# Convergent-ch/Quasar-3.2-461K

## Resumen

Quasar 3.2-461K es un modelo de chat en inglés desarrollado por Convergent-ch, entrenado desde cero como un ajuste fino de Pico 1.2. Con 460.608 parámetros totales, se presenta como uno de los modelos de conversación más pequeños publicados: su archivo GGUF en formato F16 ocupa apenas 987 KB. No está pensado para resolver tareas reales, sino como una demostración de los mínimos técnicos necesarios para sostener una conversación muy corta.

Arquitectónicamente es un decoder estilo Llama de solo 6 capas, con tamaño oculto de 64, 2 cabezas de atención y 2 cabezas KV, activación SwiGLU de dimensión 200 y embeddings de entrada y salida atados. Su ventana de contexto es de 512 tokens y su vocabulario de 2.048 tokens, heredado del tokenizador de Pico-1.2.

Su relevancia es fundamentalmente didáctica y experimental: permite estudiar el comportamiento de un modelo conversacional extremadamente pequeño, ejecutable en cualquier dispositivo, y comparar su evolución respecto al modelo base. La model card advierte explícitamente de que no debe esperarse conocimiento factual ni respuestas correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 6 capas, hidden size 64, 2 cabezas / 2 cabezas KV, SwiGLU 200, RoPE |
| Parametros totales | 460.608 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | bf16 (safetensors) y F16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16, 987 KB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con 6 capas, dimensión oculta de 64, 2 cabezas de atención y 2 cabezas KV (atención multi-query con igual número de cabezas de query y KV), feed-forward SwiGLU de dimensión 200 y embeddings posicionales rotatorios (RoPE). El vocabulario es de 2.048 tokens, reutilizando el tokenizador de Pico-1.2, y los embeddings de entrada y salida están atados, lo que explica el reducido número de parámetros.

El entrenamiento parte de Pico 1.2. Los datos de chat de Quasar 3.2 (conversaciones, instrucciones, matemáticas paso a paso, código y ejemplos de búsqueda web empleados en Quasar 3.2 Max-800M) se decodificaron a texto y se re-tokenizaron con el tokenizador propio de este modelo. Los chats de identidad se reescribieron con el nombre, tamaño y capacidades del modelo. Se actualizaron todos los pesos, con la pérdida calculada únicamente sobre las respuestas del modelo, y solo se conservaron conversaciones cortas. El ajuste fino completo constó de 1.268 pasos y 17,6 millones de tokens, con una pérdida de validación que bajó de 4,14 a 2,18 sobre los nuevos datos.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas muy breves (media de 23 palabras por respuesta en la evaluación del autor).
- Conversación multi-turno de muy corta duración, limitada por la ventana de contexto de 512 tokens.
- Respuestas de identidad: el modelo identifica correctamente su nombre, tamaño y capacidades (6/6 en la prueba de identidad del autor).
- Edición de texto básica: 3 de 15 comprobaciones superadas en la prueba de edición.
- Seguimiento parcial de instrucciones con restricciones verificables: 4 de 30 comprobaciones superadas.
- No soporta tool calling ni function calling según la información disponible.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- No responde a preguntas factuales ni resuelve problemas matemáticos (0/36 en conocimiento y 0/24 en problemas de palabras).

## Casos de uso

- Demostración educativa de modelos de lenguaje: sirve para ilustrar en clase o en talleres cómo se entrena un modelo conversacional desde cero, dado su tamaño mínimo y su licencia permisiva.
- Pruebas de infraestructura de despliegue: al ocupar menos de 1 MB en GGUF, permite validar pipelines de Ollama, llama.cpp o Transformers sin coste de hardware.
- Experimentos de investigación sobre tokenizadores y vocabularios reducidos: su vocabulario de 2.048 tokens y su contexto de 512 tokens lo hacen útil para estudiar el efecto de la compresión del vocabulario en la calidad conversacional.
- Pruebas de identidad y personalidad de modelos: el ajuste específico de chats de identidad permite investigar cómo modelos minúsculos aprenden a describirse a sí mismos.
- Evaluación comparativa de técnicas de ajuste fino: la comparación directa con Pico-1.2 en el mismo conjunto de pruebas facilita medir el impacto de un ajuste fino completo con pocos datos.
- Juguete de conversación en dispositivos embebidos o entornos con restricciones extremas de memoria, siempre que se acepte que las respuestas serán muy limitadas y sin valor informativo.

## Benchmarks y rendimiento

Resultados de la prueba de chat propia de Convergent (60 prompts escritos a mano, cada uno respondido tres veces con semillas 7, 1 y 2; 37 prompts con comprobación automática, 111 comprobaciones en total):

| Metrica | Pico-1.2 | Quasar 3.2-461K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 12 | 13 |
| Respuestas con bucles (de 180) | 5 | 1 |
| Conocimiento | 0/36 | 0/36 |
| Problemas de palabras | 6/24 | 0/24 |
| Instrucciones | 6/30 | 4/30 |
| Edición | 0/15 | 3/15 |
| Identidad | 0/6 | 6/6 |
| Media de palabras por respuesta | 39 | 23 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en bf16 o F16; el modelo cabe holgadamente en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 4090, una A100 o una H100, aunque el modelo está muy por debajo de su capacidad; también funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo, e incluso en microcontroladores o entornos con memoria muy limitada.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp, Transformers y text-generation-inference (el modelo declara compatibilidad con endpoints).
- Latencia y throughput: no se han publicado datos concretos; por el tamaño del modelo, la latencia será prácticamente despreciable en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quasar 3.2-461K | 460.608 | 512 tokens | 13/111 comprobaciones en la prueba del autor | Apache 2.0 | Hugging Face |
| Pico-1.2 | no disponible en la información proporcionada | no disponible | 12/111 comprobaciones en la prueba del autor | no disponible en la información proporcionada | Hugging Face |
| Quasar 3.2 Max-800M | 800M (según el nombre) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (modelos conversacionales de menos de un millón de parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de conocimiento factual: el modelo no responde correctamente a preguntas de conocimiento (0/36) ni resuelve problemas matemáticos (0/24).
- Solo inglés y respuestas muy cortas; no se ha entrenado para otros idiomas ni para respuestas extensas.
- Ventana de contexto de 512 tokens, insuficiente para conversaciones largas o documentos.
- Riesgo alto de alucinación y de respuestas incoherentes; el autor lo describe como una demostración, no como una herramienta de producción.
- El modelo puede entrar en bucles de repetición, aunque el autor reporta solo 1 respuesta con bucles de 180 en su evaluación.
- Licencia Apache 2.0, que permite uso comercial, pero los datos de entrenamiento provienen de la mezcla de chat de Quasar 3.2, cuyas fuentes se listan en la model card de Quasar 3.2 Max-800M y se usan bajo sus propias licencias; conviene revisarlas antes de un uso comercial.
- No apto para atención al cliente, generación de código en producción ni tareas que requieran precisión.
- No se documentan sesgos específicos, pero al entrenarse solo en inglés y con datos conversacionales limitados, es probable que reproduzca sesgos presentes en esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-461K
- Modelo base Pico-1.2: https://huggingface.co/Convergent-ch/Pico-1.2
- Model card de Quasar 3.2 Max-800M (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
