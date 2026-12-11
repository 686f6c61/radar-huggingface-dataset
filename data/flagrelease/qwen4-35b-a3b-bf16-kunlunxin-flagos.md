# FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa solo 3B de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1M de tokens. La entrada aquí descrita, FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS, no es el modelo original sino una adaptación cross-chip publicada por la comunidad Zhongzhi FlagOS: el mismo modelo en BF16 empaquetado para ejecutarse sobre aceleradores Kunlunxin (P800) mediante la pila de software unificada FlagOS y el servidor SGLang.

La relevancia de esta variante es de despliegue, no de modelado: demuestra que un MoE multimodal de gran tamaño puede portarse a hardware no NVIDIA el mismo día del lanzamiento, con scripts de inferencia preconfigurados, imagen Docker lista y validación de consistencia frente al stack nativo. FlagOS publica 11 variantes para 10 chips distintos, desde centros de datos hasta endpoints personales, con cuantizaciones que van de BF16 a W4A8.

Arquitectónicamente combina atención lineal y atención dispersa (híbrida), lo que habilita flujos agénticos de horizonte largo y análisis de documentos extensos. La licencia es Apache 2.0 con pesos abiertos. El repositorio ocupa 113,7 GB en safetensors y suma 56.823.261.843 parámetros totales según los metadatos reales del repo, cifra que no coincide con el "35B" del nombre comercial y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal y atención dispersa (sparse attention) |
| Parametros totales | 56.823.261.843 (metadatos safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B por inferencia |
| Longitud de contexto | 1M tokens nativo; el servidor de ejemplo arranca con `--context-length 32768` |
| Tipos de cuantizacion | BF16 (esta variante); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Pipeline | no disponible |
| Entrada multimodal | Texto, imagen y vídeo |
| Runtime de referencia | SGLang 0.5.17 con plugin `sglang_fl` sobre FlagOS |
| Hardware de la variante | Kunlunxin P800 (1 tarjeta en el ejemplo) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal nativo con arquitectura híbrida que combina capas de atención lineal con capas de atención dispersa. Esta mezcla busca reducir el coste computacional en secuencias muy largas sin renunciar a la recuperación precisa de información, y es lo que permite sostener una ventana de 1M de tokens y flujos agénticos de muchos pasos. Al ser MoE, solo se activan 3B parámetros por token generado, lo que abarata la inferencia frente a un denso del mismo tamaño total.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. La información disponible se centra en el proceso de adaptación de FlagOS: empaquetado del modelo en BF16 para Kunlunxin, imagen Docker con SGLang y FlagGems, y una validación de consistencia que compara los resultados del stack FlagOS contra el stack nativo NVIDIA en varios benchmarks públicos. El ejemplo de arranque desactiva la ruta QSA (`SGLANG_ENABLE_QWEN4_QSA=0`) y usa el backend de atención `kunlun` con backend multimodal `sdpa`.

## Capacidades

- Generación de texto y razonamiento general en chino e inglés.
- Comprensión de imagen y vídeo como entrada nativa, sin adaptadores externos.
- Razonamiento matemático, con 93,8 en Math_500 según resultados del stack NVIDIA original.
- Razonamiento científico y de sentido común de nivel experto, con 84,85 en GPQA Diamond.
- Comprensión visual evaluada en MMBench-en (93,2) y MMStar (79,93).
- Ingeniería de software: 61,8 en DeepSWE v1.1 según resultados oficiales de Qwen.
- Automatización de tareas y flujos agénticos: 57,9 en AutomationBench-AA.
- Soporte de contexto largo de hasta 1M tokens para documentos y conversaciones extensas.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integraciones.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada sin troceado ni recuperación externa, y responder preguntas que cruzan secciones distantes del documento.
- Bases de conocimiento empresariales: combinado con AnythingLLM (la model card incluye guía de integración), sirve como motor de preguntas y respuestas sobre corpus internos, aprovechando el contexto largo para adjuntar varios fragmentos relevantes por consulta.
- Automatización de tareas multi-paso: su puntuación de 57,9 en AutomationBench-AA lo sitúa como candidato para agentes que encadenan acciones sobre herramientas y APIs en entornos de back office.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1, es adecuado para tareas de resolución de issues, navegación de repositorios y generación de parches dentro de pipelines de integración continua.
- Procesamiento de vídeo e imagen en producción: al aceptar vídeo e imagen de forma nativa, puede emplearse en moderación de contenido, inspección visual automatizada o generación de descripciones estructuradas de material audiovisual.
- Despliegue en hardware no NVIDIA: esta variante concreta está pensada para organizaciones con aceleradores Kunlunxin P800 que necesitan ejecutar un MoE multimodal sin depender de GPUs NVIDIA, usando la imagen Docker y los scripts preconfigurados.
- Despliegue en el borde: el ecosistema FlagOS ofrece variantes W4A16 y W4A8 para chips de menor consumo, lo que abre la puerta a endpoints personales con el mismo modelo.
- Tutoría y razonamiento científico: con 84,85 en GPQA Diamond y 93,8 en Math_500, encaja en asistentes educativos de nivel avanzado que requieren justificar pasos matemáticos y científicos.

## Benchmarks y rendimiento

Resultados publicados en la model card. La columna FlagOS/Kunlunxin figura como "Evaluating" en todos los casos, por lo que solo hay cifras del stack nativo NVIDIA.

| Benchmark | Qwen4-35B-A3B (NVIDIA, original) | Qwen4-35B-A3B (Kunlunxin, FlagOS) |
|---|---|---|
| Math_500 | 93,8 | En evaluación |
| GPQA Diamond | 84,85 | En evaluación |
| MMBench-en | 93,2 | En evaluación |
| MMStar | 79,93 | En evaluación |
| DeepSWE v1.1 | 61,8 (dato oficial de Qwen) | no disponible |
| AutomationBench-AA | 57,9 (dato oficial de Qwen) | no disponible |

Según la model card, el modelo supera a Qwen3.8-Flash-Next en DeepSWE v1.1 y AutomationBench-AA, y vence a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados. No se aportan las cifras concretas de esos competidores.

## Requisitos de hardware

- VRAM estimada para BF16: el repo pesa 113,7 GB en safetensors, por lo que la inferencia en BF16 requiere del orden de 110-120 GB de memoria de acelerador, más overhead de KV cache y activaciones.
- El ejemplo oficial usa una única tarjeta Kunlunxin P800 con `--tp-size 1` y `--mem-fraction-static 0.75`, lo que sugiere que la tarjeta dispone de memoria suficiente para el modelo en BF16 con ese reparto.
- No cabe en GPUs de consumo en BF16. Para RTX 4090 (24 GB) o similares haría falta una variante cuantizada a 4 bits, que FlagOS distribuye para otros chips pero no se detalla para esta entrada.
- Opciones de despliegue: SGLang 0.5.17 con el plugin `sglang_fl` sobre FlagOS; la imagen Docker incluye el entorno Python 3.10, PyTorch 2.9 y el SDK Kunlunxin 5.0.21. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Configuración de servido del ejemplo: `--context-length 32768`, `--max-running-requests 4`, `--chunked-prefill-size 2048`, `--max-prefill-tokens 4096`, `--attention-backend kunlun`, `--mm-attention-backend sdpa`, `--enable-multimodal`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta entrada, FlagOS/Kunlunxin) | 56,8B totales, 3B activos | 1M | Sí (texto, imagen, vídeo) | Apache 2.0 | Variante BF16 para Kunlunxin P800 |
| Qwen4-35B-A3B (NVIDIA, original) | 56,8B totales, 3B activos | 1M | Sí | Apache 2.0 | Stack de referencia con cifras de benchmark |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks según la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado en la mayoría de benchmarks según la model card |

Los datos de los modelos comparables no aparecen en la información proporcionada; solo se indica que Qwen4-35B-A3B los supera en los benchmarks citados.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Discrepancia de tamaño: el nombre comercial dice 35B pero los metadatos safetensors suman 56,8B parámetros totales. Verifica el consumo real de memoria antes de dimensionar hardware.
- Benchmarks del stack FlagOS pendientes: todas las celdas de la columna Kunlunxin figuran como "Evaluating", así que no hay confirmación publicada de paridad de rendimiento con el stack NVIDIA.
- Contexto efectivo: aunque el modelo soporta 1M tokens, el servidor de ejemplo arranca con 32.768; usar la ventana completa exige ajustar la configuración y probablemente más memoria.
- Riesgo de alucinación: no se documenta ninguna mitigación específica ni tasas de error; aplica las precauciones habituales en producción.
- Sesgos: no se detallan sesgos conocidos en la información disponible.
- Tool calling y modo de razonamiento explícito: no confirmados en la documentación de esta variante.
- Dependencia de hardware propietario: la imagen Docker está atada a Kunlunxin P800, driver 5.0.21.47 y SDK 5.0.21; no es portable a otras GPUs sin cambiar de variante.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los componentes de FlagOS y del SDK de Kunlunxin que acompañan a la imagen.
- Madurez: 54 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS
- AnythingLLM: https://anythingllm.com/
- Repositorio de la imagen Docker: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-kunlunxin001-gems5.4.0-tree0.7.0-cxnone-pluginnone-vllmnone-sglang0.5.17-sglangfl0.1.0-cp310-pt29-xrt541-x64-5.0.21.47:202612101923
- Paper, blog o repositorio de FlagOS: no disponible en la información proporcionada
- Modelo original de Alibaba Qwen: no disponible en la información proporcionada
