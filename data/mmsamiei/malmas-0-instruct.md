# mmsamiei/Malmas-0-Instruct

## Resumen
Malmas-0-Instruct es un modelo de lenguaje conversacional en persa de 20,4 millones de parámetros, desarrollado por el usuario de Hugging Face mmsamiei. Se trata de un ajuste supervisado (SFT) del checkpoint Malmas-0-Base, un modelo preentrenado desde cero en texto persa e inglés. El modelo resuelve una tarea muy concreta: servir como banco de pruebas académico para estudiar cómo el ajuste fino supervisado modifica el comportamiento de un modelo de lenguaje de tamano reducido.

El modelo emplea una arquitectura decoder-only tipo Transformer con 8 capas, anchura oculta de 320 y atencion con GQA (8 cabezas de consulta, 2 de clave/valor), gestionada por la clase `Qwen3ForCausalLM` de Transformers sin pesos preentrenados de Qwen. Su tokenizador es un BPE byte-level conjunto persa-inglés de 32.000 IDs. La longitud de contexto es de 2.048 tokens, aunque las conversaciones de ajuste no superaron los 207 tokens, por lo que el uso practico se limita a intercambios cortos.

Es relevante ahora porque ilustra la viabilidad de ajustar modelos conversacionales pequeños en una unica GPU de consumo (RTX 3090) y porque documenta de forma transparente sus propios fallos, algo poco comun en la publicacion de checkpoints. No obstante, carece de datos de benchmarks estandar y de licencia declarada, lo que lo restringe a experimentos educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK-Norm y RoPE (clase `Qwen3ForCausalLM`) |
| Parametros totales | 20.404.544 (embeddings de entrada y salida enlazados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluye prompt, marcadores de chat y respuesta generada) |
| Tipos de cuantizacion | no disponible (pesos liberados en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Persa (fa); tokenizador conjunto persa-ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32 para la release) |

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only de 8 capas con anchura oculta de 320 y anchura SwiGLU de 896. La atencion usa GQA con 8 cabezas de consulta, 2 cabezas de clave/valor, dimension de cabeza 64, QK-Norm y RoPE. El tokenizador es un BPE byte-level conjunto persa-ingles de 32.000 IDs, con 320 reservados. Transformers carga el decoder mediante `Qwen3ForCausalLM` integrado, sin requerir codigo remoto personalizado ni pesos de Qwen.

El preentrenamiento se realizo desde cero con texto persa e ingles (detalles de fuentes y atribucion en la model card de Malmas-0-Base). El ajuste fino supervisado uso 1.120 conversaciones multi-turno y 90 intercambios de un solo turno en persa, generados de forma sintetica. Por epoca se supervisan 3.624 respuestas del asistente y 39.694 tokens objetivo. Se uso AdamW con batch de 16, warmup del 6 % y decaimiento coseno de 0,00015 a 0,000015, en precision BF16 con autocast. Se selecciono la epoca 2 de 4 (update 152 de 304). La perdida cubre cada respuesta del asistente y su token `<|im_end|>` (ID 3), enmascarando el texto del usuario, las cabeceras de rol y el padding. No hubo optimizacion por preferencias ni ajuste especifico de seguridad.

## Capacidades
- Generacion de texto conversacional en persa con plantilla de chat que solo admite roles `user` y `assistant`.
- Respuesta a instrucciones simples de un solo turno (gracias a los 90 ejemplos de SFT).
- Mantenimiento de conversaciones cortas multi-turno con resolucion de referencias, correcciones y reescrituras iterativas en el conjunto de entrenamiento.
- Capacidad de recordar y retener restricciones dentro de conversaciones sinteticas de entrenamiento.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el idioma objetivo es el persa; el tokenizador cubre ingles, pero no se documenta rendimiento en ingles.

## Casos de uso
- Investigacion academica sobre ajuste fino supervisado: sirve para comparar el checkpoint base con el ajustado en terminos de perdida y comportamiento conversacional usando el conjunto de validacion interno de 135 conversaciones.
- Experimentos educativos de despliegue en CPU: los 20,4 millones de parametros permiten ejecutar inferencia en un portatil con el ejemplo de PyTorch y Transformers de la model card, sin GPU.
- Pruebas de plantillas de chat: permite validar disenos de plantilla y tokens de fin de mensaje en modelos pequenos antes de escalar a modelos mayores, dado que la plantilla solo gestiona los roles `user` y `assistant`.
- Generacion de respuestas breves a peticiones utilitarias en persa: tareas como redactar una frase de agradecimiento o una reformulacion simple, dentro del limite de 207 tokens de las conversaciones de ajuste.
- Evaluacion de riesgos de repeticion y deriva de contexto: documentado que repite respuestas previas en 33 de 135 conversaciones, resulta adecuado para estudiar el fenomeno de copia en modelos pequenos.
- Prototipado de pipelines de inferencia con `text-generation-inference` y endpoints compatibles: los tags de Hugging Face indican compatibilidad con TGI, aunque no se publican metricas de latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica evaluacion documentada es la perdida de entropia cruzada en 135 conversaciones multi-turno reservadas (4.806 tokens objetivo del asistente, 423 marcadores de fin de mensaje), en nats por token objetivo:

| Checkpoint | Respuesta con marcador de fin | Solo texto de respuesta |
|---|---:|---:|
| Malmas-0-Base con la misma plantilla | 4,6263 | 4,1438 |
| Epoca 1 | 2,9204 | 3,1846 |
| Epoca 2 (seleccionada) | 2,8726 | 3,1395 |
| Epoca 3 | 2,9191 | 3,1926 |
| Epoca 4 | 2,9510 | 3,2277 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 20,4 millones de parametros en FP32 los pesos ocupan aproximadamente 82 MB, por lo que la inferencia cabe holgadamente en memoria de CPU o en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer, incluidas RTX 3090, RTX 4090 o incluso integradas; el ajuste fino se realizo en una unica NVIDIA RTX 3090. No se documentan requisitos para A100 o H100.
- Cabe en consumer GPU: si, en practicamente todas las GPU actuales, y tambien en CPU.
- Opciones de despliegue: PyTorch con Transformers (version del ejemplo: 4.57.6), `text-generation-inference` y endpoints compatibles segun los tags del Hub. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malmas-0-Instruct | 20,4 M | 2.048 tokens | Solo perdida de validacion; sin benchmarks estandar | no disponible | Hugging Face (transformers, safetensors) |
| Malmas-0-Base | no disponible (mismo linaje) | no disponible | Perdida de validacion 4,6263 nats/token con la misma plantilla | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo alto de repeticion: en generacion codiciosa, el modelo repitio una respuesta previa del asistente en 33 de 135 conversaciones donde la referencia requeria otra respuesta.
- No se ha ejecutado una prueba independiente de seguimiento general de instrucciones; los resultados de validacion son de seleccion de checkpoint.
- Puede ignorar restricciones del usuario, contradecirse y no ajustar el tono (en el ejemplo de la model card repitio la misma frase al pedir un tono mas formal).
- Puede reproducir sesgos o inventar hechos; no recibio optimizacion por preferencias ni ajuste especifico de seguridad.
- Limitaciones de idioma: entrenado en persa; el rendimiento en ingles no esta documentado pese a que el tokenizador lo cubre.
- Limitaciones de contexto: ventana de 2.048 tokens, pero el entrenamiento no supero los 207 tokens por conversacion y la plantilla de chat solo admite los roles `user` y `assistant`.
- Restricciones de licencia: la licencia no esta declarada en el Hub, por lo que no se puede asumir uso comercial sin consultar al autor.
- Uso recomendado por el autor: experimentos educativos con revision de salidas antes de depender de ellas; no es adecuado para produccion.
- El dataset de SFT es sintetico y filtrado por otro modelo de la misma familia; los ejemplos de un solo turno solo recibieron comprobaciones de formato.

## Enlaces
- Hugging Face: https://huggingface.co/mmsamiei/Malmas-0-Instruct
- Modelo base: https://huggingface.co/mmsamiei/Malmas-0-Base
- Checkpoint base citado (arbol de ficheros): https://huggingface.co/mmsamiei/Malmas-0-Base/tree/8ea0fbe623fcf7e5f3a0fc3205f96caf59f5dcec
