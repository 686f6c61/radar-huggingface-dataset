# KlangAI/pianissimo-no

## Resumen

Pianissimo-no es un modelo de reconocimiento automático del habla (ASR) para noruego, desarrollado por Klang AI. Se trata de un ajuste fino (finetune) del modelo NVIDIA Parakeet TDT 0.6B v3, una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) de 600 millones de parámetros. El modelo cubre los dos estándares escritos del noruego, Bokmål y Nynorsk, seleccionables mediante el parámetro `target_lang` en la API de NeMo.

El modelo destaca por su rendimiento en un idioma con recursos limitados: según la model card, alcanza un 13,8 % de tasa media de error por palabra (WER) en quince conjuntos de evaluación noruegos (10,4 % en los nueve de Bokmål y 18,8 % en los seis de Nynorsk), el mejor resultado entre los modelos abiertos y cerrados que probaron. Además, ofrece velocidad de inferencia muy alta (más de 3.600× tiempo real en una H100 y 500× en una L4) y soporta puntuación, mayúsculas y marcas de tiempo a nivel de palabra.

Es relevante porque el noruego suele estar infrarrepresentado en los sistemas ASR multilingües, y este modelo se publica bajo licencia CC BY 4.0 con variantes cuantizadas para servidor, portátil y móvil (ONNX, GGUF, MLX, CoreML), lo que facilita su despliegue local y el control de las grabaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer), basada en NVIDIA Parakeet TDT 0.6B v3 |
| Parametros totales | 600 millones (0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (ONNX); 8-bit, 4-bit, bf16, fp32 (MLX); 8-bit, fp16 (CoreML); Q8_0, Q5_K_M, Q4_K_M, F16, F32 (GGUF) |
| Idiomas soportados | Noruego: Bokmål (nb) y Nynorsk (nn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | NeMo/PyTorch (modelo principal), ONNX, GGUF, MLX, CoreML |

## Arquitectura y entrenamiento

El modelo se construye sobre NVIDIA Parakeet TDT 0.6B v3, un modelo ASR que combina un encoder FastConformer con un decodificador TDT. La decodificación TDT predice conjuntamente tokens y duraciones, lo que permite un alineamiento más eficiente que los transductores clásicos y habilita marcas de tiempo a nivel de palabra. El modelo tiene 600 millones de parámetros y se distribuye en el repositorio con un tamaño de 2,5 GB (pesos fp32 de unos 2,53 GB).

El entrenamiento consistió en un ajuste fino sobre el modelo base de NVIDIA para adaptarlo al noruego en sus dos estándares. La model card referencia un artículo técnico del autor (`research.klang.ai/papers/klang-pianissimo-no/`) donde se detalla el proceso, pero en la información disponible no se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se detalla el uso de decodificación especulativa u otras innovaciones de inferencia más allá de la propia arquitectura TDT.

## Capacidades

- Transcripción de voz a texto en noruego, con soporte explícito de Bokmål y Nynorsk mediante el parámetro `target_lang`.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo a nivel de palabra y de segmento (`timestamps=True`).
- Phrase boosting / vocabulario personalizado: permite indicar nombres y términos (por ejemplo, "Klang AI", "Stortinget", "Universitetet i Bergen") para mejorar su ortografía; distingue mayúsculas y minúsculas.
- Procesamiento por lotes (`batch_size`) para múltiples grabaciones.
- Ejecución en GPU, CPU (ONNX, GGUF) y Apple silicon (MLX), además de Apple Neural Engine (CoreML).
- No se documentan capacidades de traducción, diarización de hablantes ni reconocimiento de emociones.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir grabaciones de 16 kHz mono en texto con puntuación y marcas de tiempo, útil para generar actas con referencias temporales en entornos noruegos.
- Subtitulado automático: las marcas de tiempo a nivel de palabra permiten alinear subtítulos con precisión en vídeos y pódcasts en Bokmål o Nynorsk.
- Atención al cliente y centros de contacto: la alta velocidad (más de 3.600× tiempo real en H100) permite transcribir grandes volúmenes de llamadas en tiempo casi real para análisis de calidad y búsqueda.
- Aplicaciones móviles y de escritorio: las variantes CoreML (649 MB en 8-bit) y GGUF (489 MB en Q4_K_M) permiten dictado y notas de voz en el propio dispositivo, manteniendo las grabaciones bajo control del usuario.
- Investigación lingüística y corpus: el soporte de ambos estándares escritos facilita la creación de corpus transcritos y el análisis comparativo entre Bokmål y Nynorsk.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido audiovisual noruego, con despliegue en servidor o local según requisitos de privacidad.
- Integración en pipelines de datos: el vocabulario personalizado (phrase boosting) ayuda a transcribir correctamente nombres propios, instituciones y terminología específica en dominios como administración pública o sanidad.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card. La media global es del 13,8 % (10,4 % en nueve conjuntos de Bokmål y 18,8 % en seis de Nynorsk). La tabla siguiente recoge el WER por versión cuantizada sobre 200 clips de Bokmål y 200 de Nynorsk:

| Version | Ejecuta en | Descarga | WER Bokmål (%) | WER Nynorsk (%) |
|---|---|---:|---:|---:|
| Original fp32 (este modelo) | PyTorch y NeMo | 2.53 GB | 12.0 | 18.6 |
| ONNX int8 | CPU | 720 MB | 12.4 | 18.6 |
| ONNX int4 | CPU | 561 MB | 12.3 | 19.3 |
| ONNX fp16 | CPU | 1.50 GB | 12.0 | 18.5 |
| ONNX fp32 | CPU | 2.60 GB | 12.0 | 18.5 |
| MLX 8-bit | Apple silicon GPU | 768 MB | 12.1 | 18.5 |
| MLX 4-bit | Apple silicon GPU | 537 MB | 12.1 | 20.0 |
| MLX bf16 | Apple silicon GPU | 1.26 GB | 12.0 | 18.5 |
| MLX fp32 | Apple silicon GPU | 2.53 GB | 12.0 | 18.5 |
| CoreML 8-bit | Apple Neural Engine | 649 MB | 11.8 | 19.7 |
| CoreML fp16 | Apple Neural Engine | 1.24 GB | 12.0 | 19.7 |
| GGUF Q8_0 | CPU/GPU con transcribe.cpp | 744 MB | 12.0 | 18.3 |
| GGUF Q5_K_M | CPU/GPU con transcribe.cpp | 553 MB | 12.4 | 18.2 |
| GGUF Q4_K_M | CPU/GPU con transcribe.cpp | 489 MB | 12.1 | 19.5 |
| GGUF F16 | CPU/GPU con transcribe.cpp | 1.26 GB | 12.1 | 18.5 |
| GGUF F32 | CPU/GPU con transcribe.cpp | 2.53 GB | 12.1 | 18.5 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. La comparación con modelos competidores se limita a la afirmación de la model card de ser el mejor resultado entre los modelos abiertos y cerrados probados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ocupa unos 2,53 GB de pesos; en fp16 o bf16, aproximadamente 1,26 GB. Las variantes int8 (720 MB) e int4 (561 MB) reducen aún más el consumo.
- GPU recomendadas: NVIDIA H100 (más de 3.600× tiempo real) y L4 (500× tiempo real) según la model card. Cualquier GPU con suficiente memoria para los pesos puede ejecutarlo.
- Cabe en GPU de consumo: sí, con 2,53 GB de pesos en fp32 el modelo entra holgadamente en GPUs consumer con 4 GB o más de VRAM; las variantes cuantizadas permiten incluso ejecución en CPU.
- Opciones de despliegue: NeMo con PyTorch (GPU/CPU), ONNX Runtime (Windows, Linux, Mac), GGUF con `transcribe.cpp` (CPU o GPU), MLX en Apple silicon y CoreML en Apple Neural Engine.
- Latencia y throughput: más de 3.600× tiempo real en una H100 y 500× en una L4; no se proporcionan cifras de latencia absoluta por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KlangAI/pianissimo-no | 0.6B | No disponible | Noruego (nb, nn) | CC BY 4.0 | Hugging Face, variantes ONNX/GGUF/MLX/CoreML |
| KlangAI/pianissimo-sv | No disponible en la información | No disponible | Sueco | CC BY 4.0 | Hugging Face |
| KlangAI/pianissimo-da | No disponible en la información | No disponible | Danés | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | No disponible | Multilingüe (modelo base) | No disponible en la información | Hugging Face |

La información disponible no incluye cifras de WER de los modelos comparables ni de otros sistemas ASR noruegos, por lo que no es posible una comparación numérica directa más allá de la afirmación del autor de superar a los modelos abiertos y cerrados probados.

## Limitaciones y advertencias

- Solo cubre noruego (Bokmål y Nynorsk); no es un modelo multilingüe y no debe usarse para otros idiomas.
- El WER es notablemente superior en Nynorsk (18,8 % de media) que en Bokmål (10,4 %), lo que refleja el menor volumen de datos disponibles para ese estándar.
- Riesgo de alucinación y errores en nombres propios, términos técnicos y audio con ruido o acentos no representados; el phrase boosting mitiga parcialmente este problema.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución al autor.
- La API de NeMo requiere pasar el audio como arrays (no rutas de archivo) cuando se usa `target_lang`; intentar pasar rutas provoca un error.
- Las variantes int4 (ONNX int4 y MLX 4-bit) degradan el WER en Nynorsk (19,3 % y 20,0 % respectivamente), por lo que conviene evaluar el equilibrio precisión/tamaño según el caso.
- No se documentan sesgos específicos ni evaluaciones de robustez ante acentos, ruido o habla espontánea más allá de los conjuntos de prueba citados.
- El modelo está entrenado para audio de 16 kHz mono; otras tasas de muestreo requieren remuestreo previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no
- Demo: https://klang.ai/pianissimo-no/#try-pianissimo
- Artículo técnico: https://research.klang.ai/papers/klang-pianissimo-no/
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión ONNX: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Versión MLX 8-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Versión MLX 4-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-4bit
- Versión MLX bf16: https://huggingface.co/KlangAI/pianissimo-no-mlx
- Versión MLX fp32: https://huggingface.co/KlangAI/pianissimo-no-mlx-fp32
- Versión CoreML: https://huggingface.co/KlangAI/pianissimo-no-coreml
- Versión GGUF: https://huggingface.co/KlangAI/pianissimo-no-gguf
- Modelo para sueco: https://huggingface.co/KlangAI/pianissimo-sv
- Modelo para danés: https://huggingface.co/KlangAI/pianissimo-da
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
