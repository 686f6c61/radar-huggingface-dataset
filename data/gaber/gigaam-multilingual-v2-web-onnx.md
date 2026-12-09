# gaber/gigaam-multilingual-v2-web-onnx

## Resumen

GigaAM-Multilingual-v2 Web ONNX es una exportación cuantizada en formato ONNX del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, publicada por el usuario `gaber`. El objetivo de este paquete no es ofrecer un modelo nuevo, sino facilitar la inferencia del modelo base directamente en navegador mediante WebGPU o WASM, empaquetado específicamente para un caso de uso de teleprompter con alineación difusa de guion. Se distribuye en tres variantes de cuantización (INT8, Q4 y Q2) con tamaños de bundle que van desde 266,1 MB hasta 767,38 MB.

El modelo base GigaAM-Multilingual-v2 pertenece a la familia GigaAM desarrollada por el equipo de ai-sage (SberDevices), orientada a transcripción multilingüe. Esta exportación concreta conserva la licencia MIT del modelo original y añade las etiquetas `webgpu`, `onnx` y `quantized`, lo que indica que ha sido optimizada para ejecución en el cliente. El repositorio ocupa 2,3 GB en total, correspondientes a las distintas variantes de cuantización y a los ficheros auxiliares del decoder.

La relevancia de esta ficha radica en que permite desplegar ASR sin backend, con latencia de red nula y privacidad total del audio, algo poco habitual en modelos de reconocimiento de voz de calidad. No obstante, la información publicada por el autor es muy escasa: no se detallan parámetros, contexto de audio, idiomas concretos ni resultados de benchmarks, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GigaAM-Multilingual-v2 de ai-sage; arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | INT8, Q4, Q2 (exportaciones ONNX) |
| Idiomas soportados | no disponible (el nombre del modelo base indica "Multilingual", pero no se listan idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (variantes cuantizadas INT8, Q4 y Q2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El nombre `GigaAM-Multilingual-v2` sugiere que se trata de la segunda versión multilingüe de la familia GigaAM de ai-sage, pero la model card de esta exportación no detalla si emplea un transformer encoder, un modelo híbrido CTC/attention o una arquitectura Conformer, ni tampoco el número de tokens de audio usados en el entrenamiento, la composición del dataset o si hubo etapas de ajuste fino supervisado.

Lo que sí se documenta es el proceso de exportación: el autor ha generado tres variantes ONNX cuantizadas del encoder junto con un decoder "advance" (probablemente un decoder incremental para streaming o para alineación con guion). Los tamaños de bundle indican que el encoder domina el peso del modelo: INT8 ocupa 767,38 MB, Q4 baja a 426,8 MB y Q2 a 266,1 MB. Esta reducción de aproximadamente 2,9x entre INT8 y Q2 es coherente con una cuantización agresiva de los pesos, que en un modelo ASR suele degradar la precisión de transcripción de forma apreciable en la variante Q2.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio, con salida de texto transcrito.
- Ejecución en navegador mediante WebGPU y WASM, sin necesidad de servidor.
- Alineación difusa con un guion predefinido, orientada a teleprompter (el modelo compara la transcripción con el texto esperado y sigue el avance del locutor).
- Decoder "advance" incluido en el bundle, pensado para procesamiento incremental.
- Capacidad multilingüe heredada del modelo base, aunque los idiomas concretos no se detallan.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento explícito.

## Casos de uso

- Teleprompter en navegador: el caso de uso declarado por el autor. El modelo transcribe el audio del micrófono en tiempo real y lo alinea con el guion cargado, de modo que la aplicación puede resaltar o desplazar el texto según lo que lee el locutor, sin enviar audio a ningún servidor.
- Transcripción de reuniones con privacidad estricta: al ejecutarse en WebGPU/WASM dentro del navegador, el audio no sale del dispositivo, lo que resulta adecuado para entornos con requisitos de confidencialidad (sanidad, legal, administración pública).
- Subtitulado en directo de vídeo web: integrado en un reproductor HTML5, el modelo puede generar subtítulos al vuelo para contenido en directo o pregrabado, usando la variante INT8 para maximizar precisión y la Q4 para equilibrar tamaño y calidad.
- Dictado por voz en aplicaciones web: un editor de texto puede incorporar la transcripción como campo de entrada por voz, aprovechando la variante Q2 (266,1 MB) para cargar rápido en redes lentas o dispositivos de gama baja.
- Accesibilidad para personas con discapacidad auditiva: transcripción en vivo de clases, charlas o videollamadas dentro de una web, sin depender de servicios externos de ASR.
- Pruebas y demos sin infraestructura: investigadores y desarrolladores pueden desplegar una demo funcional de ASR en GitHub Pages o un CDN estático, sin GPU en servidor ni coste de inferencia en la nube.
- Procesamiento por lotes en el cliente: aplicaciones de notas de voz que transcriben grabaciones locales antes de subirlas, reduciendo el ancho de banda y el coste de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño de pesos, la variante Q2 ocupa 266,1 MB, la Q4 426,8 MB y la INT8 767,38 MB; a esto hay que sumar la memoria de activaciones y del decoder, no cuantificada en la información proporcionada.
- GPU recomendadas: al ejecutarse en navegador, depende del soporte WebGPU del cliente. Se espera funcionamiento en GPUs integradas modernas y en GPUs dedicadas de consumo (por ejemplo, series RTX 30/40, Apple Silicon con WebGPU); no hay datos de rendimiento por modelo concreto.
- ¿Cabe en GPU de consumo? Sí, por tamaño de pesos las tres variantes caben holgadamente en cualquier GPU de consumo con WebGPU, e incluso la variante Q2 podría ejecutarse en CPU vía WASM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM), servidores estáticos o CDN; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas como Whisper (OpenAI) o los modelos de la familia GigaAM original. Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- La documentación publicada es mínima: no se especifican parámetros, idiomas, ventana de audio ni métricas de calidad, lo que dificulta evaluar su idoneidad en producción.
- La cuantización Q2 (266,1 MB) es agresiva y previsiblemente degrada la precisión de transcripción frente a INT8; no hay datos que cuantifiquen esa pérdida.
- El modelo está empaquetado para un caso de uso concreto (teleprompter con alineación de guion); su comportamiento fuera de ese flujo no está documentado.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o idiomas no cubiertos, sin datos disponibles para acotar el riesgo.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia y condiciones del modelo base `ai-sage/GigaAM-Multilingual-v2`, ya que esta exportación la hereda.
- Dependencia de WebGPU: la aceleración por GPU en navegador no está disponible en todos los navegadores y versiones; en su ausencia, la variante WASM puede tener latencia notablemente mayor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaber/gigaam-multilingual-v2-web-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados obtenidos corresponden a una empresa de mobiliario y a un cantante homónimos, sin relación con el proyecto).
