# botdevhq/Mistral-5-Nano-95B-MLX-64GB

## Resumen

Mistral-5-Nano-95B-MLX-64GB es una cuantización comunitaria del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. El repositorio, publicado por el usuario `botdevhq`, ofrece una conversión a formato MLX optimizada para ejecutarse íntegramente en memoria unificada de Macs con 64 GB de RAM (chips Apple Silicon), sin descarga a SSD.

La conversión comprime los pesos de texto de 57,6 GiB a 38,38 GiB mediante una técnica propia denominada trellis, aplicada a 3,0 bits por peso en las dos matrices de cada experto enrutado de las 28 capas MoE, sobre una columna vertebral de 8 bits. El paquete completo en disco ocupa 41,50 GiB, incluyendo 3,12 GiB para la torre de visión Pixtral de carga diferida, el tokenizador y la configuración. La versión v3 declara una divergencia KL de 0,0401 frente a la conversión sin pérdida del modelo base, con 89,44 % de coincidencia top-1 y 99,45 % top-5 en un conjunto de evaluación de 64 documentos y 1.536 posiciones.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B con capacidades multimodales y de razonamiento en hardware de consumo Apple Silicon de 64 GB, algo que normalmente requiere GPUs de centro de datos. No obstante, se trata de una release no oficial, no afiliada ni respaldada por Mistral AI ni NVIDIA, y su licencia es la `mistral-5-ecosystem-open-weight-license`, cuyos términos deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 28 capas MoE, con torre de visión Pixtral |
| Parametros totales | 95B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 7B (según denominación A7B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona verificaciones de hechos plantados hasta 64.000 tokens |
| Tipos de cuantizacion | Trellis a 3,0 bits por peso en matrices de expertos + columna vertebral de 8 bits; formato MLX cuantizado |
| Idiomas soportados | 47 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | MLX + safetensors |
| Tamano en disco | 41,50 GiB (38,38 GiB pesos de texto + 3,12 GiB torre de visión, tokenizador y config) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts con 28 capas MoE y, según la model card, 56 matrices de expertos (dos por capa). El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. La cuantización de este repositorio no emplea datos de calibración: no usa conjunto de calibración, ni recuentos de enrutamiento, ni ajuste por capa. La compresión trellis a 3,0 bits se aplica de manera uniforme a las dos matrices de cada experto enrutado, sobre una columna vertebral de 8 bits heredada de la versión v2.1.

Entre las innovaciones técnicas destacadas de la conversión se incluyen: la carga diferida de la torre de visión Pixtral (que no consume memoria hasta que se envía una imagen), la inclusión en RAM de los 512 expertos enrutados (512/512) y de la cabeza MTP nativa de 3 pasos, y el cálculo de logits de salida en FP32 en la versión `botdev.11` del runtime, lo que elimina empates exactos entre los dos tokens más probables (de 35 a 0 en 1.536 posiciones). El modelo se sirve con `botdevhq/mlx-serve` v26.12.4-botdev.11 sin descarga a SSD. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en 47 idiomas, con especial atención a inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe y otros.
- Razonamiento matemático y de propósito general, con modos de esfuerzo configurables (`low` y `high`).
- Entrada de imágenes mediante torre de visión Pixtral, con carga diferida para no consumir memoria hasta recibir una imagen.
- Soporte de tool calling y function calling, compatible con el endpoint `/v1/messages` de Claude Code.
- Soporte de agentes y razonamiento multi-paso, con cabeza MTP (Multi-Token Prediction) nativa de 3 pasos.
- Modo de pensamiento configurable: la model card menciona etiquetas think y la posibilidad de desactivarlo con `thinking: {"type": "disabled"}`.
- Capacidad de extracción de información y uso de herramientas de asistente, evaluadas en la comparativa de dominios de la model card.
- Compatibilidad con clientes como Claude Code, Cursor, Cline, Open WebUI y `pi`.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse con Claude Code, Cursor o Cline mediante el endpoint compatible `/v1/messages`, ofreciendo tool calling y razonamiento multi-paso sin enviar código a servicios en la nube, gracias a que los 38,38 GiB de pesos de texto caben en RAM de un Mac de 64 GB.
- Atención al cliente multilingüe: con 47 idiomas soportados y una ventana de contexto que la model card verifica hasta 64.000 tokens en pruebas de hechos plantados, el modelo puede gestionar conversaciones multi-turno con historial extenso en español, francés, alemán y otros idiomas europeos y asiáticos.
- Análisis de documentos con imágenes: la torre de visión Pixtral permite procesar capturas, diagramas o documentos escaneados; la carga diferida evita penalización de memoria en flujos solo de texto, y la model card reporta 48/49 comprobaciones de imagen superadas bajo el límite de GPU de un Mac de 64 GB.
- Extracción estructurada de información: la model card evalúa el dominio de extracción (KL de 0,064 a 0,051 frente a v2.1), lo que lo hace adecuado para pipelines de parsing de documentos y generación de JSON estructurado con tool calling.
- Razonamiento matemático asistido: el dominio de razonamiento matemático muestra una KL de 0,095 en v3 (frente a 0,111 en v2.1), lo que permite usarlo en tutoría o verificación de cálculos en entornos educativos o de ingeniería.
- Agentes autónomos de automatización: con soporte de tool calling, modo de pensamiento configurable y cabeza MTP, el modelo puede orquestar llamadas a APIs y ejecutar tareas multi-paso en local, útil para prototipado de agentes sin coste de API.
- Desarrollo y pruebas sin conexión: al ejecutarse íntegramente en RAM con `botdev-local run 64gb`, permite a desarrolladores probar prompts, evaluar respuestas y ajustar flujos en entornos aislados o sin acceso a internet.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son métricas de fidelidad de la cuantización frente a la conversión sin pérdida del modelo base:

| Version | Disco / texto cargado | KL divergence (limite inferior) | Top-1 match | Top-5 match | Confident flips |
|---|---:|---:|---:|---:|---:|
| v3 (este repo) | 41,50 / 38,38 GiB | 0,0401 | 89,44 % | 99,45 % | 0 / 518 |
| v2.1 (spine 8-bit) | 38,86 / 35,75 GiB | 0,0472 | 89,30 % | 99,31 % | 0 / 519 |
| v2 (spine BF16) | 41,99 / 38,88 GiB | 0,0490 | 89,10 % | 99,18 % | 2 / 519 |
| v1 | 41,99 / 38,88 GiB | 0,0484 | 88,34 % | 99,45 % | 1 / 518 |

Comparaciones emparejadas: frente a v2.1, la KL baja 0,0073 (-15,3 %, intervalo del 95 % [-0,0116, -0,0033]), con 14 de 16 dominios mejores; frente a v2, baja 0,0089 (-18,2 %, intervalo [-0,0134, -0,0047]), con 15 de 16 dominios mejores. Por dominio frente a v2.1, las mayores ganancias son español (0,039 a 0,023), razonamiento matemático (0,111 a 0,095), extracción (0,064 a 0,051), uso de herramientas de asistente (0,051 a 0,039) y Go (0,026 a 0,015). La model card indica también una verificación de 12 tareas con 11/12 en esfuerzo `low` y 11/12 en `high`, igual que v2.1.

## Requisitos de hardware

- VRAM/RAM estimada: 41,50 GiB en disco; 38,38 GiB de pesos de texto cargados en RAM más 3,12 GiB para torre de visión, tokenizador y config. La model card indica que el modelo completo corre en RAM en Macs de 64 GB sin descarga a SSD.
- Hardware medido: Apple M4 Pro Mac mini de 64 GB físicos (`iogpu.wired_limit_mb=0`) y Apple M5 Ultra de 256 GB (incluyendo ejecuciones limitadas a 64 GB con `--gpu-ceiling-gib 48`).
- Compatibilidad con GPU de consumo: diseñado específicamente para Apple Silicon de 64 GB; no se indica compatibilidad con GPUs NVIDIA o AMD en la información disponible.
- Opciones de despliegue: runtime `botdevhq/mlx-serve` v26.12.4-botdev.11, cliente `botdev-local` 0.2.2 o superior (instalación vía `curl -fsSL https://bot.dev/local/install.sh | sh`), servidor OpenAI-compatible en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: la decodificación simple es entre un 3 % y un 5 % más rápida que v2.1 en modo de kernel heredado, y entre un 1 % y un 2 % más rápida en el modo de kernel rápido que `botdev.11` usa por defecto. No se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-64GB (v3) | 95B totales / ~7B activos (no verificado) | Hasta 64.000 tokens verificado en pruebas de hechos | KL 0,0401 frente a lossless; 89,44 % top-1 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX, 2.428 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | No disponible | Referencia lossless | No disponible en la información | Hugging Face (modelo base) |
| Versiones previas v1, v2, v2.1 (mismo repo) | 95B totales / ~7B activos | Igual que v3 | KL entre 0,0472 y 0,0490 | Igual que v3 | Historial de commits y tag `v1` |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~95B para Apple Silicon) en la información proporcionada.

## Limitaciones y advertencias

- Release no oficial: no está afiliada ni respaldada por Mistral AI ni NVIDIA; la calidad y el soporte dependen del mantenedor comunitario `botdevhq`.
- Licencia restrictiva: la `mistral-5-ecosystem-open-weight-license` (categoría "other") debe revisarse antes de cualquier uso comercial; no se detallan sus términos en la información disponible.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto; la cuantización introduce una divergencia KL de 0,0401 frente al modelo sin pérdida, lo que implica pequeñas diferencias de distribución en las salidas.
- Limitación de hardware: diseñado exclusivamente para Apple Silicon con 64 GB o más de memoria unificada; no es ejecutable en GPUs NVIDIA/AMD con los runtimes mencionados.
- Dependencia de runtime específico: requiere `botdevhq/mlx-serve` v26.12.4-botdev.11 y `botdev-local` 0.2.2 o superior; no se garantiza compatibilidad con otras herramientas MLX.
- Contexto: la longitud máxima de contexto no se declara explícitamente; las pruebas de hechos plantados llegan a 64.000 tokens, pero no se confirma si ese es el límite oficial.
- Idiomas: aunque se listan 47 idiomas, el rendimiento puede variar; la model card solo reporta métricas por dominio para un subconjunto (español, matemáticas, extracción, tool use, Go, Python).
- Recuento de parámetros no verificado: el tamaño de 95B totales y ~7B activos proviene de la denominación del modelo base y no ha sido verificado por el autor de la cuantización.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Guía de configuración y selección por memoria de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Script de instalación: https://bot.dev/local/install.sh
- Tag v1 del repositorio: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB/tree/v1
