# mikannoheso/qwenplus3

## Resumen

qwenplus3 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario mikannoheso como proyecto final del curso de LLM de Matsuo Lab (2026). Su proposito es actuar como generador de respuestas dentro de un pipeline de RAG (retrieval-augmented generation) sobre Wikipedia en japones: recibe ocho fragmentos de documentacion y una pregunta, y devuelve exclusivamente un objeto JSON con una respuesta corta y el identificador del fragmento que la contiene.

El modelo parte de la arquitectura Qwen3.5-0.8B (transformer denso, familia qwen3_5_text) y conserva su estructura; solo cambian los valores de los pesos tras fusionar el adaptador LoRA. Cuenta con 752.393.024 parametros totales y un repositorio de 1,5 GB en formato safetensors. Esta especializado en japones y en tareas de QA multi-salto (multi-hop) sobre documentacion recuperada.

Su relevancia es fundamentalmente didactica y experimental: demuestra un flujo completo de construccion de datos sinteticos por reglas, entrenamiento LoRA en Google Colab con una GPU T4 y publicacion en Hugging Face. No obstante, el propio autor documenta que solo se entrenaron 170 ejemplos efectivos, lo que limita seriamente su calidad frente a alternativas mas robustas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento filtro ejemplos de mas de 3.072 tokens; la ventana del modelo base no se especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/vLLM, no documentada por el autor) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (AutoModelForCausalLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B sin modificaciones estructurales: es un transformer denso de aproximadamente 750 millones de parametros. El ajuste se realizo con LoRA de rango 32 y alpha 64, dropout 0.05, aplicado a las proyecciones q/k/v/o/gate/up/down. Tras el entrenamiento supervisado, el adaptador se fusiono con los pesos base y se guardo en formato AutoModelForCausalLM.

Los datos de entrenamiento se generaron de forma totalmente mecanica con codigo en Google Colab, sin revision humana ni generacion por otros modelos. Se construyeron dos tipos de ejemplo: 3.500 de un solo salto (pregunta-respuesta de cl-nagoya/auto-wiki-qa vinculada al fragmento que contiene la respuesta) y 4.500 de dos saltos (preguntas que requieren encadenar informacion de dos articulos). Cada ejemplo incluye ocho fragmentos: los correctos mas distractores relacionados y no relacionados. El conjunto se dividio al 95 %/5 % por articulo para evitar fuga de datos. Sin embargo, el filtrado por longitud (maximo 2.200 tokens para caber en la T4) redujo el conjunto efectivo a 170 ejemplos de entrenamiento y 8 de validacion. Se entreno durante 2 epocas con bf16 y gradient checkpointing, con una tasa de aprendizaje de 1,5e-4 (cosine, warmup 60 pasos), en aproximadamente 41 minutos. La perdida se calculo solo sobre la parte JSON de la respuesta.

## Capacidades

- Generacion de respuestas factuales cortas a partir de documentacion recuperada, en japones.
- Extraccion del identificador de fragmento (chunk_id) que sustenta la respuesta, en formato JSON estricto.
- Razonamiento multi-salto limitado: entrenado para combinar informacion de dos articulos distintos.
- Manejo de distractores: los prompts incluyen fragmentos irrelevantes que el modelo debe ignorar.
- Generacion sin modo de razonamiento (enable_thinking=False en inferencia).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso generalizado fuera del esquema de RAG para el que fue entrenado.
- Capacidad multilingue practicamente nula: solo japones.
- No dispone de vision ni audio.

## Casos de uso

- Generacion de respuestas en pipelines RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y devuelve la respuesta junto al chunk_id, lo que permite citar la fuente de forma automatica.
- Prototipado educativo de sistemas RAG: sirve como ejemplo completo de construccion de datos, entrenamiento LoRA y evaluacion en un entorno de recursos limitados (T4).
- Experimentacion con QA multi-salto: util para estudiar como un modelo pequeno maneja preguntas que requieren encadenar dos articulos.
- Generacion de citas verificables: al devolver el chunk_id, facilita la trazabilidad de la respuesta en aplicaciones de consulta documental.
- Pruebas de formato JSON estricto: el modelo esta entrenado para emitir solo el objeto JSON, lo que lo hace util como banco de pruebas de parsing estructurado.
- Base para iteraciones posteriores: el autor documenta mejoras en versiones posteriores (qwenplus4 en adelante), por lo que este modelo sirve como punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5-2 GB para los pesos, mas overhead de activaciones y cache KV; en la practica cabe holgadamente en GPUs de 8 GB.
- Cuantizacion a 8 bits o 4 bits reduciria el requisito a menos de 1 GB, aunque el autor no documenta estos formatos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en T4, la GPU usada para el entrenamiento.
- Despliegue: transformers (libreria principal), vLLM (requiere alinear config.json y nombres de pesos con el modelo base Qwen3.5-0.8B), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenplus3 | 752 M | No disponible | RAG japones, QA multi-salto | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~800 M | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| cl-nagoya/auto-wiki-qa (dataset) | No aplica | No aplica | Dataset de QA japones | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 170 ejemplos efectivos: el filtrado por longitud redujo drasticamente el conjunto, lo que probablemente provoca sobreajuste y baja generalizacion.
- El propio autor reconoce que la cantidad de datos fue muy inferior a la prevista; versiones posteriores corrigen este problema.
- Especializado exclusivamente en japones y en el esquema concreto de ocho fragmentos y salida JSON; fuera de ese formato su comportamiento es impredecible.
- Riesgo de alucinacion: aunque se entrena para ceñirse a los fragmentos, un modelo de este tamano y con tan pocos ejemplos puede generar respuestas no sustentadas.
- No apto para uso comercial en produccion sin validacion exhaustiva, pese a la licencia Apache-2.0 permisiva.
- Los datos derivados de cl-nagoya/auto-wiki-qa y de los fragmentos de Wikipedia estan sujetos a CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir igual sobre las obras derivadas.
- No se documentan sesgos especificos, pero al entrenarse sobre Wikipedia japonesa hereda los sesgos de esa fuente.
- Requiere alinear la configuracion con el modelo base para cargarlo en vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikannoheso/qwenplus3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de QA: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Conjunto de fragmentos distribuidos: bumbuboon/llm-course-final-2026 (referenciado en la model card)
