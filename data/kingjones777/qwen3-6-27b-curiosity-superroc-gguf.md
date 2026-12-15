# kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-Curiosity-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Bioaligned/Qwen3.6-27B-Curiosity, publicada por el usuario kingjones777. El modelo base pertenece a la familia Qwen3.6 con aproximadamente 26.900 millones de parámetros y está orientado a generación de texto conversacional. Esta variante concreta emplea el formato ROCm-FP4 (Q4_0) con cuantización imatrix, diseñada específicamente para ejecutarse en el motor de inferencia local Super Roc sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151).

El interés de esta ficha radica en que documenta un caso de despliegue local de un modelo de ~27B en una APU con memoria unificada de 128 GB, con métricas medidas de rendimiento (604,5 tok/s de procesamiento de prompt y 14,34 tok/s de generación en contexto de 1K) y un contexto configurado de 131.072 tokens. La licencia es Apache 2.0, lo que facilita su uso comercial. No obstante, la información pública disponible es escasa: no se detallan la arquitectura interna del modelo base, los datos de entrenamiento ni los benchmarks estándar.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.6; arquitectura interna no documentada en la información disponible) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo de Super Roc) |
| Tipos de cuantización | Q4_0 ROCm-FP4 con imatrix (archivo Qwen3.6-27B-Curiosity-Q4_0-ROCmFP4-FAST-imatrix.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15.056.229.856 bytes para el archivo principal; repo de 15,1 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Bioaligned/Qwen3.6-27B-Curiosity en la documentación proporcionada. Por el nombre y el tamaño de parámetros (~26,9B), se trata de un transformer de la familia Qwen3.6, pero no se confirma si emplea atención estándar, atención lineal u otra variante, ni si incorpora componentes MoE. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovación técnica destacable de esta publicación concreta es la cuantización ROCm-FP4 (Q4_0) optimizada con imatrix para el motor Super Roc, un runtime de inferencia local para Strix Halo basado en llama.cpp/ggml. El autor reporta una perplejidad de 6,43 sobre un documento técnico en inglés de 11.000 tokens con contexto de 4096, frente a 6,34 del Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima por la cuantización. El modelo soporta un modo de razonamiento (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`, desactivado por defecto en el comando de ejemplo.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, etiqueta conversational).
- Modo de razonamiento opcional (thinking) activable por petición mediante parámetros del chat template.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Capacidad de procesar contextos largos de hasta 131.072 tokens, con caché de prompt (se midieron 6.961 tokens cacheados de 6.985 en el segundo turno).
- Generación de código: se midió una velocidad media de 13,8 tok/s en dos prompts de código.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en estación de trabajo con APU Strix Halo: el modelo puede ejecutarse íntegramente en local con 128 GB de memoria unificada, manteniendo conversaciones multi-turno gracias a la caché de prompt y al contexto de 131K tokens, sin depender de servicios en la nube.
- Generación de código en entornos de desarrollo local: con 13,8 tok/s de generación de código y soporte de tool calling, es adecuado para autocompletado, refactorización y asistencia dentro de IDE o pipelines locales en máquinas sin GPU dedicada de gran VRAM.
- Procesamiento de documentos técnicos largos: el contexto de 131K tokens permite resumir, extraer información o responder preguntas sobre manuales, informes o bases de código extensas en una sola pasada.
- Agentes locales con uso de herramientas: la tasa de acierto en tool calling (7/8) permite integrarlo en flujos agénticos que invocan funciones externas, aunque conviene validar los fallos restantes en producción.
- Investigación y experimentación con cuantizaciones ROCm-FP4: sirve como referencia reproducible para evaluar el equilibrio entre perplejidad (6,43 frente a 6,34 del Q4_K_M) y rendimiento en hardware AMD gfx1151.
- Despliegue con Lemonade: el modelo se integra mediante `lemonade pull` y `lemonade chat`, lo que facilita su uso en entornos de escritorio con configuración mínima.
- Modo razonamiento para tareas de análisis: activando el modo thinking por petición, puede emplearse en problemas que requieren cadenas de razonamiento más elaboradas, a costa de mayor latencia.

## Benchmarks y rendimiento

El autor publica métricas de inferencia medidas en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.2 (una petición a la vez, 2026-11-24):

| Métrica | Valor |
|---|---|
| Tiempo de carga | 18 s |
| Prompt tok/s (p1k) | 604,5 |
| Prompt tok/s (p8k) | 613,4 |
| Generación tok/s (p1k) | 14,34 |
| Generación tok/s (p8k) | 48,91 |
| Generación de código tok/s | 13,8 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt, turno 2 (cacheados / total) | 6.961 / 6.985 |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificación especulativa) | desactivado |
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 6,43 (Q4_K_M estándar: 6,34) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 15,06 GB; con el contexto de 131.072 tokens cargado, se necesita memoria adicional para la caché KV, por lo que se recomienda disponer de al menos 32-64 GB de memoria unificada o VRAM según la longitud de contexto efectiva.
- GPU recomendadas: el autor valida el modelo en AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en GPUs con 24 GB o más de VRAM (por ejemplo RTX 4090) usando el GGUF con llama.cpp, aunque no hay mediciones publicadas para ese hardware.
- Opciones de despliegue: Super Roc (motor propio del autor, basado en llama.cpp/ggml), Lemonade (con `llamacpp.rocm_bin` apuntando a `/opt/superroc/lemonade`), y en general llama.cpp u otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: 604,5 tok/s de prompt y 14,34 tok/s de generación en p1k; 48,91 tok/s de generación en p8k; carga en 18 s. Son datos del hardware Strix Halo indicado, no extrapolables a otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Curiosity-SuperRoc-GGUF (esta ficha) | ~26,9B | 131.072 tokens | PPL 6,43; 14,34 tok/s gen (p1k) en Strix Halo | Apache 2.0 | Hugging Face (431 descargas) |
| Bioaligned/Qwen3.6-27B-Curiosity (base) | ~26,9B | no disponible | no disponible | no disponible en la información | Hugging Face |
| Q4_K_M estándar del mismo modelo | ~26,9B | no disponible | PPL 6,34 (contexto 4096) | Apache 2.0 (heredada) | no disponible como repo específico en la información |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La información pública es muy limitada: no se documentan arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks estándar, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo thinking o con contextos muy largos.
- Tool calling imperfecto: la tasa reportada es 7/8, es decir, aproximadamente un 12,5% de fallos en llamadas a herramientas; en producción conviene implementar validación y reintentos.
- Rendimiento dependiente del hardware: las métricas solo están validadas en Ryzen AI Max+ 395 con Super Roc 0.20.2; en otras GPUs o runtimes el comportamiento puede diferir notablemente.
- La cuantización Q4_0 ROCm-FP4 introduce una pérdida mínima de calidad (PPL 6,43 frente a 6,34), pero es una degradación medible que puede afectar a tareas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Bioaligned/Qwen3.6-27B-Curiosity, no detallada en la información disponible.
- El modo thinking está desactivado por defecto en el comando de ejemplo; si se necesita razonamiento extendido, debe activarse explícitamente por petición.
- El repo tiene 431 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-Curiosity
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
