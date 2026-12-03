# Aditya02/chiraiya-grpo

## Resumen

Chiraiya es un sistema de reconocimiento automático del habla (ASR) en hindi que combina un codificador acústico convolucional preentrenado con un modelo de lenguaje pequeño, siguiendo el paradigma SLAM-ASR. Lo desarrolla Aditya02 (Aditya Kulshrestha) y toma como base el codificador IndicConformer de AI4Bharat y el LLM Nandi-Mini-150M-Instruct de FrontiersMind. La variante `chiraiya-grpo` es el checkpoint final tras un post-entrenamiento con GRPO optimizado directamente contra la tasa de error de palabras (WER).

El modelo resuelve la transcripción de audio en hindi a texto en escritura devanagari. Con aproximadamente 764-789 millones de parámetros, es un sistema compacto pensado para despliegues con recursos limitados, en contraste con los grandes modelos ASR multimodales. La arquitectura procesa audio a 16 kHz, extrae características log-mel y las proyecta al espacio de un LLM de 150M de parámetros que genera la transcripción.

Su relevancia actual radica en el uso de aprendizaje por refuerzo (GRPO) con una recompensa basada en WER para afinar el reconocimiento hacia la ortografía estándar del hindi escrito. El resultado es una mejora notable en habla leída y en dominios como Kathbath (WER del 15,30% al 11,94%), a costa de un ligero empeoramiento en habla espontánea con convenciones ortográficas coloquiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + proyector MLP + LLM decoder (estilo SLAM-ASR) |
| Parametros totales | 789.200.832 (según safetensors); ~764M según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana acústica limitada por clips de 1 a 30 s) |
| Tipos de cuantizacion | No disponible (pesos exportados en bfloat16) |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El sistema encadena tres componentes. El codificador es el encoder de IndicConformer de AI4Bharat, reimplementado en PyTorch puro y afinado completamente: 24 capas, dimensión 1024 y salida a 12,5 Hz, con 608M de parámetros. Un proyector apila dos frames del codificador (6,25 Hz de entrada al LLM) y aplica Linear-GELU-Linear hasta la anchura 832 del LLM, con 2,4M de parámetros. El decodificador es Nandi-Mini-150M-Instruct (embeddings factorizados, 832 ocultos), adaptado con LoRA (r=32, alpha=64 sobre todas las proyecciones de atención y MLP) y fusionado en los pesos, con 153M de parámetros.

El entrenamiento se realizó en tres etapas. Primero, SFT supervisado sobre IndicVoices hindi (355.222 clips, ~760 h tras filtrar por duración 1-30 s, SNR mínimo de 15 dB y normalización NFC), con 2 épocas y batch 128 en bf16. Después, SFT continuado sobre el subconjunto transcrito de Vaani (633.648 clips, ~958 h, SNR mínimo de 10 dB), con 3 épocas y batch 512. Finalmente, GRPO sobre Kathbath (1 época, 2.801 pasos, 32 clips x 8 muestras por paso) con recompensa igual a menos WER, penalización KL respecto al modelo de la etapa 2 y solo adaptadores LoRA. La decodificación es greedy con penalización de repetición de 1,1 y bloqueo de 4-gramas repetidos, usando el prompt fijo "Transcribe the audio:".

## Capacidades

- Transcripción de audio en hindi a texto devanagari (ASR monolingüe).
- Procesamiento de clips de 1 a 30 segundos de duración.
- Robustez ante ruido moderado gracias al filtrado por SNR en el entrenamiento (mínimo 10-15 dB).
- Manejo de habla leída y espontánea, con mejor rendimiento en la primera tras el GRPO.
- Normalización de la ortografía hacia el hindi escrito estándar (por ejemplo, बहुत frente a la variante coloquial बहोत).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multimodales más allá del audio de entrada (sin visión ni audio de salida).
- Capacidad multilingüe limitada al hindi; no traduce.

## Casos de uso

- Transcripción de reuniones y entrevistas en hindi: el modelo convierte grabaciones de hasta 30 segundos por segmento en texto devanagari, adecuado para generar actas o resúmenes posteriores con otro modelo.
- Subtitulado automático de contenido audiovisual hindi: integrado en un pipeline que segmenta el audio en clips cortos, produce subtítulos con una latencia baja gracias al tamaño compacto del modelo.
- Atención al cliente en centros de contacto: transcripción de llamadas en hindi para análisis de calidad, detección de intenciones o generación de resúmenes, con un coste de inferencia reducido al caber en GPUs de gama media.
- Investigación lingüística y sociolingüística: análisis de corpus de habla espontánea de distintas regiones de India, usando la variante `chiraiya` para convenciones coloquiales y esta variante GRPO para ortografía estándar.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos de habla hindi, desplegando el modelo en local con llama.cpp o servidores ligeros.
- Anotación asistida de datasets ASR: pretranscripción automática de grandes volúmenes de audio hindi para revisión humana posterior, reduciendo el coste de anotación manual.
- Sistemas de voz a texto en dispositivos con recursos limitados: al tener menos de 800M de parámetros, puede ejecutarse en GPUs de consumo o incluso en CPU con cuantización, útil para aplicaciones de dictado en hindi.

## Benchmarks y rendimiento

Resultados de WER / CER en porcentaje (menor es mejor). Se comparan las tres etapas de entrenamiento.

| Benchmark | IndicVoices SFT | + Vaani SFT | + GRPO (este modelo) |
|---|---|---|---|
| Vaani benchmark (5.050 clips) | 15,77 / 7,51 | 12,10 / 6,44 | 12,45 / 6,42 |
| Ringg IndicTTS (100 clips) | 12,59 / 4,03 | 14,65 / 4,38 | 13,47 / 3,98 |
| Ringg FLEURS (418 clips) | 14,92 / 6,08 | 17,68 / 7,22 | 14,45 / 6,03 |
| Ringg Common Voice (1.727 clips) | 19,88 / 6,90 | 21,52 / 7,84 | 16,24 / 5,96 |
| Ringg Kathbath (1.929 clips) | 15,30 / 5,37 | 15,39 / 5,57 | 11,94 / 4,42 |
| Ringg Kathbath ruidoso (1.929 clips) | 16,37 / 5,89 | 16,52 / 6,19 | 12,87 / 4,98 |
| Ringg MUCS (3.897 clips) | 13,05 / 4,08 | 14,51 / 4,55 | 13,36 / 4,05 |

El WER de validación en Kathbath tras GRPO es del 9,24%. La puntuación del benchmark Vaani sigue el método multi-referencia oficial; la del benchmark Ringg usa referencia única tras normalización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en bfloat16 (789M de parámetros); alrededor de 0,8 GB en cuantización de 8 bits y 0,4 GB en 4 bits (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16, como RTX 3050, RTX 4060 o superiores; A100/H100 para despliegues de alto throughput.
- Cabe sobradamente en GPUs de consumo actuales gracias a su tamaño compacto.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de exportación a otros runtimes; el autor no documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Chiraiya GRPO (este modelo) | ~789M | No disponible (clips 1-30 s) | Hindi | CC-BY-4.0 | ASR compacto con GRPO sobre WER |
| Chiraiya (variante base) | ~789M | No disponible (clips 1-30 s) | Hindi | CC-BY-4.0 | Mejor en convenciones ortográficas de Vaani |
| IndicConformer (AI4Bharat) | ~608M (solo encoder) | No disponible | Hindi y otras lenguas índicas | No disponible en la información | Codificador base; requiere decoder externo |
| Whisper (OpenAI) | 39M-1,55B según variante | 30 s | Multilingüe | MIT | ASR generalista; no optimizado para hindi |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se apoya en IndicVoices, Vaani y Kathbath, por lo que puede tener menor cobertura en acentos o dialectos poco representados en esos corpus.
- Riesgo de alucinación: como todo modelo generativo, puede producir palabras o frases no presentes en el audio, especialmente con ruido elevado o audio fuera de dominio.
- Limitación de idioma: solo transcribe hindi; no soporta otras lenguas ni code-switching más allá de palabras inglesas escritas en devanagari.
- Limitación de duración: los clips deben estar entre 1 y 30 segundos; audios más largos requieren segmentación previa.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; debe citarse al autor y respetarse las condiciones de las licencias de los modelos base (IndicConformer y Nandi-Mini-150M-Instruct).
- Caveat de producción: los pesos exportados en bfloat16 pueden diferir del modelo de entrenamiento en una pequeña proporción de transcripciones (cambios menores de ortografía o puntuación).
- Elección de variante: esta versión GRPO normaliza hacia la ortografía estándar y empeora ligeramente en el benchmark Vaani (12,45 frente a 12,10); para convenciones coloquiales debe usarse `Aditya02/chiraiya`.
- La puntuación de benchmarks es estricta: variantes ortográficas, espaciado de palabras compuestas y palabras inglesas en devanagari cuentan como errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditya02/chiraiya-grpo
- Variante base: https://huggingface.co/Aditya02/chiraiya
- Repositorio de código: https://github.com/AdityaKulshrestha/Chiraiya
- Codificador base IndicConformer: https://huggingface.co/ai4bharat/IndicConformer
- LLM base Nandi-Mini-150M-Instruct: https://huggingface.co/FrontiersMind/Nandi-Mini-150M-Instruct
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani-Hindi-raw: https://huggingface.co/datasets/Aditya02/Vaani-Hindi-raw
- Dataset Vaani (ARTPARK-IISc): https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Benchmark Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0
- Benchmark Ringg ASR: https://huggingface.co/datasets/RinggAI/ASR-Benchmarking-Dataset
- Paper SLAM-ASR: https://arxiv.org/abs/2402.08846
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper Conformer: https://arxiv.org/abs/2005.08100
- Paper DeepSeekMath (GRPO): https://arxiv.org/abs/2402.03300
