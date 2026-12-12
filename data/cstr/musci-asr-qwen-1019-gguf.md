# cstr/musci-asr-qwen-1019-GGUF

## Resumen

Musci-ASR-qwen-1019-GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla Musci-research/Musci-ASR-qwen-1019, publicada por el usuario cstr para su uso con el runtime CrispASR. El modelo original es un fine-tune no oficial de Qwen3-ASR-1.7B, entrenado con GRPO sobre prompts de entrenamiento del Open ASR Leaderboard y casos difíciles seleccionados. Este repositorio no reentrena nada: solo convierte y cuantiza los pesos originales.

La relevancia de esta publicación está en la ingeniería de cuantización: el autor documenta de forma explícita el proceso de re-cuantización del archivo Q4_K, motivado por un fallo detectado en la versión anterior (el modelo escribía la cabecera de idioma y devolvía una transcripción vacía en algunos casos). La solución pasa por mantener ciertas matrices sensibles en mayor precisión y aplicar una importance matrix calibrada en diez idiomas.

El resultado es un conjunto de archivos que va desde 1,61 GB en Q4_K hasta 4,70 GB en F16, con métricas de error por cuantización medidas sobre 42 clips de FLEURS y grabaciones adicionales. Es un caso útil para quien necesite desplegar ASR multilingüe en CPU o hardware modesto sin renunciar a una precisión cercana a la del modelo en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de ASR basado en Qwen3-ASR (24 bloques de encoder, proyector y LLM); detalles completos de la arquitectura del LLM no disponibles |
| Parametros totales | 2.349.243.536 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K, Q4_K con importance matrix (Q6_K en attn_v y ffn_down del LLM, F16 en proyecciones de audio) |
| Idiomas soportados | No disponibles de forma oficial; las evaluaciones cubren chino mandarín, cantonés, japonés, coreano, francés, español, ruso, árabe, inglés y alemán |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen3-ASR-1.7B con configuración, tokenizer, chat template y preprocesador idénticos a los del modelo base, lo que permite ejecutarlo en el runtime estándar qwen3 de CrispASR. El entrenamiento original empleó GRPO sobre prompts del Open ASR Leaderboard y casos difíciles curados. La arquitectura combina un front-end convolucional de audio, 24 bloques de encoder, una capa `ln_post`, un proyector hacia el espacio del LLM y el decodificador lingüístico.

Esta publicación no introduce cambios de arquitectura ni reentrenamiento: solo conversión de formato y cuantización. La innovación técnica reseñable está en la receta de cuantización: el Q4_K actual mantiene las matrices `attn_v` y `ffn_down` del LLM en Q6_K y las proyecciones de entrada y salida del encoder de audio (`audio.conv_out`, `proj1`, `proj2`) en F16. Además, se publica una importance matrix de 1,6 MB calibrada con 12 clips CC0 de Common Voice 17 dev en cada uno de los diez idiomas evaluados, aplicada en el archivo `q4_k-imatrix`.

## Capacidades

- Reconocimiento automático del habla con detección automática de idioma (cabecera de idioma generada por el propio modelo).
- Transcripción multilingüe: evaluado en mandarín, cantonés, japonés, coreano, francés, español, ruso, árabe, inglés y alemán.
- Manejo de grabaciones largas: se documenta una prueba con una grabación de 3 minutos en inglés.
- Salida con puntuación: en la validación con clip chino, la diferencia entre cuantizaciones se limita a la puntuación (CER 0 tras normalización).
- Ejecución en CPU mediante CrispASR (backend `qwen3`), con soporte de auto-descarga del modelo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos sin GPU: el archivo Q4_K con importance matrix ocupa 1,61 GB y mantiene un error medio de 0,1275 en clips cortos, idéntico al F16, lo que permite desplegarlo en portátiles o servidores de CPU.
- Subtitulado multilingüe de contenido audiovisual: la detección automática de idioma y la cobertura de diez idiomas en las pruebas lo hacen adecuado para pipelines que procesan material en varios idiomas sin seleccionar el idioma manualmente.
- Archivado y búsqueda de audio histórico: la variante F16, con error medio de 0,127 y cero transcripciones vacías en las pruebas, es la opción recomendada cuando la precisión prima sobre el coste de cómputo.
- Integración en aplicaciones de escritorio con CrispASR: el comando `crispasr -m musci-asr --auto-download` descarga directamente el archivo Q4_K con importance matrix, simplificando el despliegue en herramientas locales.
- Procesamiento de audio en ruso y árabe: la importance matrix corrige el clip ruso que el Q4_K simple devolvía vacío (error 0,0 frente a 0,25) y mejora el árabe de 0,200 a 0,169.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts de validación (`tools/ci-heavy/musci_validate.py`) y comparaciones por etapa frente a la referencia fp32, útil para equipos que quieran replicar el análisis con sus propios audios.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre 42 clips (FLEURS test, primeros 4 archivos de cada uno de 10 idiomas, `jfk.wav` y una grabación de 3 minutos en inglés). CER para zh/yue/ja y WER para el resto, con idioma autodetectado:

| Metrica | F16 | Q4_K anterior | Q4_K actual | Q4_K + imatrix |
|---|---|---|---|---|
| Error medio, 41 clips cortos | 0,1275 | 0,354 | 0,156 | 0,1275 |
| Ruso (4 clips) | 0,0 | 0,25 | 0,25 | 0,0 |
| Árabe (4 clips) | 0,177 | 0,200 | 0,200 | 0,169 |
| Grabación de 3 minutos | 0,206 | 0,270 | 0,214 | 0,216 |
| Transcripciones vacías | 0 | 9 | 1 | 0 |

Validación adicional frente a la referencia fp32 de `qwen_asr` en `jfk.wav` (inglés) y `paraformer_zh.wav` (chino): el F16 pasa todas las etapas con coseno 1,000000 (mel, front-end convolucional, 24 bloques de encoder, `ln_post`, proyector, ids de prompt y logits del primer paso). Las seis transcripciones (3 cuantizaciones × 2 clips) coinciden con la referencia; el WER de JFK es 0 en todas las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: F16 4,70 GB, Q8_0 2,51 GB, Q4_K 1,61 GB (tamaños de archivo, aproximan el consumo de memoria en inferencia).
- GPU recomendadas: no se especifican en la información disponible; el runtime documentado es CrispASR con backend `qwen3`, orientado a CPU (el autor publica ejecuciones en `heavy-cpu`).
- Cabe en GPU de consumo: el Q4_K de 1,61 GB es apto para GPUs con 4 GB o más si el runtime lo soporta; no se confirma soporte GPU explícito en la documentación.
- Opciones de despliegue: CrispASR (`crispasr -m musci-asr --auto-download` o `crispasr --backend qwen3 -m <archivo>.gguf -f audio.wav -l en`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas evaluados | Licencia | Formato |
|---|---|---|---|---|---|
| Musci-ASR-qwen-1019 (este, GGUF) | 2,35 B | No disponible | 10 (pruebas) | Apache-2.0 | GGUF |
| Qwen3-ASR-1.7B (base) | ~1,7 B | No disponible | No disponible | Apache-2.0 | Safetensors |
| Musci-ASR-qwen-1019 (original) | 2,35 B | No disponible | 10 (pruebas) | Apache-2.0 | Safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- El modelo original es un fine-tune no oficial de Qwen3-ASR-1.7B; no es un lanzamiento de Qwen y no debe presentarse como tal.
- El Q4_K simple sigue fallando en ruso (error 0,25 frente a 0,0 del F16, con un clip vacío); para máxima precisión deben usarse F16 o Q8_0.
- La grabación larga de 3 minutos muestra un error ligeramente superior en Q4_K con imatrix (0,216) que en Q4_K simple (0,214) y que en F16 (0,206); la degradación en audio largo no es despreciable.
- La versión anterior del Q4_K producía transcripciones vacías en 9 de 42 clips; si se usa una revisión antigua (`b6b266e1`), hay que tenerlo en cuenta.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; como todo modelo ASR, puede generar texto plausible en audio ruidoso o con acentos no cubiertos.
- Los idiomas oficialmente soportados no están declarados; las pruebas cubren diez idiomas, pero no hay garantía fuera de ese conjunto.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo original, al modelo base de Qwen y al repositorio de conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/musci-asr-qwen-1019-GGUF
- Modelo original: https://huggingface.co/Musci-research/Musci-ASR-qwen-1019
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Dataset de calibración de la importance matrix: https://huggingface.co/datasets/cstr/crispasr-imatrix-calib
- Ejecución CI de re-cuantización (2026-12-08): https://github.com/CrispStrobe/CrispASR/actions/runs/48126250586
- Ejecución CI de importance matrix (2026-12-10): https://github.com/CrispStrobe/CrispASR/actions/runs/48611586715
- Ejecución CI de validación: run 44600040132 (referenciada en la model card)
