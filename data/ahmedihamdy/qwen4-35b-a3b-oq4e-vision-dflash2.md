# ahmedihamdy/Qwen4-35B-A3B-oQ4e-vision-DFLASH2

## Resumen

`ahmedihamdy/Qwen4-35B-A3B-oQ4e-vision-DFLASH2` es un paquete de inferencia para Apple Silicon que combina tres piezas: el modelo objetivo Qwen 4 35B-A3B en cuantización mixta oQ4e (procedente de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`), su torre de visión en bf16 y el modelo borrador DFlash2 de Inco AI (`incoai/Qwen4-35B-A3B-DFlash2`) empaquetado en el subdirectorio `drafter/`. El objetivo es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, capaz de leer texto e imágenes, razonar antes de responder, invocar herramientas y manejar hasta 1.048.576 tokens de contexto.

La particularidad del paquete es la decodificación especulativa: mientras el modelo grande genera, el borrador DFlash2 propone en paralelo los siguientes tokens y el objetivo los verifica en una única pasada por lotes, de modo que cada acierto ahorra una decodificación secuencial. Además, incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros en 4 bits (11,92 GB) que reside en SSD y se lee bajo demanda por token, lo que permite ejecutar el modelo en Macs de 32 GB o más con velocidad completa y en equipos con menos memoria mediante streaming de expertos.

El paquete está pensado para la aplicación Astronomical (macOS 14 o superior, Apple Silicon), una app de código abierto para ejecutar modelos en local. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen 4, `qwen4_moe`) con atención de hiperconexión; torre de visión de 27 bloques |
| Parametros totales | 35B (declarado en el nombre y la model card; recuento no verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | oQ4e mixed-precision (4 bits); drafter empaquetado a 4-bit affine con group size 64; torre de visión en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`), 7 shards de pesos del objetivo + drafter empaquetado en `drafter/` |
| Parametros del encoder de visión | 446,6M en bf16 |
| Tabla de embeddings n-gram | 20B en 4 bits, 11,92 GB, residente en SSD |
| Tamano del repo | 35,6 GB (descarga de la app: ~33,18 GB) |
| Pipeline | `image-text-to-text` (multimodal) |

## Arquitectura y entrenamiento

El modelo objetivo es un MoE de Qwen 4 con 35B parámetros totales y 3B activos por token, cuantizado en precisión mixta oQ4e. El paquete no reentrena ni recuantiza el objetivo: los 7 shards de pesos, el índice de shards, la configuración, `oq_imatrix_report.json`, las configuraciones de procesador, `tiktoken.model` y los scripts de tokenizer son los ficheros sin modificar de la revisión `1818a053e7a73515b84be7661dd628c4db7e375f` de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`. La torre de visión (27 bloques, 446,6M parámetros, bf16) viaja intacta dentro de los shards del objetivo, junto con `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`.

La innovación técnica principal es la decodificación especulativa con DFlash2. En cada ronda, el borrador lee estados ocultos de un solo flujo del objetivo, extraídos de las entradas de atención de hiperconexión tras las capas 19, 23, 27, 31 y 35, y propone una continuación de 3 tokens más allá del token actual. El objetivo verifica las 4 filas en una sola pasada y conserva todos los tokens con los que coincide, más uno propio. Astronomical mide el rendimiento sobre la marcha y vuelve a decodificación simple cuando las rondas dejan de compensar; según la model card, DFlash2 acelera la decodificación en texto estructurado (matemáticas y código de contexto largo) muy por encima de la decodificación simple y de MTP. El drafter se distribuye ya empaquetado por `astronomical quantize drafter`: 47 capas lineales empaquetadas a 4-bit affine (group size 64) y los otros 34 tensores byte a byte idénticos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento previo a la respuesta (modo de pensamiento).
- Comprensión de imágenes y vídeo: pipeline `image-text-to-text` con torre de visión bf16 y preprocesadores de imagen y vídeo.
- Llamada a herramientas (tool calling / function calling).
- Ejecución como agente de programación: la model card documenta `astronomical launch claude`, `codex` y `opencode`.
- Contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa integrada con DFlash2 y soporte de MTP (multi-token prediction).
- Compatibilidad con clientes que hablan la API de OpenAI o Anthropic a través de la API local de Astronomical.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Asistente local con privacidad total en Mac: Astronomical ejecuta el modelo sin salida de datos a la red; el contexto de 1M tokens permite cargar documentación extensa y conversar sobre ella en una sola sesión.
- Agente de programación en terminal: `astronomical launch claude` o `codex` conectan el modelo como backend de un agente de código; la decodificación especulativa DFlash2 acelera la generación de código de contexto largo.
- Análisis de imágenes y vídeo: `astronomical respond "What is in this image?" --image photo.png` usa la torre de visión para describir o extraer información de capturas, diagramas o fotogramas.
- Automatización de tareas estructuradas (matemáticas, extracción de datos): la model card indica que DFlash2 rinde especialmente bien en texto estructurado, por lo que es adecuado para pipelines de cálculo y parseo repetitivo.
- Integración con herramientas externas vía API local: cualquier cliente compatible con OpenAI o Anthropic puede apuntar a la API local de Astronomical y usar el modelo con tool calling.
- Uso en equipos con poca memoria: con unos 4,97 GB de memoria de modelo, Astronomical mantiene los expertos activos en RAM y hace streaming del resto desde SSD, lo que permite ejecutar el modelo en Macs por debajo de 32 GB a costa de velocidad.
- Evaluación e investigación de decodificación especulativa: el paquete incluye el drafter y las métricas de rendimiento de Astronomical, útil para estudiar el equilibrio entre aceptación de borradores y coste de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: unos 33,18 GB de descarga (incluye la tabla n-gram de 11,92 GB residente en SSD y el drafter empaquetado de 0,38 GB); el repo ocupa 35,6 GB.
- Memoria para velocidad completa: unos 22,49 GB de memoria de modelo (pesos residentes, torre de visión, drafter y búferes de trabajo), en la práctica un Mac con 32 GB o más.
- Memoria mínima: unos 4,97 GB de memoria de modelo, con streaming de expertos desde SSD.
- Plataforma: Apple Silicon con macOS 14 o superior; librería `mlx`, no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: solo se activa cuando el modelo y el drafter están residentes en memoria.
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que DFlash2 acelera la decodificación en texto estructurado frente a decodificación simple y MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-vision-DFLASH2 (este) | 35B totales / 3B activos | 1.048.576 | Si (446,6M bf16) | Apache 2.0 | MLX / Astronomical (Apple Silicon) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | Si (incluida en el paquete) | Apache 2.0 | MLX |
| incoai/Qwen4-35B-A3B-DFlash2 | Borrador de decodificacion especulativa | no disponible | no disponible | no disponible | MLX |

El paquete se diferencia de sus dos modelos base por integrar el drafter DFlash2 preempaquetado y la torre de visión en una sola descarga. No se dispone de datos de rendimiento comparado con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modo de razonamiento previo no elimina el riesgo.
- Restricción de plataforma: requiere Apple Silicon y la librería MLX; no hay rutas de despliegue para GPU NVIDIA ni para servidores estándar.
- El rendimiento de la decodificación especulativa depende de que el modelo y el drafter quepan en memoria; con streaming de expertos no se activa.
- La tabla n-gram de 11,92 GB se lee desde SSD bajo demanda, lo que introduce dependencia del almacenamiento y de su velocidad.
- El recuento de parámetros no está verificado según la propia información de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (`mlx-community/Qwen4-35B-A3B-oQ4e-mtp` e `incoai/Qwen4-35B-A3B-DFlash2`) y de la app Astronomical.
- El paquete tiene 2 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Qwen4-35B-A3B-oQ4e-vision-DFLASH2
- Modelo base objetivo: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Astronomical (web): https://getastronomical.com/
- Astronomical (releases): https://github.com/aosama/astronomical/releases/latest
- API local de Astronomical: https://getastronomical.com/local-api.html
