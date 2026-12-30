# litert-community/North-Micro-Vision-Instruct

## Resumen
North-Micro-Vision-Instruct es un modelo de visión-lenguaje (VLM) de 2,48B parámetros desarrollado por Cohere Labs y redistribuido por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia local en dispositivos. Combina un tower de visión SigLIP2-SO400M (400M, con encoder estilo Qwen3-VL y fusores DeepStack) con un decoder Cohere de 2B, entrenado para 11 idiomas. El problema que resuelve es llevar capacidades multimodales de imagen y texto a móviles, portátiles y CPUs sin depender de la nube.

Es relevante ahora porque se trata del primer modelo de la familia Cohere convertido a LiteRT-LM, el runtime de Google AI Edge, y se publican mediciones reales en silicio de consumo: por ejemplo, 10,4 tok/s de decode y 280 tok/s de prefill en el GPU de un Galaxy S26, o 13,6 tok/s de decode y 685 ms de TTFT en un iPhone 17 Pro. La ventana de contexto en las pruebas publicadas es de 2.048 tokens y los archivos ocupan entre 2,19 GB (int4) y 3,07 GB (wi8), lo que permite ejecutarlo íntegramente en un teléfono o en el GPU de un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer: tower de visión SigLIP2-SO400M (encoder estilo Qwen3-VL con DeepStack mergers) + decoder Cohere de 2B |
| Parametros totales | 2.480 millones (2,48B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en las pruebas publicadas; no se documenta un límite máximo oficial |
| Tipos de cuantizacion | int4 (2,19 GB) y wi8 (3,07 GB); variante wi8 específica para GPU de Mac (3,04 GB) |
| Idiomas soportados | 11 idiomas (conjunto exacto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), derivado del modelo base en safetensors de CohereLabs |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura híbrida visión-lenguaje: un tower de visión SigLIP2-SO400M de 400M parámetros, con encoder de estilo Qwen3-VL y fusores DeepStack, produce representaciones visuales que se inyectan en un decoder tipo transformer Cohere de 2.000M parámetros. La inferencia en LiteRT-LM utiliza la ruta `fast_vlm`, que permite adjuntar una imagen y formular una pregunta para obtener una respuesta fundamentada completamente en el dispositivo. El archivo `_wi8_mac_gpu_v0200.litertlm` contiene los mismos pesos del archivo wi8 copiados número a número en un grafo con menos pasos por token.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `CohereLabs/North-Micro-Vision-Instruct` y esta conversión realizada por litert-community es cuantizada y empaquetada para LiteRT-LM, no un reentrenamiento.

## Capacidades
- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`).
- Respuesta a preguntas sobre imágenes adjuntas con grounding visual (ruta `fast_vlm`).
- Conversación multimodales en varios turnos dentro del contexto disponible.
- Soporte multilingüe en 11 idiomas.
- Ejecución 100 % local en teléfonos, Mac y CPU de PC.
- No se documenta explícitamente tool calling, function calling, modo de razonamiento ni capacidades de audio en la información proporcionada.

## Casos de uso
- Asistencia visual en el móvil sin conexión: describir una foto, leer un cartel o interpretar un recibo directamente en el teléfono. Es adecuado porque los archivos int4 (2,19 GB) y wi8 (3,07 GB) caben en memoria de un dispositivo de gama alta y se ejecutan a 10-23 tok/s.
- Accesibilidad en tiempo real: etiquetado de escenas y objetos en el dispositivo para personas con discapacidad visual, gracias a la baja latencia (TTFT de 685-810 ms en iPhone 17 Pro y Galaxy S26).
- Gestión documental en el borde: extracción de información de formularios, facturas o tickets en un dispositivo sin enviar imágenes a la nube, útil por privacidad y cumplimiento normativo.
- Inspección de calidad en campo: un operario toma una foto de una pieza o etiqueta y el modelo responde sobre defectos o texto visible en un dispositivo de mano.
- Prototipado rápido de VLM en portátiles Mac: el archivo `_wi8_mac_gpu_v0200.litertlm` ofrece 1,88 veces más velocidad de escritura y 1,40 veces más rapidez de lectura de prompt que el wi8 estándar en un M5 Max con contexto de 2.048 tokens.
- Aplicaciones educativas interactivas: tutor que responde preguntas sobre diagramas, mapas o ilustraciones en un iPad o teléfono con procesamiento local.
- Robots o dispositivos IoT con GPU integrada: identificación de objetos y respuestas breves de texto en entornos sin conectividad estable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se han publicado mediciones de rendimiento en dispositivo:

| Dispositivo y configuración | Decode | Prefill | TTFT | Notas |
|---|---:|---:|---:|---|
| Galaxy S26, LiteRT-LM 0.16.0, GPU, archivo wi8 anterior | 10,4 tok/s | 280 tok/s | 810 ms | 1.380 ops delegadas; prompt de 199 tokens |
| iPhone 17 Pro, LiteRT-LM 0.16.0, GPU, archivo wi8 anterior | 13,6 tok/s | 244 tok/s | 685 ms | 1.380 ops delegadas |
| Pixel 8a, LiteRT-LM 0.16.1, GPU | no disponible | no disponible | no disponible | 1.380 ops delegadas |
| Galaxy S26, LiteRT-LM 0.19.0, GPU, int4 (2026-11-16) | 23,3 tok/s | 241 tok/s (1.024 tokens) | no disponible | mediana de iteraciones 2-3 sobre dos ejecuciones |
| Apple M5 Max, LiteRT-LM 0.21.0, GPU, archivo Mac wi8 | 1,88x frente a wi8 estándar | no disponible | no disponible | lectura de prompt 1.024 tokens 1,40x más rápida; contexto 2.048, solo texto |
| Apple M5 Max, LiteRT-LM 0.21.0, GPU, int4 | 1,19x frente al archivo Mac wi8 | no disponible | no disponible | respondió 3 de 4 preguntas de foto del demo |

## Requisitos de hardware
- VRAM/RAM: los archivos pesan 2,19 GB (int4), 3,04 GB (Mac wi8) y 3,07 GB (wi8); se necesita memoria adicional para caché KV y estado del runtime. En Galaxy S26, la asignación GPU del dispositivo (`kgsl_page_alloc`) subió 6,02 GB con el int4 del 2026-11-16 (4,74 GB con la versión anterior).
- GPU recomendadas: Snapdragon SM8850 (Galaxy S26), Tensor de Pixel 8a y Pixel 9 Pro, Apple Silicon (M5 Max medido) o GPU de iPhone 17 Pro. No hay pruebas publicadas en GPU de PC.
- Cabe en GPU de consumo: sí, en teléfonos de gama alta y portátiles Mac; el archivo Mac cargó y respondió en GPU de Galaxy S26 y Pixel 9 Pro con LiteRT-LM 0.21.0, aunque sin medición de velocidad.
- Despliegue: el runtime nativo es LiteRT-LM (versión 0.20.0 o superior para el archivo Mac; 0.19.0 mínimo para el int4). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 10,4 a 23,3 tok/s de decode y 241 a 280 tok/s de prefill en móviles; TTFT de 685-810 ms. En Mac M5 Max el archivo Mac es 1,88 veces más rápido escribiendo que el wi8 estándar.

## Comparativa con modelos similares
No hay modelos comparables documentados en la información proporcionada. Como referencia directa, el archivo base publicado por CohereLabs (`CohereLabs/North-Micro-Vision-Instruct`) es el original sin convertir a LiteRT-LM, y la variante `int4.litertlm` es la alternativa compacta dentro del mismo repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| litert-community/North-Micro-Vision-Instruct (wi8) | 2,48B | 2.048 en pruebas | Apache 2.0 | LiteRT-LM (teléfono, Mac, CPU) |
| litert-community/North-Micro-Vision-Instruct (int4) | 2,48B | 2.048 en pruebas | Apache 2.0 | LiteRT-LM (teléfono, Mac) |
| CohereLabs/North-Micro-Vision-Instruct | 2,48B | no disponible | Apache 2.0 (según modelo base) | safetensors |

## Limitaciones y advertencias
- El archivo int4 respondió correctamente 3 de 4 preguntas de foto del demo del autor; el archivo wi8 las respondió todas. En tareas visuales sensibles a precisión, preferir el wi8.
- La cuantización int4 puede degradar el razonamiento visual y textual frente al modelo original; no se han publicado métricas de evaluación de calidad.
- No se han publicado datos de benchmarks académicos que permitan estimar alucinación, sesgos o rendimiento por idioma.
- La ventana de contexto documentada en las pruebas es de 2.048 tokens; contextos más largos no están verificados.
- La compatibilidad depende estrictamente de la versión de LiteRT-LM (0.19.0 en adelante; 0.20.0 para el archivo Mac; 0.19.0 para el int4 del 2026-11-16). El archivo int4 fue reemplazado el 2026-12-14 (UTC); descargas parciales anteriores deben reiniciarse con SHA-256 `84cdd6fb38730d7ac05c51bca44d4c92a32208e5f8bc7dfc13401b8aeb34b511`.
- El archivo Mac no se ha medido en el GPU de un PC; en el GPU de un teléfono cargó con LiteRT-LM 0.21.0, pero no hay datos de velocidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de CohereLabs para confirmar que no añaden restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/North-Micro-Vision-Instruct
- Archivo wi8: https://huggingface.co/litert-community/North-Micro-Vision-Instruct/blob/main/North-Micro-Vision-Instruct_wi8.litertlm
- Archivo Mac wi8: https://huggingface.co/litert-community/North-Micro-Vision-Instruct/blob/main/North-Micro-Vision-Instruct_wi8_mac_gpu_v0200.litertlm
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Tarjeta edge-compat con mediciones: https://github.com/john-rocky/edge-compat/blob/main/cards/north-micro-vision-instruct-wi8/CARD.md
