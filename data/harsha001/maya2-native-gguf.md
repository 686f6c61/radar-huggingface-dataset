# Harsha001/Maya2-Native-GGUF

## Resumen

Maya2-Native-GGUF es una cuantización en formato GGUF del modelo maya-research/maya2-native, un sistema de síntesis de voz (text-to-speech) multilingüe orientado a lenguas índicas, publicado por el usuario Harsha001. El paquete está pensado para ejecutarse con ROCmFPX, un fork de llama.cpp con runtime nativo en C++ (ggml), sin dependencias de Python ni PyTorch, y funciona sobre CPU, Vulkan (incluida la iGPU AMD Strix Halo) y CUDA.

El modelo base tiene 1.812.042.752 parámetros y una arquitectura en tres piezas: un backbone tipo Qwen3 de 28 capas que predice el primer código de cada trama de audio, un decodificador de profundidad con 44 capas transformer pequeñas agrupadas en 11 grupos que predice los códigos 1 a 31, y el decodificador de audio Mimi de Kyutai que convierte los 32 códigos por trama en audio a 24 kHz. Soporta 12 idiomas (asamés, bengalí, inglés, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, tamil y telugu) y 20 voces con nombre propio.

Su relevancia práctica radica en que permite desplegar TTS multilingüe en hardware modesto, incluidos portátiles con iGPU AMD, manteniendo una fidelidad numérica muy alta respecto a la referencia en PyTorch (coseno de 0,9997 en logits del backbone con Q8_0) y una velocidad de unas 3,2 veces tiempo real en una NVIDIA GB10 con CUDA y cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3 (28 capas) + decodificador de profundidad (44 capas pequeñas en 11 grupos) + decodificador de audio Mimi (Kyutai) |
| Parametros totales | 1.812.042.752 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_0 (ROCmFP4-FAST para Strix Halo con atención y salida en 8 bits), Q4_K_M (archivos previos al 20 de noviembre) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te (12 idiomas) |
| Licencia | Apache 2.0 (modelo); decodificador Mimi bajo CC-BY 4.0; runtime ROCmFPX/llama.cpp bajo MIT |
| Formato de pesos | GGUF (backbone y mmproj separados) |

## Arquitectura y entrenamiento

El sistema sigue un esquema de generación de audio por tokens discretos. El backbone, basado en Qwen3 con 28 capas, lee el texto de entrada y predice el código 0 de cada trama de audio. Un decodificador de profundidad, compuesto por 44 capas transformer pequeñas organizadas en 11 grupos, predice los códigos 1 a 31 de la misma trama de forma condicionada al código 0. Finalmente, el códec Mimi de Kyutai transforma los 32 códigos por trama en una señal de audio a 24 kHz. El muestreo y la regla de parada replican los del motor de referencia.

La cuantización se ha validado con teacher forcing frente a la referencia en PyTorch sobre una frase de prueba en inglés de 54 tramas. Con BF16/BF16 el coseno de logits del backbone es 0,999997, el del decodificador de profundidad 0,99999 y el del audio 0,9999995, con 55 de 55 coincidencias en la elección top. Con Q8_0/Q8_0 el coseno del backbone baja a 0,9997 y las coincidencias a 54 de 55; con Q4_K_M/Q8_0 el coseno del backbone es 0,986 y las coincidencias 50 de 55, manteniendo el coseno de audio en 0,99999. Whisper transcribe palabra por palabra la salida libre de todas las cuantizaciones en inglés. En los backbones ROCmFPX añadidos el 20 de noviembre no se repitió la tabla de teacher forcing; en pruebas con Whisper small sobre CPU y semilla 1, las variantes BF16, 6 bits y 4 bits para Strix Halo se transcribieron palabra por palabra, mientras que la de 8 bits produjo un error en 2 de 37 palabras. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en 12 idiomas índicos e inglés, con selección de idioma mediante el parámetro `--tts-lang`.
- 20 voces con nombre propio seleccionables al inicio del prompt: Ahana (por defecto), Vaidehi, Malini, Charvi, Jahnavi, Anirban, Nakul, Vasant, Siddhant, Satvik, Abhay, Nivedita, Ishwari, Ritvik, Vrinda, Sreekar, Kayal, Shaunak, Akshat y Tanushree.
- Generación determinista opcional mediante semilla (`-s <seed>`), que reproduce el mismo audio en cada ejecución.
- Ejecución nativa en C++ sobre ggml, sin Python ni PyTorch, en CPU, Vulkan y CUDA.
- Soporte de cuantizaciones de 4, 6 y 8 bits, incluida una variante ROCmFP4-FAST optimizada para la iGPU AMD Strix Halo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Locución de contenidos en lenguas índicas: generación de audiolibros, noticias leídas o material formativo en hindi, tamil, telugu, bengalí y el resto de idiomas soportados, usando la voz adecuada por idioma y semilla fija para mantener consistencia entre capítulos.
- Atención al cliente con respuestas de voz: integración en sistemas de IVR o asistentes telefónicos que necesiten responder en la lengua del usuario, aprovechando las 20 voces disponibles para asignar una voz distinta a cada canal o marca.
- Accesibilidad y lectura de pantalla: conversión de texto a voz en aplicaciones de lectura para personas con discapacidad visual en regiones donde predominan lenguas índicas, ejecutándose en portátiles con iGPU AMD gracias a las variantes ROCmFP4 y Q4_0.
- Doblaje y localización de vídeo: generación de pistas de voz para vídeos cortos o tutoriales en varios idiomas, con la posibilidad de regenerar tomas idénticas mediante semilla para sincronizar con el montaje.
- Prototipado en estaciones de trabajo sin GPU dedicada: uso del backbone Q4_0 o Q6_K con decodificador de audio en Q8_0 sobre CPU o Vulkan, con un consumo de memoria que ronda los 2 a 3 GB sumando backbone y mmproj.
- Evaluación e investigación en TTS: reproducción de experimentos de síntesis con fidelidad numérica verificada frente a la referencia en PyTorch, útil para comparar cuantizaciones o estudiar el efecto del muestreo en la inteligibilidad.
- Generación de avisos y anuncios automatizados: mensajes de megafonía o notificaciones en múltiples lenguas índicas con una latencia de aproximadamente 3,2 veces tiempo real en hardware como la NVIDIA GB10 con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de fidelidad de cuantización frente a la referencia en PyTorch (coseno de logits y coincidencias top) y una medida de velocidad: unas 40 tramas por segundo en una NVIDIA GB10 con CUDA y Q4_K_M, lo que equivale a 3,2 veces tiempo real dado que el modelo produce 12,5 tramas por segundo de audio.

## Requisitos de hardware

- VRAM estimada: entre 1,3 y 1,9 GB para el backbone según cuantización (Q4_0 ROCmFP4 1,3 GB, Q6_K 1,5 GB, Q8_0 1,9 GB, BF16 3,6 GB) más 0,8 GB del mmproj en Q8_0 o 1,5 GB en BF16; en total, aproximadamente 2,1 a 3,4 GB en las configuraciones recomendadas.
- GPU recomendadas: NVIDIA GB10 (medición oficial con CUDA y Q4_K_M a 3,2 veces tiempo real); iGPU AMD Strix Halo mediante Vulkan con las variantes ROCmFPX; cualquier GPU con soporte CUDA o Vulkan.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, y también en iGPU AMD Strix Halo con las variantes ROCmFP4-FAST.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp con el binario `llama-tts`), compilado con `-DGGML_VULKAN=ON` para Vulkan o con soporte CUDA; también funciona sobre CPU.
- Latencia y throughput: unas 40 tramas por segundo en NVIDIA GB10 con CUDA y Q4_K_M (3,2 veces tiempo real); no hay cifras oficiales para Strix Halo Vulkan, que proceden de la comunidad.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la información proporcionada. Como referencia estructural, el propio paquete depende del códec Mimi de Kyutai (CC-BY 4.0) y del modelo base maya-research/maya2-native (Apache 2.0), pero no se han publicado métricas de calidad subjetiva (MOS) ni comparativas frente a alternativas como XTTS, Bark o modelos TTS índicos de otros proveedores.

## Limitaciones y advertencias

- La salida es muestreada: dos ejecuciones con el mismo archivo pueden producir audios distintos si no se fija la semilla con `-s`.
- En la variante ROCmFPX de 8 bits se observó un error de transcripción en 2 de 37 palabras en inglés con Whisper small; no se ha repetido la validación por teacher forcing para los archivos ROCmFPX.
- Los backbones ROCmFPX (Q8_0, Q6_K y Q4_0 ROCmFP4) requieren el fork ROCmFPX de llama.cpp, no el llama.cpp estándar, por sus escalas por tensor.
- La licencia Apache 2.0 del modelo convive con la CC-BY 4.0 del decodificador Mimi de Kyutai, que exige atribución; conviene revisar ambas antes de un uso comercial.
- No hay información sobre sesgos, cobertura de acentos o variedades dialectales dentro de cada idioma, ni sobre el dataset de entrenamiento.
- No se documentan límites de longitud de texto de entrada ni de duración máxima de audio generado.
- El rendimiento en Strix Halo Vulkan no está medido oficialmente; las cifras proceden de la comunidad.
- El repositorio incluye una nota promocional sobre otro modelo (DeepSeek-V4.1-Flash-1214) sin relación con esta ficha; no debe interpretarse como parte de las especificaciones de Maya2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Maya2-Native-GGUF
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Decodificador de audio Mimi: https://huggingface.co/kyutai/mimi
