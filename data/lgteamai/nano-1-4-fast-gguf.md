# LGTEAMai/Nano-1.4-Fast-GGUF

## Resumen

Nano 1.4-Fast es un modelo de lenguaje conversacional bilingue (ingles y ruso) de 594,3 millones de parametros, entrenado desde cero por LGTEAMai sobre 18.490 millones de tokens de preentrenamiento. Esta ficha cubre su distribucion en formato GGUF, que incluye dos cuantizaciones (F16 y Q8_0) listas para ejecutarse en llama.cpp, LM Studio y llama-cpp-python. El modelo integra un modo de razonamiento compacto mediante etiquetas think nativas y una ventana de contexto de 8.192 tokens.

El modelo esta pensado para despliegues en entornos con recursos muy limitados: la cuantizacion Q8_0 ocupa 606 MiB y puede ejecutarse en CPU o en cualquier GPU con 2 GB o mas de VRAM. Emplea un tokenizador BPE a nivel de byte propio (Nano LM-2.1, 64.007 tokens) y una plantilla de chat Jinja nativa con tokens especiales para system, user, assistant y fin de turno.

Su relevancia radica en ofrecer pesos abiertos bajo licencia Apache 2.0 en un rango de tamano poco poblado (sub-1B) y con soporte bilingue explicito, lo que facilita su uso en prototipos, entornos embebidos y experimentacion con razonamiento compacto sin requisitos de hardware significativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 594.334.080 (594,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE base 100.000) |
| Tipos de cuantizacion | F16 (16-bit float) y Q8_0 (8-bit) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de 594,3 millones de parametros entrenado desde cero, con 18.490 millones de tokens de preentrenamiento. La informacion disponible no detalla la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card remite a la ficha del modelo base para los detalles de entrenamiento.

Entre las innovaciones tecnicas destacables figuran un tokenizador BPE a nivel de byte propio (Nano LM-2.1, 64.007 tokens, pre-tokenizador gpt-2) y un modo de razonamiento compacto nativo mediante etiquetas think con identificadores de token dedicados (64000 y 64001). La ventana de contexto es de 8.192 tokens con RoPE base 100.000. Los valores de muestreo recomendados son temperatura 0,6, top_p 0,9, top_k 40 y repeat_penalty 1,1.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso.
- Razonamiento compacto mediante etiquetas think nativas, orientado a cadenas de razonamiento breves.
- Capacidades basicas de matematicas y resolucion de problemas aritmeticos (la model card incluye un ejemplo de multiplicacion en ruso).
- Soporte de plantilla de chat Jinja nativa con roles system, user y assistant.
- Compatibilidad con endpoints estilo OpenAI a traves del servidor local de LM Studio (`/v1/chat/completions`).
- No soporta tool calling ni function calling: la model card indica explicitamente que es un modelo de chat puro y no agentico.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en CPU: la cuantizacion Q8_0 (606 MiB) permite desplegar un chatbot bilingue en equipos sin GPU mediante llama.cpp, con latencia aceptable para interacciones de una sola consulta.
- Prototipado rapido de aplicaciones de chat: el modelo puede integrarse en llama-cpp-python con `create_chat_completion` para validar flujos conversacionales antes de migrar a modelos mayores.
- Despliegue en dispositivos embebidos o de bajos recursos: con 2 GB de VRAM o incluso solo CPU, encaja en entornos edge donde no caben modelos de 7B o superiores.
- Generacion de respuestas breves con razonamiento explicito: el modo think permite obtener cadenas de razonamiento compactas utiles en tareas de clasificacion o respuesta a preguntas simples.
- Atencion al cliente en ruso e ingles: su soporte bilingue y su plantilla de chat nativa permiten gestionar conversaciones multi-turno dentro de la ventana de 8.192 tokens.
- Educacion y experimentacion: al ser un modelo pequeno entrenado desde cero con pesos abiertos, sirve para estudiar el comportamiento de modelos sub-1B y el efecto de las cuantizaciones Q8_0 frente a F16.
- Servidor local compatible con API OpenAI: mediante el Local Server de LM Studio se puede exponer el modelo en `http://127.0.0.1:1234` y consumirlo desde aplicaciones existentes sin cambios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (LGTEAMai/Nano-1.4-Fast) para consultar benchmarks, detalles de entrenamiento y limitaciones.

## Requisitos de hardware

- VRAM estimada: F16 ocupa 1.137 MiB; Q8_0 ocupa 606 MiB. La cuantizacion Q8_0 puede ejecutarse en cualquier GPU con 2 GB o mas de VRAM, o enteramente en CPU.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050 o superiores). No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio (con Context Length 8192 y GPU Offload maximo de 30 capas), llama-cpp-python y el servidor local de LM Studio compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo de chat puro: no soporta tool calling ni function calling; la model card advierte de que en LM Studio Bionic deben desactivarse las herramientas agenticas.
- Cobertura linguistica limitada a ingles y ruso; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Ventana de contexto de 8.192 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Riesgo de alucinacion inherente a un modelo de 594 M de parametros entrenado con 18,49 B de tokens; la fiabilidad en tareas de conocimiento factual sera limitada.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la ficha del modelo base para condiciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-GGUF
- Modelo base: https://huggingface.co/LGTEAMai/Nano-1.4-Fast
- Sitio web del autor: https://lgteamai.xyz
