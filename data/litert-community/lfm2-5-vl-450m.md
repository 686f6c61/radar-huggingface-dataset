# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo de lenguaje y visión (VLM) de pequeno tamano desarrollado originalmente por LiquidAI y convertido al formato LiteRT-LM por la comunidad litert-community para su ejecucion en dispositivos de borde. Combina un backbone de texto hibrido LFM2 (16 capas con convoluciones cortas con compuerta y atencion con consultas agrupadas) con una torre de vision SigLIP2 compacta de 12 capas y dimension oculta 768, procesando imagenes a 512x512 en 256 tokens suaves.

El modelo resuelve el problema de la inferencia multimodal en dispositivos con recursos limitados: el fichero int4 ocupa solo 0,41 GB y el int8 0,56 GB, lo que permite ejecutar tareas de image-text-to-text en telefonos moviles, navegadores y equipos de escritorio sin GPU dedicada. Es relevante ahora porque LiteRT (el nuevo nombre de TensorFlow Lite) y su runtime LiteRT-LM permiten desplegar modelos de vision-lenguaje en Android y en WebGPU con una fidelidad numerica verificada (diferencia de 4e-7 respecto al modelo original en un Galaxy S26).

La ficha se centra en la version convertida y cuantizada publicada por litert-community, que mantiene los pesos de texto, el tokenizador y los metadatos del modelo base de LiquidAI, pero adapta la torre de vision y el adaptador al formato `.litertlm` para su ejecucion con el runtime de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuerta + atencion con consultas agrupadas, vocabulario de 64k) + torre de vision SigLIP2 (12 capas, hidden 768) |
| Parametros totales | 450M (segun denominacion del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (0,41 GB), int8 dinamica (0,56 GB); variantes `_v0200` para GPU y `_fixB` con grafos de vision reparados |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (licencia "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); tambien disponible el modelo base en formato original de LiquidAI |

## Arquitectura y entrenamiento

El modelo base LFM2.5-VL-450M de LiquidAI emplea una arquitectura hibrida denominada "liquid": el backbone de texto combina 16 capas de convoluciones cortas con compuerta (gated short-convolutions) y atencion con consultas agrupadas (grouped-query attention), con un vocabulario de 64k tokens. La parte visual es una torre SigLIP2 compacta de 12 capas con dimension oculta 768. Cada imagen se procesa a 512x512 y se proyecta en 256 tokens suaves mediante un adaptador de vision; el runtime gestiona el redimensionado y solo admite una imagen por prompt.

La version publicada por litert-community es una conversion cuantizada del modelo original al formato `.litertlm`, no un reentrenamiento. Los pesos de texto, el tokenizador y los metadatos se mantienen sin cambios; la torre de vision y el adaptador se reexportan para el runtime LiteRT-LM. Una innovacion destacable es la reparacion de los grafos de vision: en los ficheros con grafos estandar, el runtime asume un factor de reduccion incorrecto porque la familia realiza el pixel-unshuffle 2x2 en el adaptador y no en el codificador; la variante `_fixB` reexporta los grafos para que el unshuffle ocurra dentro del codificador, restaurando la cobertura completa de la imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto e image-text-to-text: responde preguntas sobre imagenes, genera descripciones y realiza OCR de sujetos dominantes.
- Comprension visual basica: identificacion de colores, captioning y lectura de texto en imagenes.
- Respuestas posicionales limitadas: localizar, contar o enumerar elementos puede fallar en los ficheros con grafos de vision estandar; la variante `_fixB` restaura el area visible pero no el anclaje de coordenadas, que sigue siendo una capacidad reservada al modelo de 3B de la familia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: ejecucion en dispositivo (on-device) mediante LiteRT-LM, con backend GPU (WebGPU en Mac) y CPU; una sola imagen por prompt; sin modo thinking documentado.

## Casos de uso

- OCR en dispositivos moviles: el modelo puede leer texto en imagenes de 512x512 y devolver la transcripcion directamente en el telefono, sin conexion a la nube, gracias a su tamano int4 de 0,41 GB y al runtime LiteRT en Android.
- Descripcion de imagenes para accesibilidad: integrado en una aplicacion Android, puede generar descripciones de fotos para usuarios con discapacidad visual; el captioning y las preguntas sobre color funcionan de forma fiable incluso con los grafos de vision estandar.
- Asistente de chat multimodal en navegador: el demo web de LiteRT-LM descarga el fichero int4 de 407 MB y permite adjuntar imagenes en una conversacion; adecuado para prototipos y demos sin infraestructura de servidor.
- Clasificacion y verificacion de documentos en el borde: el modelo puede responder preguntas sobre el contenido de una imagen de documento o etiqueta, lo que permite validaciones locales en quioscos o terminales de punto de venta.
- Automatizacion de capturas de pantalla: en un pipeline de agente de escritorio, el modelo puede interpretar capturas y responder preguntas sobre el contenido visible, aunque las tareas de localizacion espacial fiable requieren la variante de 3B.
- Educacion y demos interactivas: al ejecutarse con `uvx --from litert-lm==0.20.0` en un Mac o en el navegador, sirve para ensenar conceptos de vision-lenguaje sin necesidad de GPU dedicada ni de subir datos a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta una comprobacion cualitativa: en un Mac M4 Max con litert-lm 0.20.0 y backend GPU, el modelo respondio correctamente a la pregunta "What does the text in this image say?" sobre una imagen `photo.png`, con una respuesta que comienza por `The text in this image says "HELLO".`. Tambien se documenta que la conversion de PyTorch con `litert_torch.convert` coincidio con el original con una diferencia de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05). No se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero int4 ocupa 0,41 GB y el int8 0,56 GB en disco; el consumo en memoria es del mismo orden, adecuado para dispositivos con 1-2 GB de RAM libre.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integrada. En Mac M4 Max se ha probado con backend GPU (WebGPU) mediante litert-lm 0.20.0.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna, aunque el objetivo principal es la ejecucion en CPU y en dispositivos moviles.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google), CLI `litert-lm` desde PyPI (requiere Python 3.10 o superior), demo web de LiteRT-LM en navegador, integracion Android mediante `com.google.ai.edge.litert:litert`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M (esta ficha) | 450M | No disponible | SigLIP2, 512x512, 256 tokens | lfm-open-license-v1.0 | `.litertlm` (int4/int8) en litert-community |
| LFM2.5-VL-3B (litert-community) | 3B | No disponible | Si, con anclaje de coordenadas | lfm-open-license-v1.0 | `.litertlm` en litert-community |
| LiquidAI/LFM2.5-VL-450M (modelo base) | 450M | No disponible | SigLIP2, 512x512 | lfm-open-license-v1.0 | Pesos originales en Hugging Face |

La comparativa se limita a la propia familia LFM2.5-VL porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria (VLM de menos de 1B parametros). El modelo de 3B de la misma familia ofrece anclaje de coordenadas, capacidad que el de 450M no tiene.

## Limitaciones y advertencias

- Respuestas posicionales incorrectas: con los grafos de vision estandar y las versiones de litert-lm 0.16.0, 0.17.0 y 0.19.1, solo el cuarto superior de la imagen llega al modelo; tareas de localizar, contar o enumerar pueden devolver resultados erroneos sin error visible. Usar la variante `_fixB` para el area visible, sabiendo que el anclaje de coordenadas sigue sin estar soportado.
- Una sola imagen por prompt: el runtime no admite multiples imagenes en una misma consulta.
- Resolucion fija: las imagenes se procesan a 512x512, lo que limita el detalle en documentos densos o texto pequeno.
- Problemas de compatibilidad GPU: en litert-lm 0.19.2, los ficheros `_v0200` en GPU imprimieron texto corrupto sin error y con codigo de salida 0; usar litert-lm 0.20.0 con los ficheros `_v0200` para GPU.
- Descargas incompletas: el CLI puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-450M/` y reutilizarla sin verificar el tamano; si `run` termina con error de bus (codigo 138) o con `too large for file size`, borrar el fichero y reintentar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, puede producir respuestas bien formadas pero incorrectas, especialmente en tareas posicionales.
- Restricciones de licencia: la licencia lfm-open-license-v1.0 es de tipo "other"; deben revisarse sus terminos para uso comercial antes de desplegar en produccion.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingue.
- Contexto: no se documenta la longitud de contexto, lo que limita la planificacion de conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo de la misma familia en LiteRT-LM (3B): https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-450M
- Issue del runtime sobre el factor de reduccion en vision: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportacion de vision: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado de vision: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Android (LiteRT 2.2.0): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
