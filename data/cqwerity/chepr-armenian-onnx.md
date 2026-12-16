# cqwerity/chepr-armenian-onnx

## Resumen

Chepr Armenian ONNX es un modelo experimental de reconocimiento automático del habla (ASR) para armenio oriental, publicado por el usuario cqwerity. Se trata de un ajuste fino de davitlive5/Lapillus-v2, un FastConformer híbrido RNN-T/CTC de aproximadamente 115 millones de parámetros, que a su vez deriva de stt_hy_fastconformer_hybrid_large_pc de NVIDIA. En esta variante solo se conserva la rama RNN-T y los pesos se exportan a ONNX en precisión FP32 y en cuantización dinámica int8.

El modelo está pensado para la app de dictado Chepr y se ha entrenado específicamente con habla conversacional cotidiana (pódcasts, programas de comedia y tertulia, entrevistas de radio y grabaciones privadas), unas 17 horas mezcladas con audio de FLEURS en armenio. Su relevancia radica en que cubre un nicho poco servido (ASR conversacional en armenio) y se distribuye en ONNX para integración ligera en aplicaciones de escritorio o móvil.

Es importante señalar que las transcripciones de entrenamiento son pseudoetiquetas generadas por Gemini, no transcripciones humanas, y que las métricas publicadas miden la concordancia con Gemini, no con referencias humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC (solo rama RNN-T en esta variante) |
| Parametros totales | ~115 M (modelo base Lapillus-v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 80-bin log-mel, tensor [B, 80, T]) |
| Tipos de cuantizacion | FP32 y int8 dinámico (QUInt8; convoluciones del encoder en float) |
| Idiomas soportados | armenio oriental (hy) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder y decoder/joint, en FP32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer de NVIDIA en configuración híbrida RNN-T/CTC, heredada de stt_hy_fastconformer_hybrid_large_pc a través de Lapillus-v2. En esta exportación se mantiene únicamente la rama RNN-T. El encoder consume características log-mel de 80 bins con tensor `audio_signal` [B, 80, T] y `length`; el decoder/joint consume `encoder_outputs`, `targets`, `target_length` y dos estados LSTM. El vocabulario es de 1024 tokens, con el token blank en el id 1024.

El ajuste fino se realizó sobre aproximadamente 17 horas de habla conversacional (pódcasts, comedia y tertulias, entrevistas de radio y un conjunto pequeño de grabaciones privadas) mezcladas con audio de entrenamiento de FLEURS en armenio. Se entrenaron todas las capas durante 2800 pasos con una tasa de aprendizaje máxima de 4e-5. Un detalle crítico: las transcripciones del habla conversacional son pseudoetiquetas generadas por Gemini, no transcripciones humanas, y se eliminaron los sonidos de duda. No se incluyen audio ni transcripciones en el repositorio.

## Capacidades

- Reconocimiento automático del habla en armenio oriental (hy), con foco en habla conversacional espontánea.
- Transcripción de audio de pódcasts, programas de radio, entrevistas y tertulias.
- Decodificación RNN-T con ajuste de penalización de blank (restar 1.0 a la puntuación del blank antes de elegir el mejor token).
- Ejecución en ONNX Runtime con pesos FP32 o int8 dinámico, apta para despliegue en entornos con recursos limitados.
- No soporta visión, audio más allá de ASR, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de transcripción.
- Capacidad multilingüe: no disponible (solo armenio).

## Casos de uso

- Dictado en aplicaciones de escritorio o móvil: el modelo puede integrarse en la app Chepr (o similares) para transcribir voz a texto en armenio oriental, usando ONNX Runtime para ejecución local sin depender de la nube.
- Transcripción de pódcasts y programas de radio en armenio: el ajuste fino con habla conversacional (pódcasts, comedias, entrevistas) lo hace adecuado para generar transcripciones de episodios completos, aunque conviene revisar manualmente por las pseudoetiquetas de entrenamiento.
- Subtitulado y archivado de contenido audiovisual armenio: con pesos int8 y ONNX, puede desplegarse en servidores modestos para procesar lotes de audio y producir transcripciones indexables.
- Investigación en ASR de bajos recursos: sirve como punto de partida o línea base para experimentos con armenio, dado su tamaño manejable (115 M) y su licencia permisiva CC BY 4.0.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de conversaciones para personas con discapacidad auditiva en contextos de habla armenia cotidiana.
- Evaluación comparativa de decodificadores: al exponer encoder y decoder/joint por separado en ONNX, permite probar distintas penalizaciones de blank y estrategias de decodificación (el autor documenta que con penalización 2.0 o superior el modelo añade texto no dicho).

## Benchmarks y rendimiento

Tasa de error de carácter (CER), int8, clips completos, tratando `և` y `եւ` como equivalentes. Las 23 grabaciones de test no se usaron en entrenamiento ni ajuste y se puntuaron una sola vez; sus referencias son también pseudoetiquetas de Gemini, por lo que las cifras miden concordancia con Gemini, no con un humano.

| Audio de test | Lapillus-v2 | Chepr | Chepr + penalización de blank 1.0 |
|---|---|---|---|
| Programas ausentes del entrenamiento (13 vídeos) | 12.16 | 10.77 | 10.27 |
| Episodios de pódcast (10 vídeos) | 14.99 | 14.01 | 12.93 |
| Conjunto total | 13.59 | 12.41 | 11.61 |

Una muestra de FLEURS en armenio (habla leída) permanece sin cambios: CER 4.6 antes y 4.5 después. La penalización de blank es un ajuste del decodificador, no parte de los ficheros: restar 1.0 a la puntuación del blank antes de elegir el mejor token. A partir de 2.0 el modelo añade texto que no se dijo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0.7 GB en total (FP32 + int8); con pesos int8 el modelo cabe holgadamente en menos de 1 GB de memoria, y en FP32 en torno a 0.5-1 GB adicionales según el lote y la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente orientado a ejecución local en hardware modesto.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con soporte ONNX Runtime); también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), con soporte para ejecución en CPU y GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (armenio, referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chepr Armenian ONNX (este) | ~115 M | no disponible | 11.61 (total, con penalización blank) | CC BY 4.0 | ONNX en HF |
| davitlive5/Lapillus-v2 | ~115 M | no disponible | 13.59 (total) | CC BY 4.0 | HF (modelo base) |
| NVIDIA stt_hy_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible | no disponible en la información | HF (modelo original) |

La comparativa se limita a los modelos de la cadena de derivación documentada; no se dispone de datos de otros modelos ASR en armenio en la información proporcionada.

## Limitaciones y advertencias

- Las transcripciones de entrenamiento son pseudoetiquetas de Gemini, no humanas; los benchmarks miden concordancia con Gemini y pueden no reflejar la precisión real frente a transcripciones humanas.
- Riesgo de alucinación: con penalización de blank de 2.0 o superior, el modelo añade texto que no se dijo; el autor recomienda usar 1.0.
- El modelo está ajustado a habla conversacional con sonidos de duda eliminados; puede degradarse en habla leída, con ruido o con acentos no representados en el conjunto de entrenamiento.
- Cobertura lingüística limitada exclusivamente al armenio oriental (hy); no soporta otros idiomas.
- El presentador del pódcast aparece en el entrenamiento, pero los invitados con nombre no; el rendimiento puede variar según la voz del hablante.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a davitlive5 (Lapillus-v2) y a NVIDIA (modelo base).
- Modelo marcado como experimental por el autor; no se han publicado mediciones de latencia, throughput ni robustez en producción.
- El repo no incluye audio ni transcripciones; cualquier evaluación adicional requiere datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cqwerity/chepr-armenian-onnx
- Modelo base Lapillus-v2: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
