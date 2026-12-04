# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo de vision-lenguaje de pequeno tamano desarrollado por Nice Dreamz (divinetribe) para dar soporte a personas ciegas y con baja vision. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B, orientado especificamente a responder preguntas sobre fotografias tomadas por el propio usuario, priorizando la respuesta directa sobre la descripcion generica de la escena. Forma parte de la aplicacion RealTime AI Cam, una camara asistiva que funciona completamente offline en el dispositivo.

El modelo resuelve un problema concreto: los captioners genericos describen la imagen completa sin responder a la pregunta planteada. La version v09 se ha reentrenado con el dataset VizWiz, compuesto por preguntas reales de personas ciegas sobre fotos tomadas por ellas mismas, de modo que el modelo responde primero (si/no, un numero, un color, un nombre) y solo despues anade contexto espacial si resulta util. Con aproximadamente 853 millones de parametros, el modelo cabe en un telefono movil y se ejecuta en Apple Silicon mediante MLX.

La relevancia actual reside en su enfoque de accesibilidad on-device: cuantizacion selectiva (lenguaje a 4 bits, torre de vision a precision completa), calibracion para decir "no lo puedo saber" en lugar de inventar, y un rendimiento en VizWiz que sube del 46,1% al 66,4% entre versiones. Es un caso practico de como un modelo pequeno y especializado puede superar en una tarea concreta a alternativas mas grandes y genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (Qwen3.5), con torre de vision a precision completa y decodificador de lenguaje cuantizado |
| Parametros totales | 852.985.920 (aproximadamente 853 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 para el lenguaje; torre de vision sin cuantizar (se probaron 8-bit y 4-bit con perdida de precision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-lenguaje de dos componentes: una torre de vision que procesa la imagen y un decodificador de lenguaje basado en Qwen3.5 de aproximadamente 0,8 mil millones de parametros. El ajuste se realizo mediante LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, segun indican las etiquetas del repositorio. La innovacion tecnica mas destacable es la cuantizacion asimetrica entre componentes: mientras el decodificador de lenguaje se comprime a 4 bits (afine, group size 64), la torre de vision permanece a precision completa porque, segun el autor, comprimirla provocaba errores en la lectura de importes monetarios (8-bit bajaba la exactitud al 96,2% y 4-bit al 91,5%).

El entrenamiento de la version v09 se centro en el dataset VizWiz, que contiene preguntas formuladas por personas ciegas sobre fotografias tomadas por ellas mismas. Este cambio de distribucion de datos corrigio el comportamiento de versiones anteriores, que describian la escena completa independientemente de la pregunta. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye en formato MLX para ejecucion nativa en Apple Silicon.

## Capacidades

- Generacion de texto descriptivo y respuesta a preguntas visuales (visual question answering) en ingles.
- Respuesta directa prioritaria: ante preguntas de si/no, cantidad, color o nombre, el modelo emite primero la respuesta y despues contexto espacial opcional.
- Descripcion de escenas con orientacion espacial relativa al usuario (que hay delante, a la izquierda, a la derecha).
- Lectura de documentos: identificacion del tipo de documento, remitente, importe y consecuencias (por ejemplo, en facturas).
- Reconocimiento de estado de objetos y dispositivos (luces encendidas o apagadas, recipientes llenos o vacios, pantallas activas o apagadas).
- Calibracion para la incertidumbre: el modelo esta entrenado para responder "no lo puedo saber" cuando la imagen no permite responder, en lugar de inventar.
- Generacion de instrucciones de correccion de la captura (por ejemplo, indicar que la foto esta oscura o cortada y sugerir mover el telefono o activar el flash).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ejecucion completamente offline en dispositivo, integracion con aplicaciones moviles de accesibilidad.

## Casos de uso

- Asistencia a personas ciegas en la identificacion de objetos cotidianos: el usuario apunta la camara a un electrodomestico o a una habitacion y pregunta "que hay delante de mi"; el modelo responde con una descripcion espacial breve y orientada al uso practico, adecuada para lectura en voz alta.
- Lectura asistida de correspondencia: ante una factura o carta, el modelo identifica el tipo de documento, el remitente, el importe y la fecha de vencimiento, ademas de advertir de las consecuencias del impago, lo que permite al usuario actuar sin asistencia externa.
- Verificacion de estados en el hogar: preguntas como "esta encendida la luz" o "esta llena la taza" reciben una respuesta directa de si o no, gracias al entrenamiento especifico en preguntas de tipo si/no de VizWiz.
- Guia de recaptura de imagenes: cuando la foto es ilegible o esta cortada, el modelo indica el problema concreto (oscuridad, encuadre incompleto) y sugiere una accion correctiva, lo que reduce la frustracion en el uso autonomo.
- Aplicaciones moviles de accesibilidad offline: al ejecutarse en un iPhone 14 Pro Max sin conexion, el modelo es adecuado para integrarse en aplicaciones de camara asistiva donde la privacidad y la disponibilidad sin red son requisitos.
- Prototipado de asistentes visuales en Apple Silicon: el formato MLX y el tamano reducido (aproximadamente 620 MB) permiten desplegar el modelo en portatiles y equipos de sobremesa con chips Apple para experimentacion e integracion en pipelines de vision-lenguaje.
- Evaluacion de tecnicas de cuantizacion selectiva: el modelo sirve como referencia para estudiar el impacto de cuantizar por separado la torre de vision y el decodificador de lenguaje en tareas de lectura de documentos.

## Benchmarks y rendimiento

Evaluacion sobre 295 preguntas de VizWiz cuyas imagenes se excluyeron del entrenamiento, con la metrica estandar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Exactitud global | 46,1% | 66,4% |
| Preguntas de si/no | 10,9% | 62,5% |
| Preguntas numericas | 47,3% | 61,3% |
| Otras preguntas | 50,2% | 60,7% |
| Acierta al decir "no lo puedo saber" en fotos no respondibles | 78,0% | 92,0% |
| Coloca la respuesta primero | 34,6% | 65,8% |

Prueba de descripcion de escenas: 192 de 200 hechos correctos en v09, frente a 194 de 200 en v08. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 620 MB para el modelo cuantizado a 4 bits, mas el espacio de trabajo de la torre de vision a precision completa.
- GPU recomendadas: Apple Silicon (probado en iPhone 14 Pro Max); en equipos de sobremesa, chips M1, M2, M3 o superiores con memoria unificada.
- Cabe en GPU de consumo: si, en cualquier equipo Apple Silicon con al menos 4-8 GB de memoria unificada; no se documenta soporte para GPU NVIDIA en esta version (formato MLX).
- Opciones de despliegue: libreria MLX y mlx-vlm; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica ejecucion completamente offline en un iPhone 14 Pro Max de 2022.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B (4-bit MLX) | 853 M | no disponible | VQA asistiva para personas ciegas, offline | Apache 2.0 | Hugging Face (formato MLX) |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| Captioners genericos de vision-lenguaje de menos de 1 B | no disponible | no disponible | Descripcion de imagenes | variable | variable |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con modelos de la misma categoria, por lo que la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Debilidad conocida en la direccion de ascensores: ante la pregunta "el ascensor sube o baja", el modelo suele responder que no lo puede saber; funciona mejor con preguntas sobre que flecha esta iluminada.
- La exactitud global en VizWiz es del 66,4%, lo que implica un margen de error considerable en uso real; no debe emplearse como unica fuente para decisiones criticas.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo esta entrenado para decir "no lo puedo saber", aunque puede producir respuestas plausibles incorrectas en imagenes ambiguas.
- La cuantizacion del decodificador a 4 bits y la decision de mantener la torre de vision a precision completa implican un consumo de memoria superior al de un modelo 4-bit homogeneo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no se documenta compatibilidad con CUDA ni con otros runtimes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como fine-tune de Qwen3.5-0.8B, cuyas condiciones de licencia deben verificarse por separado.
- No hay informacion publicada sobre sesgos demograficos, de genero o culturales del modelo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp
- Codigo fuente de la aplicacion RealTime AI Cam: https://github.com/nicedreamzapp/RealTimeAICam
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz (arXiv:1802.08218): https://arxiv.org/abs/1802.08218
- Paper VizWiz (arXiv:2002.08565): https://arxiv.org/abs/2002.08565
