# florian862-art/ERNIE-5.5-Flash-Preview-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Basalt es un empaquetado cuantizado en formato nativo `.basalt` v2 del modelo `baidu/ERNIE-5.5-Flash-Preview`, publicado por el usuario `florian862-art`. Se trata de una conversión determinista sin recualificación ni reentrenamiento que preserva bit a bit los códigos `MXFP4` y las escalas `UE8M0` de los 42 capas MoE con 512 expertos enrutados cada una, y mantiene el tronco denso en `Q8_0`, `BF16` y `F32`. El paquete incluye el tokenizador, la plantilla de chat y un drafter especulativo DSpark de 3 etapas.

El modelo base es un transformer MoE de Baidu con capacidades de razonamiento (`<ernie:think>` con `reasoning_effort`) y tool calling paralelo en XML (`<ernie:tool_call>`). El pack está orientado a estaciones de trabajo con GPU NVIDIA Blackwell (`sm_120`) y requiere aproximadamente 152,6 GiB de RAM+VRAM cargados, con 192 GB de RAM del sistema recomendados y una o dos GPU de 16–32 GB de VRAM. El interés actual radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de escritorio profesional mediante decodificación especulativa y cuantización de expertos sin pérdida de fidelidad respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE con 512 expertos enrutados cada una; tronco denso con HCA, MLA-DSA y Lightning Indexer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M nativo (configurado a 262 144 con YaRN; `--kv fp8` usa ~1,13 GiB a 262K) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit a bit), Q8_0 (tronco denso FP8 128x128), BF16 (embeddings, head, keys), F32 (norms, mHC, sinks, routers) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` v2 (contenedor único autocontenido; 166,7 GB / 155,3 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) con 42 capas y 512 expertos enrutados por capa, complementada con mecanismos densos de atención (HCA, MLA-DSA y Lightning Indexer) y expertos compartidos. El pack Basalt conserva los expertos enrutados en `MXFP4` bit a bit desde el upstream (133,88 GiB) y el tronco denso en `Q8_0`, `BF16` y `F32` (11,08 GiB). No se ha realizado calibración, ajuste fino ni reentrenamiento durante la conversión, conforme a la sección 4(b) de Apache 2.0.

El paquete incorpora un drafter especulativo DSpark de 3 etapas (SWA-mHC con cabeza Markov y de confianza), con decodificación especulativa de hasta 7 tokens por ventana (`--spec 8`). También soporta razonamiento con etiquetas think y niveles de esfuerzo (`reasoning_effort`: none, low, medium, high, max), así como tool calling paralelo en XML. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo think y control de esfuerzo (`none`, `low`, `medium`, `high`, `max`).
- Tool calling y function calling en formato XML paralelo (`<ernie:tool_call>`).
- Decodificación especulativa con drafter DSpark (hasta 7 tokens por ventana, salida verificada).
- Contexto largo nativo de hasta 1M tokens (YaRN) con KV en fp8.
- Capacidades multilingües limitadas a inglés y chino.
- No incluye visión: la versión preview de Baidu es solo texto.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo gestiona conversaciones multi-turno con contexto de hasta 262K tokens (configurado) o 1M nativo, adecuado para historiales largos de cliente y consultas sobre documentación extensa.
- Generación de código en producción: el soporte de tool calling paralelo en XML permite integrar el modelo en pipelines de CI/CD para invocar linters, ejecutar tests o consultar APIs externas durante la generación.
- Agentes autónomos multi-paso: el modo think con `reasoning_effort` configurable y el tool calling permiten planificar y ejecutar tareas encadenadas con distintos niveles de profundidad de razonamiento según el coste computacional.
- Análisis de documentos extensos: con 1M de contexto nativo, el modelo puede resumir o responder preguntas sobre contratos, informes técnicos o bases de código completas en una sola pasada.
- Asistentes de razonamiento matemático y técnico: el modo think de alto esfuerzo está orientado a problemas que requieren cadenas de razonamiento largas.
- Despliegue local en estaciones de trabajo Blackwell: el pack `.basalt` v2 permite ejecutar el modelo en una o dos GPU de 16–32 GB VRAM con 192 GB de RAM del sistema, sin depender de infraestructura cloud.
- Investigación en cuantización y decodificación especulativa: el pack sirve como referencia reproducible de conversión MXFP4 bit a bit y de integración de drafter DSpark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: ~152,6 GiB cargados (RAM+VRAM); se recomiendan 192 GB de RAM del sistema.
- GPU recomendadas: 1–2 GPU NVIDIA Blackwell (`sm_120`) de 16–32 GB de VRAM; modo `peer` para dos GPU o `"gpu": "0"` para una sola.
- No cabe en GPU consumer convencionales (RTX 4090, etc.) por el tamaño total del pack; requiere el esquema de RAM del sistema + VRAM descrito.
- Despliegue: motor Basalt (`bin/basalt serve --config basalt_config.json`), con `pool-workers: 20`, `peer-reserve-mib: 350` y caché de conversación en disco de 16 GiB.
- Contexto y KV: `--max-context 262144` con `--kv fp8` usa ~1,13 GiB; `--spec 8` activa la decodificación especulativa DSpark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Basalt (este) | no disponible (MoE 42x512) | 1M nativo / 262K configurado | Apache 2.0 | `.basalt` v2 | Hugging Face, 100.110 descargas |
| baidu/ERNIE-5.5-Flash-Preview | no disponible (MoE 42x512) | no disponible | no disponible | no disponible | Hugging Face (upstream) |
| Otros packs Basalt de florian862-art | variable | variable | Apache 2.0 | `.basalt` v2 | Hugging Face (serie con 550K+ descargas) |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la información proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo texto: la versión preview de Baidu no incluye visión.
- Idiomas limitados a inglés y chino; no hay soporte declarado para español ni otros idiomas.
- El pack está orientado exclusivamente a GPU NVIDIA Blackwell (`sm_120`); no es portable a otras arquitecturas sin conversión adicional.
- Requiere ~152,6 GiB de RAM+VRAM y 192 GB de RAM del sistema, lo que excluye hardware consumer convencional.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un preview de Baidu cuyas condiciones originales no se detallan en la información disponible; conviene verificar la licencia del upstream antes de producción.
- El pack es una conversión determinista sin calibración ni ajuste; el rendimiento depende de la fidelidad del formato `.basalt` v2 y del motor Basalt.
- La decodificación especulativa DSpark requiere verificación de salida; el autor indica que la salida está verificada, pero no se aportan métricas de aceptación.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de port del motor: https://github.com/jesdga95/basalt/pull/687
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Archivo de pesos: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt/blob/main/ERNIE-5.5-Flash-Preview-MXFP4.basalt
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/florian862art
