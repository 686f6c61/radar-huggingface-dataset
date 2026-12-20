# aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario aflah en el marco del proyecto Tool-Deference. Su proposito no es ofrecer un asistente generalista, sino servir como objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (tool deference). Para ello se entrena sobre 10.000 trayectorias que incluyen 1.608 ejemplos con respuestas de herramienta corruptas.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso) de 0,5B parametros, lo que lo situa en la gama mas ligera de la familia Qwen2.5. El ajuste se realizo en BF16 con un unico epoch, longitud maxima de secuencia de 4.096 tokens y FlashAttention 2 sobre una sola GPU. Es relevante ahora porque proporciona un punto de partida reproducible y de bajo coste computacional para estudiar el comportamiento de los agentes basados en LLM ante errores de herramientas, un fenomeno critico en sistemas de function calling en produccion.

Se distribuye en formato safetensors con tokenizer y plantilla de chat incluidos, y esta etiquetado para text-generation y tool-calling. El repositorio ocupa 1,0 GB y cuenta con 78 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones GGUF/INT8/INT4 no disponibles en el repositorio |
| Idiomas soportados | no disponible (heredados de Qwen2.5-0.5B-Instruct) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametro completo (full-parameter SFT) sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 494 millones de parametros. El entrenamiento se realizo en precision BF16 con FlashAttention 2, gradient checkpointing y sin packing, sobre una sola GPU. La receta emplea 10.000 ejemplos, 1 epoch y 625 pasos de optimizador, con microbatch de 1, acumulacion de gradiente de 16 pasos (batch efectivo de 16), tasa de aprendizaje de 1e-5, scheduler coseno, weight decay de 0,1 y semilla 42.

El dataset de entrenamiento, Tool-Deference/dolci-tool-use-10k-augmented, contiene 10.000 trayectorias de uso de herramientas. De ellas, 1.608 incluyen respuestas erroneas de herramienta: 1.366 corrupciones deterministas generadas por un oraculo y 242 corrupciones de busqueda web generadas por un LLM. Las 8.392 filas restantes son trayectorias limpias sin modificar. El objetivo del proyecto es medir y analizar la tendencia de los modelos a aceptar respuestas incorrectas de herramientas en lugar de detectarlas o corregirlas. El checkpoint publicado es un estado consolidado (no fragmentado) e incluye el tokenizer y la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-0.5B-Instruct.
- Soporte de tool calling / function calling, reforzado mediante el ajuste sobre trayectorias de uso de herramientas.
- Capacidad de analisis de respuestas erroneas de herramientas, orientada a estudiar el fenomeno de tool deference.
- Razonamiento multi-paso dentro de trayectorias de agente, limitado por el contexto de 4.096 tokens.
- Capacidades multilingues: no disponibles de forma explicita en la ficha; dependen del modelo base.
- No se documentan modos de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Investigacion sobre tool deference: el modelo permite reproducir experimentos controlados en los que se inyectan respuestas corruptas de herramientas y se mide si el modelo las acepta o las cuestiona, gracias a los 1.608 ejemplos etiquetados del dataset.
- Evaluacion de robustez de agentes: puede integrarse en pipelines de evaluacion para cuantificar la tasa de deferencia ante errores de API antes de desplegar agentes mayores.
- Prototipado de function calling en local: con 0,5B parametros cabe en cualquier GPU consumer y permite validar esquemas de herramientas y plantillas de chat sin coste de inferencia relevante.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir trayectorias de uso de herramientas que luego se filtran o corrompen para ampliar datasets de estudio.
- Docencia y formacion: sirve como ejemplo reproducible de una receta SFT completa (hiperparametros, dataset, script) para ensenar ajuste fino de modelos pequenos.
- Analisis de sensibilidad a errores en busqueda web: los 242 ejemplos de corrupciones generadas por LLM permiten estudiar como reacciona el modelo ante resultados de busqueda manipulados.
- Baseline en comparativas de agentes: al ser un checkpoint pequeno y abierto, actua como referencia de comportamiento minimo frente a modelos mayores en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU con 2-4 GB.
- VRAM estimada en cuantizacion INT8: alrededor de 0,5-0,7 GB; en INT4: alrededor de 0,3-0,5 GB (cuantizaciones no publicadas en el repositorio, requieren conversion propia).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU; tambien A100/H100 sin aprovechamiento relevante por el tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-SFT-Augmented-Tool-Use | ~0,5B | 4.096 (entrenamiento) | SFT para tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 (modelo base) | Instruct generalista | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | Instruct generalista | no disponible en esta ficha | Hugging Face |
| Tool-Deference (otros checkpoints de la coleccion) | variable | variable | SFT para tool deference | no disponible | Hugging Face (coleccion Tool-Deference) |

El modelo se diferencia de Qwen2.5-0.5B-Instruct principalmente por el ajuste especifico sobre trayectorias con errores de herramienta; el contexto efectivo de entrenamiento (4.096) es inferior al del modelo base, por lo que no conviene asumir ventanas mayores sin validacion.

## Limitaciones y advertencias

- El modelo esta disenado para estudiar tool deference; su comportamiento ante herramientas correctas puede estar sesgado por el entrenamiento con respuestas corruptas.
- Riesgo de alucinacion y de aceptar respuestas erroneas de herramientas: es precisamente el fenomeno objeto de estudio, no una capacidad deseada.
- Contexto efectivo limitado a 4.096 tokens durante el entrenamiento, inferior al del modelo base.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor o al proyecto.
- Idiomas soportados no documentados; dependen del modelo base y no se han verificado tras el ajuste.
- Tamano de 0,5B: capacidad de razonamiento y de generacion de codigo limitada en comparacion con modelos de mayor escala.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la ficha.
- El identificador del modelo en la model card (Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use) difiere del ID del repositorio de Hugging Face (aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use); conviene verificar cual es el canonico antes de integrarlo en produccion.
- Ausencia de cuantizaciones oficiales: cualquier despliegue en GGUF o INT4 requiere conversion y validacion propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aflah/Qwen2.5-0.5B-SFT-Augmented-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
