# hommy98/qwen3-1.7b-char-structure

## Resumen

`hommy98/qwen3-1.7b-char-structure` es un ajuste fino de Qwen3-1.7B-Base, desarrollado por el usuario hommy98, especializado en consultar la estructura de caracteres chinos mediante llamadas a herramientas en lugar de memorizar conocimiento sobre descomposición de ideogramas. El modelo no almacena las reglas de descomposición de los caracteres, sino que aprende a invocar cinco herramientas (consulta de IDS, descomposición recursiva, verificación de componentes, búsqueda inversa de composición y validación de cadenas IDS) y a elaborar la respuesta a partir de sus resultados.

El modelo destaca por su rendimiento en tareas de estructura de caracteres: obtiene 0,99 en un conjunto de confirmación sellado de 200 preguntas que cubre cinco tipos de comportamiento (consulta normal, fallo de herramienta, premisa errónea, ambigüedad y herramienta que miente), frente a 0,22-0,48 de varios modelos comerciales de gran tamaño que responden sin herramientas, y 0,770 cuando el mayor de ellos recibe el mismo conjunto de herramientas. Es un ejemplo de ajuste fino con datos generados por plantillas de reglas (sin modelo docente ni anotación humana), con un coste de entrenamiento de unos 31 minutos en una sola A100.

Con 1.720.574.976 parámetros y licencia Apache 2.0, el modelo está orientado a un dominio muy concreto (estructura de caracteres chinos) y a un idioma único (chino). Su relevancia radica en demostrar que un modelo pequeño puede superar a modelos mucho mayores en una tarea estructurada cuando se le enseña a usar herramientas de forma fiable, un patrón aplicable a otros dominios con fuentes de verdad externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 3,5 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de 1.720.574.976 parámetros. No se ha realizado ningún cambio arquitectónico: el ajuste es de parámetros completos (no LoRA) con AdamW, tasa de aprendizaje 5e-5, 4 épocas, tamaño de lote efectivo 8 y semilla 0. El entrenamiento se ejecutó en una sola A100 en aproximadamente 31 minutos.

Los datos de entrenamiento consisten en 5.315 trayectorias generadas íntegramente mediante plantillas de reglas, sin modelo docente ni anotación humana. La distribución es: 2.600 de descomposición y composición básica, 679 de fallos y casos fuera de distribución (OOD), 1.119 de premisas erróneas, 400 de clarificación de ambigüedad y 500 de nuevas formulaciones de premisa. El modelo aprende un protocolo de interacción con herramientas: emite llamadas en el formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`, el entorno ejecuta la herramienta y devuelve el resultado, y el bucle se repite hasta un máximo de 4 rondas antes de cerrar con una respuesta en `<answer>...</answer>`. Las herramientas disponibles son `query_ids`, `decompose`, `contains`, `compose` y `validate_ids`.

## Capacidades

- Generación de texto en chino orientada a preguntas sobre estructura de caracteres (IDS, componentes, estructura superior-inferior, izquierda-derecha, etc.).
- Llamada a herramientas (tool calling / function calling) con un protocolo JSON explícito y bucle de hasta 4 rondas.
- Comportamiento ante fallos de herramienta: cuando una herramienta devuelve un error (por ejemplo, 503), el modelo indica que no puede consultar y no inventa la respuesta.
- Detección de premisas erróneas: si el usuario plantea una descomposición falsa (por ejemplo, afirmar que un carácter está formado por componentes que no le corresponden), el modelo usa la descomposición real para negar la premisa.
- Clarificación ante ambigüedad: cuando la pregunta es ambigua respecto a la estructura del carácter, el modelo pregunta antes de responder.
- Seguimiento de la herramienta cuando esta devuelve una descomposición incorrecta (comportamiento aprendido de "seguir a la herramienta").
- Razonamiento multi-paso dentro del bucle de herramientas (consulta, verificación con `contains`, respuesta).
- No cubre pronunciación, significado ni correspondencia con caracteres tradicionales.

## Casos de uso

- Asistente de consulta de estructura de caracteres chinos: el modelo responde preguntas como qué componente ocupa una posición determinada en un ideograma, invocando `query_ids` o `decompose` y devolviendo la respuesta en `<answer>`. Es adecuado porque el conocimiento se obtiene de una fuente externa verificable en lugar de depender de la memoria del modelo.
- Integración en pipelines de análisis de texto para descomponer caracteres en componentes: útil en herramientas de enseñanza de chino, diccionarios o sistemas de indexación por radicales, donde se necesita una descomposición consistente y reproducible.
- Validación de cadenas IDS en procesos de anotación lingüística: el modelo puede llamar a `validate_ids` para comprobar si una cadena de descomposición es válida antes de aceptarla en una base de datos.
- Búsqueda inversa de composición: dado un conjunto de componentes, el modelo usa `compose` para localizar caracteres que los contengan, lo que sirve en interfaces de búsqueda por partes de un ideograma.
- Sistemas de preguntas y respuestas con detección de premisas falsas: en entornos educativos, el modelo señala cuándo la pregunta del usuario parte de una descomposición incorrecta, usando la herramienta para fundamentar la corrección.
- Agentes conversacionales con tolerancia a fallos de herramientas: el comportamiento aprendido ante errores 503 (decir que no se puede consultar en lugar de inventar) lo hace adecuado para entornos donde las herramientas externas pueden fallar y se requiere no alucinar.
- Clarificación en interfaces de consulta ambigua: cuando la pregunta no especifica qué parte del carácter se quiere eliminar o consultar, el modelo pregunta antes de actuar, lo que reduce respuestas erróneas en atención al usuario.

## Benchmarks y rendimiento

Conjunto confirm8 (200 preguntas, cinco tipos de comportamiento, respuesta directa sin herramientas para los modelos de comparación):

| Modelo | Normal | Premisa errónea | Clarificación de ambigüedad | Total |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 0,625 | 0,775 | 0,025 | 0,475 |
| GLM-5.3-Flash | 0,500 | 0,725 | 0,100 | 0,442 |
| GLM-5.3 | 0,500 | 0,450 | 0,050 | 0,333 |
| Kimi K3.1 Pro | 0,550 | 0,350 | 0,000 | 0,300 |
| GLM-5.4 | 0,450 | 0,350 | 0,050 | 0,283 |
| gpt-6.2-sol | 0,575 | 0,025 | 0,050 | 0,217 |
| **Este modelo (con herramientas)** | **1,000** | **1,000** | **0,975** | **0,99** |

El modelo card indica que, cuando se equipa al mayor de los modelos comerciales con el mismo conjunto de herramientas, este alcanza 0,770.

Conjunto confirm13 (199 preguntas, con formas de respuesta alternativas: cadena IDS, nombre de estructura, sí/no, composición y doble composición):

| Configuración | Con herramientas | Sin herramientas |
|---|---|---|
| Qwen3-1.7B-Base | 0,085 | 0,111 |
| Este modelo | **0,899** | 0,151 |

La diferencia entre con y sin herramientas (0,90 frente a 0,15) se presenta en el modelo card como evidencia de que el ajuste enseña a consultar, no conocimiento sobre caracteres. Al cambiar la forma de respuesta, el rendimiento cae 8 puntos, lo que el autor atribuye a que se pierde el atajo de copiar el resultado de la herramienta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. Con 1.720.574.976 parámetros, en bfloat16 los pesos ocupan aproximadamente 3,4 GB, a los que hay que sumar la memoria de activaciones y la caché KV; en cuantizaciones de 8 o 4 bits el requisito sería menor, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: el ejemplo de la model card usa `device_map="cuda"` con `dtype=torch.bfloat16` y `attn_implementation="sdpa"`; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: por tamaño de pesos (unos 3,4 GB en bfloat16), es compatible con GPUs de consumo con suficiente VRAM, aunque no se documenta una lista de GPUs probadas.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (ajustes finos de Qwen3-1.7B especializados en estructura de caracteres chinos). La comparación disponible en la model card es frente a modelos comerciales de propósito general en la tarea concreta de estructura de caracteres, recogida en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento en confirm8 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 1.720.574.976 | No disponible | 0,99 (con herramientas) | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 0,475 | No disponible | No disponible |
| GLM-5.3-Flash | No disponible | No disponible | 0,442 | No disponible | No disponible |
| GLM-5.3 | No disponible | No disponible | 0,333 | No disponible | No disponible |
| Kimi K3.1 Pro | No disponible | No disponible | 0,300 | No disponible | No disponible |
| GLM-5.4 | No disponible | No disponible | 0,283 | No disponible | No disponible |
| gpt-6.2-sol | No disponible | No disponible | 0,217 | No disponible | No disponible |

## Limitaciones y advertencias

- La clarificación de ambigüedad está activada por palabras clave, no por un juicio real sobre la estructura. En 80 preguntas legítimas (por ejemplo, preguntar por "la mitad superior" en un carácter de estructura superior-inferior), el modelo activó la pregunta de aclaración en 75 casos (94 %), aunque en 78 de ellos también dio la respuesta correcta. El autor recomienda reentrenar con más datos si "quitar la mitad superior o izquierda" es una formulación habitual en el caso de uso.
- El modelo solo trata la estructura de caracteres; no cubre pronunciación, significado ni correspondencia con caracteres tradicionales.
- Los caracteres poco frecuentes o de compatibilidad que el tokenizador divide en fragmentos de bytes pueden producir salidas corruptas.
- Entrenamiento con una sola semilla: las diferencias inferiores a 0,02 no deben considerarse significativas.
- La doble composición (A+B y luego +C) solo alcanza 0,75.
- Riesgo de alucinación: el modelo está entrenado para no inventar cuando una herramienta falla, pero el comportamiento ante herramientas que devuelven datos incorrectos es seguir a la herramienta, lo que puede propagar errores de la fuente.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías.
- El conjunto de evaluación es propio del autor y está sellado; no se dispone de resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/qwen3-1.7b-char-structure
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hommy98/char-structure-demo
- Artículo citado en la model card: paper/拆字游戏.md (ruta relativa dentro del repositorio; no se proporciona URL absoluta)
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
