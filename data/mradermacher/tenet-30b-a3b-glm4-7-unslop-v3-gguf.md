# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 31.221.488.576 parámetros totales, del cual esta ficha documenta la cuantización GGUF publicada por mradermacher. El modelo original lo desarrolla mr-andrey-isachenko y se distribuye bajo licencia Apache 2.0. La nomenclatura "A3B" indica que, pese al total de 30B, solo se activa una fracción de aproximadamente 3B de parámetros por token, lo que reduce el coste computacional en inferencia.

El modelo está afinado para uso agéntico, tool calling, generación de código y conversación, con un proceso de entrenamiento que combina GRPO (Group Relative Policy Optimization) y técnicas de "unslop" orientadas a eliminar respuestas formulaicas y verbosidad. Incorpora además rasgos de "abliterated"/"uncensored", es decir, se han atenuado los mecanismos de rechazo del modelo base, y soporta decodificación especulativa mediante MTP (multi-token prediction), lo que acelera la generación en despliegues compatibles con vLLM.

Esta ficha cubre la versión GGUF estática publicada por mradermacher, que ofrece once cuantizaciones entre Q2_K (11,6 GB) y Q8_0 (33,3 GB), pensadas para ejecución local con llama.cpp y derivados. El repositorio ocupa 212,4 GB en total y acumula 5.895 descargas desde su creación el 27 de noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 31.221.488.576 |
| Parámetros activos | Aproximadamente 3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones imatrix en repositorio i1 |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 31.221.488.576 parámetros totales y enrutamiento disperso que activa del orden de 3B de parámetros por token, según refleja el sufijo A3B. No se dispone de información sobre el número de capas, cabezas de atención, número de expertos ni dimensión oculta. El modelo base, mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3, se distribuye en safetensors y está etiquetado como compatible con transformers y vLLM.

El entrenamiento combina varias fases: un ajuste con GRPO (optimización de política relativa a grupos) y el uso de tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a tareas de SQL con refuerzo verificable (RLVR). Las etiquetas del modelo indican también procesos de abliteration (eliminación de direcciones de rechazo) y una fase "unslop" destinada a reducir el estilo redundante. Incorpora MTP (multi-token prediction) para decodificación especulativa, lo que permite acelerar la inferencia en motores que lo soportan. No se especifican el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y resolución de tareas de varios pasos (agentic, multi-step reasoning).
- Tool calling y function calling, con etiquetas explícitas de agentic y tool-use.
- Generación de código y tareas de SQL, reforzadas mediante el dataset Tenet-Incident-SQL-RLVR.
- Modo sin censura (abliterated/uncensored): se han atenuado los rechazos del modelo base.
- Decodificación especulativa mediante MTP para reducir latencia en motores compatibles.
- Compatibilidad con endpoints y despliegue en vLLM y OpenRouter según las etiquetas del repositorio.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Agentes autónomos de desarrollo: el modelo puede encadenar tool calling y razonamiento multi-paso para resolver tareas de refactorización o depuración en un pipeline de CI/CD, aprovechando su especialización en código y su entrenamiento agéntico.
- Asistencia en bases de datos: dado su ajuste con RLVR sobre incidentes SQL, resulta adecuado para generar y corregir consultas, diagnosticar errores de esquema y proponer migraciones en entornos de analítica.
- Automatización de atención al cliente en inglés, chino o ruso: su naturaleza conversacional y su ventana multi-turno permiten gestionar diálogos de soporte, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Ejecución local en estaciones de trabajo: las cuantizaciones Q4_K_M (19,0 GB) y Q5_K_M (22,3 GB) permiten desplegar el modelo en GPUs de consumo de gama alta con llama.cpp u Ollama, sin depender de servicios en la nube.
- Generación de contenido sin restricciones editoriales: el carácter abliterated lo hace útil en entornos de investigación que requieren respuestas sin rechazos predefinidos, siempre con revisión humana.
- Prototipado rápido de asistentes con tool calling: la integración con vLLM y la decodificación especulativa MTP permiten servir el modelo con baja latencia en pruebas de concepto de agentes.
- Investigación sobre alineación y evaluación de sesgos: al ser un modelo deliberadamente "uncensored", sirve como referencia para estudiar el efecto de la abliteration en la calidad y seguridad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,6 GB (Q2_K) y 33,3 GB (Q8_0). Para calidad y velocidad equilibradas, Q4_K_M requiere unos 19,0 GB y Q5_K_M unos 22,3 GB, a los que hay que sumar el espacio de caché KV, cuyo tamaño depende de la longitud de contexto (no documentada).
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores y contextos largos; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) en las mismas cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con cuantizaciones Q3_K_M (15,1 GB) o inferiores; Q2_K (11,6 GB) permite incluso GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y derivados para GGUF; vLLM para el modelo base en safetensors; versiones imatrix en el repositorio i1 para mayor calidad por bit.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP puede reducir la latencia en motores que la soportan, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B | ~3B | No disponible | Apache 2.0 | GGUF, safetensors |
| Modelos MoE de ~30B con ~3B activos de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos densos de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir información incorrecta con apariencia de veracidad.
- Sesgos conocidos: no documentados. La abliteration puede alterar el comportamiento de rechazo y aumentar la probabilidad de respuestas inapropiadas o inseguras.
- Idiomas: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está garantizado.
- Contexto: la longitud máxima no está documentada, lo que impide dimensionar la caché KV y planificar cargas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al integrador la responsabilidad sobre el filtrado y la moderación.
- Producción: al tratarse de una cuantización GGUF estática, existe una pérdida de calidad respecto al modelo en safetensors; para máxima fidelidad debe usarse el modelo base o las versiones imatrix.
- Trazabilidad: el autor de la cuantización no es el autor del modelo; conviene verificar el repositorio original antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
