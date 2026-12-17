# jparedesDS/nemotron-3-diarization-onnx

## Resumen

`jparedesDS/nemotron-3-diarization-onnx` es una exportación ONNX con cuantización dinámica a int8 del modelo Nemotron 3 Diarization de NVIDIA (Streaming Sortformer v3), orientada a la diarización de hablantes en streaming con hasta 8 interlocutores. El modelo original es de NVIDIA; esta variante es una conversión no oficial mantenida por el desarrollador jparedesDS, pensada para ejecutarse en el navegador mediante onnxruntime-web (WASM).

La ficha corresponde a la tarea de diarización de hablantes y detección de actividad de voz, no a un modelo generativo de texto: no tiene ventana de contexto lingüístico ni parámetros en el sentido de un LLM, sino un pipeline de audio que segmenta y atribuye turnos de voz. Su relevancia radica en que reduce el peso del export fp32 a un único archivo ONNX de 107 MB, manteniendo la misma precisión medida y permitiendo inferencia en cliente sin servidor, lo que habilita subtítulos en directo con identificación de hablante en aplicaciones web.

La cuantización se aplica solo a operadores MatMul con `QInt8` dinámico, y el archivo conserva las mismas entradas, salidas y metadatos ONNX (valores por defecto de streaming y el embedding de silencio aprendido) que el export fp32 del que procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer v3 (diarización de hablantes en streaming, hasta 8 hablantes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; no disponible la ventana exacta) |
| Tipos de cuantizacion | int8 dinámico (QInt8) sobre operadores MatMul |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (archivo único `nemotron3_diar_v3_int8.onnx`, 107 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es Streaming Sortformer v3 de NVIDIA, una arquitectura de diarización de hablantes diseñada para operar en flujo continuo y separar hasta 8 hablantes simultáneos. Esta ficha no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO; esa información remite a la model card oficial de NVIDIA, que el autor cita explícitamente como fuente.

La innovación técnica de esta variante es la cadena de conversión: checkpoint original de NVIDIA, export fp32 a ONNX (procedente del proyecto `altunenes/parakeet-rs`), y cuantización dinámica mediante `onnxruntime.quantization.quantize_dynamic(..., weight_type=QuantType.QInt8, op_types_to_quantize=['MatMul'])`. El resultado conserva los metadatos ONNX del export fp32, incluidos los valores por defecto de streaming y el embedding de silencio aprendido, lo que permite sustituir el modelo fp32 por el int8 sin cambiar la interfaz de inferencia.

## Capacidades

- Diarización de hablantes en streaming con atribución de turnos de voz.
- Soporte de hasta 8 hablantes simultáneos.
- Detección de actividad de voz (voice activity detection) como pipeline declarado.
- Ejecución en navegador mediante onnxruntime-web (WASM), sin backend servidor.
- Compatibilidad de interfaz con el export fp32: mismas entradas, salidas y metadatos ONNX.
- No es un modelo de generación de texto: no ofrece razonamiento, código, matemáticas, tool calling ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Subtítulos en directo con identificación de hablante: el modelo atribuye cada segmento de voz a un hablante (hasta 8) en streaming, lo que permite etiquetar subtítulos en tiempo real en aplicaciones web; es el uso declarado por el autor en subany.video.
- Transcripción de reuniones y actas: al separar turnos de voz, facilita la generación de actas con intervenciones atribuidas, útil en herramientas de videoconferencia o grabación de clases.
- Procesado de audio en el cliente sin servidor: al ejecutarse con onnxruntime-web (WASM) en el navegador, permite diarizar grabaciones o flujos de micrófono sin enviar audio a infraestructura externa, lo que reduce costes y exposición de datos.
- Indexación y búsqueda de archivos de audio: la separación por hablante permite construir índices por interlocutor en archivos de entrevistas, podcast o llamadas, habilitando búsquedas del tipo "qué dijo el hablante 2".
- Análisis de llamadas y atención al cliente: la diarización previa a la transcripción permite distinguir agente y cliente en grabaciones de soporte, mejorando métricas de tiempo de habla y detección de turnos.
- Segmentación previa para pipelines de ASR: al marcar actividad de voz y hablante, el modelo puede alimentar un sistema de reconocimiento de voz posterior con segmentos ya separados, reduciendo errores de mezcla de interlocutores.
- Aplicaciones de accesibilidad: identificación de quién habla en tiempo real en entornos con varios interlocutores, mostrando etiquetas visuales sobre el audio capturado.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado int8 |
|---|---|---|
| AMI test set (16 reuniones) | Porcentaje de tiempo de subtítulo atribuido al hablante correcto | 98,2 % |
| VoxConverse test set (43 grabaciones) | Porcentaje de tiempo de subtítulo atribuido al hablante correcto | 96,7 % |

El autor indica que la versión int8 obtiene la misma puntuación que la versión fp32 en estos conjuntos. En Chrome sobre un AMD Ryzen 7 4800H, con 16 hilos WASM, el modelo se ejecuta a aproximadamente 6,3 veces el tiempo real y con un consumo de memoria de unos 0,9 GB.

## Requisitos de hardware

- Inferencia en navegador: onnxruntime-web (WASM); el autor reporta unos 0,9 GB de memoria y unas 6,3 veces el tiempo real en Chrome con 16 hilos WASM sobre AMD Ryzen 7 4800H.
- VRAM estimada: no disponible para GPU; al ejecutarse en WASM en el cliente no requiere VRAM dedicada en ese escenario.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a ejecución en CPU/navegador.
- Cabe en GPU de consumo: no disponible; el despliegue documentado es en navegador vía WASM.
- Opciones de despliegue: onnxruntime-web (WASM) en navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: aproximadamente 6,3 veces el tiempo real en el hardware y configuración citados.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jparedesDS/nemotron-3-diarization-onnx | Diarización streaming (Sortformer v3), int8 | Hasta 8 | ONNX (107 MB) | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | Diarización streaming (Sortformer v3), original | Hasta 8 | Checkpoint original de NVIDIA | OpenMDW-1.1 | Hugging Face |
| Export fp32 de altunenes/parakeet-rs | Diarización streaming, fp32 ONNX | Hasta 8 | ONNX fp32 | OpenMDW-1.1 (modelo base) | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa se limita a las tres variantes de la misma familia.

## Limitaciones y advertencias

- No es una versión oficial de NVIDIA: el modelo, los pesos y la licencia son de NVIDIA, pero la conversión ONNX int8 la mantiene jparedesDS y no cuenta con respaldo oficial.
- La model card remite a la documentación de NVIDIA para las notas de sesgo, explicabilidad, seguridad y privacidad; esta ficha no las reproduce.
- El límite de hablantes es de 8; no se documenta el comportamiento con más interlocutores.
- Los idiomas soportados no están disponibles en la información proporcionada.
- El rendimiento medido (6,3 veces el tiempo real, 0,9 GB) corresponde a un hardware y navegador concretos; no hay garantía de que se mantenga en otros equipos o navegadores.
- La licencia OpenMDW-1.1 debe consultarse antes de uso comercial; no se detallan aquí sus restricciones.
- No se documentan requisitos de GPU ni latencias en otros backends distintos de onnxruntime-web.

## Enlaces

- Hugging Face: https://huggingface.co/jparedesDS/nemotron-3-diarization-onnx
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Export fp32 de referencia: https://huggingface.co/altunenes/parakeet-rs
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Aplicación del autor: https://subany.video
- Sitio del autor: https://jparedesds.com/
- Perfil de Hugging Face: https://huggingface.co/jparedesDS
- GitHub: https://github.com/jparedesDS
