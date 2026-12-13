# KarthikKB1998/CARD-Qwen3-4B-Phase1

## Resumen

CARD-Qwen3-4B-Phase1 es el checkpoint intermedio de la Fase 1 del proyecto CARD (Cross-component Audio Representation Distillation), presentado en el articulo "CARD: Cross-component Audio Representation Distillation for Encoder-Free Audio Captioning" para IEEE SLT 2026. Lo desarrolla Karthik Bharadhwaj Kolluri (usuario KarthikKB1998) y propone un enfoque de captioning de audio sin encoder dedicado: en lugar de un encoder acustico separado, se acopla un proyector de audio ligero a un LLM congelado, Qwen3-4B, y se entrena mediante destilacion de conocimiento desde un teacher CLAP-HTSAT congelado.

El modelo combina un proyector convolucional de 13,2 M de parametros con un adaptador LoRA de rango 16 sobre las siete proyecciones lineales de los 36 bloques de Qwen3-4B. Se entrena sobre aproximadamente 276.000 pares audio-caption procedentes de WavCaps, Auto-ACD, AudioCaps, Clotho y MACS, mas 50.000 ejemplos de texto de Infinity-Instruct intercalados. La innovacion central es la destilacion por componentes: las etapas tempranas (perceptuales) del teacher CLAP se destilan en el proyector y las etapas tardias (semanticas) en los adaptadores LoRA del LLM.

Es relevante ahora porque demuestra que un LLM de texto puro de 4B puede adquirir capacidades de comprension acustica sin un encoder especializado, reduciendo el coste de inferencia. No obstante, este checkpoint concreto es material de investigacion: no esta adaptado al formato de caption y rinde muy por debajo de sus descendientes de Fase 2. Su utilidad principal es como punto de partida para fine-tuning propio o para estudiar los cabezales de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM decoder-only (Qwen3-4B congelado) + proyector de audio convolucional + LoRA; sin encoder acustico en inferencia |
| Parametros totales | 4B (backbone) + 13,2 M (proyector) + adaptador LoRA r=16 (66 MB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, proyector fp32, cabezales de destilacion) |

## Arquitectura y entrenamiento

El backbone es Qwen3-4B, mantenido congelado. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 16, con dropout 0, en las siete proyecciones lineales (q, k, v, o, gate, up, down) de los 36 bloques. La entrada de audio pasa por un proyector de 13,2 M de parametros compuesto por Conv1d 64->512 con stride 2, Conv1d 512->2560 con stride 2, LayerNorm, una capa Linear 2560->2560 y posiciones aprendidas. Los tokens de audio atienden de forma bidireccional, mientras que el texto mantiene atencion causal.

El entrenamiento usa destilacion desde `laion/clap-htsat-fused` congelado. Las cuatro salidas de etapa de HTSAT (192, 384, 768 y 768 dimensiones) son los objetivos: las etapas 0-1 se destilan en el proyector mediante MLPs ProjectorHead (2560->768->192 y 2560->768->384) con coseno sobre media agrupada; las etapas 2-3 se destilan en los estados ocultos de los tokens de audio de los bloques 0-8 y 9-11 del LLM mediante proyecciones LLMHead (RMSNorm + Linear 2560->768) con coseno a nivel de token. La perdida total es L_cap + L_proj + L_llm con lambda_proj = lambda_llm = 1. Los datos cubren una epoca: WavCaps 140.750, Auto-ACD 82.268, AudioCaps 45.178, Clotho 3.839, MACS 3.930 y 50.000 ejemplos de texto de Infinity-Instruct en lotes de modalidad pura. Optimizacion con AdamW, betas (0,9, 0,95), lote efectivo 64, lr 2e-4 constante con 200 pasos de warmup y grad clip 1,0, sobre 2 x A6000 de 48 GB.

## Capacidades

- Captioning de audio ambiental: genera descripciones textuales de clips de 10 segundos de sonidos ambientales (no transcripcion de voz).
- Destilacion cross-component: el proyector y el LoRA codifican informacion acustica de las etapas perceptual y semantica de CLAP.
- Comprension acustica transferible: sin ver datos de QA, alcanza 76,98 % de precision zero-shot en Clotho-AQA binario, frente al 60,47 % de la variante sin destilacion.
- Capacidades de texto heredadas de Qwen3-4B mediante el adaptador LoRA (razonamiento, codigo, matematicas), aunque el checkpoint no esta optimizado para ellas.
- Soporte de tool calling y function calling: no disponible de forma especifica en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo thinking no documentado; vision y audio de entrada solo en formato de captioning.

## Casos de uso

- Punto de partida para fine-tuning de Fase 2: el repositorio esta disenado para que un investigador entrene su propia adaptacion al formato de caption sobre AudioCaps o Clotho, partiendo de un modelo que ya ha absorbido representaciones acusticas del teacher.
- Estudio de destilacion cross-component: los cabezales ProjectorHead y LLMHead permiten analizar que informacion acustica se inyecta en el proyector frente a los bloques del LLM, util para publicaciones sobre representaciones multimodales.
- Investigacion en captioning sin encoder: sirve como referencia reproducible para comparar arquitecturas encoder-free frente a enfoques con encoder acustico dedicado, con una configuracion de entrenamiento documentada (2 x A6000, 48 GB).
- Base para clasificacion de eventos sonoros: la precision zero-shot del 76,98 % en Clotho-AQA sugiere que las representaciones aprendidas pueden reutilizarse en tareas de QA acustico tras un fine-tuning ligero.
- Desarrollo de pipelines de audio-texto de bajo coste: al eliminar el encoder en inferencia, el modelo resultante tras Fase 2 ocupa menos memoria y simplifica el despliegue en comparacion con arquitecturas encoder-decoder.
- Reproduccion de resultados del paper: permite verificar las cifras de la Tabla IV y de la seccion IV-C con el codigo publicado, incluyendo la comparacion entre variantes con y sin destilacion.

## Benchmarks y rendimiento

Datos publicados en la model card (paper, seccion IV-C y tabla IV):

| Modelo | Clotho-AQA binario zero-shot (%) | AudioCaps CIDEr-D | Clotho CIDEr-D |
|---|---|---|---|
| Phase 1, CARD (este repo) | 76,98 | 10,3 | 6,3 |
| Phase 1, sin destilacion | 60,47 | no disponible | no disponible |
| Phase 2 (Clotho) de este checkpoint | 78,64 | no disponible | 27,5 |
| Phase 2 (AudioCaps) de este checkpoint | 75,10 | 55,4 | no disponible |
| Phase 2 fine-tuned en Clotho-AQA (referencia) | 80,72 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3-4B en fp16 requiere aproximadamente 8 GB, mas el proyector (53 MB en fp32) y el adaptador LoRA (66 MB); en total, en torno a 9-10 GB en fp16.
- GPU recomendadas: A6000 48 GB (usada en entrenamiento, 2 unidades), RTX 5090 (probada por el autor, con CUDA 12.8), A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en fp16; con cuantizacion del backbone cabria en 8 GB, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: el paquete propio `card` (instalable desde el repositorio de GitHub) con `load_card`; requiere torch 2.7.1, transformers 4.53.1, peft 0.18.1, torchaudio y soundfile. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de plataforma: en GPUs Blackwell (RTX 50) hay que instalar primero la build CUDA 12.8 de PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARD-Qwen3-4B-Phase1 | 4B + 13,2 M proyector | no disponible | Encoder-free con destilacion CLAP | Apache-2.0 | Hugging Face |
| CARD-Qwen3-4B-AudioCaps | 4B + proyector | no disponible | Fase 2 sobre AudioCaps (CIDEr-D 55,4) | Apache-2.0 | Hugging Face |
| CARD-Qwen3-4B-Clotho | 4B + proyector | no disponible | Fase 2 sobre Clotho (CIDEr-D 27,5) | Apache-2.0 | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | LLM de texto puro | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros sistemas de captioning de audio en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Checkpoint de investigacion: no es un captioner listo para produccion; sin Fase 2 rinde solo 10,3 CIDEr-D en AudioCaps y 6,3 en Clotho.
- Solo ingles y ventanas de audio de 10 segundos; no transcribe voz, solo describe sonidos ambientales.
- Hereda los sesgos de los datasets de caption (WavCaps, Auto-ACD, AudioCaps, Clotho, MACS) y de Qwen3-4B.
- Riesgo de alucinacion en las descripciones generadas, especialmente con audio fuera de dominio.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de robustez fuera de Clotho-AQA.
- El repositorio no incluye un `llm/` fusionado: el loader reconstruye el modelo mezclando el adaptador con Qwen/Qwen3-4B, lo que anade una dependencia de versiones concretas (transformers 4.53.1, peft 0.18.1).
- Licencia Apache-2.0, compatible con uso comercial, pero el autor no garantiza idoneidad para produccion.
- Los cabezales de destilacion (projector_heads, llm_heads) son solo para entrenamiento y no forman parte de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Phase1
- Codigo: https://github.com/KarthikKolluriKB/CARD
- Pagina del proyecto: https://karthikbharadhwajkb.github.io/CARD/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Teacher CLAP: https://huggingface.co/laion/clap-htsat-fused
- Checkpoint Fase 2 AudioCaps: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-AudioCaps
- Checkpoint Fase 2 Clotho: https://huggingface.co/KarthikKB1998/CARD-Qwen3-4B-Clotho
