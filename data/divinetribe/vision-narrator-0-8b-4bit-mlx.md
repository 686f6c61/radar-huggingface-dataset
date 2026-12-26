# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo de vision-lenguaje de aproximadamente 0,8 mil millones de parametros, publicado por el usuario divinetribe y afinado a partir de Qwen/Qwen3.5-0.8B. Su proposito concreto es la asistencia a personas ciegas y con baja vision: responde en una frase corta y hablada a preguntas sobre lo que aparece en una foto, funcionando en modo completamente offline sobre un telefono.

El modelo no busca descripciones genericas, sino respuestas utiles. En su version v09, entrenada con preguntas reales del dataset VizWiz, coloca la respuesta directa al principio ("si", "no", un numero, un importe o un nombre) y reserva las aclaraciones para despues. La arquitectura combina un codificador visual sin comprimir con una mitad de lenguaje cuantizada a 4 bits en formato MLX.

Su relevancia actual es practica: ocupa aproximadamente 620 MB, se ejecuta en un iPhone 14 Pro Max del ano 2022 y se distribuye bajo licencia Apache 2.0, lo que lo convierte en una opcion viable para aplicaciones de accesibilidad, VQA en el dispositivo y procesamiento de documentos en entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language (torre de vision de precision completa + torre de lenguaje cuantizada a 4 bits) sobre Qwen3.5 |
| Parametros totales | aproximadamente 0,8 mil millones (dentro de la serie 0.8B; recuento exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con grupo de tamano 64 (solo en la torre de lenguaje); la torre de vision permanece en precision completa |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), repositorio de 1,3 GB |

## Arquitectura y entrenamiento

Se trata de un finetune del modelo base Qwen/Qwen3.5-0.8B en formato MLX, con adaptacion basada en LoRA (etiqueta "lora" en la model card) y posterior empaquetado a 4-bit. La torre de vision se mantiene sin cuantizar de forma deliberada: segun el autor, comprimirla degrada la precision al leer importes (96,2 % de acierto con vision a 8-bit y 91,5 % con vision a 4-bit, frente a la version sin comprimir).

El entrenamiento de la version v09 se realizo con datos de VizWiz, un conjunto de preguntas de personas ciegas sobre fotos tomadas por ellas mismas. El error de la version anterior v08 estaba en describir toda la escena en lugar de responder la pregunta; la v09 corrige esto priorizando la respuesta directa. Se evaluo sobre 295 preguntas de VizWiz cuyas imagenes quedaron fuera del entrenamiento. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto a partir de imagen (image-to-text) y respuesta visual a preguntas (visual-question-answering).
- Respuesta directa en una frase corta, orientada a ser leida en voz alta.
- Modo "describe": descripcion de escenas, indicando que hay delante y donde.
- Modo "ask": prioriza la respuesta (si/no, numero, color, nombre, texto impreso) y anade contexto solo si ayuda.
- Lectura de documentos: facturas, cartas y correo, extrayendo importe, remitente, fecha y consecuencias de no pagar.
- Comportamiento de rechazo: indica "no puedo saberlo" o explica por que la foto no permite responder (por ejemplo, corte de pagina o falta de luz) en lugar de inventar.
- Adecuado para una sola imagen por consulta; no se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Multilingue: solo ingles.

## Casos de uso

- Asistencia a personas ciegas con la camara del movil: la app RealTime AI Cam apunta a una habitacion o a un objeto y el modelo responde a preguntas como "esta encendida la luz?" con respuestas de una frase, gracias a su tamano reducido y ejecucion offline.
- Lectura de correo y documentos: en modo describe identifica el tipo de documento, remitente, importe y plazo; por ejemplo, detecta una factura de 81,13 USD con vencimiento y cero inventa datos cuando la captura esta corta o borrosa.
- Deteccion de estado de aparatos: preguntas sobre si una luz o un indicador esta encendido (comprobado con un panel de cafetera Keurig), util para electrodomesticos sin pantalla accesible.
- Deteccion de recipientes llenos o vacios: responde si una taza o vaso esta lleno o vacio, util para tareas de cocina.
- Clasificacion de fotos no respondibles: su tasa de respuesta correcta "no puedo saberlo" del 92 % en fotos de VizWiz lo hace apto para filtrar imagenes iluminadas insuficientemente y pedir al usuario una nueva captura.
- VQA en el dispositivo sin conectividad: integrable en aplicaciones moviles o de escritorio Apple Silicon para escenarios con requisitos de privacidad, ya que no envia imagenes a la nube.
- Investigacion sobre accesibilidad: como referencia de modelo pequeno afinado con VizWiz para estudiar el equilibrio entre precision y utilidad en respuestas habladas.

## Benchmarks y rendimiento

Resultados publicados sobre 295 preguntas de VizWiz con las imagenes excluidas del entrenamiento, con la metrica estandar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Precision global | 46,1 % | 66,4 % |
| Preguntas de si/no | 10,9 % | 62,5 % |
| Preguntas de numero | 47,3 % | 61,3 % |
| Otras preguntas | 50,2 % | 60,7 % |
| "No puedo saberlo" correcto en fotos no respondibles | 78,0 % | 92,0 % |
| Respuesta primero | 34,6 % | 65,8 % |
| Prueba de descripcion (hechos correctos) | 194/200 | 192/200 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor senala una debilidad concreta: en preguntas de direccion de ascensor ("sube o baja?") el modelo suele responder que no puede saberlo, aunque acierta la mayoria si se le pregunta "que flecha esta iluminada?".

## Requisitos de hardware

- Tamano en disco: repositorio de 1,3 GB en safetensors 4-bit MLX; el modelo empaquetado para telefono ocupa aproximadamente 620 MB.
- Inferencia en Apple Silicon: el autor la ejecuta completamente offline en un iPhone 14 Pro Max (2022), por lo que cabe sin problemas en chips Apple de movil y de escritorio con memoria unificada.
- GPU dedicadas: no disponible informacion de ejecucion en A100, H100 o RTX 4090, ya que el formato es MLX (exclusivo del ecosistema Apple).
- Consumo de VRAM: no disponible de forma explicita; en inferencia local cabe en la memoria unificada de un telefono moderno.
- Opciones de despliegue: libreria MLX (mlx-vlm, con `load`, `generate` y `apply_chat_template`); el modelo forma parte de la app RealTime AI Cam en App Store y Google Play. No se documentan otros runtime (vLLM, llama.cpp, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos comparativos con otros modelos de vision-lenguaje del mismo rango (0,5-1 B) como SmolVLM, Moondream ni las versiones completas de Qwen3.5.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Precision global del 66,4 % en VizWiz v09: aun comete errores frecuentes en preguntas de si/no (62,5 %) y de numero (61,3 %).
- Debil con indicadores de direccion: no resuelve bien preguntas sobre si un ascensor sube o baja.
- Riesgo de alucinacion mitigado por el entrenamiento de rechazo (92 % de "no puedo saberlo" correcto), pero no eliminado; conviene mantener verificacion humana en tareas criticas como importes o plazos.
- Requiere fotografias con luz suficiente y encuadre completo; el propio modelo pide al usuario repetir la captura en esos casos.
- La cuantizacion afecta negativamente a la lectura de importes: se recomienda no comprimir la torre de vision.
- Formato MLX: pensado para Apple Silicon y iOS; su uso en Linux, Android con otros runtimes o GPU NVIDIA no esta documentado.
- Licencia Apache 2.0: no hay restricciones conocidas para uso comercial, pero el autor no publica detalles detallados de los datos de entrenamiento más allá de VizWiz.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos exactos de pesos o de memoria a partir de la etiqueta "0.8B".

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio en GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- Github del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz: https://vizwiz.org/tasks-and-datasets/vqa/
- Papers citados en las etiquetas: arXiv:1802.08218 y arXiv:2002.08565
