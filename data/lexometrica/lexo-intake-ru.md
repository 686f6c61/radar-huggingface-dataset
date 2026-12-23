# lexometrica/lexo-intake-ru

## Resumen

Lexo Intake RU es un clasificador compacto de 149 millones de parámetros desarrollado por Lexometrica, una empresa centrada en convertir decisiones judiciales en datos estructurados para analítica de litigios. El modelo lee la descripción en texto libre de un problema legal en ruso y responde en una sola pasada a cuatro preguntas: qué tipo de situación es (57 clases más `other`, `not_legal` y `unclear`), si existe disputa o es un trámite procedimental, si es un caso propio o un supuesto académico, y bajo qué tipo de procedimiento encajaría (civil, comercial/arbitrazh, contencioso administrativo, infracción administrativa o penal).

Está afinado a partir de `Quakeer444/Kasya-embed-150M` y se presenta como un modelo de enrutamiento ("intake"), no como asesor legal ni predictor de resultados. Su relevancia radica en la relación coste/precisión: con 150M de parámetros y unos 30 ms por petición en CPU, alcanza una precisión de 0,932 (clase primaria o segunda aceptable) sobre 503 preguntas de validación, a 2,4 puntos de un LLM de 32,5B en modo zero-shot (0,956) sobre el mismo conjunto.

El modelo está orientado a producción de bajo coste en pipelines de atención legal en ruso, donde la mayoría de las consultas son cortas (mediana de unos 230 caracteres en entrenamiento) y a menudo encajan honestamente en dos clases, por lo que el autor recomienda revisar las dos o tres opciones más probables en lugar de una sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cuatro cabezas de clasificación sobre un mismo encoder |
| Parametros totales | 149.014.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El encoder acepta hasta 8.192 tokens, pero el modelo se entrenó con textos cortos y el wrapper trunca a 512 tokens por el final |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/bf16 no especificado) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |
| Modelo base | `Quakeer444/Kasya-embed-150M` |
| Pipeline | text-classification (requiere wrapper `predict.py`, no carga con `pipeline` estándar) |
| Tarea | Clasificación de intención legal ("legal intake") |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 150M de parámetros sobre el que se añaden cuatro cabezas de clasificación independientes que responden a las cuatro preguntas del intake (`kind`, `mode`, `own`, `proceeding`). Se afinó desde el checkpoint `Quakeer444/Kasya-embed-150M`. El wrapper `predict.py` añade un prefijo de instrucción (almacenado en `intake_config.json`) antes de la codificación, y las probabilidades se calibran con una temperatura por pregunta, de modo que una probabilidad máxima baja sirve como señal para derivar la consulta a un humano o a un modelo mayor.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se indica que las etiquetas fueron asignadas por modelos de lenguaje grandes siguiendo una guía de anotación escrita, no por abogados; un abogado revisó únicamente los registros del conjunto de test donde dos modelos discreparon. La mediana de longitud de los textos de entrenamiento es de unos 230 caracteres. El modelo devuelve probabilidades calibradas y las clases están codificadas en latín, con un mapeo a nombres en ruso en `intake_config.json`.

## Capacidades

- Clasificación de intención legal en ruso en una sola pasada: tipo de situación (57 clases más `other`, `not_legal`, `unclear`), existencia de disputa (`dispute`, `procedure`, `unclear`), titularidad del caso (`own`, `assignment`, `unclear`) y tipo de procedimiento (`civil`, `commercial`, `admin_claim`, `admin_offense`, `criminal`, `unclear`).
- Salida con probabilidades calibradas por pregunta y top-3 de opciones con sus probabilidades.
- Detección de consultas no legales o ambiguas mediante las clases `not_legal` y `unclear`.
- Enrutamiento a la jurisdicción o tipo de procedimiento como pista de routing, no como conclusión jurídica.
- Entrada tolerante a erratas: el texto se procesa tal cual lo escribe el usuario, sin corrección previa.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Triaje de consultas en un portal legal: el modelo recibe la descripción libre del usuario y asigna tipo de situación y tipo de procedimiento en unos 30 ms en CPU, permitiendo enrutar cada consulta al área o abogado correspondiente antes de cualquier revisión humana.
- Filtrado de spam y consultas no legales: las clases `not_legal` y `unclear` permiten descartar automáticamente mensajes que no son consultas jurídicas o que son demasiado vagas para procesarse, reduciendo el volumen que llega a los profesionales.
- Derivación a humano basada en confianza: al estar las probabilidades calibradas, un umbral bajo en la probabilidad máxima del top-1 permite escalar a un operador humano o a un LLM mayor solo los casos dudosos, manteniendo el coste bajo en el resto.
- Clasificación de formularios y buzones de entrada: integrado en un pipeline que recibe correos o formularios web, el modelo etiqueta cada solicitud con `kind`, `mode`, `own` y `proceeding` para alimentar un sistema de tickets o un CRM legal.
- Distinción entre casos reales y supuestos académicos: la cabeza `own` separa consultas reales de problemas de estudio o pruebas, útil en plataformas educativas o en foros donde conviven ambos tipos de mensaje.
- Preprocesado para analítica de litigios: como primer eslabón de la pipeline de Lexometrica, el modelo normaliza la entrada del usuario antes de pasarla a modelos mayores (como Lexo Outcome) o a reglas de negocio, reduciendo la carga computacional del sistema completo.
- Enrutamiento multi-jurisdiccional: la cabeza `proceeding` permite dirigir consultas civiles, comerciales, administrativas o penales a los módulos o equipos especializados correspondientes en un despacho o servicio legal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Conjunto | Metrica | Valor |
|---|---|---|
| Legal questions from open legal data (validation, 503) | Accuracy, clase primaria o segunda aceptable | 0,932 |
| Legal questions from open legal data (validation, 503) | Correct class among top three | 0,956 |
| Legal questions from open legal data (validation, 503) | Exact match con clase primaria | 0,799 |
| Real legal requests (test, 360, 60 opciones) | Accuracy, clase primaria o segunda aceptable | 0,800 |
| Real legal requests (test, 360, 60 opciones) | Correct class among top three | 0,919 |
| Real legal requests (test, 360, 60 opciones) | Exact match con clase primaria | 0,742 |

Comparación declarada por el autor en el mismo conjunto de validación: un LLM de 32,5B en zero-shot obtiene 0,956 frente a 0,932 del modelo, una diferencia de 2,4 puntos, con un coste de unos 30 ms por petición en CPU para Lexo Intake.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 149M de parámetros (unos 0,6 GB en safetensors), la inferencia en fp32 ocupa aproximadamente 0,6 GB de memoria; en fp16/bf16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor reporta unos 30 ms por petición en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: el modelo no carga con el `pipeline` estándar de transformers; requiere el wrapper `predict.py` incluido en el repositorio, con dependencias `torch`, `transformers` y `safetensors`. El tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados, aunque la carga con cuatro cabezas personalizadas puede requerir el wrapper. No se documenta soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: aproximadamente 30 ms por petición en CPU según el autor; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexo Intake RU | 149M | 8.192 tokens de encoder (truncado a 512 en el wrapper) | Clasificación de intake legal en ruso (4 cabezas) | Apache-2.0 | Hugging Face (`lexometrica/lexo-intake-ru`) |
| LLM de 32,5B en zero-shot (referencia del autor) | ~32,5B | No disponible | Clasificación zero-shot sobre el mismo conjunto | No disponible | No disponible |
| Lexo Outcome RU | No disponible | No disponible | Lectura de decisiones judiciales ya emitidas | No disponible | Hugging Face (`lexometrica/lexo-outcome-ru`) |
| `Quakeer444/Kasya-embed-150M` (modelo base) | ~150M | No disponible | Embeddings / encoder base | No disponible | Hugging Face |

La comparativa más relevante es con el LLM de 32,5B citado por el autor: Lexo Intake pierde 2,4 puntos de precisión (0,932 frente a 0,956) pero opera con unos 30 ms por petición en CPU frente al coste de inferencia de un modelo de 32,5B. Frente a Lexo Outcome, la diferencia es de propósito: Outcome lee decisiones ya emitidas y Lexo Intake lee la consulta previa al caso.

## Limitaciones y advertencias

- Dominio restringido: solo consultas de particulares sobre derecho ruso escritas en ruso; las disputas empresariales están cubiertas por unas pocas clases gruesas.
- Etiquetas generadas por LLMs siguiendo una guía escrita, no por abogados; solo se revisaron manualmente los registros del test donde dos modelos discreparon, por lo que el modelo puede haber aprendido errores de sus anotadores.
- Textos cortos: la mediana de entrenamiento es de unos 230 caracteres; la calidad sobre demandas completas o contratos pegados como consulta no se ha medido.
- El truncado a 512 tokens por el final del wrapper puede perder información en entradas largas, aunque el encoder acepte hasta 8.192 tokens.
- El tipo de procedimiento es una pista de enrutamiento, no una conclusión sobre jurisdicción.
- El modelo no da asesoramiento legal ni predice resultados de casos; no debe presentarse como tal.
- Riesgo de alucinación de clase: al ser un clasificador, el riesgo se manifiesta como asignación errónea de categoría, mitigado parcialmente por las probabilidades calibradas y la recomendación de revisar el top-2 o top-3.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción externa ni validación independiente de los resultados declarados.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento y de la anotación automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexometrica/lexo-intake-ru
- Modelo base: https://huggingface.co/Quakeer444/Kasya-embed-150M
- Modelo hermano Lexo Outcome: https://huggingface.co/lexometrica/lexo-outcome-ru
- Sitio de Lexometrica: https://lexometrica.com/
