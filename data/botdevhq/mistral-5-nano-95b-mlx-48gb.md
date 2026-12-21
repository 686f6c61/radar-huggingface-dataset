# botdevhq/Mistral-5-Nano-95B-MLX-48GB

## Resumen

Mistral-5-Nano-95B-MLX-48GB es una cuantización comunitaria en formato MLX del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, desarrollado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La versión publicada por el usuario `botdevhq` comprime los pesos originales (57,6 GiB) hasta 32,78 GiB en disco (29,66 GiB de pesos de texto más 3,12 GiB para la torre de visión Pixtral cargada de forma diferida), con el objetivo de que el modelo completo quepa en la memoria unificada de un Mac de 48 GB de Apple Silicon sin descarga a SSD.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo MoE de gran tamaño en hardware de consumo Apple mediante una compresión personalizada denominada "trellis", que asigna más bits a las diez capas MoE más sensibles y menos al resto (entre 1,5 y 3,0 bits por peso en los expertos enrutados, con una columna vertebral en 8 bits). Incluye además soporte de visión, una cabeza MTP (multi-token prediction) nativa de 3 pasos y compatibilidad con la API de Claude Code (`/v1/messages`). No es una publicación oficial de Mistral AI ni de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de visión Pixtral y cabeza MTP de 3 pasos |
| Parámetros totales | 95B (según el nombre del modelo base; recuento sin verificar según la ficha de HF) |
| Parámetros activos | ~7B (A7B, según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Trellis personalizada: columna vertebral 8 bits; expertos enrutados a 3,0/2,0 bits (9 capas), 2,5/2,0 bits (1 capa) y 2,5/1,5 bits (18 capas) |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre específico) |
| Formato de pesos | MLX safetensors (32,78 GiB en disco; 29,66 GiB de texto) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 95B parámetros totales y ~7B activos por token, preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. La ficha de Hugging Face no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La contribución específica de esta publicación comunitaria es el esquema de compresión "trellis" aplicado sobre los expertos enrutados, que mantiene una columna vertebral en 8 bits y distribuye el presupuesto de bits de forma no uniforme: las diez capas MoE más sensibles reciben más bits (3,0/2,0 y 2,5/2,0) y las dieciocho restantes operan a 2,5/1,5 bits. La versión v3 mejora la fidelidad frente a v2.1 (divergencia KL 0,0869 frente a 0,1072, un 19% menor) y frente a v1 (0,1665). Incluye además una cabeza MTP nativa de 3 pasos, la torre de visión Pixtral cargada de forma diferida (no consume memoria hasta que se envía una imagen) y cálculo de logits de salida en FP32 en el runtime `botdev.11`, lo que elimina empates exactos entre los dos tokens más probables.

## Capacidades

- Generación de texto en 49 idiomas, con mejoras destacadas en alemán, chino, francés y Python según las mediciones de la v3.
- Razonamiento y generación de código (se mencionan dominios de Python, Go y código web en las evaluaciones).
- Entrada de imágenes mediante la torre de visión Pixtral (48/49 comprobaciones superadas en M5 Ultra, 47/49 en M4 Pro).
- Soporte de tool calling y function calling, con compatibilidad con `/v1/messages` y `/v1/messages/count_tokens` de Claude Code.
- Modo de razonamiento desactivable mediante `thinking: {"type": "disabled"}`.
- Cabeza MTP (multi-token prediction) de 3 pasos para decodificación especulativa (aproximadamente un 6% más lenta en una única petición según la model card).
- Capacidad de agentes y razonamiento multi-paso (soportada por la API de mensajes compatible con Claude Code).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede servir como backend de Claude Code, Cursor, Cline o `pi` mediante la API `/v1/messages`, ejecutándose íntegramente en memoria unificada sin conexión a la nube.
- Atención al cliente multilingüe: con 49 idiomas soportados y tool calling, puede gestionar conversaciones multi-turno e invocar funciones de consulta de pedidos o tickets.
- Análisis de documentos con imágenes: la torre Pixtral permite extraer texto de capturas o escaneos (OCR) y razonar sobre ellos sin coste de memoria hasta que se envía la imagen.
- Generación de código en pipelines de desarrollo: integrable vía API compatible con OpenAI en `http://127.0.0.1:8080/v1` para autocompletado, revisión de código o generación de tests.
- Investigación sobre cuantización MoE: el repositorio documenta métricas de divergencia KL, coincidencia top-1/top-5 y "confident flips" que sirven de referencia para estudiar el impacto de la compresión no uniforme en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon sin salida a red, es adecuado para datos sensibles que no pueden enviarse a servicios en la nube.
- Evaluación de modelos de visión en local: con la torre Pixtral cargada de forma diferida, se pueden procesar imágenes en Mac de 48 GB sin penalización de memoria en modo texto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente a la conversión MLX sin pérdida del modelo base (64 documentos, 16 dominios, 1.536 posiciones, MTP desactivado, top-20 logprobs, greedy):

| Versión | Disco / texto cargado | Divergencia KL (cota inferior) | Coincidencia top-1 | Coincidencia top-5 | Confident flips |
|---|---:|---:|---:|---:|---:|
| v3 (este repo) | 32,78 / 29,66 GiB | 0,0869 | 84,05% | 98,70% | 3 / 519 |
| v2.1 (columna 8 bits) | 30,99 / 27,88 GiB | 0,1072 | 82,80% | 98,15% | 6 / 520 |
| v2 (columna BF16) | 34,11 / 31,00 GiB | 0,1062 | 82,45% | 97,81% | 6 / 520 |
| v1 | 34,11 / 31,00 GiB | 0,1665 | 79,16% | 96,96% | 18 / 518 |

- Diferencia KL emparejada frente a v2.1: -0,0205 (intervalo del 95% [-0,0313, -0,0109]).
- Diferencia KL emparejada frente a v2: -0,0194 (intervalo del 95% [-0,0286, -0,0112]).
- 14 de 16 dominios mejoraron frente a v2.1; las mayores ganancias fueron alemán (0,190 → 0,081), chino (0,210 → 0,124), Python (0,111 → 0,050) y francés (0,153 → 0,108). Go empeoró (0,032 → 0,047, 46 posiciones).
- Velocidad: +1% a +2% en decodificación plana frente a v2.1 en una petición y en 4 u 8 chats sobre M5 Ultra; MTP aproximadamente un 6% más lento en una petición.
- Visión: 48/49 comprobaciones de imagen en M5 Ultra y 47/49 en M4 Pro (7 imágenes leídas correctamente; un fallo OCR 0/O y un cambio de redacción tras la imagen).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,78 GiB en disco; 29,66 GiB de pesos de texto cargados en RAM; la torre de visión (3,12 GiB) se carga de forma diferida.
- Hardware objetivo: Macs con Apple Silicon de 48 GB de memoria unificada (el runtime `botdevhq/mlx-serve` v26.12.4-botdev.11 sirve el modelo sin descarga a SSD).
- El autor advierte que la v3 no se ha ejecutado en un Mac físico de 48 GB: las mediciones se hicieron en un M5 Ultra de 256 GB y en un Mac mini M4 Pro de 64 GB limitado a 36 GiB de GPU (`--gpu-ceiling-gib 36`), por lo que deben tratarse como evidencia y no como prueba.
- Requisitos de software: macOS 26.2 o superior, runtime `botdev-local` 0.2.2 o superior (descarga un runtime precompilado v26.12.4-botdev.11 y verifica los pesos con SHA-256).
- Despliegue: servidor local en `http://127.0.0.1:8080/v1` compatible con OpenAI; opción `--no-vision` para servir solo texto.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de 32 GB; el requisito mínimo práctico es un Mac de 48 GB de memoria unificada.
- Latencia y throughput: no disponibles en términos absolutos; solo se reportan mejoras relativas (+1% a +2% frente a v2.1, MTP ~6% más lento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-48GB (v3) | 95B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) | Cuantización MLX trellis para Mac de 48 GB; 32,78 GiB en disco; visión Pixtral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | No disponible | Hugging Face (mistralai) | Modelo base sin cuantizar; 57,6 GiB en disco |
| v2.1 del mismo repo | 95B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) | 30,99 GiB en disco; KL 0,1072 |
| v1 del mismo repo | 95B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq, tag v1) | 34,11 GiB en disco; KL 0,1665 |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de Mistral AI ni de NVIDIA; es una cuantización comunitaria no afiliada ni respaldada por los autores del modelo base.
- La v3 no se ha probado en un Mac físico de 48 GB: las mediciones se realizaron con límite de GPU simulado en máquinas de 64 GB y 256 GB.
- La cuantización introduce pérdida de fidelidad: divergencia KL de 0,0869 y 3 "confident flips" sobre 519 posiciones frente a la conversión sin pérdida.
- El dominio de código Go empeoró ligeramente frente a v2.1 (KL 0,032 → 0,047); el código web quedó sin cambios.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" con nombre específico: es necesario revisar `LICENSE.md` antes de uso comercial, ya que no se detallan aquí sus restricciones.
- El modelo es un MoE de 95B parámetros: aunque solo ~7B estén activos, la memoria necesaria para cargar todos los expertos (29,66 GiB de texto) limita su ejecución a equipos con al menos 48 GB de memoria unificada.
- Riesgo de alucinación estándar en modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- La longitud de contexto no está documentada en la ficha; no debe asumirse un valor concreto sin consultar el modelo base.
- El runtime requiere macOS 26.2 o superior y Apple Silicon; no es portable a Linux/Windows ni a GPUs NVIDIA/AMD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `mlx-serve`: https://github.com/botdevhq/mlx-serve
- Guía de instalación y selección por memoria de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Tag v1 del repositorio: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB/tree/v1
