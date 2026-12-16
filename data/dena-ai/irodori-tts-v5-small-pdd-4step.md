# dena-ai/Irodori-TTS-v5-Small-PDD-4step

## Resumen

Irodori-TTS-v5-Small-PDD-4step es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por dena-ai, obtenido destilando el modelo base Aratako/Irodori-TTS-v5-Small mediante Parallel Decoding Distillation (PDD), una técnica descrita en el artículo arXiv:2607.26004. El modelo genera audio en solo 4 pasos de muestreo, frente a los 40 pasos del modelo original, manteniendo una precisión de lectura equivalente y una calidad perceptual (UTMOS) incluso superior, lo que reduce drásticamente el coste computacional de la inferencia.

La destilación se aplicó únicamente al bloque DiT (Diffusion Transformer); los codificadores, el predictor de duración y el códec permanecen sin cambios respecto al modelo original, por lo que acepta exactamente las mismas entradas: texto con etiquetas, audio de referencia y descripciones de voz y estilo. El modelo cuenta con aproximadamente 1.187 millones de parámetros (según los metadatos del Hub) y se distribuye en formato safetensors bajo licencia MIT, lo que facilita su integración en pipelines de producción.

Su relevancia radica en que permite síntesis de voz de alta calidad con muy pocos pasos de difusión, un factor crítico para aplicaciones en tiempo real o de alto rendimiento donde el coste por inferencia es determinante. Está orientado exclusivamente al idioma japonés y soporta tanto clonación de voz a partir de audio de referencia como diseño de voz mediante descripciones textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilación PDD; codificadores, predictor de duración y códec sin cambios respecto al modelo base |
| Parametros totales | 1.187.160.721 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Irodori-TTS, un sistema de síntesis de voz que combina un Diffusion Transformer (DiT) con codificadores de texto y audio, un predictor de duración y un códec de audio. La innovación principal de esta variante es la aplicación de Parallel Decoding Distillation (PDD), que introduce una capa de salida con una cabeza de velocidad por cada paso de muestreo (4 cabezas en esta versión) y un planificador coseno de tiempos que va del ruido (t=1) a los datos (t=0). La guía (guidance) queda destilada en los pesos, de modo que cada paso requiere una única pasada forward condicional, eliminando la necesidad de clasifier-free guidance en inferencia.

El entrenamiento siguió el procedimiento data-free descrito en el artículo (Algoritmo 3): no se utilizaron datos de voz reales como objetivo de entrenamiento, sino 40.000 ejemplos de condicionamiento construidos a partir de textos en japonés, audio de referencia y descripciones de voz y estilo. Las opciones de muestreo del modelo original (número de pasos, escalas de guía) se ignoran en esta versión destilada.

## Capacidades

- Síntesis de voz en japonés de alta calidad con solo 4 pasos de muestreo.
- Clonación de voz a partir de audio de referencia (voice cloning).
- Diseño de voz mediante descripciones textuales de voz y estilo (voice design), por ejemplo "voz masculina grave y calmada".
- Aceptación de texto con etiquetas y condicionamiento por captions de voz y estilo.
- Inferencia rápida gracias a la destilación PDD, con una única pasada forward condicional por paso.
- Compatibilidad con el runtime de Irodori-TTS (con las sustituciones de código indicadas en la model card).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Atención al cliente automatizada en japonés: el modelo puede generar respuestas habladas naturales con voces consistentes mediante clonación de referencia, y su inferencia en 4 pasos reduce la latencia en sistemas de respuesta en tiempo real.
- Audiolibros y narración de contenidos: permite sintetizar grandes volúmenes de texto japonés con una voz de referencia fija, manteniendo la similitud de hablante y una precisión de lectura (CER de 0,73 %) superior a la del modelo original.
- Diseño de voces para personajes o asistentes: mediante voice design por caption se pueden crear voces nuevas sin necesidad de grabaciones reales, útil en videojuegos, doblaje o asistentes virtuales.
- Accesibilidad y lectura de textos: conversión de documentos, noticias o contenidos web a audio en japonés con calidad perceptual alta (UTMOS 3,642), adecuada para usuarios con discapacidad visual.
- Generación de audio para prototipado rápido: al requerir solo 4 pasos, es viable integrarlo en pipelines de CI/CD o entornos de desarrollo donde se generan muchas muestras de prueba.
- Sistemas de interacción por voz en dispositivos: su bajo coste de inferencia lo hace apto para asistentes embebidos o servicios con alto volumen de peticiones donde el presupuesto de cómputo es limitado.
- Evaluación comparativa de técnicas de destilación: como referencia reproducible para investigar PDD frente a MeanFlow u otros métodos de aceleración de modelos de difusión.

## Benchmarks y rendimiento

Evaluación sobre las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition, con 5 lecturas por frase y audio de referencia para la voz. CER en porcentaje (menor es mejor); el resto de métricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 |
| MeanFlow | 4 | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 |
| PDD 4-step (este modelo) | 4 | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 |
| PDD 2-step | 2 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 |

Métricas: Sentence CER y Target CER medidas con sbintuitions/kana-whisper; Speaker similarity como similitud coseno de embeddings ECAPA; UTMOS y DNSMOS como predicciones automáticas de calidad (UTMOS22 strong y DNSMOS P.835 OVRL).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,7 GB en safetensors, por lo que se requiere al menos esa magnitud de memoria para cargar los pesos en precisión completa, y menos con cuantización (no se documentan tipos de cuantización).
- GPU recomendadas: no disponible; el ejemplo de la model card utiliza `model_device="cuda"` y `codec_device="cuda"`, lo que indica soporte para GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de pesos (aproximadamente 1.187 millones de parámetros) sugiere que podría caber en GPU de consumo de gama alta, pero no se documenta.
- Opciones de despliegue: runtime de Irodori-TTS (paquete `irodori-tts` instalado desde el repositorio GitHub en la revisión probada 671c62b078acc6477662488d12da8e5814029e45), con sustituciones de código obligatorias para la capa de salida PDD y el sampler. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la reducción de 40 a 4 pasos implica una aceleración teórica de aproximadamente 10x en el número de pasos de muestreo, pero no se publican cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS | Licencia |
|---|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (original) | 40 | 0,76 | 4,53 | 0,680 | 3,579 | 3,233 | MIT |
| Irodori-TTS-v5-Small-MF (MeanFlow) | 4 | 0,89 | 4,97 | 0,670 | 3,517 | 3,234 | MIT |
| Irodori-TTS-v5-Small-PDD-4step (este) | 4 | 0,73 | 4,57 | 0,668 | 3,642 | 3,220 | MIT |
| Irodori-TTS-v5-Small-PDD-2step | 2 | 0,79 | 4,70 | 0,660 | 3,526 | 3,207 | MIT |

Frente al original, el PDD 4-step iguala o mejora la precisión de lectura (CER 0,73 frente a 0,76) y el UTMOS (3,642 frente a 3,579), con una ligera pérdida de similitud de hablante (0,668 frente a 0,680) y un coste de 10 veces menos pasos. Frente a MeanFlow (4 pasos), el PDD 4-step obtiene mejor CER y UTMOS, con similitud de hablante ligeramente inferior. El PDD 2-step reduce aún más los pasos a 2 pero empeora ligeramente CER, similitud y UTMOS.

## Limitaciones y advertencias

- La similitud de hablante es ligeramente inferior a la del modelo original (0,668 frente a 0,680).
- La versión 2-step comete algo más de errores de lectura que el original y tiene menor similitud de hablante y UTMOS que la versión 4-step.
- El modelo está orientado exclusivamente al japonés; no se documenta soporte para otros idiomas.
- El runtime upstream de Irodori-TTS no soporta la capa de salida con una cabeza por paso ni el sampler PDD, por lo que es obligatorio sustituir `TextToLatentRFDiT` y `sample_euler_rf_cfg` antes de cargar el modelo; las opciones de muestreo del modelo original (pasos, escalas de guía) se ignoran.
- No se utilizaron datos de voz reales como objetivo de entrenamiento (procedimiento data-free), lo que puede implicar limitaciones en la cobertura de estilos y voces no representados en los ejemplos de condicionamiento.
- Riesgo de alucinación o errores de pronunciación en kanjis poco frecuentes o textos fuera del dominio del benchmark; el CER de 0,73 % indica un margen de error no nulo.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del runtime y del códec asociado.
- No se documentan tipos de cuantización ni requisitos de hardware detallados, lo que dificulta planificar despliegues en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- README en japonés: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step/blob/main/README_JA.md
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Versión 2-step: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Variante MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Artículo PDD: https://arxiv.org/abs/2607.26004
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Benchmark Joyo Kanji Yomi (Parakeet Edition): https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Modelo de transcripción kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS): https://github.com/tarepan/SpeechMOS
