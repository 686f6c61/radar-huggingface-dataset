# mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un modelo de lenguaje de gran escala derivado de la familia GLM 4.5, publicado por mr-andrey-isachenko y cuantizado en formato GGUF por mradermacher. Se trata de una variante afinada sobre el modelo base GLM-4.5 de Zhipu AI, con un total de 110.468.824.832 parámetros reales (aproximadamente 110,5 mil millones) y una arquitectura de mezcla de expertos (MoE) con unos 12 mil millones de parámetros activos por token, tal como indica el sufijo A12B. El modelo está orientado a tareas agénticas, uso de herramientas, generación de código y conversación.

La relevancia de esta ficha radica en que combina varias características poco habituales en un mismo artefacto: cuantizaciones GGUF estáticas listas para llama.cpp, soporte declarado de decodificación especulativa con MTP (multi-token prediction), etiquetas que indican un proceso de "abliteration" (eliminación de rechazos) y un ajuste con GRPO sobre datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR). El resultado es un modelo "uncensored" orientado a producción agéntica, con licencia Apache 2.0 y pesos disponibles tanto en safetensors como en GGUF.

El contexto de publicación (finales de 2026) lo sitúa en la estela de los modelos MoE de código abierto de más de 100 mil millones de parámetros, donde la eficiencia de inferencia (parámetros activos bajos) y la disponibilidad de cuantizaciones de calidad se han convertido en factores decisivos para su adopción. Esta ficha documenta exclusivamente la versión GGUF publicada por mradermacher, que es una cuantización estática del modelo base de mr-andrey-isachenko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en GLM 4.5; soporte de MTP para decodificación especulativa |
| Parametros totales | 110.468.824.832 (aprox. 110,5 B) |
| Parametros activos | Aproximadamente 12 B (según el sufijo A12B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas; no hay imatrix/weighted disponibles según el autor de la cuantización) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base ofrece safetensors |
| Tamano del repositorio | 792,3 GB |
| Modelo base | mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3 |
| Fecha de creacion | 2026-11-29 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) heredado de GLM 4.5, con 110,5 mil millones de parámetros totales y aproximadamente 12 mil millones activos por token. El nombre incluye la etiqueta MTP (multi-token prediction), lo que sugiere que el modelo incorpora cabezas de predicción multi-token utilizables para decodificación especulativa, una técnica que acelera la generación al proponer varios tokens por paso y verificarlos en paralelo. También aparecen las etiquetas fp8 y vllm, lo que indica que el modelo base se distribuye en precisión FP8 y es compatible con el motor de inferencia vLLM.

El proceso de ajuste declarado incluye GRPO (Group Relative Policy Optimization, una variante de RL para razonamiento) sobre tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Las etiquetas abliterated y uncensored indican que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir las negativas del modelo, y unslop sugiere un ajuste orientado a eliminar respuestas de relleno o de baja calidad. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del pipeline de RLHF/DPO más allá de lo citado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y resolución de problemas, con ajuste GRPO orientado a tareas de razonamiento.
- Generación y edición de código, con etiqueta explícita coding.
- Uso de herramientas y function calling (tool-use), pensado para integraciones agénticas.
- Comportamiento agéntico multi-paso (agentic), adecuado para pipelines con planificación y ejecución.
- Decodificación especulativa mediante MTP, que acelera la inferencia en motores compatibles.
- Modo "uncensored"/abliterated: menor tasa de rechazos ante peticiones que otros modelos alineados rechazarían.
- Compatibilidad con vLLM y con el ecosistema GGUF (llama.cpp y derivados).
- No se declara soporte de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y cambiar de idioma entre inglés, chino y ruso, lo que lo hace adecuado para soporte internacional; su naturaleza conversacional y su menor tasa de rechazos reducen las respuestas evasivas ante consultas legítimas.
- Generación de código en producción: con etiqueta coding y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar pruebas, invocando herramientas del repositorio mediante function calling.
- Agentes autónomos de resolución de incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para diagnóstico de incidentes con consultas SQL; el modelo puede encadenar pasos (leer logs, formular consultas, proponer remediación) en un bucle agéntico.
- Asistentes de análisis de datos: combinando tool-use con generación de SQL, puede traducir preguntas en lenguaje natural a consultas sobre bases de datos y resumir resultados, con la ventaja de un modelo de 12 B activos que reduce el coste por token frente a modelos densos equivalentes.
- Despliegue en infraestructura propia con llama.cpp: las cuantizaciones Q4_K_M (73 GB) y Q5_K_M (83,5 GB) permiten servir el modelo en servidores con suficiente VRAM o RAM, sin depender de APIs externas, lo que resulta útil para datos sensibles.
- Evaluación comparativa de alineación y censura: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo ante peticiones sensibles en entornos de investigación controlados, comparándolo con el GLM 4.5 original.
- Aceleración de inferencia con decodificación especulativa: en vLLM o llama.cpp con soporte MTP, puede reducir la latencia en cargas de generación larga, útil para asistentes interactivos o generación de documentación extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones numéricas con otros modelos. Tampoco se aportan datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~45 GB, Q3_K_S ~52,5 GB, Q3_K_M ~57 GB, Q3_K_L ~59,5 GB, IQ4_XS ~60,7 GB, Q4_K_S ~67 GB, Q4_K_M ~73 GB, Q5_K_S ~78,4 GB, Q5_K_M ~83,5 GB, Q6_K ~99,1 GB, Q8_0 ~117,6 GB. Estas cifras corresponden al tamaño de los ficheros y deben sumarse a la memoria para el contexto KV.
- GPU recomendadas: para Q4_K_M y superiores se requiere al menos una GPU de 80 GB (A100 80 GB, H100 80 GB) o varias GPUs en paralelo; para Q2_K y Q3_K_S podría intentarse en configuraciones de 48-64 GB, aunque con margen ajustado.
- Cabe en GPU de consumo: no de forma completa en una única RTX 4090 (24 GB); sería necesario repartir el modelo entre varias GPU o usar RAM del sistema con offload parcial en llama.cpp, con la consiguiente penalización de velocidad.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para GGUF; vLLM para el modelo base en FP8/safetensors; TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP puede mejorar el throughput en motores que la soporten, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 (esta ficha) | ~110,5 B / ~12 B | No disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated/uncensored con GRPO; cuantizaciones estáticas |
| GLM-4.5 (Zhipu AI, base) | ~355 B / ~32 B (según versión pública) | No disponible en esta ficha | No disponible en esta ficha | safetensors | Modelo original del que deriva; mayor tamaño y alineación estándar |
| Modelos MoE de ~100 B con ~12 B activos (categoría general) | ~100 B / ~10-13 B | Variable | Variable | GGUF, safetensors | La categoría incluye alternativas de código abierto con perfiles de activación similares; no se dispone de comparación numérica |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas concretas. La comparación con GLM-4.5 se basa únicamente en la relación de derivación declarada en la model card, no en mediciones.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir información falsa con apariencia de veracidad; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documentan análisis de sesgo; el ajuste abliterated puede alterar el comportamiento ante temas sensibles y aumentar la probabilidad de respuestas inapropiadas en producción.
- Censura reducida: la etiqueta uncensored/abliterated implica que el modelo puede cumplir peticiones que modelos alineados rechazarían; requiere filtros y políticas de uso adicionales en despliegues públicos.
- Idiomas: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con ventanas largas sin verificación empírica.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones del modelo base GLM-4.5, que pueden imponer restricciones adicionales.
- Cuantizaciones: las versiones Q2_K y Q3_K_M tienen calidad reducida según el propio autor; para producción se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix/weighted disponibles en el momento de la publicación.
- Tamaño: con 110,5 B de parámetros, el despliegue requiere hardware de gama alta; las opciones en GPU de consumo implican offload y latencia elevada.
- Fecha de los datos: la información procede de la model card y de los metadatos del repositorio; no se han verificado de forma independiente los resultados del ajuste GRPO ni la eficacia de la abliteración.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-106B-A12B-GLM4.5-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
