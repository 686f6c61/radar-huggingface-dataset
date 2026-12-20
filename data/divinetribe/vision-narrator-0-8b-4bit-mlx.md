# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo de vision-lenguaje desarrollado por divinetribe (Nice Dreamz) y afinado a partir de Qwen/Qwen3.5-0.8B. Su proposito es asistir a personas ciegas y con baja vision: recibe una imagen y una pregunta en lenguaje natural y responde en una frase corta pensada para ser leida en voz alta, empezando por la respuesta (si/no, un numero, un color, un nombre o el texto impreso). Es el modelo que impulsa la aplicacion RealTime AI Cam, disponible en App Store y Google Play, y que funciona completamente offline en el telefono.

La version v09 se reentreno especificamente con preguntas reales del conjunto VizWiz VQA, lo que eleva la precision global del 46,1% al 66,4% en 295 preguntas cuyo material no se uso en entrenamiento, y la tasa de respuestas correctas "no puedo saberlo" en imagenes no respondibles del 78,0% al 92,0%. El modelo pesa unos 620 MB en 4 bits y se ejecuta en un iPhone 14 Pro Max sin conexion.

Su relevancia actual radica en que demuestra que un VLM de menos de mil millones de parametros, cuantizado a 4 bits, puede ofrecer asistencia visual conversacional en dispositivos moviles con calidad util para un caso de uso concreto y bien definido, manteniendo el vision tower a precision completa para no degradar la lectura de importes y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (vision tower + LLM Qwen3.5), afinado con LoRA |
| Parametros totales | 0,8B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (afine, group size 64) en el componente de lenguaje; vision tower a precision completa |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha afinado mediante LoRA para la tarea de image-to-text y visual question answering. La mitad de lenguaje se cuantiza a 4 bits con cuantizacion afine y group size 64, mientras que el vision tower se mantiene a precision completa: segun la model card, comprimir el tower a 8 bits reduce la precision al 96,2% y a 4 bits al 91,5%, con errores en la lectura de importes en dolares.

El entrenamiento de la version v09 se realizo con preguntas reales de personas ciegas sobre fotos propias, extraidas del conjunto VizWiz VQA. El objetivo de entrenamiento prioriza que la respuesta aparezca primero en la salida y que el modelo admita explicitamente cuando no puede determinar la respuesta, en lugar de inventar contenido plausible. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagen y respuesta a preguntas visuales (visual question answering).
- Descripcion de escenas: indica que hay delante del usuario y donde esta.
- Lectura y resumen de documentos: identifica el tipo de documento, remitente, importe y consecuencias (por ejemplo, facturas y cartas).
- Respuestas en formato hablado: frases cortas que comienzan por la respuesta (si/no, numero, color, nombre o texto impreso).
- Deteccion de imagenes no respondibles: devuelve mensajes de "no puedo saberlo" con sugerencias de accion (acercar, iluminar, activar el flash).
- Modo conversacional con dos system prompts diferenciados (modo pregunta y modo descripcion).
- Ejecucion offline en dispositivo (Apple Silicon, iOS y Android).
- Soporte de cuantizacion 4-bit MLX para despliegue en movil.
- No se documenta soporte de tool calling, agentes multi-paso, vision adicional, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia a personas ciegas o con baja vision: el modelo responde a preguntas directas sobre el entorno ("esta encendida la luz?", "esta llena la taza?") en una frase hablada, con la respuesta al principio, lo que permite integrarlo en una app de camara que lee la salida en voz alta.
- Lectura de correspondencia y facturas: identifica el tipo de documento, quien lo envia, el importe y la fecha de vencimiento, y avisa de consecuencias como el corte de suministro, util para gestionar correo sin asistencia visual.
- Descripcion de escenas para orientacion: al apuntar la camara a una habitacion, indica que obstaculos hay delante y a que lado, lo que ayuda a la navegacion en espacios interiores.
- Verificacion de estado de electrodomesticos: responde si un piloto esta encendido, si un deposito esta lleno o si una pantalla muestra algo, usando preguntas concretas en lugar de descripciones genericas.
- Deteccion de fotos deficientes: cuando la imagen es demasiado oscura, borrosa o esta cortada, el modelo lo indica y sugiere corregir la captura, evitando respuestas inventadas en entornos de poca luz.
- Aplicaciones moviles offline en iOS y Android: al pesar unos 620 MB en 4 bits y ejecutarse en un iPhone 14 Pro Max sin conexion, es adecuado para apps de accesibilidad que no pueden depender de la nube por privacidad, coste o conectividad.
- Evaluacion de accesibilidad en investigacion: sirve como referencia de un VLM sub-1B afinado con datos VizWiz para estudiar el rendimiento de modelos pequenos en tareas de asistencia visual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 295 preguntas VizWiz cuyas fotos quedaron fuera del entrenamiento, con la metrica estandar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Global | 46,1% | 66,4% |
| Preguntas si/no | 10,9% | 62,5% |
| Preguntas numericas | 47,3% | 61,3% |
| Otras preguntas | 50,2% | 60,7% |
| "No puedo saberlo" correcto en fotos no respondibles | 78,0% | 92,0% |
| Respuesta primero | 34,6% | 65,8% |

Prueba de descripcion de habitaciones y lectura de correo: 192/200 hechos correctos en v09, frente a 194/200 en v08. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,3 GB y la model card indica un peso en dispositivo de unos 620 MB en 4 bits.
- GPU recomendadas: Apple Silicon (el formato es MLX); probado en un iPhone 14 Pro Max.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: libreria MLX y mlx_vlm (load, generate, apply_chat_template); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B 4-bit MLX | 0,8B | no disponible | VQA de accesibilidad, offline en movil | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM de proposito general | no disponible en la informacion | Hugging Face |
| Otros VLM sub-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos comparativos de rendimiento frente a otros VLM de tamano similar, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Debilidad conocida en direccion de ascensores: ante "el ascensor sube o baja?" suele responder que no puede saberlo; con "que flecha esta encendida?" acierta en la mayoria de los casos.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo esta entrenado para decir "no puedo saberlo", aunque en fotos oscuras o cortadas puede fallar; la model card recomienda indicar al usuario que corrija la captura.
- Solo soporta ingles (idioma declarado: en); no hay evidencia de capacidades multilingues.
- La cuantizacion del vision tower degrada la precision en la lectura de importes (96,2% con 8 bits, 91,5% con 4 bits), por lo que se mantiene a precision completa.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir del tamano de los pesos.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se documentan conversiones a GGUF ni a otros formatos.
- No se documentan soporte de tool calling, agentes ni contexto largo, lo que restringe su uso a tareas de un solo turno o conversaciones cortas.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Codigo fuente en GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Dataset VizWiz VQA: https://vizwiz.org/tasks-and-datasets/vqa/
- Referencias citadas en los tags: arXiv:1802.08218 (https://arxiv.org/abs/1802.08218) y arXiv:2002.08565 (https://arxiv.org/abs/2002.08565)
