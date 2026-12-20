# emee-ai/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es el drafter DFlash-2 en BF16 para decodificación especulativa del modelo base Muse-Glimmer-1.5-30B, publicado por Meta Superintelligence Labs y redistribuido por el usuario emee-ai en Hugging Face. No es un modelo de lenguaje autónomo, sino un componente auxiliar de unos 2.772 millones de parámetros (5,5 GB en safetensors) que predice tokens candidatos para acelerar la inferencia del modelo principal de 29,6B parámetros.

El modelo base es un transformer causal denso con un encoder de percepción ViT-G/14 de unos 1,8B parámetros, contexto de más de 1 millón de tokens, atención con patrón `[Local, Local, Local, Global]` y ventana deslizante de 2048, orientado a flujos agénticos y programación en despliegues locales. La relevancia de este repositorio concreto reside en que habilita decodificación especulativa con cuantización W4A16 (NVFP4 o INT4) sobre hardware de consumo, reduciendo la latencia sin degradar la calidad del modelo principal.

La licencia es Apache 2.0, lo que permite uso comercial, modificación y redistribución con atribución. El conocimiento del modelo base tiene fecha de corte 2026-02-28 y su fecha de publicación es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (5 capas) para decodificación especulativa del modelo base Dense Causal Transformer con Perception Encoder |
| Parametros totales | 2.772.159.744 (drafter); modelo base: ~29,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M+ tokens (heredada del modelo base) |
| Tipos de cuantizacion | W4A16 NVFP4 (bloques 1x16) y W4A16 INT4 (grupo 256) en atención, MLP y proyección de características; sin cuantización de activaciones ni KV-cache en el drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente el drafter DFlash-2, una red de 5 capas y aproximadamente 2,8B parámetros entrenada mediante QAT W4A16 sobre el modelo base Muse-Glimmer-1.5-30B. Su función es generar borradores de tokens que el modelo principal verifica en paralelo, técnica conocida como decodificación especulativa. El drafter se distribuye en BF16 en este repo, mientras que las variantes cuantizadas NVFP4 e INT4 se publican en el mismo esquema de cuantización que el modelo base.

El modelo base, del que depende este drafter, es un transformer causal denso de 29,6B parámetros con dimensión oculta 6656, 52 capas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, codificación posicional RoPE con theta 500.000 aplicada solo en capas locales, y vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). Incluye un encoder de percepción ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen. El entrenamiento del modelo base combina datos multimodales públicos, datos de terceros e información de productos de Meta, curados por proveedores externos y personal de Meta. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica destacable es la combinación de destilación con conciencia de cuantización (QAD) y decodificación especulativa con DFlash-2, que según la model card reduce la pérdida de precisión a un 1,3% de media en NVFP4 frente al 2,0% en INT4, con un consumo de memoria similar entre ambos esquemas.

## Capacidades

- Generación de texto en el modelo base (el drafter por sí solo no genera respuestas completas).
- Razonamiento y uso de herramientas: el modelo base está optimizado para trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas.
- Capacidades agénticas y de programación multi-paso.
- Soporte multimodal de entrada: texto, imagen y vídeo; salida solo texto.
- Contexto largo de más de 1M de tokens para flujos de trabajo prolongados.
- Decodificación especulativa: el drafter acelera la inferencia del modelo base en hardware compatible.
- Compatibilidad con cuantización NVFP4 e INT4 para despliegue local.
- El motor muse-inference soporta tool calling y múltiples sesiones mediante servidor HTTP local.

## Casos de uso

- Aceleración de inferencia local del modelo base: integrar el drafter DFlash-2 en un pipeline de decodificación especulativa con Muse-Glimmer-1.5-30B para reducir la latencia de generación en GPU de consumo, aprovechando su formato W4A16 y su tamaño reducido de 2,8B parámetros.
- Asistentes de programación en estación de trabajo: el modelo base con este drafter puede servir autocompletado y generación de código en un servidor HTTP local (muse-inference) que las herramientas de desarrollo consumen mediante tool calling.
- Flujos agénticos de larga duración: tareas de varios pasos con contexto superior a 1M de tokens, donde la decodificación especulativa compensa el coste computacional de secuencias largas.
- Atención al cliente multimodal: el modelo base acepta imágenes y vídeo además de texto, y el drafter acelera las respuestas en conversaciones multi-turno con ventana extendida.
- Análisis de documentos extensos con imágenes: procesamiento de informes, capturas o vídeos junto a texto largo, con hasta 4.096 tokens visuales por imagen.
- Despliegue en hardware sin Tensor Cores NVFP4: la variante INT4 del drafter permite servir el modelo base en Apple M5+, GPU NVIDIA pre-Blackwell, AMD/Intel o CPU con activaciones INT8 nativas.
- Evaluación comparativa de técnicas de decodificación especulativa: el repo sirve como referencia reproducible para medir el impacto de DFlash-2 en throughput y calidad frente a decodificación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta la pérdida media de precisión de las variantes cuantizadas del modelo base: 1,3% en NVFP4 y 2,0% en INT4 frente al modelo en BF16. No se incluyen cifras de MMLU, HumanEval, GSM8K ni de velocidad de decodificación especulativa.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 5,5 GB en BF16 (tamaño del repo); en W4A16 NVFP4 o INT4 el consumo se reduce a una fracción de esa cifra, aunque la model card indica que ambos esquemas cuantizados tienen un consumo de memoria similar entre sí.
- VRAM del modelo base: no disponible en la información proporcionada; con 29,6B parámetros en BF16 requeriría del orden de 60 GB, y en NVFP4/INT4 aproximadamente 15-20 GB, pero son estimaciones no confirmadas por la model card.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel GPU y CPU para INT4 con activaciones INT8.
- Hardware de consumo: el drafter en cuantización W4A16 cabe en GPU de consumo; el modelo base completo en cuantización NVFP4/INT4 podría caber en GPU de 24 GB, aunque no se confirma en la documentación.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion) con servidor HTTP local; la model card menciona que el soporte nativo en motores upstream está pendiente. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (drafter DFlash-2) | 2,77B (drafter) | 1M+ (heredado del base) | Apache 2.0 | Hugging Face, 9 descargas |
| Muse-Glimmer-1.5-30B (modelo base) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face, colección oficial |
| Drafters especulativos de otros modelos | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de modelos drafter comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene solo el drafter, no el modelo base; sin Muse-Glimmer-1.5-30B no es funcional por sí solo.
- El soporte nativo en motores de inferencia upstream (vLLM, llama.cpp, etc.) no está confirmado; la model card remite a una guía temporal de inicio.
- No se han publicado benchmarks de calidad ni de velocidad; no es posible validar empíricamente las ganancias de la decodificación especulativa.
- Los idiomas soportados no están documentados.
- La cuantización introduce degradación de precisión (1,3% NVFP4, 2,0% INT4 según el autor), con riesgo de alucinación y errores en tareas sensibles a la precisión numérica.
- La fecha de corte de conocimiento es 2026-02-28; el modelo no conoce información posterior.
- El modelo base se entrenó con datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- El número de descargas (9) y likes (0) es muy bajo, por lo que la validación comunitaria es escasa.
- Licencia Apache 2.0: permite uso comercial, pero exige atribución y conservación del aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización NVFP4: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
