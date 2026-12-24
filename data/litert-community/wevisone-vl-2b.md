# litert-community/WeVisOne-VL-2B

## Resumen

WeVisOne-VL-2B es un modelo de vision-lenguaje de 2.000 millones de parámetros desarrollado por WeChat Vision (Tencent) sobre la arquitectura Qwen3-VL, orientado a tareas de percepción visual estructurada: detección de objetos, comprensión de expresiones referenciales, point grounding, conteo de objetos y OCR. Devuelve sus resultados como texto estructurado con tokens de coordenadas del `<0>` al `<1000>`, que representan milésimas del ancho y alto de la imagen.

Esta ficha corresponde a la conversión comunitaria publicada por litert-community al formato LiteRT-LM de Google AI Edge, pensada para ejecución en dispositivo (on-device) en móviles, Macs y PCs. Se ofrece en tres variantes: int8 (2,9 GB), int8 optimizada para GPU de Mac (2,86 GB) y float16 (4,9 GB), todas con un contexto de 2.048 tokens y un tipo de modelo `fast_vlm` de una sola imagen.

Su relevancia radica en que demuestra que un VLM de 2B con capacidades de grounding puede ejecutarse en un smartphone moderno con latencias de primer token de 1,26 s y 21,1 tokens/s en GPU (Galaxy S26), manteniendo una fidelidad razonable respecto al modelo PyTorch original y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + adaptador visual + decoder transformer de 28 capas (base: Qwen3-VL) |
| Parametros totales | 2B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int8 (decoder y token embedder) con float16 en encoder visual y adaptador; float16 completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), tres ficheros: int8, int8 Mac GPU y float16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-VL con un encoder visual, un adaptador de proyección y un decoder de 28 capas. La conversión a LiteRT-LM (realizada con litert-torch 0.10.0 sobre LiteRT-LM 0.18.1) empaqueta el encoder visual, el adaptador, el token embedder, el decoder y el `tokenizer.json` original en un único fichero `.litertlm` configurado como modelo `fast_vlm` de una sola imagen. El encoder visual y el adaptador son idénticos en bytes en las tres variantes; solo cambia el decoder y el embedder (int8 o float16).

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Una innovación técnica destacable de esta conversión es la variante específica para GPU de Mac (`WeVisOne-VL-2B_int8_mac_gpu_v0200.litertlm`), que mantiene los mismos pesos int8 pero reemplaza el grafo del decoder por uno con menos pasos por token, logrando 1,31x de velocidad de escritura y 1,12x de velocidad de lectura de prompt en un Apple M5 Max. Ninguno de los ficheros declara tipo de activación, por lo que LiteRT-LM ejecuta el decoder en float16 por defecto en GPU y el encoder visual en float32.

## Capacidades

- Detección de objetos con salida estructurada en tokens de coordenadas `<0>`–`<1000>` (milésimas del ancho y alto de la imagen).
- Comprensión de expresiones referenciales (referring expression comprehension).
- Point grounding: señalar puntos concretos en la imagen a partir de una descripción textual.
- Conteo de objetos.
- OCR (reconocimiento óptico de caracteres) sobre imágenes.
- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Salida en texto estructurado apto para parseo programático de cajas y puntos.
- Procesamiento de una única imagen por consulta (tipo `fast_vlm`).

## Casos de uso

- Inspección visual en apps móviles: en una aplicación Android con LiteRT-LM 0.18.1 o superior, el modelo responde a preguntas de detección o conteo sobre una foto de 512×512 píxeles en ~1,26 s hasta el primer token en GPU de Galaxy S26, lo que permite asistencia visual en tiempo casi real sin nube.
- Digitalización de documentos en dispositivo: aprovechando su capacidad de OCR y su licencia Apache 2.0, se puede integrar en una app de escaneo para extraer texto de facturas o tickets y posteriormente aplicar reglas de negocio localmente, evitando enviar datos sensibles a servidores externos.
- Point grounding para anotación asistida: el modelo devuelve puntos en milésimas de la imagen, lo que resulta directamente convertible a píxeles tras remuestrear a 512×512 con BICUBIC; útil para herramientas de anotación semiautomática de datasets de visión.
- Conteo de inventario en retail: integrado en una cámara fija o app de almacén, el modelo puede contar productos en una estantería a partir de una consulta en lenguaje natural, operando en CPU de móvil (Pixel 8a: 13,58 s por consulta, 8,0 tokens/s) con la variante int8.
- Asistente de accesibilidad en Mac: con la variante Mac GPU (`WeVisOne-VL-2B_int8_mac_gpu_v0200.litertlm`) sobre LiteRT-LM 0.20/0.21, se puede describir o localizar objetos en capturas de pantalla a 1,31x de velocidad respecto a la int8 estándar, para usuarios con discapacidad visual.
- Prototipado de agentes visuales con coordenadas: al devolver cajas y puntos como texto estructurado, el modelo puede encadenarse con un parser que convierta los tokens `<0>`–`<1000>` en coordenadas reales para automatizar clics o acciones de UI en pipelines de automatización.
- Evaluación comparativa de cuantizaciones en el borde: útil para investigadores que quieran medir la pérdida de precisión de int8 frente a float16 en tareas de grounding; en las pruebas publicadas, float16 reproduce 35 de los 44 puntos del modelo original en 29 preguntas frente a 28 del int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento medidos y publicados en la model card son los siguientes:

| Escenario | Fichero | TTFT | Velocidad de decodificación | Memoria pico |
|---|---|---|---|---|
| Galaxy S26 GPU (pregunta sobre imagen 512×512) | int8 | 1,26 s | 21,1 tok/s | 2,70 GB |
| Galaxy S26 GPU (pregunta sobre imagen 512×512) | float16 | 1,54 s | 12,9 tok/s | 6,86–6,90 GB |
| Pixel 8a CPU (pregunta sobre imagen) | int8 | 13,58 s | 8,0 tok/s | no disponible |
| Mac M4 Max GPU, LiteRT-LM 0.18.1 | int8 | 0,29 s | 113,3 tok/s | 3,85 GB |
| Mac M4 Max GPU, LiteRT-LM 0.18.1 | float16 | 0,30 s | 81,4 tok/s | 8,0 GB |
| Mac M4 Max CPU | int8 | 4,64 s | 26,8 tok/s | no disponible |
| Mac M4 Max CPU | float16 | 4,85 s | 12,6 tok/s | no disponible |
| Apple M5 Max GPU, LiteRT-LM 0.21.0 (texto, contexto 2.048) | int8 Mac GPU vs int8 | no disponible | 1,31x escritura, 1,12x lectura de prompt de 1.024 tokens | no disponible |

Corrección respecto al modelo PyTorch original (44 puntos en 29 preguntas de test con respuesta conocida): el fichero float16 reproduce 35 puntos en GPU de Galaxy S26; el int8 reproduce 28. En las pruebas del autor, el int8 acierta al menos con la misma frecuencia que el float16 más grande en preguntas con respuesta conocida.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,70 GB de memoria pico en Galaxy S26 GPU con int8; ~6,9 GB con float16; ~3,85 GB en Mac M4 Max GPU con int8 y ~8,0 GB con float16. No se probó el float16 en Pixel 8a (8 GB de RAM) y la creación del motor int8 en GPU de Pixel 8a se detuvo por falta de memoria libre.
- GPU recomendadas: Apple M4 Max, Apple M5 Max (GPU, LiteRT-LM 0.18.1–0.21.0), Snapdragon SM8850 (Galaxy S26) y Pixel 9 Pro con LiteRT-LM 0.21.0. No hay pruebas publicadas en GPU de PCs Windows/Linux.
- Cabe en GPU de consumo: sí, en Macs con chip Apple Silicon (M4 Max, M5 Max) y en GPU de smartphone modernas (Galaxy S26, Pixel 9 Pro). No hay datos de RTX 4090 ni GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM (única librería soportada). No hay conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: ver tabla de benchmarks. En CPU de móvil (Pixel 8a), 13,58 s de TTFT y 8,0 tok/s; en GPU de móvil, 1,26 s y 21,1 tok/s; en GPU de Mac M4 Max con LiteRT-LM 0.18.1, 0,29 s y 113,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeVisOne-VL-2B (LiteRT-LM, esta ficha) | 2B | 2.048 | Grounding, OCR, on-device | Apache 2.0 | HF (litert-community) |
| tencent/WeVisOne-VL-2B (original PyTorch) | 2B | no disponible | Grounding + segmentación/matting con decoder de píxeles de 9,5M | Apache 2.0 | HF (tencent) |
| Qwen3-VL (familia base) | varios tamaños | no disponible | VLM generalista | según variante | HF |

Nota: los ficheros LiteRT-LM no contienen el decoder de píxeles de 9,5M del modelo original, por lo que no realizan segmentación ni matting; esa tarea queda fuera del alcance de esta conversión. El contexto de 2.048 tokens es sustancialmente menor que el de otros VLM de la familia Qwen3-VL, lo que limita comparativas directas.

## Limitaciones y advertencias

- La ventana de contexto es de solo 2.048 tokens entre prompt y respuesta, insuficiente para conversaciones largas o documentos extensos.
- Solo procesa una imagen por consulta y no hace segmentación ni matting (requiere el decoder de píxeles de 9,5M del modelo original, ausente en estos ficheros).
- Es imprescindible rotar la imagen según su EXIF y remuestrearla a 512×512 con BICUBIC sin padding ni recorte antes de enviarla; ni `Image.open` de Pillow ni LiteRT-LM aplican la orientación EXIF automáticamente. Las coordenadas `<0>`–`<1000>` son milésimas del ancho y alto de la imagen enviada, por lo que el remuestreo debe hacerse manualmente.
- La cuantización int8 reduce la fidelidad: reproduce 28 de 44 puntos del modelo original frente a 35 del float16, aunque el autor indica que acierta al menos con la misma frecuencia en preguntas con respuesta conocida.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar riesgos de alucinación o cobertura multilingüe.
- En Pixel 8a con 8 GB de RAM, la variante int8 en GPU falló por falta de memoria y el float16 no se inició; int8 en CPU es la única opción viables en esos dispositivos.
- La variante Mac GPU solo está optimizada para GPUs de Apple con LiteRT-LM 0.20/0.21; con versiones más recientes debe compararse su rendimiento frente a la int8 estándar antes de adoptarla.
- No hay pruebas publicadas del modelo en GPUs de PC Windows/Linux, por lo que su comportamiento en esos entornos es desconocido.

## Enlaces

- Hugging Face (conversión LiteRT-LM): https://huggingface.co/litert-community/WeVisOne-VL-2B
- Modelo original: https://huggingface.co/tencent/WeVisOne-VL-2B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
