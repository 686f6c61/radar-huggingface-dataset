# monydochev/bgmasr

## Resumen

bgmasr es un modelo de reconocimiento automático del habla (ASR) especializado en búlgaro, desarrollado por monydochev y entrenado sobre la infraestructura BRAIN++. Convierte audio en texto con mayúsculas, puntuación, marcas temporales a nivel de palabra y, opcionalmente, separación de hablantes (diarización) y corrección ortográfica mediante un modelo de lenguaje KenLM. Su relevancia radica en que ofrece un rendimiento competitivo en búlgaro con un coste computacional muy inferior al de alternativas multilingües genéricas como Whisper.

El modelo tiene 199.321.199 parámetros (aproximadamente 0,2 B en los pesos safetensors, aunque la model card declara 0,35 B incluyendo componentes auxiliares) y se construye sobre el encoder de audio de `google/embeddinggemma-2` (Apache 2.0), con una cabeza CTC propia. Está publicado bajo licencia MIT, lo que facilita su uso comercial, y se distribuye con un paquete Python (`bgmasr`) que incluye CLI, generación de subtítulos SRT y salida JSON con tiempos por palabra.

En las pruebas declaradas por el autor sobre FLEURS búlgaro (658 clips, 1,86 horas), bgmasr alcanza un WER del 8,54 % sin modelo de lenguaje y del 6,88 % con KenLM, superando a Whisper large-v3 (11,75 %), Whisper large-v3-turbo (12,63 %), Canary 1B v2 (9,10 %) y Parakeet TDT 0.6B v3 (12,64 %), con un throughput muy superior en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio basado en `google/embeddinggemma-2` con cabeza CTC |
| Parametros totales | 199.321.199 (pesos safetensors); la model card declara 0,35 B incluyendo componentes auxiliares |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por segmentos; por defecto paquetes de hasta 300 s) |
| Tipos de cuantizacion | No disponible (se usa bf16 en GPU; el autor no documenta otros formatos) |
| Idiomas soportados | Búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

bgmasr es un modelo CTC (Connectionist Temporal Classification) que reutiliza el encoder de audio de `google/embeddinggemma-2` como extractor de representaciones acústicas y añade una cabeza de clasificación CTC entrenada específicamente para búlgaro. El pipeline completo integra además un modelo de lenguaje KenLM opcional (aproximadamente 2 GB) que corrige la ortografía de las palabras decodificadas, y un módulo de diarización que asigna cada palabra a un hablante.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de ASR). El modelo se entrenó sobre la infraestructura BRAIN++, la «fábrica de IA búlgara». Entre las innovaciones destacables están la decodificación por paquetes de hasta 300 segundos (con opción `batch_s` para reducir memoria en GPUs pequeñas), la salida con puntuación y mayúsculas nativa, y la integración opcional de KenLM con `pyctcdecode` para mejorar el WER.

## Capacidades

- Transcripción de voz a texto en búlgaro con mayúsculas y puntuación (`. , ? ! : ; — …`).
- Marcas temporales a nivel de palabra (inicio, fin y confianza por palabra).
- Separación opcional de hablantes (diarización) con marcas `|` o salida por turnos.
- Corrección ortográfica opcional mediante KenLM (las palabras corregidas incluyen el campo `orig` con la predicción original).
- Generación de subtítulos en formato SRT y salida JSON estructurada.
- Escritura de números con palabras tal como se pronuncian y transliteración al cirílico de palabras inglesas.
- Detección de silencio y ruido débil (devuelve texto vacío en la mayoría de casos).
- Ejecución en GPU (CUDA), Apple MPS o CPU.
- Procesamiento de audio de cualquier duración y de arrays NumPy con `sr=16000`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera archivos SRT con tiempos por palabra, adecuado para entrevistas, podcasts y contenido divulgativo en búlgaro.
- Transcripción de entrevistas y reuniones: con `--speakers` produce un turno por hablante, útil para actas y resúmenes posteriores.
- Archivado y búsqueda de contenido audiovisual: la salida JSON con tiempos permite indexar y buscar fragmentos concretos en grandes volúmenes de audio.
- Atención al cliente y centros de llamadas: transcripción rápida de conversaciones telefónicas en búlgaro para análisis de calidad y cumplimiento.
- Accesibilidad: generación de subtítulos para personas con discapacidad auditiva en medios búlgaros.
- Investigación lingüística y corpus: creación de corpus orales anotados con tiempos y hablantes para estudios fonéticos o sociolingüísticos.
- Integración en pipelines de transcripción masiva: su throughput (3,2 s para 1,86 h de audio en RTX 4090, 2 065× tiempo real) lo hace apto para procesar lotes grandes en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLEURS búlgaro (bg_bg, test; 658 clips, 1,86 h), con normalización común y ejecución en RTX 4090. Los valores de WER y CER de bgmasr sin KenLM están marcados como no verificados en el model-index.

| Modelo | Parámetros | WER % | CER % | Tiempo 1,86 h en RTX 4090 | Memoria GPU |
|---|---|---|---|---|---|
| bgmasr + KenLM | 0,35 B + 2 GB | 6,88 | 2,49 | 3,2 s + 1,9 s CPU | 3,4 GB |
| bgmasr (sin LM) | 0,35 B | 8,54 | 2,95 | 3,2 s (2 065×) | 3,4 GB |
| Canary 1B v2 | 1,0 B | 9,10 | 2,95 | 20,1 s (333×) | 6,5 GB |
| Whisper large-v3 | 1,55 B | 11,75 | 3,37 | 343,9 s (19×) | 16,2 GB |
| Whisper large-v3-turbo | 0,8 B | 12,63 | 3,56 | 59,2 s (113×) | 5,0 GB |
| Parakeet TDT 0.6B v3 | 0,6 B | 12,64 | 3,75 | 4,1 s (1 632×) | 3,0 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB para paquetes de 300 s en bf16; con `batch_s=120` se reduce el consumo en GPUs pequeñas.
- GPU recomendadas: RTX 4090 (referencia de los benchmarks), A100, H100; funciona también en GPUs consumer con al menos ~4 GB de VRAM.
- Cabe en GPUs consumer: sí, con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 3060).
- Opciones de despliegue: paquete Python `bgmasr` (CLI y API), PyTorch con CUDA, Apple MPS o CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje generativo).
- Latencia y throughput: 3,2 s para 1,86 h de audio en RTX 4090 (2 065× tiempo real); 11,4 s por clip individual (585×). Con KenLM se añaden 1,9 s de búsqueda en 8 núcleos de CPU.
- Descarga: ~3,2 GB con `lm/`, ~1,2 GB sin él; el encoder base (~1,5 GB) se descarga automáticamente en el primer uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER búlgaro (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmasr | 0,35 B | Búlgaro | 8,54 (6,88 con LM) | MIT | Hugging Face + paquete Python |
| Canary 1B v2 | 1,0 B | Multilingüe (25 lenguas europeas) | 9,10 | CC-BY-4.0 | NVIDIA NeMo / Hugging Face |
| Whisper large-v3 | 1,55 B | Multilingüe (99 idiomas) | 11,75 | MIT | OpenAI / Hugging Face |
| Parakeet TDT 0.6B v3 | 0,6 B | Multilingüe (25 lenguas europeas) | 12,64 | CC-BY-4.0 | NVIDIA NeMo / Hugging Face |

bgmasr destaca por su especialización en búlgaro, su menor tamaño y su licencia permisiva, a costa de no cubrir otros idiomas.

## Limitaciones y advertencias

- Solo soporta búlgaro; no es multilingüe.
- El fin de cada palabra suele ser ligeramente anterior al real (característica del CTC).
- La música fuerte o ruidos intensos pueden generar texto espurio; el silencio y el ruido débil suelen producir texto vacío.
- Los benchmarks de WER/CER sin KenLM están marcados como no verificados (`verified: false`) en el model-index.
- Riesgo de alucinación en segmentos con audio degradado o acentos no representados en el entrenamiento.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta evaluar su robustez ante variedades dialectales.
- El uso comercial está permitido por la licencia MIT, pero el encoder base `google/embeddinggemma-2` se rige por Apache 2.0; conviene revisar ambas licencias en producción.
- La corrección con KenLM requiere `pyctcdecode==0.5.0` instalado con `--no-deps` para evitar conflictos con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmasr
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmasr-demo
- BRAIN++ (infraestructura de entrenamiento): https://brainplusplus.bg/
- Modelo base del encoder: https://huggingface.co/google/embeddinggemma-2
- Paper de referencia (arXiv): https://arxiv.org/abs/2511.01066
- Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
