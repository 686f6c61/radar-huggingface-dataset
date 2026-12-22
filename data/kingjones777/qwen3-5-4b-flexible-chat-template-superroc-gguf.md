# kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF es una cuantización en formato GGUF ROCm-FP4 del modelo distil-labs/Qwen3.5-4B-flexible-chat-template, publicada por el usuario kingjones777. Está optimizada para ejecutarse en Super Roc, un motor de inferencia local orientado a Strix Halo (Ryzen AI Max+ 395, gfx1151), y se distribuye como un único archivo de 2,5 GB con cuantización Q4_0 combinada con ROCm-FP4.

El paquete es relevante porque ofrece un build listo para usar en hardware AMD con memoria unificada, con decodificación especulativa MTP (multi-token prediction) y soporte de contexto de hasta 131.072 tokens en la configuración medida. Incluye además instrucciones de integración con Lemonade y una build preliminar para otras GPU AMD (RDNA 3, RDNA 3.5 y RDNA 4).

No se dispone de datos sobre la arquitectura interna, el número de parámetros totales ni los idiomas soportados del modelo base en la información proporcionada; el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: distil-labs/Qwen3.5-4B-flexible-chat-template; cuantización GGUF con decodificación especulativa MTP) |
| Parametros totales | no disponible (el nombre del modelo indica 4B, pero el dato no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración medida en Super Roc) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4 (archivo único: Qwen3.5-4B-Flexible-Chat-Template-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base ni su proceso de entrenamiento (datos, número de tokens, RLHF/DPO). Lo que sí se documenta es el proceso de cuantización: el modelo base se ha convertido a GGUF con cuantización Q4_0 combinada con formatos ROCm-FP4, usando una matriz de importancia (imatrix) para preservar la calidad. El archivo resultante integra un drafter MTP para decodificación especulativa, que acelera la generación al proponer varios tokens por paso.

La cuantización mantiene una perplejidad de 9,50 sobre un documento técnico en inglés de 11.000 tokens (contexto 4096), frente a 9,46 de la cuantización Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima de calidad. El build está afinado para el chip Strix Halo (gfx1151) y existe una build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Modo de razonamiento ("thinking") activable por petición mediante chat_template_kwargs.enable_thinking; en el comando de ejemplo se desactiva con --think off.
- Soporte de tool calling: en las mediciones se reportan 7/8 llamadas correctas tanto en modo required como auto.
- Decodificación especulativa con drafter MTP (--speculative mtp) para acelerar la generación.
- Caché de prompt: en el segundo turno se reutilizaron 6.961 de 6.986 tokens del prompt.
- Contexto largo de hasta 131.072 tokens en la configuración medida.
- Capacidades multilingües: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con Ryzen AI Max+ 395: el modelo se ejecuta íntegramente en memoria unificada con Super Roc y ofrece 74,23 tok/s de generación con contexto de 1K, suficiente para chat interactivo sin dependencia de la nube.
- Generación de código en local: con 107,0 tok/s de media en dos prompts de código y soporte de tool calling, es adecuado para autocompletado y asistencia de programación en entornos de desarrollo sin conexión.
- Agentes con llamadas a herramientas: la tasa de 7/8 llamadas correctas en modo required y auto permite construir flujos de agente que invocan funciones externas, aunque conviene validar las respuestas por la tasa de fallo observada.
- Procesamiento de documentos técnicos largos: el contexto de 131.072 tokens y la perplejidad de 9,50 en documentos técnicos en inglés lo hacen apto para resumen y preguntas sobre documentación extensa.
- Integración en Lemonade: el modelo se puede instalar y usar desde Lemonade con los comandos documentados (lemonade pull y lemonade chat), lo que facilita su despliegue en estaciones de trabajo AMD.
- Servidor local compatible con API de endpoints: la etiqueta endpoints_compatible y el comando superroc serve permiten exponer el modelo en 127.0.0.1:8080 como servicio HTTP para aplicaciones locales.
- Evaluación de cuantizaciones ROCm-FP4: el paquete sirve como referencia para comparar calidad (perplejidad 9,50 frente a 9,46 de Q4_K_M) y velocidad en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de rendimiento y calidad del build:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 9,50 (Q4_K_M estándar del mismo modelo: 9,46) |
| Prompt tok/s (p1k) | 2440,9 |
| Prompt tok/s (p8k) | 2321,3 |
| Generación tok/s (p1k) | 74,23 |
| Generación tok/s (p8k) | 57,82 |
| Generación de código tok/s | 107,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Tiempo de carga | 2 s |
| Contexto cargado | 131.072 tokens |

Mediciones realizadas en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una petición a la vez, el 2026-11-24.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 2.505.533.056 bytes (aproximadamente 2,5 GB); el repositorio completo mide 2,5 GB. La memoria necesaria para inferencia con contexto de 131.072 tokens es mayor que el tamaño de los pesos, pero no se publica una cifra exacta.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, el chip para el que está afinado Super Roc.
- Otras GPU AMD: build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. En GPU con menos memoria que el modelo, algunas capas se mantienen en memoria del sistema a menor velocidad.
- GPU consumer: no se documenta compatibilidad con GPU NVIDIA ni con GPU consumer de AMD distintas de las listadas; no disponible.
- Opciones de despliegue: Super Roc (superroc serve), Lemonade (llamacpp.rocm_bin apuntando a /opt/superroc/lemonade) y, por el formato GGUF, potencialmente llama.cpp/ggml, aunque solo Super Roc está documentado para este build.
- Latencia y throughput: prompt processing de 2440,9 tok/s (p1k) y 2321,3 tok/s (p8k); generación de 74,23 tok/s (p1k) y 57,82 tok/s (p8k); carga en 2 s; decodificación especulativa MTP con --min-draft-tokens 1 y --draft-depth 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF | no disponible (nombre indica 4B) | 131.072 tokens (configuración medida) | Perplejidad 9,50; 74,23 tok/s generación en Strix Halo | Apache 2.0 | GGUF en Hugging Face, ejecutable con Super Roc y Lemonade |
| distil-labs/Qwen3.5-4B-flexible-chat-template | no disponible | no disponible | no disponible | no disponible | Modelo base en Hugging Face |
| Cuantización Q4_K_M estándar del mismo modelo | no disponible | no disponible | Perplejidad 9,46 | Apache 2.0 (según modelo base) | GGUF genérico |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El build está afinado para Strix Halo (gfx1151); en otras GPU AMD solo existe una build preliminar sin velocidades publicadas y con posibles fallos.
- Si la GPU tiene menos memoria que el modelo, parte de las capas se mantienen en memoria del sistema, lo que reduce la velocidad.
- La tasa de tool calling medida es de 7/8 (87,5 %), por lo que en producción conviene validar y reintentar las llamadas fallidas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base distil-labs/Qwen3.5-4B-flexible-chat-template mantenga la misma licencia.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Las mediciones de rendimiento se hicieron con una sola petición a la vez; el throughput con concurrencia no está documentado.
- El modo "thinking" está desactivado por defecto en el comando de ejemplo y debe activarse por petición con chat_template_kwargs.enable_thinking.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF
- Modelo base: https://huggingface.co/distil-labs/Qwen3.5-4B-flexible-chat-template
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build preliminar para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
