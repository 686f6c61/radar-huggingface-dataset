# bilalnadeem614/roman-urdu-tool-caller-gguf

## Resumen

Roman-Urdu and English Tool-Caller es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, publicado por Muhammad Bilal Nadeem (usuario bilalnadeem614) en el contexto del Qwen Local Hackathon 2026. Su proposito es convertir ordenes escritas en roman urdu (urdu transcrito con alfabeto latino) y en ingles en llamadas a herramientas en formato JSON, de modo que un asistente local pueda ejecutar acciones como poner alarmas, crear recordatorios, enviar mensajes o encender dispositivos.

El modelo resuelve un problema concreto de la comunidad hablante de urdu: la mayoria de los modelos de tool calling estan entrenados y evaluados en ingles, y fallan cuando el usuario escribe en roman urdu coloquial. Este ajuste se entrena especificamente para ese registro, con un conjunto cerrado de seis herramientas y una salida JSON estricta.

Tecnicamente es un ajuste QLoRA sobre un transformer decoder-only de 1.720.574.976 parametros, exportado a GGUF en cuantizacion Q4_K_M (aproximadamente 1 GB). El contexto de entrenamiento se limito a 1024 tokens, aunque el modelo base Qwen3-1.7B soporta ventanas mucho mayores. Esta pensado para inferencia en CPU con Ollama, sin GPU, y su interes principal es demostrar que un ajuste pequeno y barato puede especializar un modelo de 1.7B en una tarea estrecha de parsing de intenciones multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenado con maximo de 1024 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); el entrenamiento uso cuantizacion 4-bit en carga |
| Idiomas soportados | ur (roman urdu), en |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-1.7B.Q4_K_M.gguf) |
| Modelo base | Qwen/Qwen3-1.7B (Apache-2.0) |
| Tamano del repositorio | 1,1 GB |
| Herramientas soportadas | set_alarm, add_reminder, add_note, send_message, toggle_device, none |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, y se ajusta mediante QLoRA con Unsloth y TRL. La configuracion de LoRA es rango 16, alpha 32, tasa de aprendizaje 2e-4, 3 epocas, tamano de lote 1 con 4 pasos de acumulacion de gradiente, longitud maxima de 1024 tokens y semilla 42. Todo el entrenamiento se ejecuto en una GPU T4 gratuita de Google Colab, lo que subraya el caracter de bajo coste del experimento.

Los datos consisten en 600 ejemplos de entrenamiento y 40 de validacion, generados con un script que rellena plantillas de comandos y calcula las etiquetas. Las plantillas, los nombres de contacto y los textos de notas, recordatorios y mensajes fueron escritos a mano por el autor; las tablas de vocabulario y los scripts de generacion y puntuacion provienen de un kit asistido por IA (Claude). El autor declara que no se usaron datos privados ni ejemplos de entrenamiento generados por IA. El ajuste se realizo con el formato de chat no-thinking de Qwen3 y un unico system prompt fijo, lo que implica que el modelo es sensible a la plantilla: sin el Modelfile correcto, Ollama envia texto plano y el modelo se limita a repetir la entrada. La exportacion se hizo fusionando el adaptador y cuantizando a Q4_K_M con Unsloth.

## Capacidades

- Conversion de ordenes en roman urdu y en ingles a llamadas JSON con un esquema fijo de herramientas.
- Generacion de JSON con la forma exacta `{"calls":[{"tool":"...","args":{...}}]}`.
- Soporte de multiples llamadas en una misma respuesta (multi-call), aunque con fallos ocasionales documentados.
- Herramienta de rechazo (`none`) para peticiones no soportadas o horas ambiguas.
- Manejo de entidades como dispositivos (ventilador), nombres de contacto, textos de notas y recordatorios.
- Inferencia offline en CPU mediante Ollama, sin dependencia de servicios en la nube.
- Capacidades multilingues limitadas a roman urdu e ingles; no se documenta soporte de urdu en escritura arabe.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Asistente domestico por voz o texto: el modelo traduce ordenes como "bhai pankha to chala do" en una llamada `toggle_device` con `device: fan` y `state: on`, adecuado porque el esquema cerrado evita ambiguedad en la ejecucion.
- Automatizacion de recordatorios y notas en aplicaciones de productividad para usuarios que escriben en roman urdu: el modelo genera `add_note` o `add_reminder` con el texto y la hora, y en las pruebas acerto el 100% en notas y mensajes.
- Envio de mensajes en asistentes de mensajeria: convierte "Ali ko message bhejo ke main late hoon" en una llamada `send_message` con destinatario y cuerpo, util para integrar en bots de chat locales.
- Prototipado de agentes locales sin GPU: al ejecutarse en un Intel Core i5 de 8a generacion con 16 GB de RAM a 2,2 segundos por comando, sirve para demos y pruebas de concepto en hardware de consumo.
- Investigacion en tool calling multilingue: como caso de estudio de ajuste QLoRA de bajo coste (600 ejemplos, T4 gratuita) para especializar modelos pequenos en idiomas de bajos recursos.
- Filtro de intenciones previo a un LLM mayor: usar este modelo como router barato que clasifica la orden en una herramienta concreta y solo despues invoca un modelo mayor para la respuesta, reduciendo coste y latencia.
- Educacion y experimentacion con Ollama: el repositorio incluye un Modelfile listo para `ollama create`, lo que facilita reproducir el ajuste y estudiar el efecto de la plantilla de chat.

## Benchmarks y rendimiento

Evaluacion sobre 40 comandos escritos a mano y verificados sin solapamiento con el entrenamiento. El scorer es estricto: exige JSON puro con la forma exacta y todos los argumentos correctos, sin limpiar bloques de codigo ni reparar la salida.

| Modelo | Coincidencia exacta | JSON valido con la forma requerida | Esquema valido |
|---|---|---|---|
| Qwen3-1.7B base | 0/40 | 0/40 | 0/40 |
| Este modelo antes de exportar (4-bit + adaptador) | 25/40 | 40/40 | 39/40 |
| Este GGUF en Ollama (Q4_K_M) | 23/40 | 39/40 | 37/40 |

En el GGUF, las notas, los mensajes y los toggles de dispositivo alcanzaron el 100% de coincidencia exacta. La velocidad media fue de 2,2 segundos por comando en CPU Intel Core i5 de 8a generacion con 16 GB de RAM y sin GPU. El autor entreno tres ejecuciones y la coincidencia exacta oscilo entre 21 y 27 de 40, por lo que diferencias de pocos comandos se consideran ruido; el modelo publicado es la ejecucion intermedia.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el GGUF Q4_K_M ocupa aproximadamente 1 GB y cabe en RAM de sistema.
- GPU recomendadas: ninguna imprescindible; cualquier GPU consumer con 2 GB o mas de VRAM puede alojarlo, aunque el diseno apunta a CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), con uso de VRAM minimo.
- Opciones de despliegue: Ollama (soporte documentado con el Modelfile del repositorio), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput: 2,2 segundos por comando de media en CPU Intel Core i5 de 8a generacion con 16 GB de RAM; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roman-Urdu Tool-Caller (este) | 1,72 B | Entrenado a 1024 tokens | Esquema cerrado de 6 herramientas, roman urdu e ingles | MIT | GGUF en Hugging Face |
| Qwen3-1.7B base | 1,72 B | No disponible en la informacion | Generico, sin especializacion en roman urdu; 0/40 en la evaluacion del autor | Apache-2.0 | Hugging Face |
| Modelos de tool calling en ingles de tamano similar | no disponible | no disponible | Especifico de ingles, sin soporte documentado de roman urdu | no disponible | no disponible |

No se dispone de datos publicados que comparen este ajuste con otras alternativas especializadas en roman urdu; la comparacion con el modelo base es la unica con mediciones directas.

## Limitaciones y advertencias

- Alarmas debiles: solo 1 de 7 coincidencias exactas; confunde horas como "paune 8" (devuelve 08:00 en lugar de 07:45) y a veces inventa minutos.
- Escribe a menudo "today" cuando el comando dice "kal", lo que puede desplazar recordatorios un dia.
- Rara vez rechaza horas ambiguas como "kal 9 baje alarm rakhna", cuando deberia usar la herramienta `none`.
- Salidas rotas ocasionales: se documento un nombre de herramienta inventado (`set_reminder`) y una respuesta multi-call malformada.
- Dependencia estricta de la plantilla de chat y del system prompt de entrenamiento; sin el Modelfile, el modelo repite la entrada.
- Evaluado solo en CPU de escritorio y sobre un conjunto de prueba pequeno escrito a mano (40 comandos), por lo que la generalizacion no esta garantizada.
- No debe usarse para fijar alarmas reales ni enviar mensajes reales sin validar el JSON generado.
- Sesgos conocidos: no documentados por el autor; al entrenarse con plantillas y nombres escritos a mano, puede tener cobertura limitada de vocabulario y nombres fuera de ese conjunto.
- Riesgo de alucinacion en argumentos (horas, minutos, nombres) incluso cuando el esquema JSON es valido.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3-1.7B es Apache-2.0; conviene revisar ambas condiciones.
- Idiomas limitados a roman urdu e ingles; no se documenta soporte de urdu en escritura arabe ni de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bilalnadeem614/roman-urdu-tool-caller-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto y entrada del hackathon: https://github.com/junaiddshaukat/finetune-anywhere (entrada de showcase `roman-urdu-tool-caller`)
- Perfil del autor en GitHub: https://github.com/bilalnadeem614
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Ollama: https://ollama.com
