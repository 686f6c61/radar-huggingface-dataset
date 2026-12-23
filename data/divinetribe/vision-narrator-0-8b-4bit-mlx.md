# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo vision-language de pequeno tamano desarrollado por divinetribe (Nice Dreamz) como fine-tune de Qwen/Qwen3.5-0.8B, disenado especificamente para asistir a personas ciegas y con baja vision. El modelo responde preguntas sobre imagenes capturadas por la camara del telefono y devuelve respuestas habladas, todo ejecutandose de forma completamente offline en dispositivos Apple Silicon (iPhone 14 Pro Max probado) y Android.

Su relevancia radica en dos innovaciones practicas: primero, esta entrenado sobre preguntas reales del dataset VizWiz (preguntas que personas ciegas hacen sobre fotos que ellas mismas tomaron), no sobre descripciones genericas; segundo, prioriza la respuesta directa ("si", "no", un numero, un color) frente a la descripcion exhaustiva, con una tasa del 66,4% de acierto en VizWiz en la version v09. Ademas, la torre de vision se mantiene en precision completa mientras el componente de lenguaje usa cuantizacion 4-bit afina con grupo de 64, porque comprimir la vision degradaba la precision al leer importes monetarios.

El modelo ocupa aproximadamente 620 MB y esta pensado para inferencia on-device, no para servidores. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (base Qwen3.5-0.8B, fine-tune con LoRA; torre de vision en precision completa, LLM en 4-bit) |
| Parametros totales | 0.8B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 (solo en el componente de lenguaje); vision en precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha adaptado mediante fine-tuning con LoRA para la tarea de image-to-text y visual question answering orientada a accesibilidad. La arquitectura mantiene un tower de vision acoplado a un LLM de 0.8B parametros; el componente de lenguaje se cuantiza a 4-bit (affine, group size 64) mientras que la torre de vision permanece en precision completa. Esta decision es deliberada: segun la model card, comprimir la vision a 8-bit redujo la precision al 96,2% y a 4-bit al 91,5% en la lectura de importes monetarios.

El entrenamiento de la version v09 se realizo sobre preguntas reales de personas ciegas provenientes del dataset VizWiz, con el objetivo de que el modelo anteponga la respuesta directa a la descripcion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Se menciona que la evaluacion se hizo sobre 295 preguntas VizWiz cuyas fotos quedaron fuera del entrenamiento.

## Capacidades

- Generacion de texto a partir de imagenes (image-to-text) y respuesta a preguntas visuales (VQA).
- Respuesta directa primero: el modelo devuelve "si", "no", un numero, un color o un nombre antes de anadir contexto, entrenado explicitamente para este patron.
- Reconocimiento de escenas: describe que hay delante del usuario y donde esta situado.
- Lectura de documentos: identifica el tipo de documento, remitente, importe y consecuencias (por ejemplo, fecha de vencimiento de una factura).
- Capacidad de abstenerse: entrenado para decir "no puedo saberlo" cuando la foto no muestra la respuesta o es de baja calidad, en lugar de inventar.
- Modo conversacional con dos system prompts distintos (modo pregunta y modo descripcion).
- Ejecucion on-device y offline en Apple Silicon (iOS) y Android.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistencia a personas ciegas o con baja vision mediante camara: el usuario apunta el telefono a un objeto o documento, formula una pregunta y recibe una respuesta hablada; el modelo esta entrenado con preguntas reales de este colectivo y prioriza la respuesta directa.
- Lectura de correspondencia y facturas: el modelo identifica el tipo de documento, el remitente, el importe y la fecha limite, util para gestionar correo fisico de forma autonoma.
- Identificacion de estado de electrodomesticos y dispositivos: responde a preguntas como "esta encendida la luz?" o "esta llena la taza?" con respuestas concisas, adecuadas para sintesis de voz.
- Aplicaciones moviles de accesibilidad offline: al ejecutarse en un iPhone 14 Pro Max sin conexion, es adecuado para apps que deben funcionar en entornos sin cobertura o con requisitos de privacidad estrictos.
- Descripcion de escenas para orientacion: en modo descripcion, indica que hay delante y a los lados, util para navegacion en interiores.
- Deteccion de fotos problematicas: el modelo avisa cuando la imagen esta oscura, cortada o borrosa y sugiere como repetir la captura, lo que mejora la experiencia en un flujo de camara en tiempo real.
- Integracion en apps de terceros: la licencia Apache 2.0 y el formato MLX permiten integrarlo en aplicaciones iOS/Android propias sin restricciones comerciales.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la evaluacion sobre 295 preguntas VizWiz con fotos excluidas del entrenamiento, puntuadas con la metrica estandar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Global | 46,1% | 66,4% |
| Preguntas si/no | 10,9% | 62,5% |
| Preguntas numericas | 47,3% | 61,3% |
| Otras preguntas | 50,2% | 60,7% |
| Acierta "no puedo saberlo" en fotos no respondibles | 78,0% | 92,0% |
| Respuesta primero | 34,6% | 65,8% |

Ademas, en la prueba de descripcion de salas y lectura de correo se mantuvo en 192/200 hechos correctos (frente a 194/200 en v08). No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 620 MB en disco; el consumo en memoria en inferencia no esta detallado, pero por el tamano del repo (1,3 GB) y la cuantizacion 4-bit del LLM se situa en el orden de 1 GB o menos.
- GPU recomendadas: Apple Silicon (iPhone 14 Pro Max probado en modo offline); no se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en cualquier dispositivo Apple Silicon con memoria unificada suficiente; el modelo esta disenado para telefonos.
- Opciones de despliegue: libreria MLX (mlx_vlm) para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Los unicos puntos de referencia internos son las versiones anteriores del propio modelo (v08 frente a v09), con las metricas mostradas en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Debilidad conocida en indicadores de direccion: ante la pregunta "el ascensor sube o baja?" suele responder que no puede saberlo; con "que flecha esta iluminada?" acierta en la mayoria de casos.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo esta entrenado para abstenerse ante fotos no respondibles (92% de acierto en v09), pero el 8% restante puede producir respuestas incorrectas.
- La cuantizacion de la torre de vision degrada la precision en lectura de importes (96,2% con 8-bit, 91,5% con 4-bit), por lo que se mantiene en precision completa; no debe cuantizarse la vision si se requiere precision en documentos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El recuento de parametros (0.8B) procede del nombre del modelo y no esta verificado.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.
- El modelo esta orientado a inferencia on-device; no se documentan opciones de despliegue en servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub (RealTimeAICam): https://github.com/nicedreamzapp/RealTimeAICam
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz VQA: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz (arXiv:1802.08218): https://arxiv.org/abs/1802.08218
- Paper VizWiz (arXiv:2002.08565): https://arxiv.org/abs/2002.08565
