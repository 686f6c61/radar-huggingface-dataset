# alfredoalv/parakeet-ultra-onnx-int8

## Resumen

Parakeet Ultra (ONNX, int8) es una exportación a formato ONNX del modelo de reconocimiento automático del habla moondream/parakeet-ultra, que a su vez deriva de nvidia/parakeet-tdt-0.6b-v3. Lo publica el usuario alfredoalv y su aportación consiste en exportar el modelo original a ONNX y aplicar cuantización dinámica a int8 sobre las redes encoder y decoder-joint, con el objetivo de permitir inferencia en CPU mediante ONNX Runtime. El resultado es un paquete de aproximadamente 0,6 GB pensado para transcripción de audio en inglés y español.

El modelo resuelve el problema de desplegar un sistema ASR de calidad en entornos sin GPU, manteniendo la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) del modelo original de NVIDIA. Frente al checkpoint en PyTorch, esta versión elimina la dependencia de NeMo y facilita su integración en aplicaciones ligeras mediante la librería onnx-asr.

Es relevante para desarrolladores que necesitan transcripción local, sin servicios en la nube, con un consumo de recursos moderado. La licencia CC-BY-4.0 permite uso comercial con atribución. No obstante, el repositorio no incluye información sobre datos de entrenamiento, resultados de benchmarks ni detalles del proceso de cuantización más allá de la descripción del export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer encoder + TDT (Token-and-Duration Transducer) decoder-joint |
| Parametros totales | aproximadamente 0,6 B (heredados de parakeet-tdt-0.6b-v3; no se detalla el recuento exacto en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (encoder y decoder-joint); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | inglés (en), español (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Parakeet de NVIDIA: un encoder Conformer que procesa características log-mel de 128 bins (extraídas por nemo128.onnx) y un decoder-joint basado en TDT, que predice conjuntamente tokens y duraciones para la decodificación. Esta variante TDT sustituye al transducer RNN-T clásico y permite saltos de tiempo variables, lo que reduce el coste computacional en la decodificación. El modelo base parakeet-tdt-0.6b-v3 fue entrenado por NVIDIA; moondream/parakeet-ultra es una derivación del mismo y esta exportación aplica cuantización dinámica int8 sobre encoder y decoder-joint.

La model card no proporciona información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino supervisado o RLHF. Tampoco se detalla el método exacto de cuantización dinámica más allá de indicar que se aplicó a las dos redes principales. Los ficheros nemo128.onnx, vocab.txt y config.json provienen de istupakov/parakeet-tdt-0.6b-v3-onnx, según indica el autor.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y español.
- Transcripción de audio con extracción de características log-mel de 128 bins incluida en el paquete.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Inferencia en CPU mediante ONNX Runtime y la librería onnx-asr.
- Soporte de cuantización int8 para reducir el tamaño y el coste computacional.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio en inglés o español sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeos: se puede integrar en pipelines de postproducción que generan subtítulos a partir de pistas de audio, usando ONNX Runtime en servidores sin GPU.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de soporte telefónico en texto para análisis de calidad y búsqueda, con coste de infraestructura bajo al ejecutarse en CPU.
- Dictado y accesibilidad: integración en aplicaciones de escritorio que ofrecen dictado por voz, aprovechando el tamaño reducido del paquete (0,6 GB) y la licencia permisiva.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos históricos para hacerlos buscables, con despliegue en contenedores sin acelerador hardware.
- Prototipado e investigación en ASR: base para experimentos de evaluación o comparación de arquitecturas Conformer/TDT en entornos de recursos limitados, dado el formato ONNX portable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo int8 requiere del orden de 1-2 GB de memoria, aunque no se documenta oficialmente.
- GPU recomendadas: no especificadas en la model card; al ser un export ONNX int8 orientado a CPU, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime con la librería onnx-asr (método documentado); otros runtimes ONNX no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| alfredoalv/parakeet-ultra-onnx-int8 | aprox. 0,6 B | no disponible | en, es | CC-BY-4.0 | ONNX int8 |
| nvidia/parakeet-tdt-0.6b-v3 | aprox. 0,6 B | no disponible | no disponible en la informacion | no disponible en la informacion | PyTorch/NeMo |
| istupakov/parakeet-tdt-0.6b-v3-onnx | aprox. 0,6 B | no disponible | no disponible en la informacion | no disponible en la informacion | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés y español; otros idiomas no están soportados según los metadatos.
- Al ser una cuantización int8, puede existir una degradación de precisión respecto al modelo en precisión completa, no cuantificada en la model card.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio con ruido o acentos marcados.
- La licencia CC-BY-4.0 exige atribución a NVIDIA, moondream e istupakov; es compatible con uso comercial con esa condición.
- El repositorio tiene cero descargas y fue creado recientemente, por lo que no hay validación comunitaria ni informes de errores.
- No se especifican requisitos de longitud de audio, muestreo ni formato de entrada más allá del extractor log-mel incluido.
- La información sobre el proceso de exportación y cuantización es mínima; conviene validar la calidad de transcripción antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfredoalv/parakeet-ultra-onnx-int8
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
