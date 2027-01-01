# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo vision-language de 0,8 mil millones de parámetros derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA, desarrollado por divinetribe (Nice Dreamz). Su propósito es responder preguntas visuales formuladas por personas ciegas o con baja visión sobre lo que tienen delante, ejecutándose de forma completamente offline en un móvil. Es el motor que impulsa la aplicación RealTime AI Cam, disponible en App Store y Google Play.

La versión v09 se entrenó específicamente con preguntas reales del conjunto VizWiz VQA, lo que corrige el principal defecto de versiones anteriores: responder primero a la pregunta en lugar de describir toda la escena. El resultado es una mejora de precisión del 46,1 % al 66,4 % en el benchmark VizWiz, con un 92,0 % de respuestas correctas cuando debe indicar que no puede determinar la respuesta en fotos imposibles de interpretar.

Su relevancia radica en la combinación de tamaño reducido (unos 620 MB en disco), cuantización selectiva (4-bit solo en el decodificador) y despliegue nativo en Apple Silicon mediante MLX, lo que permite inferencia en dispositivos iPhone y Android sin conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.5-0.8B) con torre de visión en precisión completa y decodificador cuantizado |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64 en el decodificador; torre de visión en precisión completa (8-bit redujo precisión a 96,2 %, 4-bit a 91,5 %) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo vision-language de 0,8 mil millones de parámetros, y se ajusta con LoRA sobre datos del conjunto VizWiz VQA, cuyas imágenes y preguntas provienen de usuarios ciegos reales. La torre de visión se mantiene en precisión completa mientras que el decodificador de lenguaje se comprime a 4-bit con cuantización affine de grupo 64; el autor documenta que comprimir la torre de visión degradaba la precisión al leer importes en dólares (96,2 % con 8-bit, 91,5 % con 4-bit).

El entrenamiento se orientó a que el modelo responda primero a la pregunta (sí/no, un número, un color, un nombre), añadiendo después, solo si aporta, información sobre ubicación o contexto. Adicionalmente se entrenó para emitir respuestas de incapacidad explícita ("no puedo leer esto, la foto es demasiado oscura") cuando la imagen no permite responder, en lugar de inventar contenido plausible. En la evaluación sobre 295 preguntas VizWiz cuyas fotos quedaron fuera de entrenamiento, v09 pasa de 34,6 % a 65,8 % de respuestas que comienzan con la contestación directa.

## Capacidades

- Respuesta de preguntas visuales (VQA) en un formato hablado de una frase corta, con la respuesta primero.
- Descripción de escenas (modo describe), con identificadores de posición y contenido relevante.
- Lectura de correo y facturas: qué es, quién lo envía, importe y consecuencias de ignorarlo.
- Detección de incapacidad de respuesta ("I can't tell") cuando la foto es ilegible, está oscura o recortada, con sugerencia de corrección.
- Capacidades multilingües: solo inglés ("en").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: optimizado para accesibilidad (personas ciegas y con baja visión); inferencia offline en dispositivos.

## Casos de uso

- Asistencia a personas ciegas y con baja visión: aplicación móvil (RealTime AI Cam) que escucha la pregunta del usuario, toma una foto y responde por voz; el modelo está entrenado sobre el tipo exacto de preguntas que esta audiencia formula en VizWiz, así que prioriza respuestas breves y directas sobre descripciones largas.
- Lectura de correo y facturas: identifica el remitente, el importe y las fechas de vencimiento o las consecuencias de impago, útil para personas que necesitan comprobar correspondencia sin depender de terceros.
- Identificación de elementos en el hogar: preguntas del tipo "¿está la luz encendida?", "¿está la nevera llena?" o "¿qué botón es este?", con respuesta afirmativa/negativa en primer lugar.
- Verificación de estado de dispositivos: permite consultar si un electrodoméstico tiene un indicador encendido o si la pantalla muestra algo legible.
- Triaje de fotos deficientes: cuando la imagen no es suficientemente buena (oscura, recortada), el modelo lo indica explícitamente y propone una acción correctiva (acercarse, alejar, activar el flash), evitando informar erróneamente.
- Despliegue offline en Apple Silicon: uso como componente de apps iOS y Android mediante MLX, sin necesidad de conexión a internet ni de envío de imágenes a servidores externos.

## Benchmarks y rendimiento

Resultados sobre 295 preguntas VizWiz con imágenes excluidas del entrenamiento, usando la métrica estándar de VizWiz (acuerdo con 10 respuestas humanas):

| Métrica | v08 | v09 |
|---|---|---|
| Precisión global | 46,1 % | 66,4 % |
| Preguntas sí/no | 10,9 % | 62,5 % |
| Preguntas numéricas | 47,3 % | 61,3 % |
| Otras preguntas | 50,2 % | 60,7 % |
| "No puedo determinarlo" correcto en fotos no respondibles | 78,0 % | 92,0 % |
| Respuesta primero | 34,6 % | 65,8 % |

En la prueba de descripción de correo y habitaciones se mantuvo en 192/200 hechos correctos (frente a 194/200 en v08).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 1,3 GB y el modelo pesa unos 620 MB en disco según la model card.
- GPU recomendadas: hardware Apple Silicon (macOS/iOS) mediante la librería MLX. El autor documenta pruebas en un iPhone 14 Pro Max, completamente offline.
- ¿Cabe en una GPU consumer?: sí, en Apple Silicon; para GPU NVIDIA u otras plataformas no se proporciona conversión (formato MLX y safetensors).
- Opciones de despliegue: librería `mlx_vlm` (Python) y integración directa en aplicaciones iOS y Android.
- Latencia y throughput: no se han publicado cifras concretas; el autor indica ejecución en un iPhone 14 Pro Max.

## Comparativa con modelos similares

No se proporcionan en la información disponibles modelos comparables con cifras cuantitativas; se indica "no disponible". Como referencia contextual, el modelo base Qwen/Qwen3.5-0.8B es el punto de partida del ajuste, y VizWiz VQA es el benchmark empleado, pero no se publican comparaciones directas con otras alternativas.

## Limitaciones y advertencias

- Idioma: solo inglés ("en"); las preguntas y respuestas en otros idiomas, incluyendo el castellano, no están soportadas.
- Punto débil conocido: la dirección de un ascensor (subida/bajada) no la determina con fiabilidad; el autor recomienda preguntar "¿qué flecha está encendida?" en esos casos.
- Riesgo de alucinación: mitigado mediante entrenamiento para decir "no puedo determinarlo", pero persiste en fotografías ambiguas.
- La torre de visión no puede cuantizarse sin pérdida sustancial de precisión en la lectura de importes.
- La cuantización de 4-bit es específica para MLX; no hay artefactos GGUF publicados en la información disponible, lo que limita el uso fuera de Apple Silicon.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a un uso de accesibilidad muy específico; la calidad en dominios ajenos (documentos técnicos, escenas complejas) no está validada.
- El alcance del recuento de parámetros no se ha verificado; no se debe inferir el tamaño exacto de los pesos o la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto RealTime AI Cam: https://github.com/nicedreamzapp/RealTimeAICam
- App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play: https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz VQA: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz: https://arxiv.org/abs/1802.08218
- Paper VizWiz VQA (segunda referencia): https://arxiv.org/abs/2002.08565
