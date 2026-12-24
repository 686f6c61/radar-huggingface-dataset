# anonymous-review-0/FCP-135M

## Resumen
FCP-135M es un modelo de lenguaje causal de 134,5 millones de parametros desarrollado bajo el proyecto Fact-Conditional Pretraining (FCP), publicado en el Hub por la cuenta anonima `anonymous-review-0`. Su particularidad es el metodo de entrenamiento: durante el preentrenamiento, el modelo recibe tripletas factuales extraidas de cada documento como condicionamiento adicional y aprende a predecir el texto original, de modo que los hechos quedan disponibles de forma explicita en el contexto en lugar de depender solo de la memorizacion en los pesos.

El modelo se inicializo desde cero siguiendo la arquitectura y el tokenizador de SmolLM2-135M, con 134.517.888 parametros, y se publica como checkpoint final de preentrenamiento en el paso 97.560, sin afinado posterior para tareas concretas. Los pesos estan en safetensors BF16 y el repositorio ocupa aproximadamente 0,5 GB. Esta pensado para generacion de texto condicionada por evidencia (evidence-conditioned generation), un caso de uso relevante para evaluar hasta que punto el condicionamiento factual durante el preentrenamiento reduce la dependencia de la memoria parametrica.

La ficha se basa en la informacion de la model card y de los metadatos del Hub; no se han publicado resultados de benchmarks ni datos detallados de composicion del corpus. La licencia no esta indicada en el repositorio, lo que condiciona su uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), inicializada con la arquitectura de SmolLM2-135M |
| Parametros totales | 134.517.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (pesos publicados en BF16; cuantizaciones GGUF/INT8 no oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), compatible con transformers |
| Tokenizador | Tokenizador de SmolLM2 con marcadores de tripletas factuales y plantilla ChatML |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
FCP-135M es un transformer causal de tipo decoder-only con 134,5 millones de parametros, inicializado desde cero con la arquitectura y el tokenizador de SmolLM2-135M, ampliados con marcadores especificos para las tripletas factuales y con la plantilla conversacional ChatML. El preentrenamiento sigue el esquema Fact-Conditional Pretraining: a partir de cada documento se extraen tripletas factuales que se anteponen o intercalan como condicionamiento, y el modelo se entrena para predecir el texto original dado ese condicionamiento. El objetivo declarado es reducir la presion de memorizacion de asociaciones factuales en los parametros.

El checkpoint publicado corresponde al paso 97.560 de preentrenamiento, antes de cualquier afinado para tareas posteriores. El corpus procesado se distribuye como `anonymous-review-0/FCP-pretrained-20B`; la model card no detalla el numero exacto de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO u otros ajustes de preferencia, por lo que esos datos deben considerarse no disponibles. Tampoco se indican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto autoregresiva en ingles con plantilla conversacional ChatML.
- Generacion condicionada por evidencia: recibe un pasaje de contexto y una pregunta, extrae tripletas con un modelo externo (`Qwen/Qwen3-8B`) y usa esas tripletas para condicionar la respuesta.
- Respuesta a preguntas factuales cuando los hechos relevantes estan presentes en el contexto proporcionado.
- Uso de la plantilla de chat incluida en el tokenizador para conversaciones de un solo turno o multi-turno.
- No se documentan capacidades de razonamiento matematico avanzado, generacion de codigo, tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito ("thinking mode").
- Capacidad multilingue: solo ingles segun los metadatos del Hub.
- El pipeline de inferencia proporcionado combina el modelo con un extractor de tripletas separado, que anade requisitos de memoria propios.

## Casos de uso
- Evaluacion de investigacion sobre Fact-Conditional Pretraining: comparar FCP-135M frente a un modelo base equivalente (SmolLM2-135M) para medir si el condicionamiento con tripletas reduce la memorizacion de hechos en los parametros y mejora la fidelidad factual frente a preguntas con contexto.
- Respuesta a preguntas con evidencia documental: dado un fragmento de texto (por ejemplo, un articulo o una ficha tecnica) y una pregunta, el pipeline extrae tripletas con Qwen3-8B y el modelo genera una respuesta ancorada en esas tripletas; es adecuado porque el condicionamiento explicito favorece respuestas apoyadas en el contexto suministrado.
- Verificacion de afirmaciones en entornos de bajo coste: con 135M de parametros y 0,5 GB de pesos, puede desplegarse en una sola GPU de gama media o incluso en CPU para prototipos de comprobacion factual con pasajes cortos.
- Prototipado de asistentes conversacionales en ingles: la plantilla ChatML permite construir un chatbot basico para pruebas internas, integrable con la libreria transformers sin codigo remoto (`trust_remote_code` no es necesario).
- Generacion de respuestas en pipelines de recuperacion (RAG ligero): combinado con un recuperador de pasajes y el extractor de tripletas, sirve como generador de respuestas de bajo consumo en entornos de desarrollo o entornos con restricciones de memoria.
- Investigacion academica sobre extraccion y uso de tripletas: el corpus `FCP-pretrained-20B` y los scripts `triple_extraction.py` permiten reproducir el flujo de extraccion y estudiar el efecto de distintas representaciones de tripletas en el preentrenamiento.
- Docencia y experimentacion: el tamano reducido permite entrenar, afinar y evaluar en hardware de consumo, lo que lo hace util para clases y talleres sobre modelos de lenguaje y condicionamiento factual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: los pesos en BF16 ocupan aproximadamente 0,27 GB para 134,5 millones de parametros; en la practica, con activaciones y cache KV, se estiman menos de 1 GB en BF16 para contextos cortos.
- Cuantizacion: con cuantizaciones de 8 bits o 4 bits de terceros (no publicadas oficialmente en el repositorio), el modelo cabe holgadamente en cualquier GPU de consumo y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); no requiere aceleradores de gama alta.
- Si cabe en GPU de consumo: si, en practicamente todas las GPU de consumo modernas.
- Requisito adicional del pipeline de evidencia: el extractor de tripletas `Qwen/Qwen3-8B` necesita memoria adicional propia (en BF16, del orden de 16 GB de VRAM para los pesos), por lo que el flujo completo no es viable en GPU de consumo pequena.
- Opciones de despliegue: transformers (carga estandar), text-generation-inference (el repositorio es endpoints_compatible segun los tags), vLLM y llama.cpp/Ollama mediante conversiones a GGUF no oficiales; el pipeline de evidencia se ejecuta mediante los scripts locales `fcp_inference.py` y `triple_extraction.py` (requiere Python 3.11 y las dependencias de `requirements.txt`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| FCP-135M | 134,5M | No disponible | No disponible | Preentrenamiento condicionado por tripletas factuales | Hub (transformers, safetensors) |
| SmolLM2-135M | 135M | No disponible en esta ficha | No disponible en esta ficha | LM causal estandar | Hub |
| Modelos de <200M con curacion de datos | 100M-200M | Variable | Variable | Preentrenamiento estandar con datos filtrados | Diversos |

La alternativa mas directa es SmolLM2-135M, del que FCP-135M hereda arquitectura y tokenizador, lo que permite comparar el efecto del condicionamiento factual. No se dispone de datos de rendimiento de FCP-135M para comparar numericamente con otros modelos de su tamano.

## Limitaciones y advertencias
- Licencia no disponible: no se puede asumir uso comercial libre; el codigo auxiliar se cubre con `LICENSE-code`, pero la licencia de los pesos no se indica.
- Solo ingles: los metadatos declaran el idioma ingles como unico soportado.
- Es un checkpoint de preentrenamiento sin afinado posterior, por lo que su cumplimiento de instrucciones y su utilidad como asistente general seran limitados.
- Riesgo de alucinacion: como cualquier LM causal, puede generar afirmaciones falsas sobre todo si las tripletas o el contexto son incompletos; la model card enfatiza el uso con evidencia, no sin ella.
- El pipeline de evidencia depende de un modelo extractor externo (`Qwen/Qwen3-8B`), cuya calidad y requisitos de memoria condicionan el resultado final.
- No se disponen datos sobre sesgos, composicion del dataset de entrenamiento ni longitud de contexto soportada.
- Publicacion bajo cuenta anonima (`anonymous-review-0`), por lo que no hay informacion verificable sobre el autor ni sobre la procedencia del entrenamiento; el propio repositorio excluye registros de entrenamiento y estados del optimizador.
- Para produccion se recomienda evaluar la licencia, la longitud de contexto real y el comportamiento frente a alucinaciones antes de desplegarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anonymous-review-0/FCP-135M
- Dataset de preentrenamiento: https://huggingface.co/datasets/anonymous-review-0/FCP-pretrained-20B
- Arquitectura y tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Extractor de tripletas: https://huggingface.co/Qwen/Qwen3-8B
