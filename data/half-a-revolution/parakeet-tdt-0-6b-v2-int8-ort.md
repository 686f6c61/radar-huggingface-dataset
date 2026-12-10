# Half-a-Revolution/parakeet-tdt-0.6b-v2-int8-ort

## Resumen

Parakeet TDT 0.6B v2 int8 ORT es una adaptación del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v2 de NVIDIA, convertido al formato nativo de ONNX Runtime (`.ort`) y cuantizado a 8 bits. Lo publica el desarrollador independiente Half-a-Revolution para que su aplicación de notas, lnxy, pueda ejecutar dictado en local en iPhone y iPad. El problema que resuelve es de formato y despliegue: las librerías iOS de ONNX Runtime que usa la app (una build mínima de Moonshine Voice 1.23.2) solo cargan ficheros `.ort`, y no existía un publicador estable con estos grafos en ese formato.

El modelo subyacente es un sistema ASR de arquitectura TDT (token-and-duration transducer) con unos 0,6 mil millones de parámetros, entrenado por NVIDIA para inglés. La conversión no altera los pesos: parte del export ONNX de Ilya Stupakov (onnx-asr) ya cuantizado a 8 bits, y solo cambia el contenedor mediante `convert_onnx_models_to_ort` con optimización fija para CPU y plataforma ARM.

Es relevante para desarrolladores que necesiten ASR en inglés dentro de apps móviles o entornos embebidos con ONNX Runtime, porque ofrece un paquete de 0,7 GB con hashes SHA-256 verificables, licencia CC BY 4.0 y transcripciones verificadas palabra por palabra frente al export `.onnx` original en 12 clips de LibriSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (token-and-duration transducer); encoder + decoder-joint |
| Parametros totales | aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del encoder; no especificada) |
| Tipos de cuantizacion | int8 (export de onnx-asr, pesos sin cambios de valor) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.ort` (ONNX Runtime), con `vocab.txt` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un transducer TDT de NVIDIA: un encoder que consume características log-mel de 128 bandas según el formato de NeMo, seguido de un decodificador conjunto (decoder-joint) que realiza decodificación greedy token-and-duration. Esta variante TDT predice simultáneamente el token y su duración, lo que permite emitir varios tokens por paso y mejora la eficiencia frente a transductores clásicos. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están recogidos en la información disponible y remiten a la model card original de NVIDIA.

La contribución de este repositorio es exclusivamente de empaquetado. Los grafos `encoder-model.int8.onnx` y `decoder_joint-model.int8.onnx` de onnx-asr se convirtieron con onnxruntime 1.23.2 usando `--optimization_style Fixed --target_platform arm`, con optimizaciones de grafo a nivel "all" que fusionan `MatMulInteger` en `MatMulIntegerToFloat` y `DynamicQuantizeMatMul`. El autor verificó que todos los operadores están registrados en el runtime iOS de Moonshine 0.1.6, que la salida del encoder `.ort` coincide byte a byte con la del `.onnx` en la misma entrada, y que las transcripciones de 12 clips de LibriSpeech son idénticas palabra por palabra. La conversión no es reproducible byte a byte entre ejecuciones, por lo que los ficheros se fijan por SHA-256.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio, con salida de texto.
- Decodificación greedy token-and-duration (TDT), que reduce pasos de decodificación frente a esquemas autoregresivos token a token.
- Ejecución en local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Compatible con el runtime iOS de Moonshine Voice 1.23.2 (build mínima), lo que habilita dictado on-device en iPhone y iPad.
- Verificación de integridad mediante SHA-256 de cada fichero.
- No soporta tool calling, agentes, visión, audio de entrada más allá del ASR ni modos de razonamiento extendido.

## Casos de uso

- Dictado on-device en apps iOS: integrado en una app de notas como lnxy, el modelo transcribe voz a texto sin enviar audio a servidores, usando los ficheros `.ort` cargados por el runtime de Moonshine y verificados por SHA-256 al descargarse.
- Subtitulado local de reuniones o clases en inglés: el modelo procesa el audio capturado y genera transcripciones en el propio dispositivo, útil cuando la privacidad impide usar APIs externas.
- Transcripción de notas de voz en entornos sin conectividad: al no requerir red en inferencia, sirve para grabaciones en campo, aviones o zonas con cobertura limitada.
- Indexación y búsqueda de audio pregrabado: transcribir archivos en lote para alimentar un índice de texto y permitir búsqueda sobre el contenido hablado.
- Asistentes de voz embebidos: la salida de texto puede alimentar un pipeline posterior de comandos o resúmenes, con la ventaja de que el ASR corre en local y reduce la latencia de ida y vuelta.
- Prototipado de ASR en ARM: al estar optimizado para CPU ARM con fusión de operadores, es adecuado para validar flujos de transcripción en dispositivos de bajos recursos antes de pasar a producción.
- Cumplimiento normativo en sectores regulados: al mantener el audio en el dispositivo y publicarse bajo CC BY 4.0, facilita auditorías de tratamiento de datos y despliegues con atribución clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de equivalencia: salida del encoder `.ort` idéntica byte a byte a la del `.onnx` y transcripciones idénticas en 12 clips de LibriSpeech. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB; el encoder int8 ocupa 652.576.616 bytes y el decoder-joint 9.011.312 bytes.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los grafos, el consumo de memoria debe situarse en el orden de cientos de MB, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; la conversión está orientada a CPU ARM, no a GPU.
- Cabe en dispositivos de consumo: sí, está pensado para iPhone y iPad mediante el runtime iOS de Moonshine Voice 1.23.2; no se documenta compatibilidad con GPU de consumo como RTX 4090.
- Opciones de despliegue: ONNX Runtime (formato `.ort`), en particular la build mínima de Moonshine Voice para iOS; también puede ejecutarse con el runtime ONNX Runtime completo, según la verificación del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Parakeet TDT 0.6B v2 int8 ORT (este) | ~0,6B | no disponible | en | CC BY 4.0 | `.ort` int8 | Optimizado para CPU ARM e iOS |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | no disponible | en | CC BY 4.0 | NeMo | Modelo original de NVIDIA |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | no disponible | en | CC BY 4.0 | `.onnx` int8 | Export y cuantización de onnx-asr (MIT) |

Las tres variantes comparten pesos y arquitectura; difieren en el contenedor y en el objetivo de despliegue. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- La cuantización a 8 bits puede reducir ligeramente la precisión frente al modelo completo, según advierte el autor.
- Las limitaciones de sesgo, alucinación y datos de entrenamiento del modelo original de NVIDIA se heredan y no se detallan aquí; remiten a su model card.
- La conversión no es reproducible byte a byte entre ejecuciones; la integridad depende de los SHA-256 publicados, no de la receta.
- El uso comercial está permitido bajo CC BY 4.0, pero exige atribución a NVIDIA, a Ilya Stupakov (export y cuantización) y a esta conversión; no implica respaldo de NVIDIA.
- Depende de un runtime concreto (build mínima de ONNX Runtime en Moonshine Voice 1.23.2) para el caso iOS; otros runtimes pueden no cargar los grafos si no registran los mismos operadores.
- No se documentan cifras de latencia, throughput ni WER, por lo que la evaluación en producción requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Half-a-Revolution/parakeet-tdt-0.6b-v2-int8-ort
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Export ONNX y cuantización de onnx-asr: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Moonshine Voice: https://github.com/moonshine-ai/moonshine
- Aplicación lnxy: https://halfarevolution.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
