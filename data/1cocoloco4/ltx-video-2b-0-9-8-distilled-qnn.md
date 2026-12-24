# 1CocoLoco4/LTX-Video-2B-0.9.8-distilled-QNN

## Resumen

LTX-Video 2B 0.9.8 distilled en formato QNN es una conversión del modelo de generación de vídeo LTX-Video 2B de Lightricks (versión destilada 0.9.8) a binarios de contexto QNN para la NPU Hexagon de Qualcomm. El objetivo es ejecutar generación de vídeo texto-a-vídeo e imagen-a-vídeo íntegramente en dispositivos Android con chip Snapdragon, sin depender de la nube ni de GPUs de escritorio. La conversión la mantiene el usuario 1CocoLoco4 y está pensada como artefacto de descarga para la aplicación LLM Hub.

El modelo subyacente tiene unos 2.000 millones de parámetros en un transformer de difusión, con un VAE decodificador condicionado por timestep (versión 0.9.5) y un codificador de texto T5-XXL que en este despliegue se ejecuta en la CPU. La versión destilada reduce la generación a 8 pasos de denoising. En un Snapdragon 8 Elite se generan 25 fotogramas a 768x512 en torno a 26 segundos, todo en el dispositivo.

Su relevancia actual radica en que demuestra la viabilidad de la generación de vídeo local en móviles de gama alta: los grafos se compilan con formas fijas para cada familia de NPU Hexagon (v69, v73, v75, v79, v81, v85), lo que obliga a distribuir builds específicos por chip. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo describe como material de descarga para su propia aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (LTX-Video 2B, versión destilada 0.9.8) compilado a grafos QNN para NPU Qualcomm Hexagon |
| Parametros totales | Aproximadamente 2.000 millones (según denominación "2B" del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de difusión vídeo con ventana fija de 25 o 121 fotogramas; codificador de texto T5-XXL externo) |
| Tipos de cuantizacion | Builds FP16 para HTP con FP16 y 8 MB de VTCM; `v73-int/` con pesos INT8 y activaciones INT16 sobre grafos compilados para 4 MB de VTCM |
| Idiomas soportados | No disponible (texto de prompt procesado por T5-XXL) |
| Licencia | LTX-Video Open Weights License 0.x (licencia `other`) |
| Formato de pesos | Binarios de contexto QNN (`ltxv_chunk0.bin` a `ltxv_chunk3.bin`, `ltxv_vae_<W>x<H>x<F>.bin`) más `ltxv_qnn_stub.safetensors` solo con tensores de forma |

## Arquitectura y entrenamiento

El modelo base es LTX-Video de Lightricks, un transformer de difusión de unos 2.000 millones de parámetros para generar vídeo a partir de texto o de una imagen inicial. En esta distribución, los 28 bloques del transformer se reparten en cuatro binarios de contexto QNN: el chunk 0 incluye las proyecciones de patchify, caption y timestep, y el chunk 3 incluye la cabeza de salida. El decodificador VAE empleado es el de la versión 0.9.5, condicionado por timestep (decode timestep 0,05). El archivo `ltxv_qnn_stub.safetensors` aporta únicamente los tensores de forma que necesita stable-diffusion.cpp para detectar la arquitectura; los pesos reales residen en los binarios de contexto.

Los grafos tienen formas fijas, por lo que cada build produce exactamente la resolución y el número de fotogramas indicados en la tabla de carpetas. Las NPU de Snapdragon 8 Gen 1 y 8 Gen 2 no disponen de espacio de direcciones suficiente para 768x512; en el 8 Gen 1, además, los cuatro chunks del transformer no caben simultáneamente y el runner mantiene dos cargados mientras transmite los otros dos en cada paso. Los builds FP16 requieren un HTP con FP16 y 8 MB de VTCM; la variante `v73-int/` está pensada para HTP v73 sin FP16, con todos los operadores en entero (INT8 en pesos, INT16 en activaciones) y grafos compilados para 4 MB de VTCM. Según el autor, su salida del transformer es equivalente al build FP16 (1,08 % frente a 1,11 % de error por chunk contra FP32), aunque solo se ha probado de extremo a extremo en una NPU v73 (Snapdragon 8 Gen 2). Los chips 7 Gen 1 y 6 Gen 1, con 2 MB de VTCM, no tienen build.

El proceso de destilado del modelo original no se detalla en la información disponible (número de pasos de entrenamiento, composición del dataset o si hubo RLHF/DPO). La información disponible confirma que la versión destilada permite generar con 8 pasos de denoising. El codificador de texto T5-XXL y el codificador VAE para imagen-a-vídeo se ejecutan en la CPU y proceden de `calcuis/ltxv-gguf` (`t5xxl_fp16-q4_0.gguf` y `ltxv_0.9.5_vae_fp16.safetensors`).

## Capacidades

- Generación de vídeo texto-a-vídeo con prompts descriptivos, en clips de 25 fotogramas a 768x512 (chips v75, v79, v81 y v85) o 512x320 (chips v69 y v73).
- Generación de vídeo imagen-a-vídeo: el codificador VAE de imagen se ejecuta en la NPU en menos de medio segundo según el autor.
- Clips largos de 5 segundos: 121 fotogramas a 512x320 mediante decodificación por ventanas con el decodificador de 25 fotogramas, disponible en v79, v75 y v73.
- Denoising destilado en 8 pasos, lo que hace viable la inferencia en NPU móvil en decenas de segundos.
- Ejecución íntegra en el dispositivo en Android sobre NPU Hexagon, sin servicio en la nube.
- Integración con stable-diffusion.cpp y con la aplicación LLM Hub mediante los archivos stub y los binarios QNN.
- Capacidad de streaming de chunks del transformer por limitaciones de memoria en chips como el 8 Gen 1 y en clips largos.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni otros idiomas distintos del procesado por el T5-XXL.

## Casos de uso

- Generación de clips cortos en móvil sin conexión: la aplicación tarda unos 26 s en un Snapdragon 8 Elite para un clip de 25 fotogramas a 768x512, por lo que resulta adecuada para creadores que necesitan prototipos de vídeo en el propio dispositivo sin subir contenido a servicios externos.
- Demostraciones y demos en dispositivos Android: los binarios QNN permiten mostrar generación de vídeo en un teléfono de gama alta, en ferias o pruebas de producto, sin infraestructura adicional.
- Edición rápida de previsualizaciones: el modo imagen-a-vídeo (codificación de imagen en menos de 0,5 s) sirve para animar capturas o fotos del carrete en clips de 1-5 s como recurso editorial.
- Experimentación en investigación sobre compresión y cuantización en NPU: las variantes FP16 e INT8/INT16 con métricas de error por chunk facilitan comparar precisiones de cuantización sobre el mismo modelo.
- Integración en aplicaciones de mensajería o redes sociales: el pipeline text-to-video puede incrustarse en apps que quieran ofrecer generación de clips cortos localmente, reduciendo la latencia y el coste de servidor.
- Evaluación de despliegues QNN en flota de dispositivos: la tabla de builds por familia de chip (v69, v73, v75, v79, v81, v85) permite planificar qué gama de móviles soportará cada resolución y número de fotogramas.
- Benchmarking de NPU móvil: los tiempos medidos por dispositivo (25,9 s en 8 Elite, 39,8 s en 8 Gen 3, 51,5 s en 8 Gen 1 para 25 fotogramas a 512x320 o 768x512 según el caso) convierten el modelo en una referencia práctica para medir rendimiento de IA en el silicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica tiempos de inferencia medidos por dispositivo:

| Dispositivo | Chip | Salida | Tiempo total | Text encoder (CPU) | 8 pasos denoising (NPU) | VAE decode (NPU) |
|---|---|---|---|---|---|---|
| Teléfono Snapdragon 8 Elite Extreme Gen 6 | 8 Elite Extreme Gen 6 | 768x512x25 | 27,8 s | – | – | – |
| Galaxy Z Fold8 Ultra | 8 Elite Gen 5 | 768x512x25 | 26 s | – | – | – |
| Teléfono Snapdragon 8 Elite | 8 Elite | 768x512x25 | 25,9 s | 6,1 s | 15,2 s | 4,4 s |
| Teléfono Snapdragon 8 Elite | 8 Elite | 512x320x25 | 12,2 s | – | – | – |
| Teléfono Snapdragon 8 Gen 3 | 8 Gen 3 | 768x512x25 | 39,8 s | 10,3 s | 22,7 s | 6,7 s |
| Galaxy Tab S9+ | 8 Gen 2 | 512x320x25 | 36 s | 22,9 s | 9,2 s | 4,1 s |
| Galaxy Tab S8 Ultra | 8 Gen 1 | 512x320x25 | 51,5 s | 24,6 s | 21,6 s | 4,8 s |
| motorola razr plus 2024 (`v73-int`) | 8s Gen 3 | 512x320x25 | 41 s | – | – | 12,5 s |

Clips de 5 s (512x320, 121 fotogramas), medidos en LLM Hub sobre BrowserStack: Galaxy S25 Ultra (8 Elite) 72 s (text encoder 12 s, 8 pasos 45 s incluyendo recarga de chunks, decodificación NPU por ventanas 11 s); Galaxy S25 (8 Elite) 83 s; Galaxy S24 Ultra (8 Gen 3) 2,5 min (8 pasos 117 s, decodificación NPU por ventanas 14 s); Galaxy Tab S9+ (8 Gen 2) 3 min (text encoder 14 s, 8 pasos 143 s con chunks transmitidos en cada paso, decodificación NPU por ventanas 18 s).

Re-medición el 2026-11-30 con el runtime QAIRT 2.52: Galaxy S25 Ultra (8 Elite) 768x512x25 en 46 s y Galaxy S24 Ultra (8 Gen 3) 768x512x25 en 72 s, ambos con decodificador en NPU. En el 8 Elite Gen 5 (Galaxy S26 Ultra, Z Fold8 Ultra) el decodificador v81 falla en la NPU con el runtime 2.52 y la aplicación decodifica en CPU (unos 12 minutos por clip), mientras el transformer sigue ejecutándose en la NPU.

## Requisitos de hardware

- El despliegue no está pensado para GPU discreta: los artefactos son binarios QNN para NPU Hexagon de Qualcomm, y el runtime es Android sobre chips Snapdragon.
- VRAM equivalente: no disponible; la NPU Hexagon impone límites de memoria y VTCM (8 MB en builds FP16, 4 MB en `v73-int/`, 2 MB en 7 Gen 1 y 6 Gen 1 sin build).
- Chips soportados: Snapdragon 8 Gen 1 y 8+ Gen 1 (v69, salida 512x320x25); 8 Gen 2 (v73, 512x320x25); 8 Gen 3 (v75, 768x512x25); 8 Elite (v79, 768x512x25); 8 Elite Gen 5 (v81, 768x512x25); 8 Elite Gen 6 y 8 Elite Extreme Gen 6 (v85, 768x512x25); 8s Gen 4, 8s Gen 3, 7+ Gen 3 y 7 Gen 4 mediante `v73-int/` (512x320x25).
- Memoria de dispositivo: los clips de 121 fotogramas requieren liberar los chunks del transformer para el codificador de texto y recargarlos después; en un motorola razr plus 2024 de 12 GB Android mató la aplicación con ambos en memoria.
- Decodificación: el decodificador VAE puede ejecutarse en NPU (por ventanas en clips de 121 fotogramas) o en CPU; con el runtime QAIRT 2.52 el decodificador v81 falla en NPU en 8 Elite Gen 5.
- Modelos auxiliares obligatorios en CPU: `t5xxl_fp16-q4_0.gguf` (codificador de texto T5-XXL) y `ltxv_0.9.5_vae_fp16.safetensors` (codificador VAE de imagen), ambos de `calcuis/ltxv-gguf`.
- Opciones de despliegue: aplicación LLM Hub (Android) y stable-diffusion.cpp; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 12,2 s (512x320x25 en 8 Elite) y 51,5 s (512x320x25 en 8 Gen 1) para 25 fotogramas; entre 72 s y 3 min para 121 fotogramas según el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LTX-Video 2B 0.9.8 distilled QNN (este) | ~2 B (transformer) | Salida fija 25 o 121 fotogramas, 768x512 o 512x320 según chip | LTX-Video Open Weights 0.x | Hugging Face (repo de terceros, 0 descargas) | Solo NPU Hexagon en Android |
| Lightricks/LTX-Video (modelo base) | ~2 B | Resoluciones y fotogramas configurables | LTX-Video Open Weights 0.x | Hugging Face, modelo oficial | Requiere GPU para ejecución práctica; no compilado a QNN |
| calcuis/ltxv-gguf | Derivado del base | Según build GGUF | Según licencia base | Hugging Face | Aporta codificador T5-XXL en GGUF y VAE safetensors consumidos por este despliegue |
| stable-diffusion.cpp | No aplica (runtime) | No aplica | No disponible | GitHub | Runtime que detecta el stub safetensors y carga los binarios QNN |

No se dispone de datos de rendimiento de calidad comparables entre el modelo base y esta conversión más allá de los tiempos de inferencia; no hay resultados de benchmarks publicados para establecer comparación cuantitativa.

## Limitaciones y advertencias

- La licencia LTX-Video Open Weights 0.x es `other` no estándar: conviene revisar sus términos antes de cualquier uso comercial, en especial la redistribución de los binarios derivados.
- Repositorio de terceros (1CocoLoco4) con 0 descargas y 0 likes: no es el repositorio oficial de Lightricks y su mantenimiento futuro no está garantizado. La model card enlaza a un repositorio distinto (timmyboy26) para la licencia y las muestras.
- Resoluciones y número de fotogramas fijos: los grafos QNN tienen formas estáticas, por lo que no se pueden pedir salidas arbitrarias; cada chip solo produce la resolución y longitud listadas en su carpeta.
- Compatibilidad muy restringida a Snapdragon: no funciona en GPUs, Apple Silicon ni otros SoCs; los chips 7 Gen 1 y 6 Gen 1 no tienen build.
- El build `v73-int/` no ha sido probado de extremo a extremo en los cuatro chips a los que se destina (8s Gen 4, 8s Gen 3, 7+ Gen 3, 7 Gen 4); solo en 8 Gen 2.
- Decodificador v81 inestable bajo QAIRT 2.52 en 8 Elite Gen 5: falla en NPU y cae a CPU con unos 12 minutos por clip.
- Gestión de memoria sensible: los clips de 5 s y los dispositivos con 12 GB de RAM pueden matar la aplicación si se cargan transformer y codificador de texto simultáneamente.
- El codificador de texto T5-XXL y el codificador VAE de imagen se ejecutan en CPU, lo que supone una parte notable del tiempo total (hasta 24,6 s en 8 Gen 1).
- No se documentan sesgos del modelo base ni evaluación de calidad de las muestras más allá de los clips de demostración subidos por el autor.
- Riesgo de alucinación visual inherente a los modelos de difusión: no se ofrecen métricas de fidelidad prompt-vídeo.
- No se indican idiomas soportados; el comportamiento multilingüe depende del T5-XXL y no está verificado en este despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1CocoLoco4/LTX-Video-2B-0.9.8-distilled-QNN
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/blob/main/LICENSE.txt
- Aplicación LLM Hub: https://github.com/timmyy123/LLM-Hub
- Modelos auxiliares GGUF y VAE: https://huggingface.co/calcuis/ltxv-gguf
- Repositorio de referencia de muestras: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN
- Muestra de vídeo 768x512: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_city_768x512.mp4
- Muestra de vídeo 512x320: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_puppy_512x320.mp4
