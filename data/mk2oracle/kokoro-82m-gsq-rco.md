# Mk2Oracle/Kokoro-82M-GSQ-RCO

## Resumen

Kokoro-82M-GSQ-RCO es una cuantización experimental del modelo de síntesis de voz hexgrad/Kokoro-82M (v1.0), publicada por el usuario Mk2Oracle en Hugging Face. El objetivo del autor es reducir el consumo de VRAM en inferencia manteniendo la calidad de audio del modelo original, mediante una técnica propia denominada GSQ (cuantización a bloques GGML K-quant) que mantiene los pesos comprimidos en la GPU y los expande capa a capa durante la ejecución. El repositorio se publicó originalmente como Kokoro-82M-GSQ-RCO y fue reconstruido después al detectar el autor que la calibración inicial no se había aplicado correctamente.

El modelo base, Kokoro-82M, es un sistema text-to-speech de 82 millones de parámetros con arquitectura StyleTTS2 e ISTFTNet, muy popular por su relación calidad/tamaño. Esta variante cuantizada reduce el peso de los pesos en GPU de 541 MB a entre 37 y 51 MB, y el consumo total de VRAM de 1.400 MB a 860-880 MB, con descargas de entre 28,8 y 44,1 MB frente a los 327 MB del original. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (K-quants GGML aplicados a un modelo TTS en safetensors, con expansión por capas en GPU); por otro, advierte de que se trata de un experimento sin benchmarks formales de calidad publicados, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decoder ISTFTNet (modelo base Kokoro-82M) |
| Parametros totales | 81.763.410 (~82 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por chunks; el autor indica que la memoria de trabajo no crece con la longitud del texto) |
| Tipos de cuantizacion | GSQ a bloques GGML K-quant en seis niveles: 4.25, 3.75, 3.50, 3.25, 3.00 y 2.75 BPW objetivo (BPW efectivo 4.32, 3.82, 3.57, 3.32, 3.07 y 2.82) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un fichero por nivel de cuantizacion) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint hexgrad/Kokoro-82M v1.0, que emplea la arquitectura StyleTTS2 con un decoder ISTFTNet para la generación de forma de onda. No se ha reentrenado nada: los pesos originales se han cuantizado a bloques GGML K-quant mediante el procedimiento GSQ del autor, que los mantiene comprimidos en memoria de GPU y expande una capa cada vez durante la inferencia. Según la model card, la primera publicación no aplicó correctamente ni RCO ni GSQ; la versión actual elimina RCO (el autor argumenta que Kokoro es lo bastante pequeño para asignar bits exactos sin él) y reconstruye todos los ficheros con GSQ calibrado.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se recogen en la información proporcionada. Tampoco se documenta en esta ficha ninguna innovación de decodificación más allá de la propia técnica de cuantización con expansión por capas. Cada fichero cuantizado incluye un recibo JSON con su SHA-256 en el directorio `safetensors/`, lo que facilita la verificación de integridad.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano, con voces predefinidas como `af_heart` (femenina) y `am_michael` (masculina).
- Generación de audio de pasajes largos: el autor demuestra la síntesis de un texto de 3,5 minutos con timing natural, procesado por chunks.
- Control de memoria: los pesos permanecen comprimidos en GPU y se expanden capa a capa, lo que permite ejecutar el modelo con menos VRAM que la versión FP32.
- Seis niveles de cuantización seleccionables según el compromiso calidad/tamaño deseado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio de entrada ni modo thinking; es exclusivamente un modelo TTS.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Síntesis de voz en GPUs de consumo: con 860-880 MB de VRAM total en cualquier nivel de cuantización, el modelo cabe en tarjetas modestas y en portátiles, lo que permite prototipar TTS local sin GPU de datacenter.
- Lectura de artículos o documentos largos: el autor valida la síntesis de un pasaje de 3,5 minutos con memoria de trabajo constante, adecuado para convertir textos extensos en audio por chunks.
- Empaquetado en aplicaciones de escritorio o edge: los ficheros de 28,8-44,1 MB frente a 327 MB del original reducen el tamaño del bundle, útil para distribuir un motor TTS dentro de una app.
- Generación de audiolibros o pódcasts con voces fijas: las voces `af_heart` y `am_michael` permiten narración consistente; conviene validar la calidad subjetiva en el nivel 3.75 o 4.25, que el autor marca como recomendados.
- Asistentes de accesibilidad y lectores de pantalla: la baja huella de VRAM y la licencia Apache 2.0 facilitan integrarlo en herramientas de lectura sin coste de licencia.
- Pruebas de integración en pipelines TTS existentes: al mantener la interfaz de Kokoro (dependencia `kokoro==0.9.4`), se puede sustituir el checkpoint original por uno cuantizado para medir ahorro de memoria sin cambiar el código de aplicación.
- Investigación sobre cuantización: sirve como caso de estudio reproducible de K-quants GGML aplicados a un modelo TTS con expansión por capas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, similitud de hablante) en la información disponible. El autor solo aporta muestras de audio por nivel y mediciones de VRAM y tamaño de fichero:

| Metrica | Original FP32 | GSQ (cualquier nivel) |
|---|---|---|
| VRAM total (pasaje de 3 min, RTX 5080 Laptop) | 1.400 MB | 860-880 MB |
| Pesos del modelo en GPU | 541 MB | 37-51 MB |
| Contexto CUDA | 250 MB | 250 MB |
| Memoria de trabajo durante la síntesis | 460 MB | 460 MB |
| Tamano de descarga | 327 MB | 28,8-44,1 MB |

No se dispone de datos de latencia ni de throughput (RTF) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 860-880 MB en total para cualquier nivel de cuantización, medido en una RTX 5080 Laptop GPU sintetizando un pasaje de 3 minutos. De ellos, solo 37-51 MB corresponden a pesos.
- El ahorro proviene casi por completo de los pesos; el contexto CUDA (250 MB) y la memoria de trabajo (460 MB) son constantes e independientes del nivel elegido.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre. El autor midió en una RTX 5080 Laptop; por las cifras, cabe en GPUs de consumo de gama media y baja y en portátiles.
- Cabe en GPU de consumo: sí, con margen amplio según las mediciones del autor.
- Opciones de despliegue: el autor documenta uso con PyTorch, `safetensors`, `kokoro==0.9.4`, `numpy` y `soundfile`, más spaCy (`en_core_web_sm`) para el procesado de texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GSQ-RCO (esta ficha) | ~82 M | no disponible | en | Apache 2.0 | safetensors cuantizado, 28,8-44,1 MB |
| hexgrad/Kokoro-82M (base) | ~82 M | no disponible | en (y variantes multilingües en otros checkpoints) | Apache 2.0 | safetensors FP32, 327 MB |
| Alternativas TTS de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos TTS comparables (parámetros, contexto, rendimiento o licencia) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y no publica métricas objetivas de calidad de audio por nivel de cuantización; las muestras son la única referencia.
- Historial de errores: la primera publicación no aplicó correctamente RCO ni GSQ; si se descargaron los ficheros antiguos, deben sustituirse por los actuales.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de artefactos de audio en los niveles más bajos (2.75 y 3.00 BPW): el autor no cuantifica la degradación, por lo que conviene validar subjetivamente antes de usar en producción.
- El ahorro de VRAM es limitado en la práctica (de 1.400 a ~870 MB) porque el contexto CUDA y la memoria de trabajo dominan el consumo; los niveles bajos solo reducen el tamaño de descarga.
- Sin benchmarks publicados de MOS, WER ni similitud de hablante; no se puede afirmar equivalencia con el original sin evaluación propia.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base hexgrad/Kokoro-82M.
- Dependencia de una versión concreta de la librería `kokoro` (0.9.4) y de spaCy con `en_core_web_sm`; cambios de versión pueden romper la carga de los pesos cuantizados.
- No se documentan sesgos del modelo base en la información proporcionada; al ser un TTS, los riesgos principales son de uso indebido (suplantación de voz) y de calidad del audio generado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ-RCO
- Repositorio reconstruido (referenciado en la model card): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Directorio de ficheros cuantizados con recibos SHA-256: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/tree/main/safetensors
- Muestras de audio y texto del pasaje largo: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/tree/main/samples
