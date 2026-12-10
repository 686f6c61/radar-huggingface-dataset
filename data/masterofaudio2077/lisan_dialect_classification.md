# masterofaudio2077/Lisan_Dialect_Classification

## Resumen

Lisan (لسان) es un modelo de identificación de dialectos del árabe hablado desarrollado por el usuario masterofaudio2077. Clasifica un clip de audio en una de 19 etiquetas dialectales regionales o en árabe estándar moderno (MSA), sumando 20 clases de salida. El modelo parte del codificador de CohereLabs/cohere-transcribe-arabic-07-2026, del que ajusta finamente las 12 capas superiores para la tarea de clasificación.

El modelo resuelve el problema de la identificación de dialecto en audio, una tarea relevante para análisis de habla, enrutamiento de pipelines de ASR por dialecto y estudios sociolingüísticos. Su principal reclamo es la robustez fuera de dominio: sobre el conjunto de adaptación NADI 2025 SLID, que no vio durante el entrenamiento, alcanza 72,77 % de macro-F1 restringido a 8 dialectos y 69,69 % con las 20 etiquetas disponibles.

Con 1.895.677.510 parámetros y un repositorio de 4,7 GB en safetensors, es un modelo de tamaño medio-alto que requiere GPU para inferencia cómoda. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de las 12 capas superiores de un encoder Cohere transcribe-arabic) |
| Parametros totales | 1.895.677.510 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (ar) en 20 variantes dialectales/regionales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lisan se construye sobre el codificador de CohereLabs/cohere-transcribe-arabic-07-2026. El autor ajusta finamente las 12 capas superiores del encoder para la tarea de clasificación de dialecto, manteniendo el resto congelado. La cabeza de clasificación emite 20 etiquetas: argelino, bareiní, egipcio, iraquí, jordano, saudí, kuwaití, libanés, libio, mauritano, marroquí, MSA, omaní, palestino, catarí, sudanés, sirio, tunecino, emiratí y yemení.

El entrenamiento utiliza los conjuntos ArabicSpeech/ADI17 y ArabicSpeech/ADI20. El checkpoint seleccionado fue el paso 19.500, elegido por macro-F1 de validación. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de clasificación y no de generación.

## Capacidades

- Clasificación de audio de habla árabe en 20 etiquetas dialectales (19 dialectos regionales más MSA).
- Identificación de dialecto en audio de una sola fuente, orientada a clips cortos.
- Salida de 20 clases simultáneas, lo que permite restringir el conjunto de etiquetas en tiempo de inferencia (por ejemplo, a las 8 de NADI).
- Capacidad multilingüe limitada al árabe y sus variedades; no cubre otras lenguas.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No incorpora visión ni audio más allá de la clasificación de habla.

## Casos de uso

- Enrutamiento de ASR por dialecto: clasificar el clip antes de enviarlo a un modelo de reconocimiento de habla específico del dialecto, mejorando la precisión en pipelines de transcripción árabe.
- Análisis de contenido audiovisual: etiquetar automáticamente grandes volúmenes de vídeo o podcast en árabe por dialecto para catalogación y búsqueda.
- Moderación y analítica de centros de contacto: identificar el dialecto del cliente para dirigir la llamada al agente o al modelo de idioma adecuado.
- Investigación sociolingüística: cuantificar la distribución de dialectos en corpus de habla a gran escala, con métricas macro-F1 y Cavg reproducibles.
- Filtrado de datos para entrenamiento de modelos de habla: seleccionar clips de un dialecto concreto para construir datasets balanceados.
- Sistemas de subtitulado adaptativo: elegir el modelo de ASR o el léxico de normalización según el dialecto detectado en cada segmento.
- Verificación de calidad en localización: comprobar que el doblaje o la locución de un contenido coincide con el dialecto objetivo.

## Benchmarks y rendimiento

| Test | Clips | Accuracy | Macro-F1 | Weighted F1 | Cavg |
|---|---:|---:|---:|---:|---:|
| Balanced test | 20.000 | 89,03 % | 88,90 % | 88,90 % | 0,0577 |
| Official ADI17 test | 12.150 | 89,64 % | 89,79 % | 89,72 % | 0,0548 |
| Official ADI20 test | 2.307 | 69,53 % | 87,10 % | 80,84 % | 0,0976 |

Comparativa fuera de dominio en NADI 2025 SLID (25.600 clips):

| Modelo | Accuracy | Macro-F1 | Cavg |
|---|---:|---:|---:|
| Lisan (8-way) | 76,14 % | 72,77 % | 0,1363 |
| Lisan (20-way) | 63,80 % | 69,69 % | 0,1873 |
| Elyadata/ADI-whisper-ADI17 | 66,98 % | 62,56 % | 0,1887 |
| Elyadata/ADI-whisper-ADI20 | 64,54 % | 62,42 % | 0,2026 |
| mesoj8/whisper-large-v3-arabic-dialect-30s | 56,62 % | 54,85 % | 0,2479 |
| NAMAA-Space/nadi26-adi20-whisper-small | 57,44 % | 54,21 % | 0,2432 |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 58,16 % | 53,38 % | 0,2391 |

F1 por dialecto en balanced test (selección): MOR 95,35 %, MAU 95,24 %, BAH 95,73 %, IRA 93,72 %, MSA 93,65 %, YEM 93,25 %, SUD 92,52 %, PAL 92,71 %, LEB 91,22 %, KSA 90,13 %, EGY 89,85 %, ALG 89,37 %, SYR 86,72 %, OMA 85,90 %, JOR 85,64 %, UAE 84,11 %, KUW 84,08 %, LIB 83,10 %, QAT 81,23 %, TUN 74,57 %.

## Requisitos de hardware

- VRAM estimada: en fp32 los 1,9 mil millones de parámetros ocupan aproximadamente 7,6 GB; en fp16/bf16 alrededor de 3,8 GB; en int8 unos 1,9 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para lotes grandes y throughput alto; RTX 4090 o RTX 3090 para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16; en int8 podría ajustarse a 4-6 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de exportar a ONNX o usar vLLM/TGI solo si se adapta a clasificación; llama.cpp y Ollama no son adecuados para un clasificador de audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 NADI 2025 (8-way) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lisan | 1,90 B | no disponible | 72,77 % | Apache 2.0 | Hugging Face |
| Elyadata/ADI-whisper-ADI17 | basado en Whisper large | 30 s de audio | 62,56 % | no disponible | Hugging Face |
| mesoj8/whisper-large-v3-arabic-dialect-30s | basado en Whisper large-v3 | 30 s de audio | 54,85 % | no disponible | Hugging Face |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | basado en HuBERT | no disponible | 53,38 % | no disponible | Hugging Face |

Lisan supera a los baselines abiertos probados en el conjunto fuera de dominio NADI 2025, aunque en los tests in-domain oficiales ADI17 y ADI20 ocupa el cuarto y segundo puesto respectivamente, por detrás de modelos que ajustan el encoder completo de Whisper sobre los mismos canales que los tests.

## Limitaciones y advertencias

- Los resultados en NADI 2025 SLID no son resultados oficiales de leaderboard: las etiquetas del test oficial de NADI no son públicas y no se verificó clip a clip contra el train de ADI-17.
- El rendimiento cae de forma notable en ADI20 oficial (69,53 % de accuracy frente a 89,64 % en ADI17), lo que sugiere sensibilidad a la distribución de grabaciones.
- El dialecto tunecino es el más débil en balanced test (74,57 % de F1) y en ADI20 (76,81 %).
- Los códigos ISO 639 del metadata no mapean uno a uno con las etiquetas de país de salida; no debe interpretarse como cobertura de todas las variedades regionales.
- Riesgo de confusión entre dialectos geográficamente próximos y entre MSA y variedades formales; los sesgos concretos no se documentan en la información disponible.
- Al ser un clasificador, no genera texto ni admite instrucciones; su uso en producción debe limitarse a la tarea de clasificación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs del que deriva.
- No se publican cuantizaciones oficiales ni datos de latencia, lo que dificulta planificar despliegues de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Dataset ADI17: https://huggingface.co/datasets/ArabicSpeech/ADI17
- Dataset ADI20: https://huggingface.co/datasets/ArabicSpeech/ADI20
- Paper ADI (arXiv:2511.10070): https://arxiv.org/abs/2511.10070
- Paper NADI 2025 (arXiv:2603.21900): https://arxiv.org/abs/2603.21900
