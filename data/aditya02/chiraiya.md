# Aditya02/chiraiya

## Resumen

Chiraiya es un sistema de reconocimiento automático del habla (ASR) para hindi que combina un codificador acústico Conformer preentrenado con un modelo de lenguaje pequeño, siguiendo el paradigma SLAM-ASR. Lo desarrolla Aditya02 (Aditya Kulshrestha) y se publica bajo licencia CC BY 4.0. Con unos 764 millones de parámetros, convierte audio en transcripciones en escritura devanagari sin necesidad de un decodificador externo: el propio LLM genera el texto a partir de las representaciones acústicas proyectadas.

La arquitectura encadena un extractor de características log-mel de 80 bandas a 16 kHz, el codificador de IndicConformer (24 capas, dimensión 1024, salida a 12,5 Hz), un proyector que apila dos tramas del codificador y las reduce a 6,25 Hz antes de mapearlas a la anchura del LLM mediante dos capas lineales con GELU, y el modelo Nandi-Mini-150M-Instruct adaptado con LoRA ya fusionado en los pesos. El resultado es un modelo compacto de 789.200.832 parámetros totales en bfloat16.

Su relevancia actual radica en dos puntos: por un lado, demuestra que un LLM de apenas 150M de parámetros puede actuar como decodificador de ASR con calidad razonable en hindi; por otro, la segunda fase de ajuste sobre habla espontánea de Vaani rebaja el WER del benchmark Vaani de 15,77 a 12,10, a costa de degradar ligeramente los benchmarks de habla leída. Es un caso de estudio útil sobre el compromiso entre dominio espontáneo y ortografía estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + proyector MLP + LLM decoder (estilo SLAM-ASR) |
| Parametros totales | 789.200.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | hindi (hi) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (bfloat16), con custom_code |

Desglose de componentes: codificador IndicConformer de 608M parámetros (reimplementado en PyTorch y ajustado por completo), proyector de 2,4M parámetros y LLM Nandi-Mini-150M-Instruct de 153M parámetros (embeddings factorizados, 832 de dimensión oculta, LoRA r=32, alpha=64 fusionado). El repositorio ocupa 3,2 GB.

## Arquitectura y entrenamiento

El flujo de inferencia es: audio a 16 kHz, log-mel de 80 bandas, codificador Conformer de 24 capas con dimensión 1024 y tasa de 12,5 Hz, apilado de tramas (k=2) que baja la tasa a 6,25 Hz para el LLM, proyector Linear-GELU-Linear hacia las 832 dimensiones del LLM, y secuencia `[BOS | audio | prompt]` con la instrucción fija "Transcribe the audio:" en el formato de chat del modelo. La decodificación es greedy con penalización de repetición de 1,1 y guarda de no repetición de 4-gramas, ambos configurables.

El entrenamiento consta de dos fases de SFT supervisado. La primera usa IndicVoices Hindi (355.222 clips, unas 760 h tras filtrado: duración 1-30 s, SNR estimada de al menos 15 dB, al menos 3 palabras, texto normalizado NFC), 2 épocas, batch 128, bf16. La segunda continúa desde esos pesos con optimizador nuevo sobre Vaani Hindi (633.648 clips, 958 h tras filtrado: SNR de al menos 10 dB, 0,5-5 palabras por segundo, deduplicado, solo devanagari, sin marcas de anotación), 3 épocas (3.693 pasos), batch 512, bf16 y tasas de aprendizaje más bajas. El checkpoint publicado corresponde al paso 2.000 de la segunda fase. No se documenta uso de RLHF ni DPO en este modelo; existe una variante posterior, chiraiya-grpo, que aplica GRPO.

## Capacidades

- Reconocimiento automático del habla en hindi con salida en escritura devanagari.
- Acepta audio de cualquier frecuencia de muestreo y canales mono o estéreo (el extractor remuestrea).
- Transcripción de habla leída (IndicVoices, FLEURS, Common Voice) y de habla espontánea (Vaani).
- Manejo de clips de 1 a 30 segundos en el régimen de entrenamiento.
- Instrucción fija de transcripción integrada en el prompt de chat del LLM.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio adicional ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al hindi; no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripción de reuniones y entrevistas en hindi: el modelo procesa clips de hasta 30 s con habla espontánea, adecuado para segmentar y transcribir conversaciones grabadas en entornos con ruido moderado (SNR de al menos 10 dB en entrenamiento).
- Subtitulado de vídeo en hindi: al ser compacto (menos de 800M de parámetros), puede ejecutarse en una GPU de consumo para generar subtítulos por lotes sin depender de servicios en la nube.
- Atención al cliente en hindi: transcripción de llamadas grabadas para análisis de calidad o generación de actas, aunque requiere trocear el audio en segmentos de 30 s o menos.
- Investigación en ASR de bajo recurso: sirve como línea base reproducible para estudiar el paradigma SLAM-ASR con LLMs pequeños y para comparar estrategias de ajuste sobre habla espontánea frente a habla leída.
- Archivado y búsqueda de audio: transcripción masiva de archivos de radio o podcasts en hindi para indexación y búsqueda por texto.
- Evaluación de pipelines de datos: al publicar métricas estrictas de WER/CER con normalización documentada, puede usarse como referencia en la construcción de conjuntos de evaluación en hindi.
- Prototipado en dispositivos con recursos limitados: su tamaño reducido permite experimentar con despliegue en GPU únicas, aunque no se documentan cifras de latencia.

## Benchmarks y rendimiento

Resultados en WER / CER (%), menor es mejor. Cada celda compara la versión anterior (solo SFT con IndicVoices) con este modelo (SFT adicional con Vaani).

Benchmark Vaani (ARTPARK-IISc/Vaani-Benchmark-V1.0, hindi, 5.050 clips / 10,9 h, puntuación multi-referencia oficial):

| Conjunto | Versión anterior | Este modelo |
|---|---|---|
| Vaani benchmark | 15,77 / 7,51 | 12,10 / 6,44 |

Benchmark Ringg ASR (RinggAI/ASR-Benchmarking-Dataset, hindi, 10.000 clips, puntuación de referencia única tras normalización):

| Parte | Clips | Versión anterior | Este modelo |
|---|---|---|---|
| IndicTTS | 100 | 12,59 / 4,03 | 14,65 / 4,38 |
| FLEURS | 418 | 14,92 / 6,08 | 17,68 / 7,22 |
| Common Voice | 1.727 | 19,88 / 6,90 | 21,52 / 7,84 |
| Kathbath | 1.929 | 15,30 / 5,37 | 15,39 / 5,57 |
| Kathbath (ruidoso) | 1.929 | 16,37 / 5,89 | 16,52 / 6,19 |
| MUCS | 3.897 | 13,05 / 4,08 | 14,51 / 4,55 |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM de propósito general. No se han publicado comparaciones directas con otros sistemas ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,6 GB solo para pesos (789M parámetros a 2 bytes), más activaciones y caché; una GPU con 4-6 GB debería ser suficiente, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte bfloat16; para producción, A100 o H100 por throughput; para desarrollo, RTX 4090, RTX 3090 o similares.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (única vía documentada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el uso de `custom_code` complica la integración con servidores de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Chiraiya | 789M | no disponible | hindi | CC BY 4.0 | ASR con LLM decoder, ajustado sobre Vaani |
| IndicConformer (ai4bharat) | 608M (codificador) | no disponible | indic (incl. hindi) | no disponible en la información | Codificador base usado por Chiraiya; requiere decodificador CTC o similar |
| Whisper (OpenAI) | 39M-1,55B según variante | 30 s de audio | multilingüe | MIT (variantes abiertas) | ASR encoder-decoder clásico; no comparable directamente en WER sin datos |
| Nandi-Mini-150M-Instruct | 153M | no disponible | no disponible | no disponible en la información | LLM base usado como decodificador; no es un sistema ASR |

No se dispone de comparaciones de WER con otros sistemas ASR en la información proporcionada; la comparativa se limita a parámetros, licencia y rol arquitectónico.

## Limitaciones y advertencias

- Solo soporta hindi; no hay evidencia de funcionamiento en otras lenguas indias ni en inglés.
- El ajuste sobre Vaani mejora el habla espontánea pero empeora los benchmarks de habla leída (FLEURS, Common Voice, MUCS, IndicTTS): el modelo se desplaza hacia la ortografía coloquial de los anotadores de Vaani.
- La evaluación es estricta: variantes ortográficas, espaciado de palabras compuestas y palabras inglesas escritas en devanagari cuentan como errores, lo que infla el WER absoluto frente a métricas más laxas.
- Los pesos exportados en bfloat16 pueden diferir del modelo de entrenamiento en una pequeña proporción de transcripciones (cambios menores de ortografía o puntuación).
- Entrenado con clips de 1 a 30 s; no se documenta comportamiento con audios más largos ni con segmentación automática.
- Riesgo de alucinación del LLM decoder: al ser un modelo generativo, puede producir texto no presente en el audio, especialmente con ruido o silencios.
- Sesgos: los datos de entrenamiento (IndicVoices y Vaani) cubren determinadas regiones y condiciones de grabación; el rendimiento puede degradarse con acentos, dialectos o dominios poco representados.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar las licencias de los modelos base (IndicConformer y Nandi-Mini-150M-Instruct) y de los datasets, que pueden imponer condiciones adicionales.
- El uso de `custom_code` con `trust_remote_code=True` implica ejecutar código del autor; audítese antes de desplegar en producción.
- No se documentan cifras de latencia, throughput ni requisitos mínimos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditya02/chiraiya
- Variante con GRPO: https://huggingface.co/Aditya02/chiraiya-grpo
- Código (preparación de datos, SFT, GRPO, evaluación, exportación): https://github.com/AdityaKulshrestha/Chiraiya
- Modelo base del codificador: https://huggingface.co/ai4bharat/IndicConformer
- Modelo base del LLM: https://huggingface.co/FrontiersMind/Nandi-Mini-150M-Instruct
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani-Hindi-raw: https://huggingface.co/datasets/Aditya02/Vaani-Hindi-raw
- Dataset Vaani (ARTPARK-IISc): https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Benchmark Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0
- Benchmark Ringg ASR: https://huggingface.co/datasets/RinggAI/ASR-Benchmarking-Dataset
- Paper referenciado (arXiv:2402.08846): https://arxiv.org/abs/2402.08846
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper Conformer (arXiv:2005.08100): https://arxiv.org/abs/2005.08100
