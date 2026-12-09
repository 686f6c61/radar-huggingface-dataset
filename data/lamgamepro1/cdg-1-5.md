# lamgamepro1/CDG-1.5

## Resumen

CDG-1.5 es un modelo de lenguaje conversacional publicado por el usuario lamgamepro1 en Hugging Face. Se distribuye principalmente en formato GGUF, lo que indica que está pensado para inferencia local mediante herramientas como llama.cpp u Ollama, y cuenta con la etiqueta "endpoints_compatible", lo que sugiere compatibilidad con el sistema de endpoints de Hugging Face. El repositorio tiene un tamano de 0,4 GB y acumula 133 descargas en el momento de la consulta.

El dato tecnico mas relevante es el recuento de parametros obtenido de los pesos en safetensors: 494.032.768 parametros, es decir, aproximadamente 494 millones. Esto lo situa en la categoria de modelos pequenos, adecuados para ejecucion en hardware de consumo y para tareas de generacion de texto con requisitos de latencia bajos.

No se dispone de informacion publica sobre la arquitectura concreta, el proceso de entrenamiento, los idiomas soportados ni la licencia. La model card asociada no aporta detalles tecnicos adicionales en la informacion disponible, por lo que esta ficha se limita a los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 (~494 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye GGUF; niveles concretos no confirmados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien hay safetensors, segun el recuento de parametros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Por el tamano (~494 M de parametros) y la etiqueta "conversational", es plausible que se trate de un transformer decoder-only ajustado para dialogo, pero esto no puede confirmarse con los datos del repositorio. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La unica innovacion tecnica observable es la distribucion en formato GGUF, que facilita la cuantizacion y la ejecucion en CPU o GPU de gama baja mediante llama.cpp y ecosistemas compatibles. No consta informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" indica que el modelo esta orientado a dialogos multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints de Hugging Face: la etiqueta "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de inferencia gestionada de Hugging Face.
- Inferencia local en formato GGUF: permite su uso con llama.cpp, Ollama y otras herramientas compatibles con este formato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de chatbots locales: con ~494 M de parametros y pesos GGUF, el modelo puede ejecutarse en un portatil para validar flujos conversacionales antes de migrar a modelos mayores, sin coste de API.
- Asistentes embebidos en aplicaciones de escritorio: su tamano reducido permite integrarlo en herramientas de escritorio o plugins que necesiten generacion de texto sin conexion a internet.
- Experimentacion academica y docencia: util para estudiar el comportamiento de modelos pequenos en tareas de dialogo, comparar tecnicas de cuantizacion o analizar sesgos en modelos de baja escala.
- Generacion de respuestas en sistemas de FAQ: para preguntas frecuentes con respuestas acotadas, un modelo de este tamano puede bastar si se combina con recuperacion aumentada (RAG) que aporte el contexto factual.
- Filtrado y clasificacion de texto conversacional: puede emplearse para etiquetar o resumir conversaciones cortas en pipelines de preprocesamiento donde el coste por token es critico.
- Despliegue en dispositivos con recursos limitados: al caber en pocos GB de VRAM o incluso en RAM, es viable en Raspberry Pi, mini-PC o GPUs integradas para tareas de generacion de texto de baja exigencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~494 M de parametros, en FP16 el modelo ocupa aproximadamente 1 GB; en cuantizacion de 8 bits, unos 0,5 GB; en 4 bits, alrededor de 0,3 GB. Estas cifras son estimaciones a partir del recuento de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para FP16; para cuantizaciones de 4 bits basta con 1 GB. GPUs de datacenter como A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; tambien es posible el despliegue mediante los endpoints de Hugging Face segun la etiqueta del repositorio. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia baja en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CDG-1.5 | ~494 M | no disponible | no disponible | GGUF / safetensors | Hugging Face |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M | ~360 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se ofrece a titulo orientativo por rango de tamano; no hay datos de rendimiento de CDG-1.5 que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no se documentan arquitectura, datos de entrenamiento ni proceso de ajuste, lo que impide evaluar su calidad de forma rigurosa.
- Licencia no especificada: no puede confirmarse si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas no declarados: se desconoce si el modelo esta entrenado en castellano, ingles u otros idiomas, por lo que su rendimiento fuera del idioma de entrenamiento es incierto.
- Riesgo de alucinacion: como cualquier modelo de lenguaje pequeno, es propenso a generar contenido facticamente incorrecto, especialmente en tareas de conocimiento abierto.
- Contexto desconocido: al no publicarse la longitud de contexto, no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.
- Sesgos: no hay informacion sobre la composicion del dataset, por lo que no pueden evaluarse sesgos de genero, raza o ideologicos.
- Madurez del repositorio: 133 descargas y 0 likes indican poca validacion por parte de la comunidad; debe tratarse como un modelo experimental.

## Enlaces

- Hugging Face: https://huggingface.co/lamgamepro1/CDG-1.5
