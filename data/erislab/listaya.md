# ERISLab/LisTAya

## Resumen

LisTAya (Listening Tiny Aya) es una familia de modelos de reconocimiento automático del habla (ASR) construida con la receta SLAM-ASR: un codificador de voz Whisper-medium congelado, un decodificador de lenguaje grande también congelado y un proyector lineal entrenable entre ambos. Solo se entrena el proyector, lo que reduce drásticamente el coste computacional del ajuste. El modelo lo desarrolla ERISLab y se presenta en el artículo *Does Regional Decoder Specialization Help Low-Resource ASR Based on the SLAM-ASR Framework?* (ROCLING 2026).

La familia cubre doce idiomas (amárico, hausa, suajili, hindi, maratí, tamil, urdu, inglés, español, francés, indonesio y criollo seychelense) y combina cada idioma con seis decodificadores distintos: cuatro variantes de Tiny Aya (3.35B parámetros, con diferente ponderación regional en su post-entrenamiento: Global, Earth, Fire y Water), Tiny Aya Base y Qwen3-4B como control de otra familia.

Cada checkpoint publicado corresponde a una celda (idioma, decodificador) del estudio y contiene el modelo completo (codificador, proyector y decodificador), además del estado del entrenador con la curva de validación. Es relevante porque explora empíricamente si especializar el decodificador por región mejora el ASR en lenguas de bajos recursos, un área con pocos estudios controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SLAM-ASR: codificador Whisper-medium congelado + proyector lineal entrenable + decodificador LLM congelado (Qwen2AudioForConditionalGeneration) |
| Parametros totales | 3.35B en los decodificadores Tiny Aya; total del sistema no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de audio de menos de 30 segundos en entrenamiento) |
| Tipos de cuantizacion | Pesos almacenados en bfloat16; evaluaciones en float32; otras cuantizaciones no disponibles |
| Idiomas soportados | am, ha, sw, hi, mr, ta, ur, en, es, fr, id, crs |
| Licencia | No disponible |
| Formato de pesos | Safetensors (checkpoint completo de transformers) |

## Arquitectura y entrenamiento

La arquitectura sigue la receta SLAM-ASR: el codificador de voz es Whisper-medium congelado, el decodificador es un LLM congelado (Tiny Aya en cuatro variantes o Qwen3-4B) y entre ambos se sitúa un proyector lineal que es el único componente entrenado. El modelo se carga con la clase `Qwen2AudioForConditionalGeneration` de transformers 4.57.5 y usa un prompt fijo de transcripción con etiquetas de audio especiales.

El entrenamiento usa AdamW con tasa de aprendizaje 1.5e-3, tamaño de lote 8 con acumulación de gradiente 64 (lote efectivo 512), 1000 pasos, sin weight decay y una única NVIDIA H200. Se valida cada 10 pasos y se guardan checkpoints cada 50, conservando el de menor pérdida de validación en FLEURS (con excepciones para hausa, validado en WorldSpeech test, y criollo seychelense, validado en un 2% reservado de WorldSpeech). Los datos de entrenamiento son el split de entrenamiento de WorldSpeech por idioma: habla formal de procedimientos parlamentarios, emisiones y audiolibros, con clips de menos de 30 segundos.

## Capacidades

- Transcripción de voz a texto en doce idiomas, con especial énfasis en lenguas de bajos recursos (amárico, hausa, suajili, hindi, maratí, tamil, urdu).
- Reconocimiento de habla formal: parlamentaria, emisiones y audiolibros.
- Procesamiento de audio de 16 kHz mono con clips cortos (menos de 30 segundos).
- Generación autoregresiva de transcripciones mediante decodificador LLM con prompt de instrucción.
- Capacidades multilingües limitadas a los doce idiomas del estudio.
- No se documentan tool calling, function calling, agentes, visión, audio más allá de ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo se entrenó con habla formal de procedimientos parlamentarios, por lo que es adecuado para digitalizar y buscar actas legislativas en amárico, hausa o suajili.
- Subtitulado de emisiones y programas de radio: los clips cortos de menos de 30 segundos encajan con segmentos de emisión, y el prompt de transcripción permite generar texto alineado con cada fragmento.
- Audiolibros y contenido narrado: el entrenamiento con audiolibros lo hace útil para convertir narraciones en texto en lenguas como hindi o maratí.
- Investigación en ASR de bajos recursos: cada checkpoint es una celda controlada (idioma, decodificador) que permite reproducir y comparar el efecto de la especialización regional del decodificador.
- Evaluación comparativa de decodificadores LLM: los seis decodificadores (Global, Earth, Fire, Water, Base, Qwen3-4B) permiten medir el impacto del post-entrenamiento regional en la transcripción.
- Prototipado de ASR con coste de ajuste mínimo: al entrenarse solo el proyector lineal, es viable adaptar el sistema a un nuevo idioma o dominio con un único H200 y 1000 pasos.
- Transcripción multilingüe en inglés, español, francés e indonesio: los CER de validación bajos en estos idiomas (3.5-10.2%) permiten usarlo en tareas de dictado o documentación.

## Benchmarks y rendimiento

CER de validación (%) del checkpoint conservado, leído de `trainer_state.json`:

| Idioma | Región | Global | Earth | Fire | Water | Base | Qwen3-4B |
|---|---|---|---|---|---|---|---|
| Amárico (am_et) | Earth | 35.1 | 36.3 | 31.0 | 28.6 | 47.3 | 39.5 |
| Hausa (ha_ng) | Earth | 37.1 | 37.2 | 36.9 | 38.7 | 36.6 | 34.1 |
| Suajili (sw_ke) | Earth | 15.6 | 17.2 | 22.9 | 19.7 | 19.2 | 14.7 |
| Hindi (hi_in) | Fire | 15.7 | 18.8 | 18.5 | 16.4 | 12.2 | 15.5 |
| Maratí (mr_in) | Fire | 14.2 | 14.4 | 14.7 | 19.4 | 14.3 | 15.4 |
| Tamil (ta_in) | Fire | 84.5 | 72.9 | 47.3 | 80.6 | 45.7 | 53.4 |
| Urdu (ur_pk) | Fire | 33.1 | 21.8 | 26.2 | 25.5 | 25.3 | 48.4 |
| Inglés (en_us) | Water | 10.2 | 7.2 | 4.4 | 14.8 | 5.5 | 7.2 |
| Español (es_mx) | Water | 3.5 | 5.6 | 3.6 | 3.5 | 3.1 | 3.8 |
| Francés (fr_ca) | Water | 8.6 | 7.4 | 8.5 | 7.1 | 11.1 | 7.2 |
| Indonesio (id_id) | Water | 6.1 | 9.1 | 5.9 | 6.1 | 6.1 | 7.4 |
| Criollo seychelense (crs_sc) | none | 23.1 | 18.9 | 23.5 | 21.4 | 24.6 | 18.6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en float32, el sistema completo (codificador Whisper-medium, proyector y decodificador de 3.35B) requiere aproximadamente 14-16 GB; en bfloat16, alrededor de 7-8 GB.
- GPU recomendadas: el entrenamiento usó una NVIDIA H200; para inferencia basta una GPU con 16 GB o más.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con bfloat16.
- Opciones de despliegue: transformers 4.57.5 con `Qwen2AudioForConditionalGeneration`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para esta arquitectura multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (ejemplo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LisTAya (Tiny Aya) | 3.35B decodificador | No disponible | 3.5-84.5% según idioma | No disponible | Hugging Face |
| LisTAya (Qwen3-4B) | 4B decodificador | No disponible | 3.8-53.4% según idioma | No disponible | Hugging Face |
| Whisper-medium (codificador base) | ~769M | 30 s de audio | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros sistemas ASR en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El criollo seychelense no está soportado por el codificador ni por ningún decodificador, y su rendimiento es limitado.
- El tamil presenta CER muy alto (45.7-84.5%), lo que lo hace poco fiable en producción para ese idioma.
- El modelo está entrenado con habla formal; el rendimiento en habla espontánea, dialectal o con ruido no está documentado.
- Los clips de entrenamiento son de menos de 30 segundos; audios más largos requieren segmentación.
- Riesgo de alucinación del decodificador LLM en transcripciones ambiguas o con audio de baja calidad.
- Sesgos potenciales derivados de los datos de WorldSpeech (procedimientos parlamentarios, emisiones y audiolibros).
- La carga en bfloat16 cambió 3 de 40 transcripciones de validación en inglés respecto a float32.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/LisTAya
- Colección de checkpoints: https://huggingface.co/collections/ERISLab/listaya-slam-asr-projectors-on-tiny-aya-rocling-2026-6ab031414095f3df8805ed7b
- Dataset de transcripciones: https://huggingface.co/datasets/ERISLab/LisTAya-transcripts
- Dataset WorldSpeech (ERISLab): https://huggingface.co/datasets/ERISLab/WorldSpeech
- Dataset WorldSpeech (disco-eth): https://huggingface.co/datasets/disco-eth/WorldSpeech
