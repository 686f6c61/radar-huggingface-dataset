# EryriLabs/Llama-3.2-SARA-3b-GGUF

## Resumen

SARA-3b-GGUF es la version cuantizada en formato GGUF de EryriLabs/Llama-3.2-SARA-3b, un ajuste fino de Llama-3.2-3B orientado a ofrecer asistencia conversacional en ciberseguridad basica en ingles. El proyecto, desarrollado por EryriLabs (Dwain Barnes) como iniciativa personal de investigacion abierta, busca un asistente ligero que funcione en portatiles de gama baja y entornos sin conexion.

El modelo parte de los pesos de Llama-3.2-3B de Meta (3.606.752.320 parametros) y se distribuye en multiples cuantizaciones GGUF, lo que permite ejecutarlo con llama.cpp, Ollama u otros runtimes compatibles en hardware con poca memoria. Su relevancia radica en el nicho concreto: orientacion practica de seguridad informatica para usuarios cotidianos, no consultoria profesional.

La model card documenta un uso previsto claramente acotado (asistencia basica offline en ingles), una licencia llama3.2 heredada del modelo base y un aviso explicito de que no es apto para asesoramiento profesional avanzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B) |
| Parametros totales | 3.606.752.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples variantes; la model card menciona F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama-3.2-3B, un transformer decoder-only denso de 3.606.752.320 parametros. La model card indica que el modelo base de partida para la cuantizacion es unsloth/Llama-3.2-3B-GGUF y que el ajuste fino original es EryriLabs/Llama-3.2-SARA-3b, entrenado como parte de una serie de articulos de blog sobre la construccion de un asistente ligero de ciberseguridad para portatiles cotidianos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas especificas mas alla de la cuantizacion GGUF para reducir huella de memoria. El template de chat empleado en el Modelfile de Ollama sigue el formato de Llama 3 con etiquetas `<|im_start|>` y `<|im_end|>` y un bloque de sistema generico ("You are a helpful assistant.").

## Capacidades

- Generacion de texto conversacional en ingles orientada a orientacion basica en ciberseguridad.
- Respuestas practicas para usuarios no expertos (consejos de seguridad cotidiana, buenas practicas, higiene digital).
- Funcionamiento offline en hardware de bajos recursos gracias a la cuantizacion GGUF.
- Compatibilidad con el formato de chat de Llama 3 (etiquetas im_start/im_end) y con el ecosistema Ollama mediante Modelfile.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.

## Casos de uso

- Asistencia de ciberseguridad para usuarios domesticos: el modelo puede responder preguntas frecuentes sobre contrasenas, phishing, configuracion segura de dispositivos o reconocimiento de estafas, en un entorno offline que evita enviar consultas a servicios en la nube.
- Formacion y concienciacion en entornos educativos: util como apoyo en talleres de seguridad basica para estudiantes o personal no tecnico, con la ventaja de ejecutarse en portatiles modestos sin GPU dedicada.
- Prototipado de asistentes locales: sirve como base para desarrolladores que quieran construir un chatbot de nicho sobre llama.cpp u Ollama y necesiten un modelo de 3B con huella de memoria reducida.
- Despliegue en entornos air-gapped: al funcionar sin conexion, encaja en escenarios donde no se permite el envio de datos a APIs externas, como laboratorios de formacion o pequenas organizaciones con requisitos de privacidad.
- Integracion en herramientas de escritorio: mediante el Modelfile de Ollama documentado, puede embeberse en aplicaciones locales de ayuda o documentacion interactiva.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica multiples variantes GGUF, lo que permite comparar calidad y consumo de memoria entre cuantizaciones sobre un mismo ajuste fino.
- Base para experimentacion academica o de hobby: al ser un ajuste fino abierto sobre Llama 3.2 3B, puede servir como punto de partida para estudiar adaptaciones de dominio en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 3,6B en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 2-2,5 GB en memoria, las de 8 bits en torno a 4 GB y F16 alrededor de 7-8 GB; estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas en la model card. Por tamano, el modelo es apto para GPU consumer como RTX 3060, RTX 4060, RTX 4070 o superiores en cuantizaciones bajas.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 6-8 GB de VRAM usando cuantizaciones de 4-8 bits.
- Opciones de despliegue: llama.cpp, Ollama (la model card incluye un Modelfile de ejemplo), y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o servidores basados en llama.cpp). No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs/Llama-3.2-SARA-3b-GGUF | 3,6B | No disponible | Ciberseguridad basica (EN) | llama3.2 | GGUF en HF |
| Llama-3.2-3B (Meta) | 3,2B | No disponible en esta ficha | Proposito general | llama3.2 | Pesos oficiales en HF |
| EryriLabs/Llama-3.2-SARA-3b | 3,6B | No disponible | Ciberseguridad basica (EN) | llama3.2 | Pesos base en HF |
| unsloth/Llama-3.2-3B-GGUF | ~3,2B | No disponible | Proposito general cuantizado | llama3.2 | GGUF en HF |

La comparativa se limita a variantes derivadas del mismo modelo base, ya que la informacion disponible no incluye benchmarks ni detalles de contexto que permitan contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Disenado solo para orientacion general en ciberseguridad; la model card advierte explicitamente que no es apto para consultoria profesional o avanzada.
- Riesgo de alucinacion: el propio autor advierte que los modelos de lenguaje pueden generar salidas inexactas, incompletas o sesgadas, y que nada de lo generado constituye asesoramiento legal, medico, financiero o de seguridad critica.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Longitud de contexto no documentada en la informacion disponible.
- Restricciones de licencia: hereda la licencia llama3.2 del modelo base de Meta, por lo que su uso comercial y redistribucion estan sujetos a los terminos de dicha licencia.
- Proyecto personal de hobby e investigacion: el autor declara que se distribuye "AS IS", sin garantias, y no asume responsabilidad por danos en el sistema, perdida de datos o mal uso de las salidas.
- El repositorio tiene un volumen de descargas bajo (77 descargas, 1 like en el momento de la consulta), lo que sugiere una validacion comunitaria limitada.
- El template de sistema por defecto del Modelfile es generico ("You are a helpful assistant."), por lo que el comportamiento especializado en ciberseguridad depende del ajuste fino y no de un prompt de sistema especifico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/Llama-3.2-SARA-3b-GGUF
- Modelo base del ajuste fino: https://huggingface.co/EryriLabs/Llama-3.2-SARA-3b
- Modelo de partida para la cuantizacion: https://huggingface.co/unsloth/Llama-3.2-3B-GGUF
- Articulo de blog del autor sobre SARA: https://www.eryrilabs.co.uk/post/building-sara-a-lightweight-cybersecurity-assistant-for-everyday-laptops
- Modelo base original (Llama 3.2 3B, Meta): no se proporciona enlace directo en la informacion disponible.
