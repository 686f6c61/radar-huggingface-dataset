# Mk2Oracle/Kokoro-82M-GSQ-RCO

## Resumen

Kokoro-82M-GSQ-RCO es una versión cuantizada del modelo de síntesis de voz Kokoro-82M de Hexgrad, publicada por el usuario Mk2Oracle. El modelo base es un TTS ligero de 82 millones de parámetros que se ha convertido en una referencia en el ecosistema open source por su relación calidad/tamaño. Esta variante aplica una cuantización propia denominada GSQ-RCO (presumiblemente Grouped Scalar Quantization con reconstrucción de coeficientes), que reduce el peso del checkpoint original de 327,2 MB en FP32 a archivos empaquetados de entre 18,9 MB y 39,2 MB según el número de bits por peso.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible comprimir un modelo TTS de 82M hasta ~3,75 bits por peso manteniendo una transcripción fiel en una muestra de prueba, lo que abarata el almacenamiento y la distribución. Por otro, evidencia los límites de la cuantización agresiva: por debajo de 3,00 bpw aparecen errores de pronunciación y ritmo medibles en la transcripción automática.

El autor solo soporta oficialmente el checkpoint de 3,75 bpw. Los cuatro checkpoints inferiores (3,00, 2,25, 2,00 y 1,75 bpw) se incluyen como experimentos para escucha comparativa y se declaran no aptos para uso regular. El modelo es monoidioma (inglés) y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (modelo base Kokoro-82M, estilo StyleTTS2 con decoder basado en ISTFTNet; no confirmado en la model card) |
| Parametros totales | 82 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no LLM) |
| Tipos de cuantizacion | GSQ-RCO a 3,75 bpw (soportado), 3,00, 2,25, 2,00 y 1,75 bpw (experimentales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PTH empaquetado (PyTorch), con recetas de desempaquetado a PTH estándar; se menciona la dependencia `gguf==0.19.0` en el entorno de ejecución |
| Tamano del repo | 0,1 GB |
| Tamano del checkpoint soportado | 39,2 MB (3,75 bpw); original FP32: 327,2 MB |
| Bits por peso efectivos | 3,749997 sobre pesos elegibles; 3,807695 sobre el payload completo |
| Voces incluidas | `af_heart`, `am_michael` (presets) |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una cuantización post-entrenamiento del checkpoint Kokoro v1.0 en la revisión `f3ff357`. El autor no documenta en la model card la arquitectura interna del modelo base ni los datos de entrenamiento originales; lo que sí detalla es el proceso de compresión. Los pesos se agrupan y cuantizan con un esquema GSQ-RCO que empaqueta los valores en archivos PTH con una estructura propia. Al desempaquetar con `recipes/kokoro_pth.py unpack`, se reconstruye la estructura PTH original de Kokoro y se expanden los pesos a sus dtypes nativos, de modo que la inferencia se ejecuta con el runtime estándar de Kokoro y sus kernels habituales de CPU o GPU.

La innovación técnica reseñable es el propio formato de empaquetado: cada checkpoint incluye un recibo JSON con el recuento real de bytes y el SHA-256, y el autor publica las mediciones de bits por peso tanto sobre pesos elegibles como sobre el payload completo. La model card aporta además artefactos de evaluación reproducibles (transcripciones automáticas y mediciones de render) para una misma muestra de texto y la voz Heart, lo que permite comparar la degradación entre niveles de cuantización. No se documentan pasos de RLHF, DPO ni ajuste fino adicional sobre el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Presets de voz incluidos: `af_heart` (femenina) y `am_michael` (masculina), con archivos `voices/af_heart.pt` en el paquete.
- Generación de audio WAV mediante el script `preview.py` incluido en el repositorio.
- Desempaquetado reversible a la estructura PTH original de Kokoro para su uso con el runtime estándar (`kokoro==0.9.4`).
- Cinco niveles de compresión seleccionables (3,75 bpw soportado; 3,00, 2,25, 2,00 y 1,75 bpw experimentales).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Síntesis de voz en local para aplicaciones de escritorio: el checkpoint de 3,75 bpw ocupa 39,2 MB y, tras desempaquetar, se ejecuta con el runtime Kokoro estándar en CPU, lo que permite integrar TTS en equipos sin GPU dedicada.
- Distribución de paquetes con restricciones de tamaño: al reducir el peso de 327,2 MB a 39,2 MB, el modelo cabe en imágenes de contenedor ligeras, aplicaciones móviles o actualizaciones OTA con ancho de banda limitado.
- Generación de audiolibros y locuciones en inglés: las voces `af_heart` y `am_michael` permiten narrar pasajes largos; conviene validar la pronunciación con la muestra de referencia incluida antes de producción.
- Pruebas de concepto y demos interactivas: el script `preview.py` y los samples WAV del repositorio permiten evaluar la calidad subjetiva sin montar un pipeline completo.
- Investigación sobre cuantización de modelos TTS: los cinco checkpoints con sus recibos SHA-256, transcripciones y mediciones de render constituyen un conjunto reproducible para estudiar la degradación de calidad frente a bits por peso.
- Comparación A/B de calidad de voz: el repositorio incluye el clip `stock-af_heart.wav` como referencia y clips por nivel de bits, lo que facilita evaluaciones de escucha ciega internas.
- Integración en pipelines de accesibilidad: lectura de texto a voz en inglés para lectores de pantalla o asistentes domésticos, con la salvedad de que solo se soporta el nivel de 3,75 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, WER sobre corpus completos, MMLU, etc.) en la información disponible. La model card aporta únicamente mediciones cualitativas y de transcripción automática sobre una sola muestra de texto y una sola voz (Heart):

| Nivel (bpw) | Tamano empaquetado | Ediciones de palabra en transcripcion | Duracion del clip | Estado |
|---|---:|---:|---:|---|
| 3,75 | 39,2 MB | 0 | 29,85 s | Soportado |
| 3,00 | 31,7 MB | 2 | 34,40 s | Experimental |
| 2,25 | 24,0 MB | 4 | 33,80 s | Experimental |
| 2,00 | 21,5 MB | no indicado | 33,55 s | Experimental |
| 1,75 | 18,9 MB | 22 | 27,85 s | Experimental |

El autor advierte que estas observaciones provienen de un único pasaje y una única voz, y que una transcripción legible en un clip no garantiza pronunciación, ritmo ni calidad de voz consistentes. No se comparan resultados con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo base Kokoro-82M es conocido por ejecutarse en CPU, pero este dato no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles. El autor indica que, tras desempaquetar, la inferencia usa "la memoria y los kernels habituales de CPU o GPU" del runtime estándar de Kokoro, sin especificar modelos concretos.
- ¿Cabe en GPU de consumo? El tamaño del checkpoint (39,2 MB) sugiere que sí, pero no se aportan requisitos de VRAM ni modelos concretos (RTX 4090, etc.) en la documentación.
- Opciones de despliegue: runtime Kokoro (`kokoro==0.9.4`) con PyTorch, NumPy, SoundFile y spaCy (`en_core_web_sm`). Se menciona la dependencia `gguf==0.19.0` en el entorno de ejecución, aunque el formato de pesos es PTH. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles. Solo se publican duraciones de los clips de muestra (entre 27,85 s y 34,40 s para el mismo pasaje), que reflejan la duración del audio generado, no el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Kokoro-82M-GSQ-RCO (esta ficha) | 82M | no aplica | en | Apache 2.0 | PTH empaquetado (3,75 bpw soportado) | Cuantización post-entrenamiento; solo inglés; checkpoint de 39,2 MB |
| hexgrad/Kokoro-82M (base) | 82M | no aplica | en (multilingüe en variantes) | Apache 2.0 | PTH / safetensors | Referencia de calidad; checkpoint FP32 de 327,2 MB |
| Piper (variantes ligeras) | variable (decenas de M) | no aplica | múltiples | MIT / otras | ONNX | Orientado a CPU y dispositivos embebidos; ecosistema distinto |
| Coqui TTS (modelos ligeros) | variable | no aplica | múltiples | MPL 2.0 / otras | PyTorch | Framework generalista; no directamente comparable en tamaño |

La comparación con Piper y Coqui TTS es orientativa: no se dispone de datos de rendimiento comparables en la información proporcionada. La única comparación directa posible es con el modelo base Kokoro-82M, del que esta publicación es una cuantización.

## Limitaciones y advertencias

- Solo inglés: no se declaran capacidades multilingües; usar el modelo con texto en otros idiomas producirá resultados no validados.
- Solo el checkpoint de 3,75 bpw está soportado. Los niveles de 3,00, 2,25, 2,00 y 1,75 bpw se declaran explícitamente no aptos para uso regular; a 1,75 bpw la transcripción automática registró 22 ediciones de palabra en un solo pasaje.
- La evaluación de calidad se basa en una única muestra de texto y una única voz (Heart); no hay evidencia de consistencia en pronunciación, ritmo o calidad de voz en otros pasajes o voces.
- Riesgo de alucinación en el sentido de pronunciación incorrecta, omisión o inserción de palabras, especialmente en los niveles de cuantización bajos.
- El proceso de desempaquetado debe ejecutarse antes de la inferencia con el runtime estándar; usar los archivos empaquetados directamente con Kokoro no está soportado.
- Dependencias específicas y versionadas (`kokoro==0.9.4`, `gguf==0.19.0`, `en_core_web_sm`); cambios de versión en el runtime pueden romper la compatibilidad.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; no obstante, el autor no ofrece garantías sobre la calidad de los checkpoints experimentales en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- No se documentan sesgos de género, acento o prosodia más allá de las dos voces incluidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Revisión del modelo base usada: https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987
- Checkpoint soportado (3,75 bpw): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/supported/kokoro-82m-gsq-rco-3p75.pth
- Muestra de audio Heart (3,75 bpw): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/samples/heart-3p75.wav
- Muestra de audio Michael (3,75 bpw): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/samples/michael-3p75.wav
- Clip de referencia del modelo base: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/samples/stock-af_heart.wav
- Transcripciones de evaluación: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/samples/transcription.json
- Mediciones de render: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/resolve/main/samples/renders.json
- Recetas de desempaquetado PTH: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/blob/main/recipes/kokoro-pth.md
- Licencia: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/blob/main/LICENSE
- Avisos legales: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO/blob/main/NOTICE
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
