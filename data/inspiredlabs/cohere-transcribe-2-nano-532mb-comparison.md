# inspiredlabs/Cohere-Transcribe-2-Nano-532MB-Comparison

## Resumen

Cohere Transcribe 2 Nano · 532.06 MB Research Comparison es un checkpoint derivado de CohereLabs/cohere-transcribe-2.0-nano, publicado por inspiredlabs para tareas de reconocimiento automático del habla (ASR) en inglés. Se trata de una versión cuantizada a INT8 con una corrección de rango ocho (seed 4198) obtenida mediante destilación recursiva, pensada exclusivamente para comparaciones offline de transcripción en inglés.

El modelo reduce el almacenamiento de pesos de 912.147.414 a 532.061.870 bytes (un 41,67 % menos), con una descarga completa de aproximadamente 535,5 MB incluyendo tokenizador y configuración. Es un derivado independiente, no oficial, del modelo Nano de Cohere Labs, y su propósito declarado es servir como referencia de investigación frente al modelo original, no como un sistema listo para producción.

Su relevancia radica en demostrar que la destilación recursiva y la cuantización INT8 pueden reducir el tamaño de un modelo ASR sin degradar la perplejidad de forma apreciable en el conjunto de evaluación empleado (1,6406 frente a 1,6479 del control), lo que resulta interesante para despliegues de transcripción en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline: cohere_asr_v2) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado personalizado, requiere loader incluido) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `cohere_asr_v2` y su naturaleza de modelo de reconocimiento automático del habla. El checkpoint deriva de CohereLabs/cohere-transcribe-2.0-nano mediante un proceso de destilación recursiva documentado en el repositorio de inspiredlabs, que incluye una corrección de rango ocho con semilla 4198 y pesos cuantizados a INT8.

El proceso de empaquetado es personalizado: el loader incluido convierte audio WAV o FLAC a 16 kHz mono y expande los pesos a FP32 en CPU para la inferencia. El modelo se distribuye junto con un archivo de sumas de verificación SHA256 y requiere mantener ambos archivos juntos. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación greedy.
- Transcripción en modo verbatim para inglés.
- Conversión de audio de entrada desde WAV o FLAC a 16 kHz mono mediante el loader incluido.
- Inferencia offline sin necesidad de inicio de sesión ni conexión a servicios externos.
- Ejecución en CPU (expansión de pesos a FP32), aunque la información no detalla requisitos de memoria ni latencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Evaluación comparativa de modelos ASR: el checkpoint permite medir perplejidad y edición de palabras frente al modelo Nano original usando el mismo audio y decodificación greedy, como se hizo en las 72 clips de LibriSpeech de 12 hablantes nuevos.
- Investigación en destilación recursiva: sirve como referencia reproducible para estudiar el efecto de la cuantización INT8 y la corrección de rango ocho sobre la calidad de transcripción.
- Transcripción offline en entornos con recursos limitados: al ocupar unos 535,5 MB completos y ejecutarse en CPU, puede desplegarse en máquinas sin GPU para procesar audio en inglés de forma local.
- Prototipado de pipelines de ASR en inglés: el loader incluido y el script `transcribe.py` permiten integrar la transcripción en flujos de prueba con audio WAV o FLAC.
- Validación de sumas de verificación y reproducibilidad: el repositorio incluye `SHA256SUMS` y avisos de modificación, útil para auditorías de artefactos en investigación.
- Benchmarking de latencia y memoria: el propio autor recomienda medir RAM y latencia por separado, por lo que el checkpoint sirve para caracterizar el coste de inferencia en CPU frente al modelo original.

## Benchmarks y rendimiento

| Métrica | Este checkpoint | Control teacher-only |
|---|---|---|
| Perplejidad (72 clips LibriSpeech, 12 hablantes nuevos) | 1,6406 | 1,6479 |
| Ediciones de palabra (de 849 palabras) | 12 | 12 |
| Tamaño de pesos | 532.061.870 bytes | 912.147.414 bytes |
| Reducción de almacenamiento | 41,67 % | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el loader expande los pesos a FP32 en CPU, por lo que la memoria necesaria depende de la implementación y no se cuantifica en la información.
- GPU recomendadas: no disponibles; el flujo documentado se ejecuta en CPU.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: el repositorio proporciona un loader propio y el script `transcribe.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que deben medirse por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inspiredlabs/Cohere-Transcribe-2-Nano-532MB-Comparison | no disponible | no disponible | Perplejidad 1,6406 en 72 clips LibriSpeech | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Perplejidad 1,6479 (control teacher-only) | no disponible en la información | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint está pensado solo para inferencia y comparaciones de investigación; no se declara apto para producción.
- Solo soporta inglés; no se ha establecido su rendimiento en otros idiomas.
- No se ha validado en conversaciones largas ni en audio de larga duración.
- La evaluación se limita a 72 clips de LibriSpeech de 12 hablantes nuevos, una muestra pequeña que no garantiza generalización.
- El empaquetado personalizado exige usar el loader incluido; no es compatible directamente con cargadores estándar sin adaptación.
- Los pesos se expanden a FP32 en CPU, lo que puede implicar un consumo de memoria superior al tamaño del archivo descargado.
- Es un derivado independiente no oficial de Cohere Labs; los avisos de modificación deben conservarse según la licencia Apache 2.0.
- Riesgo de sesgos y alucinaciones en transcripción: no documentado en la información disponible, pero aplicable a cualquier modelo ASR.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, aunque el propósito declarado del artefacto es la investigación.

## Enlaces

- Hugging Face: https://huggingface.co/inspiredlabs/Cohere-Transcribe-2-Nano-532MB-Comparison
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de destilación recursiva: https://github.com/inspiredlabs/recursive-distillation/blob/main/recursive-distillation.md
- Documento de comparación y limitaciones: https://github.com/inspiredlabs/recursive-distillation/blob/main/docs/COHERE_GATED.md
