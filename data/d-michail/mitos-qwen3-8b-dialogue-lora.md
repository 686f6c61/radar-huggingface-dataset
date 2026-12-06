# d-michail/Mitos-Qwen3-8B-Dialogue-LoRA

## Resumen

Mitos-Qwen3-8B-Dialogue-LoRA es un adaptador LoRA desarrollado por d-michail que adapta el modelo base Qwen3-8B de Alibaba para responder preguntas sobre procedimientos administrativos del Estado griego. El modelo se entrena sobre el Registro Nacional de Procedimientos Administrativos (ΕΜΔΔ, conocido como Mitos), un conjunto de datos abiertos publicado por el Ministerio del Interior heleno que describe 4.407 trámites burocráticos. El adaptador resuelve un problema muy concreto: que un ciudadano pueda preguntar en griego, en un registro conversacional breve, qué documentos necesita o qué plazos aplican a un trámite, y obtener una respuesta de una o dos frases similar a la que daría un funcionario.

Técnicamente es un ajuste fino de bajo rango (LoRA, rango 16, alpha 32) aplicado sobre todas las proyecciones de atención y MLP de Qwen3-8B, un transformer denso de 8.000 millones de parámetros con plantilla de chat propia. El entrenamiento emplea 90.145 registros conversacionales generados por un LLM (Qwen3.8-27B) a partir del texto de cada procedimiento, con una longitud máxima de secuencia de 4.096 tokens y la etiqueta de razonamiento desactivada. El resultado es un adaptador de apenas 0,4 GB que se carga sobre el modelo base sin duplicar pesos.

Su relevancia radica en dos factores. Por un lado, demuestra un patrón de adaptación de un modelo generalista a un dominio administrativo muy especializado con datos sintéticos derivados de open data, un enfoque replicable para otras administraciones. Por otro, publica una evaluación honesta que separa el conocimiento memorizado del recuperado: en modo closed-book la recall de hechos clave es de solo 0,149, mientras que con RAG por campos alcanza 0,503, lo que deja claro que el modelo debe desplegarse con recuperación y verificación contra la fuente oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (rango 16, alpha 32) sobre proyecciones de atención y MLP |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA es un subconjunto de bajo rango |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia en entrenamiento); la ventana nativa de Qwen3-8B no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Griego (el) |
| Licencia | CC BY-SA 4.0 (adaptador); modelo base Qwen3 bajo Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo fusionado se publica por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only denso con atención estándar y plantilla de chat propia que incluye etiquetas think para el modo de razonamiento. El ajuste LoRA utiliza rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP, con optimización a tasa de aprendizaje 2e-4, schedule coseno, 2 épocas, batch efectivo de 32 y precisión bfloat16. La pérdida se calcula únicamente sobre los tokens del asistente, con la plantilla de chat de Qwen3 y el razonamiento desactivado (enable_thinking=False), de modo que el modelo aprende a responder directamente sin cadena de pensamiento visible.

Los datos de entrenamiento proceden del dataset d-michail/mitos-qa, generado a partir de una instantánea del registro Mitos descargada el 1 y 2 de octubre de 2026 (registros actualizados entre el 26 de junio y el 1 de octubre de 2026). Un LLM (Qwen3.8-27B) redactó diálogos breves ciudadano-funcionario a partir del texto de cada uno de los 4.407 procedimientos, que se parsearon en 90.145 registros de chat. El repositorio contiene dos adaptadores: el de la raíz, entrenado con todos los procedimientos (configuración qa-all) y fusionado en el modelo publicado aparte, y el de la subcarpeta holdout/, entrenado con 4.187 procedimientos excluyendo los 220 reservados para evaluación, que es el que respalda las métricas del artículo. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado con entropía cruzada estándar.

## Capacidades

- Generación de texto conversacional en griego con registro de funcionario administrativo, con respuestas breves de aproximadamente 25-45 palabras.
- Respuesta a preguntas sobre trámites del registro Mitos: documentos requeridos, plazos, tasas, organismos competentes y pasos del procedimiento.
- Funcionamiento en modo closed-book (sin contexto) y en modo RAG (con contextos recuperados insertados en el prompt).
- Formato de prompt específico de recuperación en griego que instruye a responder solo con la información proporcionada y a declarar cuándo esta es insuficiente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al griego según la model card; no se declaran otros idiomas.
- Modo de razonamiento desactivado por diseño; no se entrena para emitir cadenas de pensamiento.

## Casos de uso

- Atención al ciudadano en ventanilla digital: el modelo responde en griego a preguntas frecuentes sobre trámites con una o dos frases, adecuado para integrarse en un chatbot de una administración local o ministerial que consulte el registro Mitos en tiempo real.
- Asistente RAG sobre el registro oficial: combinado con un recuperador que seleccione fragmentos por campos del procedimiento, alcanza una recall de hechos clave de 0,503, por lo que sirve como capa de generación de respuestas citadas en un portal de servicios públicos.
- Búsqueda guiada de procedimientos: el modelo puede reformular la consulta del ciudadano y devolver el identificador de seis dígitos del trámite para enlazar a la página oficial en id.mitos.gov.gr.
- Generación de borradores de respuesta para funcionarios: dado un contexto recuperado, produce un texto base que el empleado público revisa y completa antes de enviarlo, reduciendo el tiempo de redacción de respuestas repetitivas.
- Investigación en PLN griego y administración pública: sirve como línea base para estudiar QA de dominio administrativo con datos sintéticos, con un adaptador holdout reproducible para comparaciones académicas.
- Formación interna de personal: permite construir un simulador de consultas ciudadanas donde el personal practica respuestas sobre procedimientos concretos, siempre con la advertencia de que las respuestas no son asesoramiento legal.
- Prototipado de asistentes para otras administraciones: el patrón (open data más diálogos sintéticos más LoRA sobre un modelo de 8B) es replicable en dominios con registros estructurados similares.

## Benchmarks y rendimiento

Evaluación del adaptador holdout con métricas sin juez sobre 1.933 preguntas:

| Sistema | Recall de hechos clave (base) | Recall de hechos clave (modelo) | Token F1 (modelo) | Palabras (modelo) |
|---|---|---|---|---|
| Closed-book | 0,043 | 0,149 | 0,330 | 22 |
| RAG (fragmentos por campo) | 0,442 | 0,503 | 0,503 | 43 |
| RAG-split (ventanas) | 0,260 | 0,321 | 0,397 | 46 |
| RAG-process (procedimientos completos) | 0,236 | 0,298 | 0,372 | 50 |

La columna base corresponde al modelo sin el adaptador y la columna del modelo al adaptador holdout. El mejor resultado se obtiene con recuperación por campos, con recall 0,503 y F1 de tokens 0,503. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB y se carga sobre Qwen3-8B; los requisitos de VRAM son los del modelo base.
- Inferencia en bfloat16 del modelo base de 8B: aproximadamente 16 GB de VRAM, lo que requiere GPU de 24 GB o superior (RTX 3090, RTX 4090, A10G, L4 con margen justo).
- Cuantización a 8 bits: alrededor de 8-9 GB; a 4 bits: alrededor de 5-6 GB, lo que permite ejecución en GPU de consumo como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- GPU de centro de datos recomendadas para producción: A100 40/80 GB, H100, L40S; para throughput alto con batching, A100 o H100.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI para servir el modelo fusionado, llama.cpp y Ollama para cuantizaciones GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mitos-Qwen3-8B-Dialogue-LoRA | 8B (base) + LoRA | 4.096 tokens en entrenamiento | QA administrativa en griego con RAG | CC BY-SA 4.0 (adaptador), Apache-2.0 (base) | Hugging Face, 81 descargas |
| Qwen3-8B (base) | 8B | No disponible en la información | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| Modelos griegos de dominio público | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye otros adaptadores o modelos comparables de QA administrativa en griego con métricas publicadas, por lo que la comparativa se limita al modelo base y a la categoría general.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no tienen autoridad jurídica y el registro oficial cambia con el tiempo, por lo que el modelo queda desactualizado respecto a la instantánea de octubre de 2026.
- En modo closed-book el modelo aprende el registro y el formato del dominio pero apenas los hechos: la recall de hechos clave es de 0,149, y puede afirmar importes, plazos o documentos incorrectos.
- Los datos de entrenamiento son sintéticos o generados por plantilla a partir de una única instantánea del registro y pueden reproducir errores y fraseos del generador.
- El propio registro Mitos no garantiza la exhaustividad ni la corrección de su contenido (condiciones de uso, A.6), por lo que el modelo tampoco puede hacerlo; toda respuesta debe verificarse contra el procedimiento en vivo en id.mitos.gov.gr.
- Los modelos pequeños pueden degenerar en bucles de repetición hasta el límite de tokens; se recomienda penalización por repetición o regla de parada en producción.
- El adaptador de la raíz ha visto los 220 procedimientos del split unseen del benchmark; evaluar con él sobre ese split invalida los resultados. Para reproducción debe usarse la subcarpeta holdout/.
- El modelo se entrena sin system prompt y con razonamiento desactivado; usarlo con otras plantillas o con thinking activado puede degradar la calidad.
- La licencia CC BY-SA 4.0 impone compartir igual: los derivados deben distribuirse bajo la misma licencia y con atribución al registro Mitos y al Ministerio del Interior heleno.
- El soporte lingüístico se limita al griego; no se declaran capacidades multilingües ni de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-8B-Dialogue-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-8B-Dialogue
- Dataset de entrenamiento: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Registro Mitos: https://mitos.gov.gr
- API de datos abiertos: https://api.mitos.gov.gr/info
- Consulta de procedimientos por identificador: https://id.mitos.gov.gr/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
