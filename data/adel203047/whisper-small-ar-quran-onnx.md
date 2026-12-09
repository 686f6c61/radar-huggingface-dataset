# adel203047/whisper-small-ar-quran-onnx

## Resumen

whisper-small-ar-quran-onnx es una exportación a ONNX del modelo deepdml/whisper-small-ar-quran-mix-norm, un Whisper small (OpenAI) afinado para reconocimiento automático de habla (ASR) de recitación coránica en árabe. El autor, adel203047, parte de ese checkpoint y lo afina adicionalmente con unas 37.000 grabaciones de lectores ordinarios, usuarios de la aplicación Tarteel y un 20% de recitadores profesionales, para después exportarlo y publicarlo con el objetivo de ejecutarse en el navegador vía transformers.js sobre WASM.

La relevancia del modelo es práctica: ofrece una alternativa ligera (2,6 GB de repositorio, encoder de 353 MB en fp32 y decoder cuantizado de 196 MB en q8) que puede correr del lado del cliente sin GPU, algo poco habitual en ASR especializado en árabe coránico. El modelo base es whisper-small, con arquitectura transformer encoder-decoder y una ventana de contexto de audio de 30 segundos por segmento, heredada de Whisper.

La ficha se limita a lo declarado en la model card y en los metadatos de Hugging Face; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a ONNX |
| Parametros totales | no disponible (Whisper small: ~244 M en el modelo original; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s por segmento) |
| Tipos de cuantizacion | fp32 (encoder y decoder), q8 / uint8 dynamic quantization (decoder) |
| Idiomas soportados | ar (árabe) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un Whisper small estándar (transformer encoder-decoder con atención completa) que parte de deepdml/whisper-small-ar-quran-mix-norm, a su vez un fine-tuning de openai/whisper-small sobre recitación coránica. Sobre esa base, el autor realizó un afinamiento adicional con aproximadamente 37.000 clips: la mayoría de usuarios de la app Tarteel (dataset tarteel-ai/tlog, CC-BY-4.0), usuarios de Tarteel.io y un 20% de recitadores profesionales. Las etiquetas se revisaron contra el audio y se escribieron sin diacríticos, siguiendo el estilo del modelo base. Algunos clips se cortaron en una pausa y se etiquetaron por mitades, de modo que el modelo aprende a detenerse donde termina el habla.

El entrenamiento se ejecutó durante 3.500 pasos con learning rate 5e-6 y optimizador Adafactor. Los versos y lectores usados en los tests quedaron fuera del entrenamiento (held out). La exportación se hizo para transformers.js 3.8.1 sobre WASM; el encoder se mantiene en fp32 porque WASM carece de un operador que necesita el encoder cuantizado, mientras que el decoder se ofrece en q8 (cuantización dinámica de ONNX Runtime, pesos uint8) y en fp32.

## Capacidades

- Reconocimiento automático de habla (ASR) en árabe, especializado en recitación coránica.
- Transcripción de audio a texto en árabe sin diacríticos.
- Detección implícita de pausas: el modelo tiende a detenerse donde termina el habla, por el etiquetado por mitades durante el entrenamiento.
- Ejecución en navegador mediante transformers.js sobre WASM, sin GPU.
- Soporte de cuantización q8 en el decoder para reducir peso y requisitos de memoria.
- No se declaran capacidades de tool calling, agentes, visión, audio más allá de ASR ni modos de razonamiento.
- Capacidad multilingüe limitada al árabe; no se documentan otros idiomas.

## Casos de uso

- Transcripción de recitación coránica en aplicaciones móviles o web: el modelo puede convertir audio de recitadores en texto árabe sin diacríticos, con un WER medido del 16,6% en lectores ordinarios y del 10,0% en recitadores profesionales, lo que lo hace adecuado para herramientas de seguimiento de recitación.
- Corrección y seguimiento de recitación (tajwid y memorización): al transcribir lo recitado, una aplicación puede comparar con el texto esperado y señalar errores; el modelo se entrenó con clips de usuarios de Tarteel, un caso de uso directamente alineado.
- Procesamiento por lotes de archivos de audio coránico: con el decoder q8 y ejecución en CPU/WASM, se pueden transcribir grandes volúmenes de grabaciones sin infraestructura GPU.
- Aplicaciones web sin backend de inferencia: al ejecutarse en el navegador con transformers.js, permite ofrecer transcripción local sin enviar audio a servidores, útil por privacidad y latencia.
- Investigación en ASR de árabe dialectal y coránico: sirve como línea base ligera y reproducible para comparar con modelos mayores o con enfoques de diacritización.
- Indexación y búsqueda de contenido audiovisual religioso: transcribir sermones o recitaciones para hacerlos buscables en texto.
- Herramientas educativas de aprendizaje del árabe coránico: transcripción de audio de estudiantes para evaluar pronunciación y pausas, aprovechando la tendencia del modelo a detenerse en los límites del habla.

## Benchmarks y rendimiento

La model card publica word error rate (WER) medido con los mismos fragmentos de audio y ajustes de decodificación para todos los modelos, con conjuntos de test no usados en entrenamiento ni en selección de checkpoint.

| Modelo | Lectores ordinarios, 451 grabaciones¹ | Profesional (Maher Al-Muaiqly), 500 ayat |
|---|---|---|
| tarteel-ai/whisper-base-ar-quran | 28,1% | 18,4% |
| deepdml/whisper-small-ar-quran-mix-norm | 17,6% | 10,7% |
| este modelo | 16,6% | 10,0% |

Además, en transformers.js con el decoder q8, sobre 100 de esas grabaciones: 28,1% (whisper-base), 14,9% (deepdml) y 13,6% (este modelo).

¹ Dataset sobolev210/quran-recitation-errors (MIT), parte Hafs: 57 lectores no profesionales.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de archivos, el encoder fp32 ocupa 353 MB y el decoder q8 196 MB (unos 549 MB en disco para la configuración recomendada). En fp32 completo, el decoder suma 775 MB adicionales.
- GPU recomendadas: no se documentan; el modelo está pensado para ejecución en CPU vía WASM en el navegador.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB en la configuración fp32 encoder + q8 decoder), aunque no se publican requisitos oficiales.
- Opciones de despliegue: transformers.js 3.8.1 sobre WASM (soporte declarado); al ser ONNX, podría desplegarse con ONNX Runtime, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (lectores ordinarios) | WER (profesional) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo (whisper-small-ar-quran-onnx) | no disponible (~244 M, Whisper small) | no disponible (ventanas de 30 s) | 16,6% | 10,0% | apache-2.0 | Hugging Face, ONNX |
| deepdml/whisper-small-ar-quran-mix-norm | no disponible (~244 M, Whisper small) | no disponible (ventanas de 30 s) | 17,6% | 10,7% | apache-2.0 | Hugging Face |
| tarteel-ai/whisper-base-ar-quran | no disponible (~74 M, Whisper base) | no disponible (ventanas de 30 s) | 28,1% | 18,4% | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Especializado exclusivamente en árabe coránico; no se declaran otros idiomas ni dominios, por lo que su uso fuera de recitación coránica probablemente degrade el rendimiento.
- Escribe árabe sin diacríticos; no sirve para tareas que requieran vocalización completa.
- El encoder no está cuantizado porque WASM carece del operador necesario para el encoder cuantizado; esto limita la reducción de tamaño en ese componente.
- El WER medido en lectores ordinarios es del 16,6%, lo que implica errores frecuentes en audio no profesional o ruidoso.
- No se documentan sesgos específicos, pero al entrenarse con grabaciones de usuarios de apps y recitadores, puede tener menor cobertura de dialectos o estilos de recitación no representados.
- Riesgo de alucinación: como todo modelo de ASR generativo, puede producir texto plausible no presente en el audio, especialmente en silencios o audio degradado.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (tarteel-ai/tlog es CC-BY-4.0) y del modelo base.
- La fecha de creación del repositorio (2026-12-06) y el reducido número de descargas (36) sugieren poca validación comunitaria; no hay likes ni incidencias reportadas.
- No se publican requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adel203047/whisper-small-ar-quran-onnx
- Modelo base: https://huggingface.co/deepdml/whisper-small-ar-quran-mix-norm
- Dataset de entrenamiento: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de evaluación: https://huggingface.co/datasets/sobolev210/quran-recitation-errors
- Modelo comparable: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Librería transformers.js: https://github.com/huggingface/transformers.js
