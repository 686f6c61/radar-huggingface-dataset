# litert-community/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V-4.7-1B es un modelo de vision-lenguaje (VLM) de 1.000 millones de parámetros desarrollado por OpenBMB y publicado el 12 de octubre de 2026. Esta ficha corresponde a la conversión a formato LiteRT-LM (`.litertlm`) publicada por la comunidad `litert-community` el 13 de octubre de 2026, pensada para ejecución local en dispositivos: móviles Android e iOS, Mac con GPU y CPU. El modelo combina un decodificador de texto híbrido de estilo Qwen3.5 (18 capas GatedDeltaNet de atención lineal y 6 capas de atención completa, dimensión oculta 1024, vocabulario de 248.094 tokens) con un codificador de visión SigLIP de 27 capas que comprime los tokens visuales dentro del propio codificador.

El problema que resuelve es el de dotar de comprensión de imagen a un modelo lo bastante pequeño como para caber en un móvil con 8-12 GB de RAM, manteniendo un coste de inferencia bajo gracias a las capas de atención lineal. El bundle expone la ruta de imagen única en modo "Instruct" (respuestas directas, sin modo de razonamiento), con un coste fijo de 64 tokens de imagen tras redimensionar la entrada a 448×448.

Es relevante ahora porque demuestra que un VLM de 1B puede ejecutarse con latencia interactiva en hardware de consumo: en un Galaxy S26 devuelve el primer token de una respuesta sobre una foto de 448×448 en 0,93 s sobre GPU y decodifica a 36,5 tokens/s sobre CPU. El repo ocupa 7,3 GB y distribuye cuatro ficheros `.litertlm` con recetas de cuantización int8 distintas según el destino (GPU de Mac, GPU de móvil, CPU de móvil o texto sin visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM híbrido: decodificador de texto Qwen3.5-style (18 capas GatedDeltaNet de atención lineal + 6 capas de atención completa) + codificador de visión SigLIP de 27 capas con window-attention merger |
| Parámetros totales | ~1.000 millones (denominación 1B; desglose exacto no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámico por canal en el decodificador de texto (las proyecciones decay/gate de las 36 capas GatedDeltaNet permanecen en float), tabla de embeddings int8, codificador de visión fp16 o int8 según variante, adaptador de visión fp16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), 4 variantes: `VL_int8`, `VL_int8vis`, `int8` (solo texto) y `VL_int8_gpu_composite_v0200` |

## Arquitectura y entrenamiento

El decodificador de texto es un híbrido con 18 capas GatedDeltaNet de atención lineal intercaladas con 6 capas de atención completa, dimensión oculta 1024 y vocabulario de 248.094 tokens. En GatedDeltaNet, las proyecciones decay/gate se mantienen en float32 en la conversión int8, mientras que el resto de pesos full-connected se cuantizan dinámicamente por canal. Las activaciones del decodificador se declaran en fp32 para ejecución en GPU. El codificador de visión tiene 27 capas y aplica un window-attention merger 2×2 tras la capa 6 y después un merger 2×2 adicional, de modo que la compresión de tokens visuales ocurre dentro del propio encoder. Un adaptador fp16 proyecta la salida de visión al espacio del decodificador.

En el runtime LiteRT-LM, la ruta `fast_vlm` acepta una imagen por mensaje, la redimensiona a 448×448 y sustituye la marca `<image_id>0</image_id><image>` del chat template por 64 tokens de imagen. El chat template se ha reescrito y verificado para que el segundo turno coincida token a token con el original de OpenBMB. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni procedimientos de alineación, ya que la información proporcionada corresponde a la conversión y no a la model card original.

## Capacidades

- Comprensión de imágenes y respuesta en texto (pipeline `image-text-to-text`), en ruta de imagen única por mensaje.
- Generación de texto conversacional en el fichero de solo texto `MiniCPM-V-4.7-1B_int8.litertlm`, sin secciones de visión.
- Ejecución en dispositivo (on-device) sobre GPU de Mac, GPU de móvil Android/iOS y CPU, sin servidor ni conectividad.
- Modo Instruct con respuestas directas; el modo de razonamiento (etiquetas think) no está incluido en este bundle.
- Integración con Google AI Edge Gallery 1.0.24 o superior en Android mediante importación del modelo con la opción "Support image" activada.
- Puntuación con tool calling, function calling, agentes y flujos multi-paso: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible (el campo de idiomas no está declarado).

## Casos de uso

- Accesibilidad móvil: lectura de documentos, etiquetas o carteles fotografiados con la cámara del teléfono y respuesta hablada o en pantalla, aprovechando el tamaño de 1,70-2,21 GB y la ejecución local sin conexión.
- Asistencia en robótica ligera o drones de bajo coste: describir escenas de 448×448 en tiempo real con presupuesto de 64 tokens de imagen, apto para hardware embebido limitado en memoria.
- Modo sin conexión en campo: identificación de componentes, fichas de seguridad o revisiones visuales en entornos sin red, usando `MiniCPM-V-4.7-1B-VL_int8vis.litertlm` en teléfonos Android con GPU Mali y 8 GB de RAM.
- Aplicaciones de búsqueda visual en el navegador o en apps Android: consulta sobre una imagen capturada y devolución de texto, con la latencia de primer token medida (0,93 s en GPU Galaxy S26) adecuada para interacción.
- Prototipado y evaluación de VLM en investigación: cuantizar y ejecutar MiniCPM-V en Mac Apple Silicon con LiteRT-LM 0.18.0 o posterior para comparar calidad int8 frente a fp16 sin necesidad de GPU de datacenter.
- Chat de texto embebido: usando el fichero de 1,22 GB `MiniCPM-V-4.7-1B_int8.litertlm` en dispositivos muy limitados cuando no se necesita visión, evitando cargar el codificador y, por tanto, la memoria asociada.
- Integración en flujos de descripción automática de capturas de pantalla en apps de productividad Android, mediante AI Edge Gallery o el SDK de LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible.

Los únicos datos de rendimiento son de latencia y velocidad de decodificación reportados para la conversión LiteRT-LM:

| Dispositivo / Runtime | Métrica | Valor |
|---|---|---|
| Galaxy S26, GPU, `VL_int8` | Tiempo hasta el primer token sobre imagen 448×448 | 0,93 s |
| Galaxy S26, CPU, `VL_int8` | Velocidad de decodificación de texto | 36,5 tokens/s |
| Mac M4 Max | Prueba funcional de los tres primeros ficheros con litert-lm 0.18.0 | no disponible en cifras |
| Pixel 8a, CPU, `VL_int8vis` | Ejecución correcta | sin valor reportado |
| iPhone 18 Pro, `VL_int8` | Ejecución correcta | sin valor reportado |

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros pesan entre 1,22 GB (solo texto) y 2,21 GB (`VL_int8`), pero debe sumarse el pudridero de ejecución del runtime y las activaciones, por lo que el autor recomienda teléfonos Android de la clase de 12 GB para `VL_int8` y de 8 GB con GPU Mali para `VL_int8vis`.
- GPU recomendadas: no hay lista oficial de GPUs de datacenter; el autor reporta pruebas en Mac M4 Max, Galaxy S26, Pixel 8a e iPhone 18 Pro. Para la ruta GPU con ops composite se requiere LiteRT-LM 0.20.1 (Mac) o 0.20.2 (Galaxy S26).
- Cabe en GPU de consumo: sí; en Mac Apple Silicon y en GPU de teléfono (Arm Mali, GPU de Galaxy S26). También funciona en CPU de móvil.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm` 0.18.0 o posterior; `v0200` para el fichero gpu_composite) y Google AI Edge Gallery 1.0.24 o superior en Android. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput conocidos: 0,93 s hasta el primer token en GPU de Galaxy S26 y 36,5 tokens/s en CPU del mismo dispositivo; sin datos para el resto de plataformas.
- Restricción específica de memoria: en Android con GPU Arm Mali de la clase de 8 GB, el codificador de visión en fp16 ha provocado reinicios del dispositivo en conversiones anteriores, de ahí la variante `int8vis`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/MiniCPM-V-4.7-1B | ~1B | no disponible | apache-2.0 | `.litertlm` | 3.614 descargas, 2 likes (2026-12-28) |
| openbmb/MiniCPM-V-4.7-1B | ~1B | no disponible | no disponible en la información | pesos originales de OpenBMB | modelo base referenciado |
| Otros VLM de 1B en LiteRT-LM | no disponible | no disponible | no disponible | `.litertlm` | no disponible |
| Alternativas de la misma categoría (VLM 1B on-device) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros VLM porque no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Ruta de imagen única: LiteRT-LM `fast_vlm` acepta una sola imagen por mensaje y la redimensiona a 448×448 de forma fija; no hay soporte documentado de multi-imagen ni de vídeo en este bundle, aunque OpenBMB posicione el modelo base para esas tareas.
- Modo "Instruct" únicamente: el modo con razonamiento (etiquetas think) no está incluido.
- El fichero de solo texto opera sobre IDs de token en lugar de embeddings, lo cual afecta a prompts que contengan el carácter `!`. No se documenta la lista completa de problemas conocidos del runtime.
- Riesgo de reinicio en teléfonos Android con GPU Arm Mali de 8 GB si se usa la variante con codificador de visión en fp16; debe elegirse `VL_int8vis`.
- Dependencia de versión: el fichero `v0200` requiere LiteRT-LM 0.20.1 o posterior; los demás se probaron con 0.18.0. El código y documentación del runtime cambian entre versiones.
- Riesgo de alucinación: no se documenta en la información disponible. Como modelo de 1B cuantizado en int8 y con entrada de imagen reducida a 448×448, la calidad de lectura de texto fino o detalles pequeños no está evaluada en estos datos.
- Sesgos conocidos: no disponibles.
- Idioma: la conversión no declara idiomas soportados; no hay garantía explícita de calidad en castellano.
- Licencia: apache-2.0, permisiva para uso comercial, sin garantía ni soporte formal por parte de la comunidad que publica la conversión.
- Repo de 7,3 GB: hay que descargar únicamente la variante necesaria en lugar del snapshot completo.
- El chat template está reescrito respecto al original; solo se documenta la coincidencia token a token para el segundo turno.

## Enlaces

- Modelo: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Fichero `MiniCPM-V-4.7-1B-VL_int8_gpu_composite_v0200.litertlm`: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8_gpu_composite_v0200.litertlm
- Fichero `MiniCPM-V-4.7-1B-VL_int8.litertlm`: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8.litertlm
- Fichero `MiniCPM-V-4.7-1B-VL_int8vis.litertlm`: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/MiniCPM-V-4.7-1B-VL_int8vis.litertlm
- Manifest con metadatos: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/litertlm_manifest.json
- Reproducción de la conversión: https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Google AI Edge Gallery (ficha del modelo): https://developers.google.com/edge/gallery/open?url=https://huggingface.co/litert-community/MiniCPM-V-4.7-1B&task=ask-image
