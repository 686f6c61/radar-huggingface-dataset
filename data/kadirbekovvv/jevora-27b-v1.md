# kadirbekovvv/jevora-27b-v1

## Resumen

Jevora 27B V1.7 es un modelo de decisión desarrollado por el usuario kadirbekovvv (repositorio asociado en GitHub bajo el identificador doxanocap). No es un modelo generativo al uso: recibe un contexto y un conjunto ordenado de entre 2 y 255 opciones, y devuelve en una sola pasada hacia delante el índice de la opción elegida junto con una probabilidad para cada alternativa, sin generar texto. Está afinado a partir de Qwen/Qwen3.5-27B mediante LoRA de rango 64 y una cabeza de decisión entrenable, lo que da 27.364.215.296 parámetros totales de los que 468.216.832 son entrenables.

El modelo se publica bajo licencia Apache-2.0 y está orientado exclusivamente a inglés. Su relevancia radica en convertir un LLM de 27B en un clasificador de decisión de baja latencia (mediana de 89,9 ms por decisión en una H100) con probabilidades por opción, lo que lo hace adecuado para enrutamiento, selección y clasificación zero-shot donde se necesita una única elección entre alternativas predefinidas.

La adaptación congela los pesos base y añade adaptadores sobre proyecciones de atención, Gated DeltaNet y MLP, además de una cabeza de decisión de 5120 x 255 inicializada a partir de las filas del LM-head preentrenado. El modelo no ofrece respuesta libre, razonamiento explícito ni tool calling, y requiere un cargador personalizado en lugar del pipeline estándar de Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (base Qwen/Qwen3.5-27B) más LoRA y cabeza de decisión lineal |
| Parámetros totales | 27.364.215.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | máximo 8192 tokens renderizados por petición |
| Tipos de cuantización | BF16 (único formato publicado; no se documentan otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (términos de terceros en LICENSES.md) |
| Formato de pesos | safetensors (BF16, ~51 GiB), cargador personalizado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B (revisión fc05daec) y aplica una adaptación LoRA de rango 64, alpha 128 y dropout 0 sobre las proyecciones de atención, Gated DeltaNet y MLP, manteniendo congelados los pesos base. Sobre el estado oculto del último token no de relleno del prompt se aplica una cabeza de decisión sin sesgo de 5120 x 255; se toman los primeros K logits para K opciones y se aplica softmax con temperatura 1. La cabeza se inicializa a partir de las filas del LM-head preentrenado correspondientes a los tokens de respuesta. De los 27.364 millones de parámetros totales, 466.911.232 son adaptadores y 468.216.832 son entrenables en conjunto.

El prompt utilizado es `jevora-v0.2-lm-head-codes`: un estado más las opciones ordenadas y codificadas por letras, terminando en `Answer:`. Todo el texto de la tarea, incluida la pregunta, debe incluirse en el campo `context`. No hay decodificación autorregresiva de respuesta: todas las K opciones comparten un único prompt y se resuelven en una sola pasada. Los límites operativos son de 2 a 255 opciones no vacías y como máximo 8192 tokens renderizados; las entradas que exceden el límite se rechazan, nunca se truncan. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión entre opciones: selecciona una opción entre 2 y 255 alternativas ordenadas y devuelve su índice.
- Probabilidades por opción: genera una probabilidad para cada alternativa mediante softmax sobre los logits de la cabeza de decisión, con temperatura 1 y sin calibrar.
- Clasificación zero-shot: etiquetado de texto entre categorías predefinidas en una sola pasada.
- Inferencia de una sola pasada: no hay generación de texto ni decodificación autorregresiva, lo que reduce la latencia por decisión.
- Procesamiento de contexto: admite hasta 8192 tokens renderizados por petición, incluyendo la pregunta y las opciones.
- Cobertura de peticiones: 99,77 % de peticiones respondidas en la evaluación publicada (140.299 de 140.620).
- No soporta respuesta en texto libre, justificación, tool calling, visión ni audio.
- No dispone de endpoint alojado ni de pipeline estándar de Transformers; requiere el cargador personalizado del repositorio.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: dado un mensaje del usuario y una lista de departamentos o intenciones, el modelo devuelve la opción más probable en una sola pasada con latencia mediana inferior a 100 ms en H100, lo que permite clasificar en tiempo real antes de derivar a un agente o a un flujo automatizado.
- Clasificación de tickets de soporte: con hasta 255 categorías ordenadas y contextos de hasta 8192 tokens, se puede asignar prioridad, tipo de incidencia y equipo responsable en una única llamada, sustituyendo cadenas de clasificadores o reglas.
- Moderación y etiquetado de contenido: selección entre un conjunto fijo de políticas o niveles de riesgo, aprovechando las probabilidades por opción para aplicar umbrales y derivar casos ambiguos a revisión humana.
- Selección de herramientas o acciones en un agente: aunque no hace tool calling generativo, puede elegir entre un catálogo cerrado de acciones o APIs predefinidas y devolver la probabilidad de cada una para que un orquestador decida.
- Evaluación de respuestas en pipelines de QA: dado un contexto y varias respuestas candidatas, el modelo elige la más adecuada, útil para reranking o validación automática en sistemas de generación aumentada por recuperación.
- Triaje en entornos de investigación: clasificación zero-shot de textos científicos o clínicos entre categorías predefinidas, con la ventaja de que las probabilidades por opción permiten analizar la incertidumbre del modelo.
- Filtrado y selección en sistemas de recomendación: elección entre un conjunto acotado de ítems o categorías candidatas generadas por un recuperador previo, usando la probabilidad por opción como señal de ranking.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo con el runner oficial del Decision Index (revisión 25c6ec7), temperatura 1.

| Medición | Resultado | Ámbito |
|---|---:|---|
| Public balanced skill | 59,52 | Índice corregido por azar y ajustado por cobertura, escala 0-100 |
| Balanced raw | 69,41 | Puntuaciones nativas ponderadas; no es accuracy ordinaria |
| Breadth skill | 58,62 | Puntos de índice, escala 0-100 |
| Cobertura de peticiones | 99,77 % | 140.299 respondidas de 140.620; 321 no soportadas, 0 errores |
| Resultados puntuables | 140.172 OK, 6 no soportados | 140.178 peticiones puntuables completadas; 442 excluidas por el contrato de puntuación |
| Latencia por petición | mediana 89,9 ms; media 326,6 ms; p95 1.047 ms | Una H100, sincronización de dispositivo, por decisión |

El índice principal procede del scorer oficial: 37 benchmarks en cinco áreas con pesos fijos, corrección por azar y ajuste por cobertura. La comparación publicada en la model card sitúa a Jevora 27B V1.7 en 59,52 puntos frente a Jevora 9B V1.6 con 49,83 puntos, ambos ejecutados con la misma revisión del runner sobre el mismo panel público 0.3.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan aproximadamente 51 GiB, por lo que se necesita al menos esa cantidad más memoria para activaciones y contexto; el proyecto no declara un mínimo universal.
- GPU recomendadas: H100 (utilizada en la medición de latencia oficial); A100 de 80 GB como alternativa con memoria suficiente para BF16.
- GPU de consumo: no cabe en GPU de consumo de 24 GB (RTX 4090) en BF16 sin cuantización adicional, que no está documentada en la información disponible.
- Opciones de despliegue: cargador personalizado del repositorio con servidor HTTP local (`make serve`) y endpoint `/decision`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 89,9 ms, media de 326,6 ms y p95 de 1.047 ms por decisión en una H100 con sincronización de dispositivo.
- Almacenamiento: el repositorio ocupa 54,7 GB; se recomienda usar un `--local-dir` nuevo por revisión y conservar descargas anteriores para rollback.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevora 27B V1.7 | 27.364 millones (468 millones entrenables) | 8192 tokens renderizados | Decisión entre 2-255 opciones con probabilidades | Apache-2.0 | Hugging Face y GitHub, cargador personalizado |
| Jevora 9B V1.6 | no disponible | no disponible | Decisión entre opciones | no disponible | Referenciado en la model card; 49,83 puntos en Decision Index public 0.3 |
| Qwen/Qwen3.5-27B (base) | 27.000 millones (aproximado, no confirmado en la información) | no disponible | LLM generativo | no disponible en la información | Hugging Face |

La información disponible solo permite comparar con el modelo base y con la variante Jevora 9B V1.6 del mismo autor. No se dispone de datos de benchmarks de modelos de decisión alternativos en la documentación proporcionada.

## Limitaciones y advertencias

- No genera texto libre, justificaciones ni tool calls; solo devuelve un índice y probabilidades por opción.
- Las probabilidades no están calibradas (temperatura 1), por lo que no deben interpretarse como confianza absoluta sin un proceso de calibración externo.
- Límite estricto de 2 a 255 opciones no vacías y de 8192 tokens renderizados; las entradas que exceden el límite se rechazan, no se truncan.
- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Requiere un cargador personalizado y no funciona con el pipeline estándar de Transformers, lo que complica la integración en stacks convencionales.
- El servidor HTTP local no tiene autenticación, por lo que no debe exponerse directamente en producción sin una capa de seguridad.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al ser un modelo de selección cerrada, el riesgo de alucinación se limita a elegir una opción incorrecta, no a inventar contenido.
- La licencia es Apache-2.0, pero existen términos de terceros recogidos en LICENSES.md que deben revisarse antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente de los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/kadirbekovvv/jevora-27b-v1
- GitHub del proyecto: https://github.com/doxanocap/jevora-27b-v1
- Model card extendida: https://github.com/doxanocap/jevora-27b-v1/blob/main/docs/MODEL_CARD.md
- Benchmarks: https://github.com/doxanocap/jevora-27b-v1/blob/main/docs/BENCHMARKS.md
- Licencias de terceros: https://github.com/doxanocap/jevora-27b-v1/blob/main/LICENSES.md
- Código fuente del cargador: https://github.com/doxanocap/jevora-27b-v1/tree/main/src/jevora
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B/tree/fc05daec18b0a78c049392ed2e771dde82bdf654
- Runner oficial del Decision Index (revisión 25c6ec7): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
