# gaud3/Taifv0.1

## Resumen

Taif v0.1 (طيف) es un ajuste fino mediante PEFT/LoRA del modelo LiquidAI/LFM2-1.2B, desarrollado por Gouda Nasrallah (usuario gaud3) con el objetivo de construir un asistente de voz y texto local en arabe. El modelo esta disenado para ejecutarse en el propio dispositivo del usuario y responder con frases cortas de una a tres oraciones en arabe estandar simplificado, sin emojis, listas ni formato complejo, de modo que la salida sea apta para sintesis de voz.

La propuesta no es un modelo generalista, sino un asistente de tareas locales que expone siete herramientas concretas: organizacion de carpetas, busqueda de archivos, gestion de recordatorios, temporizador de concentracion, consulta del estado del sistema y resumen del portapapeles. El modelo base LFM2-1.2B aporta la arquitectura y el conocimiento linguistico; el adaptador LoRA anade el estilo de respuesta y el comportamiento orientado a herramientas.

Con 1.170.340.608 parametros totales y un repositorio de 5,4 GB que incluye pesos safetensors y GGUF, Taif v0.1 es relevante para quienes buscan un asistente en arabe de baja huella que pueda desplegarse sin conexion. El modelo registra 102 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM2-1.2B) con adaptador LoRA via PEFT |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (presente en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Arabe (estandar simplificado y dialecto egipcio segun la model card); no disponible lista formal |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento

Taif v0.1 no es un modelo entrenado desde cero, sino un adaptador LoRA aplicado sobre LiquidAI/LFM2-1.2B. La model card indica un ajuste fino con PEFT/LoRA y un "entrenamiento acumulativo" sobre datos arabes y egipcios orientados a tareas practicas breves. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la configuracion del adaptador (rango, alpha, modulos objetivo) ni hiperparametros de entrenamiento.

El comportamiento del modelo se define en gran medida mediante un system prompt que fija la identidad ("eres Taif, version Taif v0.1, asistente local desarrollado por Gouda Nasrallah"), el registro linguistico (arabe claro, una a tres frases) y las restricciones de formato. La model card incluye un ejemplo de inferencia con transformers y PEFT que carga el modelo base en float16 con device_map automatico y aplica el adaptador con PeftModel.from_pretrained. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal propia del ajuste.

## Capacidades

- Generacion de texto conversacional en arabe estandar simplificado, con respuestas de una a tres frases cortas.
- Soporte de tool calling mediante siete herramientas definidas: organize_folder, find_files, set_reminder, list_reminders, start_focus_timer, system_status y summarize_clipboard.
- Organizacion de carpetas por tipo, tamano, fecha o nombre.
- Busqueda de archivos por nombre o extension dentro de directorios concretos.
- Gestion de recordatorios: alta con titulo y hora, y listado de los existentes.
- Temporizador de concentracion por numero de minutos.
- Consulta del estado del sistema: rendimiento, memoria, bateria y almacenamiento.
- Resumen del ultimo contenido copiado en el portapapeles.
- Orientacion a salida apta para voz (sin emojis, listas ni formato complejo).
- No dispone de acceso a datos en tiempo real ni de conexion a Internet.

## Casos de uso

- Asistente de voz sin conexion en escritorio: el modelo puede integrarse en un pipeline de reconocimiento de voz y sintesis para responder ordenes locales en arabe, manteniendo la conversacion en frases cortas aptas para TTS.
- Organizacion automatica de carpetas de descargas: ante una instruccion como "ordena la carpeta de descargas por tipo", el modelo emite la llamada a organize_folder con los parametros adecuados y el orquestador ejecuta la operacion en el sistema de archivos.
- Gestion de recordatorios personales: el usuario dicta un recordatorio y el modelo invoca set_reminder con titulo y hora; posteriormente puede listarlos con list_reminders.
- Busqueda de archivos por lenguaje natural: el modelo traduce una peticion como "busca los PDF en documentos" a una llamada a find_files con el directorio y la extension correctos.
- Sesiones de concentracion tipo pomodoro: start_focus_timer permite iniciar un temporizador de N minutos a partir de una orden hablada, util en entornos de productividad local.
- Monitorizacion ligera del equipo: system_status permite consultar bateria, memoria o almacenamiento mediante voz sin abrir paneles del sistema.
- Resumen rapido de texto copiado: summarize_clipboard resulta util para condensar un parrafo copiado antes de pegarlo en otro documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en float16 para el modelo base de 1,2B; menos de 1,5 GB con cuantizacion GGUF de 4 bits (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM, como RTX 3050, RTX 4060 o superiores; tambien cabe en A100/H100 si se busca alto throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama usando los GGUF del repositorio.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), llama.cpp u Ollama con los ficheros GGUF, y servidores compatibles con endpoints (el tag endpoints_compatible sugiere integracion con plataformas tipo TGI o similares).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taif v0.1 | 1,17B (LoRA sobre LFM2-1.2B) | no disponible | Arabe | no disponible | Hugging Face (gaud3/Taifv0.1) |
| LiquidAI/LFM2-1.2B (base) | 1,2B | no disponible en esta ficha | Multilingue | no disponible en esta ficha | Hugging Face (LiquidAI) |
| Alternativas arabes de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables sobre alternativas arabes de tamano similar en la informacion proporcionada. Taif v0.1 se diferencia del base por el ajuste LoRA, el sesgo hacia arabe egipcio/estandar y el conjunto fijo de siete herramientas locales.

## Limitaciones y advertencias

- No dispone de datos en tiempo real: no responde sobre noticias, meteorologia ni precios en vivo.
- No ejecuta acciones fuera de sus siete herramientas: no envia mensajes, no realiza llamadas y no elimina archivos.
- Riesgo de alucinacion inherente a un modelo de 1,2B, especialmente en consultas fuera del dominio de las herramientas.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de un despliegue en produccion.
- El modelo esta orientado casi exclusivamente al arabe; su rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica; para conversaciones multi-turno largas conviene verificar el limite real del modelo base.
- El sesgo hacia respuestas de una a tres frases limita su utilidad para tareas que requieran explicaciones extensas.
- El repositorio tiene un volumen de 5,4 GB, superior al esperado para un adaptador LoRA de 1,2B, probablemente por incluir pesos base y GGUF; conviene revisar los ficheros antes de descargar.
- No se documentan evaluaciones de seguridad, sesgos ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaud3/Taifv0.1
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Perfil del autor: https://huggingface.co/gaud3
