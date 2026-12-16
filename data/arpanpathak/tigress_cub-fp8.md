# arpanpathak/tigress_cub-FP8

## Resumen

Tigress Cub v2.1 (FP8) es un checkpoint cuantizado en FP8 selectivo de un modelo Mixture-of-Experts (MoE) disperso de 26.000 millones de parametros totales y 4.000 millones activos, desarrollado por arpanpathak y obtenido mediante ajuste fino de `google/gemma-4-26B-A4B-it`. El ajuste combina SFT con LoRA en BF16 (con mascara de asistente) y alineacion DPO con LoRA sobre 64 pares, ejecutado en una Jetson AGX Thor. El modelo esta orientado a programacion de sistemas, computacion cientifica, razonamiento agentico y "humildad intelectual" (reconocer incertidumbre), segun las etiquetas del autor.

La relevancia de esta variante FP8 reside en que reduce el peso en disco a unos 28 GiB frente a los ~49 GiB del checkpoint BF16, lo que permite desplegarlo en GPUs Hopper y Ada (H100, L40S, A100 de 40/80 GB) con vLLM y cache KV en FP8, manteniendo una ventana de contexto declarada de 262.144 tokens en el ejemplo de servicio. Es un modelo multimodal imagen-texto-a-texto (pipeline `image-text-to-text`) aunque la libreria declarada es `transformers` y el pipeline de Hugging Face figura como `text-generation`.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026. La cuantizacion se realizo con `nvidia-modelopt` en modo FP8 selectivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia Gemma 4 (transformers) |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de `vllm serve --max-model-len 262144`) |
| Tipos de cuantizacion | FP8 selectivo (nvidia-modelopt); variantes disponibles: NVFP4 (~17,6 GiB), FP8 (~28 GiB), BF16 (~49 GiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 28,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture-of-Experts dispersa de 26B parametros totales y 4B activos por token. Sobre esa base, el autor aplico un ajuste fino supervisado (SFT) con LoRA en BF16 en el que se enmascaran los turnos del asistente, seguido de una alineacion DPO con LoRA sobre 64 pares de preferencias. Todo el proceso se ejecuto en una Jetson AGX Thor, lo que sugiere un flujo de trabajo orientado a hardware de borde (etiqueta `edge-ai`).

El dataset de entrenamiento es `arpanpathak/scientific-computing-and-autonomous-systems-programming`, publicado por separado bajo Apache 2.0, y cubre programacion de sistemas y computacion cientifica. La cuantizacion a FP8 se realizo con `nvidia-modelopt` de forma selectiva (no todos los tensores se cuantizan), lo que busca preservar la calidad del modelo original mientras se reduce el espacio de memoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento agentico y razonamiento multi-paso (etiqueta `agentic-reasoning`).
- Programacion de sistemas y computacion cientifica (etiquetas `systems-programming`, `scientific-computing`).
- Capacidad multimodal imagen-texto-a-texto (tag `image-text-to-text` y familia `gemma4`), aunque la model card no detalla el soporte de vision.
- Soporte de tool calling / function calling: el ejemplo de vLLM incluye `--enable-auto-tool-choice --tool-call-parser gemma4`.
- Modo de razonamiento: el ejemplo de vLLM incluye `--reasoning-parser gemma4`, lo que indica soporte de etiquetas think.
- "Humildad intelectual": el autor etiqueta el modelo con `intellectual-humility`, orientado a que el modelo reconozca incertidumbre.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Asistente de programacion de sistemas: el modelo puede generar y revisar codigo de bajo nivel (C, Rust, scripts de sistema) gracias a su ajuste especifico en `systems-programming`, integrándose en editores o pipelines de revision.
- Automatizacion de tareas cientificas: con su entrenamiento en `scientific-computing`, puede asistir en la generacion de scripts de analisis numerico, simulaciones y procesamiento de datos cientificos.
- Agentes autonomos multi-paso: su soporte de tool calling y razonamiento agentico permite construir agentes que planifican, llaman a herramientas y verifican resultados en flujos de varias etapas.
- Atencion al cliente tecnica en ingles: la ventana de contexto de 262.144 tokens permite mantener conversaciones largas con historial extenso y documentacion adjunta.
- Despliegue en hardware de borde: la variante FP8 (~28 GiB) y la NVFP4 (~17,6 GiB) estan pensadas para GPUs Hopper/Ada y Blackwell (Jetson AGX Thor, RTX 50-series), lo que facilita inferencia en entornos con memoria limitada.
- Procesamiento de documentos con imagenes: al ser un modelo imagen-texto-a-texto, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Servicio de inferencia de alto rendimiento con vLLM: el ejemplo de despliegue con cache KV en FP8, prefix caching y chunked prefill lo hace adecuado para servir peticiones concurrentes con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~28 GiB en FP8 (tamano del repo 28,8 GB); ~17,6 GiB en la variante NVFP4; ~49 GiB en BF16. A esto hay que sumar la memoria de la cache KV, que con 262.144 tokens de contexto y `--kv-cache-dtype fp8` puede ser considerable.
- GPUs recomendadas: H100, L40S, A100 40/80 GB para la variante FP8; NVIDIA Blackwell (Jetson AGX Thor, RTX 50-series, B200, Colab G4 96 GB) para la variante NVFP4; A100/H100 80 GB para BF16.
- Cabe en GPU de consumo: la variante NVFP4 (~17,6 GiB) es la mas adecuada para GPUs de consumo con 24 GB o mas (por ejemplo, RTX 50-series); la FP8 (~28 GiB) requiere al menos 32 GB de VRAM.
- Opciones de despliegue: vLLM (ejemplo oficial con `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`); el autor menciona conversion a GGUF/AWQ a partir del checkpoint BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tigress_cub-FP8 | 26B totales / 4B activos (MoE) | 262.144 tokens | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos (MoE) | no disponible | Gemma Terms of Use | Hugging Face |
| tigress_cub (NVFP4) | 26B totales / 4B activos (MoE) | 262.144 tokens | Gemma Terms of Use | Hugging Face |
| tigress_cub-BF16 | 26B totales / 4B activos (MoE) | 262.144 tokens | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes ni frente a modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Gemma 4 hereda los sesgos del modelo base, no documentados en la ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el ajuste DPO con solo 64 pares es limitado para mitigar alucinaciones.
- Limitaciones de contexto o idioma: solo ingles; el contexto de 262.144 tokens esta declarado en el ejemplo de vLLM, pero no se documenta el rendimiento real en contextos largos.
- Restricciones de licencia: el modelo se rige por los Gemma Terms of Use, que imponen condiciones de uso (incluidas obligaciones de atribucion y restricciones de uso comercial) distintas de una licencia open source permisiva. El dataset de entrenamiento se publica aparte bajo Apache 2.0.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado recientemente (16 de diciembre de 2026), por lo que no hay evidencia de uso en produccion ni validacion comunitaria. La cuantizacion FP8 selectiva puede degradar ligeramente la calidad respecto al BF16; se recomienda validar en la tarea concreta.
- El pipeline declarado en Hugging Face es `text-generation`, pero las etiquetas indican `image-text-to-text`; conviene verificar el soporte multimodal real antes de usarlo con imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpanpathak/tigress_cub-FP8
- Variante NVFP4: https://huggingface.co/arpanpathak/tigress_cub
- Variante BF16: https://huggingface.co/arpanpathak/tigress_cub-BF16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/arpanpathak/scientific-computing-and-autonomous-systems-programming
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Demo en Google Colab (openBatarangs): https://raw.githubusercontent.com/arpanpathak/openbatrangs/main/colab/tigress_cub_demo.sh
