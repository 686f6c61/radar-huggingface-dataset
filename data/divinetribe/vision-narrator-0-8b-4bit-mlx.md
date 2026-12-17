# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo vision-language de 0,8B parámetros desarrollado por divinetribe, obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen3.5-0.8B. Su propósito es responder preguntas visuales formuladas por personas ciegas o con baja visión, priorizando la respuesta directa (sí/no, un número, un color, un nombre) sobre la descripción genérica de la escena. Es el modelo que impulsa la aplicación RealTime AI Cam, disponible en App Store y Google Play.

La versión v09 incorpora un reentrenamiento específico sobre preguntas reales del dataset VizWiz, lo que eleva la precisión global en VizWiz del 46,1% al 66,4%. El modelo está cuantizado a 4 bits en su componente de lenguaje (afín, grupo de 64), mientras que la torre de visión se mantiene en precisión completa para evitar errores en la lectura de importes y texto. El repositorio ocupa 1,3 GB y el modelo pesa aproximadamente 620 MB, ejecutándose de forma totalmente offline en un iPhone 14 Pro Max.

Su relevancia actual radica en demostrar que un modelo de 0,8B puede ofrecer asistencia visual práctica en dispositivos móviles de gama alta sin conexión, con capacidad de reconocer cuándo no puede responder y pedir una nueva foto en lugar de inventar una respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (torre de visión + LLM Qwen3.5-0.8B con LoRA), cuantización MLX 4-bit |
| Parametros totales | 0,8B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (componente de lenguaje); torre de visión en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante LoRA para tareas de image-to-text y visual question answering. La torre de visión se mantiene en precisión completa porque, según el autor, comprimirla degrada la precisión: con visión a 8 bits cae al 96,2% y con visión a 4 bits al 91,5% (frente al 100% de referencia en la tarea de lectura de importes). El componente de lenguaje sí se cuantiza a 4 bits con cuantización afín y grupo de 64.

El entrenamiento de la versión v09 se realizó sobre preguntas reales de personas ciegas procedentes del dataset VizWiz, con el objetivo de que el modelo responda primero la pregunta y solo después añada contexto. Se evaluó sobre 295 preguntas de VizWiz cuyas fotos quedaron fuera del entrenamiento, usando la métrica estándar de VizWiz (acuerdo con 10 respuestas humanas). No se dispone de datos sobre número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto a partir de imágenes (image-to-text) y respuesta a preguntas visuales (VQA).
- Respuesta directa primero: sí/no, número, color, nombre o texto impreso, seguida de contexto breve si aporta.
- Descripción de escenas con orientación espacial ("delante de ti", "a tu izquierda").
- Lectura de documentos: identifica tipo de documento, remitente, importe y consecuencias (por ejemplo, facturas).
- Reconocimiento de cuándo no puede responder: dice "no puedo saberlo" ante fotos oscuras, borrosas o incompletas y sugiere cómo repetir la foto.
- Modo de descripción (describe) y modo de pregunta (ask), cada uno con su system prompt.
- Ejecución offline en dispositivo (Apple Silicon, iOS, Android).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Asistencia a personas ciegas o con baja visión: el usuario apunta la cámara a un objeto o escena y pregunta; el modelo responde en una frase corta apta para síntesis de voz, gracias a su entrenamiento en preguntas reales de VizWiz.
- Lectura de correspondencia y facturas: identifica el tipo de documento, el remitente, el importe y la fecha de vencimiento, y advierte de consecuencias si no se paga; útil para usuarios que necesitan decidir si una carta es urgente.
- Verificación de estado de electrodomésticos: preguntas como "¿está encendida la luz?" o "¿está llena la taza?" reciben una respuesta directa, evitando descripciones largas que oculten la información relevante.
- Detección de fotos inservibles: cuando la imagen es demasiado oscura o está cortada, el modelo lo indica y sugiere una acción correctiva ("acércate", "activa el flash"), lo que reduce errores en producción.
- Aplicaciones móviles offline en iOS y Android: el modelo cabe en unos 620 MB y se ejecuta en un iPhone 14 Pro Max sin conexión, adecuado para apps de accesibilidad en entornos sin red.
- Descripción de escenas para orientación: informa de qué hay delante y a los lados, con referencias espaciales, para ayudar a una persona a situarse en una habitación.
- Integración en pipelines de accesibilidad web o de atención al cliente con imágenes: al ser Apache 2.0 y MLX, puede desplegarse en servidores Apple Silicon para procesar imágenes enviadas por usuarios.

## Benchmarks y rendimiento

Evaluación sobre 295 preguntas de VizWiz con fotos excluidas del entrenamiento, métrica estándar de VizWiz (acuerdo con 10 respuestas humanas):

| Métrica | v08 | v09 |
|---|---|---|
| Global | 46,1% | 66,4% |
| Preguntas sí/no | 10,9% | 62,5% |
| Preguntas numéricas | 47,3% | 61,3% |
| Otras preguntas | 50,2% | 60,7% |
| Dice correctamente "no puedo saberlo" en fotos no respondibles | 78,0% | 92,0% |
| Respuesta primero | 34,6% | 65,8% |

Prueba de descripción: 192/200 hechos correctos en v09 frente a 194/200 en v08.

Precisión de lectura de importes según precisión de la torre de visión: 100% en precisión completa, 96,2% con visión a 8 bits y 91,5% con visión a 4 bits.

Punto débil declarado: dirección de ascensores. Ante "¿el ascensor sube o baja?" suele responder que no puede saberlo; con "¿qué flecha está iluminada?" acierta la mayoría.

## Requisitos de hardware

- Tamaño del modelo: aproximadamente 620 MB en disco (repositorio de 1,3 GB); el recuento de parámetros no está verificado.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, el modelo está pensado para ejecutarse en memoria unificada de dispositivos Apple Silicon.
- GPU recomendadas: Apple Silicon (probado en iPhone 14 Pro Max, totalmente offline). No se proporcionan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en dispositivos Apple Silicon; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: biblioteca MLX (mlx_vlm) para Apple Silicon, iOS y Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B (4-bit MLX) | 0,8B | No disponible | 66,4% en VizWiz (v09) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible para VQA | No disponible en la información | Hugging Face |
| Modelos VQA genéricos de 0,8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Punto débil conocido en dirección de ascensores: responde "no puedo saberlo" ante preguntas de subida/bajada.
- Riesgo de alucinación mitigado parcialmente: el modelo está entrenado para decir "no puedo saberlo" (92% en fotos no respondibles), pero el 8% restante puede generar respuestas incorrectas.
- La cuantización de la torre de visión degrada la lectura de importes (91,5% a 4 bits frente a 100% en precisión completa); no se recomienda cuantizar la visión si la tarea implica leer cifras.
- La cuantización de 4 bits del componente de lenguaje puede afectar a tareas no evaluadas en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- El modelo está orientado a un caso de uso concreto (accesibilidad); su rendimiento en otras tareas de VQA no está documentado.
- Requiere MLX y Apple Silicon para el despliegue previsto; no hay información sobre conversión a otros formatos (GGUF, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Repositorio GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Dataset VizWiz VQA: https://vizwiz.org/tasks-and-datasets/vqa/
- Referencias arXiv citadas en los tags: arxiv:1802.08218 y arxiv:2002.08565
