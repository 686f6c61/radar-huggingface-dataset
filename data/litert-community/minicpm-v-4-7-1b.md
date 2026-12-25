# litert-community/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V-4.7-1B es un modelo de lenguaje y visión (VLM) de 1.000 millones de parámetros desarrollado por OpenBMB, publicado como versión cuantizada y empaquetada en formato LiteRT-LM por la comunidad litert-community para su ejecución en dispositivos. Resuelve el problema de dotar de comprensión de imágenes a dispositivos con recursos limitados (móviles, portátiles y equipos de borde) sin depender de la nube, ya que el paquete completo ocupa entre 1,22 GB y 2,21 GB según la variante.

El modelo combina un decodificador de texto híbrido de estilo Qwen3.5 (18 capas de atención lineal GatedDeltaNet y 6 capas de atención completa, dimensión oculta 1024 y vocabulario de 248.094 tokens) con un codificador visual SigLIP de 27 capas que comprime tokens visuales dentro del propio codificador mediante un fusionador de ventana 2×2 tras la capa 6 y un segundo fusionador 2×2. El resultado son 64 tokens de imagen por cada imagen de 448×448 píxeles, lo que reduce el coste de contexto frente a enfoques que insertan centenares de tokens visuales.

Este paquete es relevante porque traduce las capacidades de MiniCPM-V 4.7 al contrato `fast_vlm` del runtime LiteRT-LM de Google, con rutas específicas para la GPU de Mac, la GPU de teléfono y la CPU, además de una variante solo de texto. Las mediciones publicadas por el autor del paquete muestran 0,93 s hasta el primer token en la GPU de un Galaxy S26 y 36,5 tokens/s en CPU sobre el mismo dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de texto híbrido (18 capas GatedDeltaNet de atención lineal + 6 capas de atención completa) con codificador visual SigLIP de 27 capas |
| Parámetros totales | 1B (1.000 millones, según el nombre del modelo) |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 dinámico por canal en el decodificador (las 36 proyecciones de compuerta/decaimiento de GatedDeltaNet permanecen en float), embeddings int8, codificador visual fp16 o int8 según variante, adaptador visual fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaños de 1,22 GB, 1,70 GB, 2,17 GB y 2,21 GB |

## Arquitectura y entrenamiento

La parte textual del modelo sigue un diseño híbrido: 18 capas de atención lineal basadas en GatedDeltaNet alternadas con 6 capas de atención completa, con dimensión oculta de 1024 y un vocabulario de 248.094 tokens. Este diseño reduce el coste computacional y de memoria de la atención frente a un transformer completamente cuadrático, lo que resulta crítico en dispositivos de borde. El codificador visual tiene 27 capas y comprime la información temprano: aplica un fusionador de atención de ventana 2×2 tras la capa 6 y otro fusionador 2×2 posterior, de modo que cada imagen de 448×448 se reduce a 64 tokens visuales que se insertan en el prompt en la posición donde la plantilla de chat coloca las etiquetas `<image_id>` y `<image>`.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El paquete distribuido en este repositorio conserva únicamente la ruta de imagen única en el modo «Instruct» del modelo, es decir, respuestas directas con el razonamiento desactivado. Existen variantes cuantizadas a int8 con recetas idénticas para el decodificador de texto, y una variante sin secciones de visión destinada a chat de solo texto. El archivo `v0200` reexporta el decodificador con operadores compuestos para GPU y separa los pesos int8 de las capas totalmente conectadas en una sección aparte, pensada para LiteRT-LM 0.20.1 y superiores.

## Capacidades

- Comprensión de imagen única por mensaje, con redimensionado a 448×448 y 64 tokens visuales insertados en el prompt.
- Generación de texto en respuesta a instrucciones sobre la imagen (modo «Instruct», con el razonamiento desactivado en este paquete).
- Capacidad multimodal de entrada imagen + texto (pipeline `image-text-to-text`).
- Conversación multi-turno con plantilla de chat que, según el repositorio, coincide token a token con la del modelo original a partir del segundo turno.
- Ejecución íntegra en dispositivo mediante LiteRT-LM, con rutas diferenciadas para GPU de Mac, GPU de teléfono y CPU.
- Variante solo de texto (`MiniCPM-V-4.7-1B_int8.litertlm`) para casos sin imagen, que consume identificadores de token en lugar de embeddings.
- Integración con Google AI Edge Gallery 1.0.24 o superior en Android, incluyendo la opción «Support image» para habilitar el uso de fotografías.
- No se ha documentado en la información disponible el soporte de tool calling, agentes, múltiples idiomas ni audio.

## Casos de uso

- Asistencia por voz o chat en aplicaciones móviles: el paquete de 1,70 GB (variante int8vis) está diseñado para teléfonos Android de 8 GB de memoria con GPU Arm Mali, lo que permite ofrecer respuestas sobre una foto capturada sin enviar la imagen a un servidor.
- Catalogación de productos en comercio electrónico: con 64 tokens por imagen de 448×448, el modelo puede describir, clasificar y resumir fotografías de productos desde el propio terminal de trabajo, reduciendo el coste de ancho de banda y la latencia de subida.
- Accesibilidad en dispositivos: descripción automática de escenas a personas con discapacidad visual a través de la cámara del teléfono, ejecutando el modelo en local y sin conexión.
- Automatización de soporte técnico con capturas de pantalla: el model puede recibir una captura de una interfaz y devolver una explicación o una respuesta al usuario, útil en aplicaciones de atención al cliente que ya manejan imágenes.
- Análisis de documentos escaneados y formularios: en un portátil Mac M4 Max, la variante con GPU procesa imágenes de 448×448 en menos de un segundo hasta el primer token, lo que la hace viable para extraer texto y campos de recibos o etiquetas.
- Investigación sobre sistemas en el borde: al distribuirse con manifiesto legible por máquina (`litertlm_manifest.json`), sirve como referencia reproducible para evaluar arquitecturas híbridas de atención lineal con codificadores visuales en tiempo real.
- Aplicaciones de privacidad crítica: al no requerir conexión, el modelo es adecuado para procesar fotografías médicas, documentos de identidad o imágenes industriales que no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados por el autor del paquete son de latencia y velocidad de decodificación en dispositivo:

| Dispositivo | Variante | Métrica | Valor |
|---|---|---|---|
| Galaxy S26 | `MiniCPM-V-4.7-1B-VL_int8.litertlm` | Tiempo hasta el primer token (foto 448×448, GPU) | 0,93 s |
| Galaxy S26 | `MiniCPM-V-4.7-1B-VL_int8.litertlm` | Velocidad de decodificación de texto (CPU) | 36,5 tokens/s |

Los datos corresponden a mediciones del 2026-10-13. No se han encontrado cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria del paquete: 1,70 GB (`MiniCPM-V-4.7-1B-VL_int8vis.litertlm`, pensado para teléfonos Android de 8 GB con GPU Arm Mali), 2,17 GB (`MiniCPM-V-4.7-1B-VL_int8_gpu_composite_v0200.litertlm`, para GPU con LiteRT-LM 0.20.1 o posterior), 2,21 GB (`MiniCPM-V-4.7-1B-VL_int8.litertlm`, para macOS, iPhone y Android de gama 12 GB) y 1,22 GB en la variante solo de texto.
- VRAM estimada: no disponible de forma explícita; al estar el decodificador en int8 por canal y las activaciones declaradas en fp32, la huella de memoria ronda el tamaño del archivo más la memoria de trabajo de LiteRT-LM.
- GPU recomendadas: la GPU de un Mac M4 Max (medido con litert-lm 0.18.0) y la GPU de un Galaxy S26 (con LiteRT-LM 0.20.2). No se mencionan RTX 4090, A100 ni H100 porque el runtime objetivo es LiteRT-LM, no un servidor de inferencia convencional.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon y en teléfonos Android de gama alta; en concreto se ha ejecutado en Pixel 8a (variante int8vis en CPU) y en iPhone 18 Pro.
- Opciones de despliegue: LiteRT-LM 0.18.0 o superior según el archivo, con LiteRT-LM 0.20.1/0.20.2 para el paquete con operadores compuestos de GPU; Google AI Edge Gallery 1.0.24 o superior en Android. No se incluyen instrucciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 0,93 s hasta el primer token en GPU y 36,5 tokens/s en CPU sobre un Galaxy S26; para el resto de combinaciones no se ofrecen cifras más allá de la indicación de que el paquete se ha probado en Mac M4 Max, Pixel 8a e iPhone 18 Pro.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables. No obstante, la ficha puede situarse en el panorama de VLMs de tamaño reducido:

| Modelo | Parámetros | Contexto | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|
| MiniCPM-V-4.7-1B (este paquete) | 1B | No disponible | Apache-2.0 | Sí, vía LiteRT-LM en móvil, Mac y CPU |
| MiniCPM-V 4.7 original (`openbmb/MiniCPM-V-4.7-1B`) | 1B | No disponible | No disponible en esta ficha | No confirmado en la información disponible |
| Otros VLM ligeros comparables | No disponible | No disponible | No disponible | No disponible |

La única fuente base disponible en el repositorio es `openbmb/MiniCPM-V-4.7-1B`; no se ha accedido a información de benchmarks o alternativas que permita una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; el modelo se ha entrenado presumiblemente con datos con sesgos habituales, pero no se han publicado evaluaciones al respecto.
- Riesgo de alucinación: no se ha cuantificado; en un modelo de 1B de parámetros, la tendencia a inventar detalles sobre imágenes puede ser relevante, especialmente cuando la imagen es pequeña o poco nítida.
- Limitaciones de contexto: la ventana de contexto no se especifica en la información disponible, y el paquete LiteRT-LM solo admite una imagen por mensaje en la ruta `fast_vlm`, lo que impide conversaciones con varias imágenes simultáneas o tareas de vídeo.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible, y en el repositorio no se documenta la calidad de las respuestas en castellano.
- Restricción funcional: la variante distribuida usa el modo «Instruct» con el razonamiento desactivado, por lo que no se beneficia de posibles modos de razonamiento del modelo original.
- Restricción funcional: el contrato `fast_vlm` fija la imagen a 448×448; imágenes con texto pequeño (por ejemplo, recibos o pantallas densas) pueden perder detalle tras el redimensionado.
- Restricción de runtime: los archivos solo son compatibles con LiteRT-LM; los archivos con sufijo `v0200` exigen LiteRT-LM 0.20.1 o posterior.
- Limitación de plataforma: la variante `int8vis` incluye un codificador visual en int8 para teléfonos Android de 8 GB con GPU Mali, porque en conversiones anteriores un codificador fp16 provocó reinicios del dispositivo.
- Limitación funcional: la variante solo de texto recibe identificadores de token en lugar de embeddings, lo que según el repositorio «importa para prompts que contienen `!`»; el paquete completo contiene apartados de «Known runtime issues» que no se han reproducido aquí.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en `openbmb/MiniCPM-V-4.7-1B`, cuya licencia no figura en esta información.
- Métricas no verificables: los datos de latencia y throughput proceden del autor de la conversión y no se han reproducido de forma independiente en esta ficha.

## Enlaces

- [Modelo en Hugging Face (litert-community/MiniCPM-V-4.7-1B)](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B)
- [Modelo base (openbmb/MiniCPM-V-4.7-1B)](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)
- [Archivo `MiniCPM-V-4.7-1B-VL_int8_gpu_composite_v0200.litertlm`](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8_gpu_composite_v0200.litertlm)
- [Archivo `MiniCPM-V-4.7-1B-VL_int8.litertlm`](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8.litertlm)
- [Archivo `MiniCPM-V-4.7-1B-VL_int8vis.litertlm`](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8vis.litertlm)
- [Manifiesto del paquete `litertlm_manifest.json`](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/litertlm_manifest.json)
- [Repositorio LiteRT-LM de Google](https://github.com/google-ai-edge/LiteRT-LM)
- [Reproducción de la conversión (`REPRODUCE.md`)](https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md#2026-10-13--minicpm-v-47-1b-a-qwen35-text-hybrid-vlm-as-a-fast_vlm-file-the-window-merger-vit-re-authored-in-plain-torch-and-a-chat-template-whose-second-turn-matches-upstream-token-for-token)
- [Google AI Edge Gallery: abrir el modelo](https://developers.google.com/edge/gallery/open?url=https://huggingface.co/litert-community/MiniCPM-V-4.7-1B&task=ask-image)
