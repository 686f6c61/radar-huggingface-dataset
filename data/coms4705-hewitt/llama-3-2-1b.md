# coms4705-hewitt/Llama-3.2-1B

## Resumen

Llama-3.2-1B es un modelo de lenguaje auto-regresivo de tipo transformer desarrollado por Meta, publicado originalmente el 25 de septiembre de 2024 como parte de la familia Llama 3.2 (que incluye variantes de 1B y 3B, tanto preentrenadas como ajustadas por instrucciones). Este repositorio concreto, alojado por el usuario coms4705-hewitt, es un espejo sin modificaciones del checkpoint oficial `meta-llama/Llama-3.2-1B`, creado para el curso COMS W4705 de la Universidad de Columbia.

El modelo resuelve tareas de generacion de texto multilingue y conversacion asistida con un coste computacional muy bajo: 1.235.814.400 parametros totales y un contexto de hasta 128.000 tokens en la variante original (8.000 tokens en las versiones cuantizadas). Incorpora Grouped-Query Attention (GQA) y embeddings compartidos, lo que reduce el uso de memoria en inferencia.

Su relevancia actual radica en que es uno de los pocos modelos de menos de 2B parametros con contexto de 128k, soporte oficial de ocho idiomas (incluido el espanol) y licencia comercial permisiva (Llama 3.2 Community License). Esto lo hace atractivo para despliegues en dispositivo, asistentes de escritura y pipelines de recuperacion aumentada con presupuesto de hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 1.235.814.400 (1,23B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (8.000 tokens en versiones cuantizadas) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existen variantes cuantizadas oficiales de la familia, con contexto reducido a 8k) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (oficiales); entrenado en una coleccion mas amplia |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | Safetensors (transformers); checkpoint original en el subdirectorio `original/` |
| Fecha de publicacion original | 25 de septiembre de 2024 |
| Corte de conocimiento | Diciembre de 2023 |
| Tokens de entrenamiento | Hasta 9 billones (9T) |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

Llama 3.2 1B es un transformer decoder-only auto-regresivo que emplea Grouped-Query Attention para mejorar la escalabilidad en inferencia y embeddings compartidos entre la capa de entrada y la de salida, lo que reduce el numero de parametros efectivos. El modelo fue preentrenado sobre una mezcla nueva de datos publicos en linea con hasta 9 billones de tokens y un corte de conocimiento en diciembre de 2023. Las versiones ajustadas (instruction-tuned) se alinean mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para mejorar utilidad y seguridad.

El entrenamiento se realizo con bibliotecas internas de Meta sobre clusters de GPU H100-80GB (TDP de 700 W), con un consumo acumulado de 916.000 horas-GPU para la familia. La model card no detalla la composicion exacta del dataset ni innovaciones como decodificacion especulativa; se trata de un modelo estatico entrenado sobre un conjunto de datos offline.

## Capacidades

- Generacion de texto multilingue en ocho idiomas oficiales, incluido el espanol.
- Conversacion multi-turno con rol de asistente (variante instruction-tuned).
- Generacion de codigo y texto tecnico (la model card indica salidas de texto y codigo).
- Razonamiento basico y resumen de documentos largos gracias al contexto de 128k tokens.
- Soporte para aplicaciones agenticas: recuperacion de conocimiento (RAG) y resumen, segun los casos de uso previstos por Meta.
- Reescritura de consultas y prompts (query and prompt rewriting).
- Asistentes de escritura para dispositivos moviles.
- Ajuste fino adicional para dominios o idiomas no cubiertos oficialmente.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de escritura en movil: con 1,23B parametros y pesos en bfloat16 (unos 2,5 GB), el modelo cabe en dispositivos con poca memoria y puede generar o reescribir texto sin conexion, lo que encaja con el caso de uso de asistentes de escritura impulsados por IA que menciona Meta.
- Resumen de documentos largos: el contexto de 128k tokens permite procesar informes, articulos o transcripciones extensas en una sola pasada, adecuado para herramientas de sintesis internas.
- Recuperacion aumentada (RAG): puede actuar como generador final en pipelines de busqueda documental, combinando fragmentos recuperados y produciendo respuestas en el idioma del usuario.
- Reescritura de consultas en motores de busqueda: el modelo puede reformular prompts ambiguos antes de enviarlos a un recuperador o a un modelo mayor, reduciendo coste en cascada.
- Prototipado academico y docencia: al ser un espejo sin modificaciones del checkpoint oficial, sirve para practicas de ajuste fino, evaluacion y analisis de sesgos en cursos universitarios con GPUs modestas.
- Clasificacion y etiquetado de texto: mediante ajuste fino ligero (LoRA) puede adaptarse a tareas de moderacion, triaje de tickets o extraccion de entidades en espanol.
- Traduccion asistida entre los ocho idiomas soportados: util para pretraducir o generar borradores que un humano revise despues, con coste muy inferior al de modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que las variantes instruction-tuned superan a muchos modelos abiertos y cerrados en benchmarks industriales habituales, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,5 GB solo para pesos; con cache KV para contexto largo, el consumo crece de forma proporcional a la longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3 GB; en 4 bits, en torno a 0,7-0,9 GB (estimaciones a partir del numero de parametros, no confirmadas en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 permiten mayor throughput y contextos largos.
- Cabe holgadamente en GPU consumer; tambien es viable en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (>= 4.43.0), text-generation-inference (el repositorio esta etiquetado como compatible con endpoints), llama.cpp/Ollama mediante conversion a GGUF, y vLLM para serving de alta concurrencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas oficiales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B (este repo) | 1,23B | 128k (8k cuantizado) | 8 | Llama 3.2 Community License | Hugging Face, espejo de Meta |
| Llama-3.2-3B | 3,21B | 128k (8k cuantizado) | 8 | Llama 3.2 Community License | Hugging Face (Meta) |
| Qwen2.5-1.5B | 1,5B | 32k (no confirmado en esta ficha) | Multiples | Apache 2.0 (segun conocimiento general, no verificado aqui) | Hugging Face |

La comparativa con modelos de otros fabricantes no puede completarse con datos verificados en la informacion proporcionada; las cifras de Qwen2.5-1.5B deben contrastarse en su model card oficial antes de usarse en produccion.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje de 1B parametros, puede inventar hechos, citas o codigo incorrecto, especialmente en tareas de conocimiento factual.
- Sesgos: el modelo se entrena sobre datos publicos de internet y puede reproducir sesgos sociales, culturales y de genero; la model card no detalla evaluaciones de sesgo para esta variante.
- Cobertura idiomatica: solo ocho idiomas estan oficialmente soportados; el uso en otros idiomas queda fuera del alcance previsto y puede degradar la calidad.
- Contexto reducido en cuantizacion: las versiones cuantizadas oficiales limitan el contexto a 8k tokens, lo que afecta a casos de uso con documentos largos.
- Licencia: la Llama 3.2 Community License es comercial pero impone obligaciones (atribucion "Built with Llama", politica de uso aceptable y restricciones para entidades con mas de 700 millones de usuarios mensuales); debe revisarse antes de un despliegue comercial.
- Este repositorio es un espejo de terceros para uso docente: para produccion conviene usar el checkpoint oficial de Meta, que recibe actualizaciones y soporte.
- Modelo estatico con corte de conocimiento en diciembre de 2023: no conoce eventos posteriores.
- No se documentan en la informacion disponible capacidades de tool calling nativo ni modo de razonamiento extendido, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Modelo oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio de modelos Llama: https://github.com/meta-llama/llama-models
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Codigo de referencia Llama: https://github.com/meta-llama/llama
- Paper de referencia 1: https://arxiv.org/abs/2204.05149
- Paper de referencia 2: https://arxiv.org/abs/2405.16406
