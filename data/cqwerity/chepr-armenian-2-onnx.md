# cqwerity/chepr-armenian-2-onnx

## Resumen

Chepr 2 Armenian ONNX es un modelo de reconocimiento automático del habla (ASR) para armenio oriental, desarrollado por el usuario cqwerity como parte de la aplicación de dictado Chepr. Se trata de un ajuste fino de davitlive5/Lapillus-v2, un FastConformer híbrido RNN-T/CTC de 115 millones de parámetros, que a su vez deriva del modelo de NVIDIA stt_hy_fastconformer_hybrid_large_pc. En esta versión solo se exporta y utiliza la rama RNN-T, en formato ONNX para inferencia optimizada.

El modelo está entrenado específicamente para habla conversacional cotidiana y para mejorar el reconocimiento de nombres propios armenios, un punto débil típico de los sistemas ASR en idiomas con menor representación. La versión 2 incorpora aproximadamente 38,6 horas de habla conversacional (programas de radio, pódcasts, espacios de comedia y paneles, además de grabaciones privadas) mezcladas con audio de entrenamiento de FLEURS en armenio, más unas 2 horas de frases sintéticas con nombres y apellidos armenios generadas mediante TTS.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino y cuantización de un modelo ASR de NVIDIA para un idioma de bajos recursos, con resultados medidos de forma transparente (aunque con referencias generadas por máquina) y una licencia permisiva CC BY 4.0 que facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC (solo rama RNN-T en esta versión) |
| Parametros totales | 115 millones (heredados del modelo base Lapillus-v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana dependiente de la longitud del audio de entrada) |
| Tipos de cuantizacion | FP32 y int8 dinámico (QUInt8); las convoluciones del encoder permanecen en float |
| Idiomas soportados | Armenio (hy), variante oriental |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (hy-encoder.onnx, hy-decoder_joint.onnx y variantes .int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer híbrida RNN-T/CTC de NVIDIA, con un encoder convolucional-aumentado de tipo transformer y un decoder/joint RNN-T que incluye dos estados LSTM. En esta exportación ONNX solo se emplea la rama RNN-T. El encoder recibe características log-mel de 80 bins con forma [B, 80, T] y longitudes; el decoder/joint recibe encoder_outputs, targets, target_length y los dos estados LSTM. El vocabulario original de 1024 tokens se mantiene, con el token blank en el id 1024.

El entrenamiento se realizó sobre aproximadamente 38,6 horas de habla conversacional (programas de radio, pódcasts, comedia, paneles y un pequeño conjunto de grabaciones privadas) mezcladas con audio de entrenamiento de FLEURS en armenio, más unas 2 horas (5%) de frases sintéticas con nombres y apellidos armenios generadas con la voz de davit312/piper-TTS-Armenian a tres velocidades. Un dato crítico: las transcripciones conversacionales son pseudoetiquetas generadas por Gemini, no transcripciones humanas, y se eliminaron los sonidos de duda. Se entrenaron todas las capas durante 8000 pasos con una tasa de aprendizaje máxima de 4e-5. No se incluyen audio ni transcripciones en el repositorio.

## Capacidades

- Reconocimiento automático del habla en armenio oriental, orientado a habla conversacional cotidiana.
- Mejora del reconocimiento de nombres propios y apellidos armenios gracias al entrenamiento con frases sintéticas.
- Inferencia en formato ONNX con variantes FP32 e int8 dinámico para despliegue ligero.
- Procesamiento de audio con características log-mel de 80 bins y vocabulario de 1024 tokens.
- No soporta tool calling, agentes, visión, audio generativo ni modos de razonamiento: es exclusivamente un modelo ASR.
- Capacidad multilingüe: no disponible; solo armenio (hy).

## Casos de uso

- Aplicaciones de dictado por voz en armenio: el modelo puede transcribir dictado continuo de usuarios en tiempo real, aprovechando su tamaño compacto (115M parámetros) y su exportación ONNX int8 para ejecutarse en dispositivos con recursos limitados.
- Transcripción de programas de radio y pódcasts en armenio: entrenado sobre habla conversacional de radio y pódcasts, es adecuado para generar transcripciones de contenido hablado espontáneo con un CER medido de 6,32 en el conjunto de prueba combinado.
- Subtitulado y accesibilidad para contenido audiovisual armenio: puede integrarse en pipelines de generación de subtítulos para vídeos y emisiones, con la ventaja de reconocer nombres propios que otros sistemas suelen fallar.
- Sistemas de atención al cliente con entrada de voz: el modelo puede transcribir consultas orales de usuarios armenios en centros de llamadas o asistentes virtuales, alimentando posteriormente un componente de comprensión del lenguaje.
- Herramientas de documentación clínica o legal con dictado: en escenarios donde el profesional dicta notas en armenio, el modelo ofrece transcripción local sin depender de servicios en la nube, gracias a su licencia permisiva y formato ONNX.
- Investigación en ASR para idiomas de bajos recursos: sirve como punto de partida reproducible para ajustar modelos FastConformer a otras lenguas o dominios, dado que el autor documenta el proceso de entrenamiento y las métricas de evaluación.

## Benchmarks y rendimiento

Los resultados publicados miden la tasa de error de caracteres (CER) en int8, con clips completos y tratando `և` y `եւ` como equivalentes. El conjunto de prueba son 34 extractos de radio de 17 vídeos de 6 programas no usados en entrenamiento ni ajuste, puntuados una sola vez. Las referencias son también pseudoetiquetas de Gemini, por lo que las cifras reflejan la concordancia con Gemini, no con un humano.

| Prueba | Chepr | Chepr 2 |
|---|---|---|
| Programas de armradiotv (A) | 8,24 | 8,02 |
| Programas de LratvakanRadio (B) | 5,09 | 4,96 |
| Conjunto combinado | 6,48 | 6,32 (2,6% menos errores, rango 95% de 0,3 a 4,6) |
| Muestra de FLEURS armenio | 4,5 | 4,6 |
| Nombres aislados o en frase, 75 nombres ausentes del entrenamiento (voz sintética) | 46% | 54% |

La mejora es inferior al 5% fijado de antemano para sustituir al primer modelo, por lo que ambos se ofrecen.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 115M parámetros, la variante FP32 ocupa aproximadamente 0,5 GB en pesos y la int8 alrededor de 0,15-0,2 GB; el consumo total en inferencia depende del tamaño del lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en GPUs de consumo como GTX 1060, RTX 2060, RTX 3050 o superiores, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con más de 2 GB de VRAM, y también en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), NeMo (para la versión original del modelo base), y conversión a otros runtimes compatibles con ONNX como TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chepr 2 Armenian ONNX | 115M | No disponible | 6,32 (conjunto combinado) | CC BY 4.0 | Hugging Face (ONNX) |
| Chepr Armenian ONNX (v1) | 115M | No disponible | 6,48 (conjunto combinado) | CC BY 4.0 | Hugging Face (ONNX) |
| davitlive5/Lapillus-v2 | 115M | No disponible | No disponible | No disponible | Hugging Face |
| NVIDIA stt_hy_fastconformer_hybrid_large_pc | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las transcripciones de entrenamiento y las referencias de evaluación son pseudoetiquetas generadas por Gemini, no transcripciones humanas; los CER publicados reflejan concordancia con Gemini y no con anotación humana.
- La mejora frente a la versión 1 es de solo el 2,6% en el conjunto combinado, por debajo del umbral del 5% fijado por el autor, y el rendimiento en FLEURS empeora ligeramente (4,6 frente a 4,5).
- El reconocimiento de nombres propios ausentes del entrenamiento es bajo: 54% de acierto en nombres sintéticos, lo que indica limitaciones claras en vocabulario abierto de nombres.
- El modelo está entrenado solo para armenio oriental; no cubre otras variantes del armenio ni otros idiomas.
- Solo se incluye la rama RNN-T; la rama CTC del modelo híbrido original no está disponible en esta exportación.
- La licencia CC BY 4.0 exige atribución a davitlive5 (Lapillus-v2) y a NVIDIA (modelo base) en cualquier uso.
- Es un modelo experimental y no se han publicado datos de latencia, throughput ni pruebas en producción.
- El repositorio no incluye audio ni transcripciones, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cqwerity/chepr-armenian-2-onnx
- Modelo base: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
- Versión 1: https://huggingface.co/cqwerity/chepr-armenian-onnx
- Voz TTS armenia: https://huggingface.co/davit312/piper-TTS-Armenian
