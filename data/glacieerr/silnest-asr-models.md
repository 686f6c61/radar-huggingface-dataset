# Glacieerr/silnest-asr-models

## Resumen

`Glacieerr/silnest-asr-models` es un repositorio de archivos GGUF para llama.cpp que empaqueta tres modelos de la familia Qwen3 de Alibaba Cloud: Qwen3-ASR 0.6B y Qwen3-ASR 1.7B para reconocimiento automatico del habla (ASR), y Qwen3-ForcedAligner 0.6B para alineamiento forzado con marcas de tiempo a nivel de palabra. No es un modelo entrenado por el autor del repositorio, sino una recopilacion de conversiones y cuantizaciones de los pesos originales publicados en safetensors y en GGUF por el proyecto llama.cpp (ggml-org).

El interes practico del repositorio es que permite ejecutar ASR y alineamiento temporal de audio en local con llama.cpp (soporte multimodal) sin depender de los pesos en BF16 ni de infraestructura de servidor. Incluye seis archivos: tres son copias sin modificar de los GGUF de ggml-org y tres han sido convertidos o cuantizados por el autor (Qwen3-ASR 1.7B en Q5_K_M y los dos archivos de Qwen3-ForcedAligner en Q8_0). Cada modelo necesita su archivo `mmproj` correspondiente, que contiene el codificador de audio.

El repositorio se publico el 23 de diciembre de 2026, ocupa 3,8 GB en total y acumula 923 descargas. La licencia es Apache 2.0, heredada de los modelos originales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de audio (Qwen3-ASR / Qwen3-ForcedAligner); pesos en formato GGUF para llama.cpp |
| Parametros totales | 751.632.384 (metadatos del Hub para el conjunto); variantes de 0,6B y 1,7B en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (0.6B ASR, ForcedAligner y todos los `mmproj`), Q5_K_M (1.7B ASR) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b12751); originales en safetensors BF16 y GGUF BF16 |

## Arquitectura y entrenamiento

Los modelos subyacentes son Qwen3-ASR (0.6B y 1.7B) y Qwen3-ForcedAligner 0.6B, desarrollados por el equipo Qwen de Alibaba Cloud. Se trata de modelos multimodales con un codificador de audio (empaquetado en los archivos `mmproj-*`) acoplado a un modelo de lenguaje tipo transformer, disenados para transcripcion de voz y, en el caso del ForcedAligner, para producir marcas de tiempo por palabra sobre un texto de referencia.

El repositorio no ha entrenado, ajustado ni fusionado ningun modelo: solo cambia el formato y la precision de los pesos. Las conversiones se hicieron con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp b12751. La cuantizacion Q5_K_M de Qwen3-ASR 1.7B se hizo desde el GGUF BF16 de ggml-org sin matriz de importancia. Los archivos de ForcedAligner se convirtieron desde safetensors BF16 a Q8_0, incluido el `mmproj`. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) con Qwen3-ASR 0.6B y 1.7B.
- Alineamiento forzado con marcas de tiempo a nivel de palabra mediante Qwen3-ForcedAligner 0.6B.
- Ejecucion local con llama.cpp (soporte multimodal) a partir de la release b12751.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Uso conversacional (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.
- Cobertura de idiomas: no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: con Qwen3-ASR 0.6B en Q8_0 (unos 805 MB de pesos mas 214 MB de `mmproj`) se puede transcribir audio en un portatil o equipo de sobremesa sin GPU dedicada, integrandolo en un flujo con llama.cpp.
- Subtitulado con marcas de tiempo: combinando Qwen3-ASR para la transcripcion y Qwen3-ForcedAligner 0.6B para alinear el texto con el audio, se obtienen timestamps por palabra utiles para generar subtitulos SRT/VTT.
- Prototipado de asistentes de voz: el par ASR + ForcedAligner permite construir un pipeline de voz a texto con temporizacion en entornos de desarrollo sin depender de APIs en la nube.
- Procesado por lotes de archivos de audio: los GGUF de llama.cpp se pueden invocar desde scripts para transcribir carpetas completas de grabaciones de forma reproducible, verificando la integridad de cada archivo con los SHA-256 publicados.
- Evaluacion de modelos ASR: el repositorio sirve como punto de comparacion reproducible entre las variantes 0.6B (Q8_0) y 1.7B (Q5_K_M) en terminos de calidad y coste computacional.
- Integracion en aplicaciones de escritorio o edge: al no requerir servidor, los archivos se pueden empaquetar en aplicaciones locales de dictado o indexado de audio.
- Verificacion de cadena de custodia de pesos: los SHA-256 y la distincion entre archivos modificados y copias literales permiten auditar que se esta ejecutando exactamente el modelo esperado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Qwen3-ASR 0.6B Q8_0 + mmproj Q8_0, aproximadamente 1,0 GB; Qwen3-ASR 1.7B Q5_K_M + mmproj Q8_0, aproximadamente 1,8 GB; Qwen3-ForcedAligner 0.6B Q8_0 + mmproj Q8_0, aproximadamente 1,0 GB. Hay que sumar la memoria del contexto y de los buffers de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, caben en GPUs de consumo con 4 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, todas las variantes son inferiores a 2 GB de pesos.
- Opciones de despliegue: llama.cpp (release b12751, soporte multimodal); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glacieerr/silnest-asr-models (Qwen3-ASR 0.6B/1.7B + ForcedAligner) | 0,6B y 1,7B | no disponible | GGUF (Q8_0, Q5_K_M) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (original) | 1,7B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| ggml-org/Qwen3-ASR-0.6B-GGUF | 0,6B | no disponible | GGUF | Apache 2.0 | Hugging Face |

La diferencia principal frente a los originales es el formato y la precision: este repositorio ofrece GGUF listos para llama.cpp, con Q5_K_M para el 1.7B (menor tamano que BF16) y Q8_0 para el resto. Frente a los GGUF de ggml-org, anade la conversion de Qwen3-ForcedAligner y la cuantizacion Q5_K_M del 1.7B. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no ha sido creado ni respaldado por Alibaba Cloud, el equipo Qwen ni el proyecto llama.cpp; es una recopilacion de terceros.
- Tres de los seis archivos son modificados (cuantizados o convertidos); la cuantizacion Q5_K_M del 1.7B se hizo sin matriz de importancia, lo que puede degradar ligeramente la calidad frente al BF16 original.
- La cuantizacion puede introducir diferencias de transcripcion o de marcas de tiempo; conviene validar con el SHA-256 de cada archivo antes de usarlo.
- Cada modelo requiere su archivo `mmproj` correspondiente; emparejar mal el `mmproj` con el modelo produce fallos o resultados incorrectos.
- Solo se ha probado con llama.cpp release b12751; otras versiones pueden no ser compatibles con estos GGUF.
- No hay informacion sobre sesgos, cobertura de idiomas ni tasa de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion a Alibaba Cloud.
- No se documentan limites de longitud de contexto ni de duracion de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Glacieerr/silnest-asr-models
- Modelo original Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo original Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo original Qwen3-ForcedAligner 0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Codigo y informe tecnico: https://github.com/QwenLM/Qwen3-ASR
- Paper: https://arxiv.org/abs/2601.21337
- GGUF de ggml-org (Qwen3-ASR 0.6B): https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF
- GGUF de ggml-org (Qwen3-ASR 1.7B): https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
- llama.cpp (release b12751): https://github.com/ggml-org/llama.cpp/releases/tag/b12751
