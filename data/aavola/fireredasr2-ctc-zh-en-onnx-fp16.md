# Aavola/fireredasr2-ctc-zh-en-onnx-fp16

## Resumen

FireRedASR2-AED (encoder + CTC) ONNX fp16 es una exportación cuantizada en fp16 del modelo de reconocimiento automático del habla FireRedTeam/FireRedASR2-AED, distribuida por el usuario Aavola para uso offline en aplicaciones propias. El paquete incluye únicamente el encoder y la cabeza CTC del modelo original, convertidos a ONNX con el conversor float16 de ONNX Runtime, manteniendo entradas y salidas en fp32.

La relevancia de esta versión radica en su empaquetado reproducible: un único archivo ZIP sin compresión (`firered-asr2.zip`, 1,47 GB) acompañado de sumas SHA-256 verificables y un fichero de autocomprobación (`selfcheck.txt`) que permite validar que la GPU del usuario ejecuta correctamente los pesos fp16. Está pensada para transcripción de voz en chino y inglés, sin dependencia de servidores externos.

El modelo base emplea una arquitectura conformer orientada a ASR, con licencia Apache 2.0 y disponible en formato ONNX para su integración en sherpa-onnx y entornos similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (conversión desde fp32 con `keep_io_types=True`; entradas y salidas en fp32) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.onnx.data`) |

## Arquitectura y entrenamiento

Esta versión deriva del modelo FireRedASR2-AED de FireRedTeam, del que se conservan únicamente el encoder conformer y la cabeza CTC para decodificación no autorregresiva. La conversión a ONNX proviene de la exportación de sherpa-onnx (k2-fsa) con revisión fijada `5816c6e906b01242cb707fd989967a8db8b2a556`, y el único cambio aplicado a los pesos es la conversión de fp32 a fp16 mediante el conversor float16 de ONNX Runtime.

No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base. El fichero `weights.provenance` incluido en el paquete documenta el origen de los pesos y los datos de entrenamiento, pero su contenido no se ha detallado en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés mediante decodificación CTC.
- Transcripción offline sin conexión a servicios externos, con verificación de integridad mediante SHA-256.
- Autocomprobación de ejecución en GPU mediante `selfcheck.txt`, que compara la huella de referencia calculada en CPU con los pesos fp16.
- Instalación manual del archivo ZIP para entornos donde el sitio de descarga está bloqueado.
- Integración con sherpa-onnx (k2-fsa) como runtime de inferencia.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Subtitulado offline de vídeo en aplicaciones de escritorio: la app descarga `firered-asr2.zip`, descomprime los ficheros y verifica cada uno con su SHA-256 antes de transcribir audio en chino o inglés sin enviar datos a la nube.
- Instalación en entornos con restricciones de red: usuarios en regiones donde el sitio de descarga está bloqueado pueden obtener el ZIP por otros medios y usar la opción "Subtitles → Install by hand" de la aplicación.
- Validación de integridad en pipelines de despliegue: el fichero `SHA256SUMS` y `selfcheck.txt` permiten automatizar comprobaciones de que los pesos no se han corrompido y de que la GPU calcula correctamente.
- Transcripción de reuniones y notas de voz en chino e inglés en herramientas locales, aprovechando el empaquetado de 1,47 GB y la ausencia de dependencia de servidores.
- Integración en aplicaciones basadas en sherpa-onnx: el formato ONNX con revisión fijada permite reproducir exactamente el mismo modelo en distintos clientes sin variaciones de versión.
- Procesamiento por lotes de audio en servidores sin GPU de gama alta: al estar en fp16 y con runtime ONNX, puede ejecutarse en CPU o GPU con menor huella de memoria que el modelo base en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos `model.onnx.data` ocupa 1.468.889.526 bytes (aproximadamente 1,47 GB) en fp16; la VRAM necesaria será algo superior por los tensores intermedios, aunque no se han publicado cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el paquete incluye `selfcheck.txt` para verificar que una GPU concreta calcula correctamente los pesos fp16.
- Opciones de despliegue: ONNX Runtime (conversión generada con su conversor float16) y sherpa-onnx (k2-fsa), del que procede la exportación original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Aavola/fireredasr2-ctc-zh-en-onnx-fp16 | Conformer + CTC | zh, en | ONNX fp16 | Apache 2.0 | Encoder y cabeza CTC del modelo base, con verificación SHA-256 |
| FireRedTeam/FireRedASR2-AED | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base original completo (incluye decodificador AED) |
| csukuangfj2/sherpa-onnx-fire-red-asr2-ctc-zh_en-2026-02-25 | Conformer + CTC | zh, en | ONNX | Apache 2.0 | Exportación de sherpa-onnx en fp32 de la que deriva esta versión |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se incluyen el encoder y la cabeza CTC; no están disponibles las capacidades del decodificador AED del modelo base.
- La conversión a fp16 puede introducir pequeñas diferencias numéricas frente al modelo en fp32; se recomienda usar `selfcheck.txt` para validar la ejecución en GPU.
- El número de descargas y likes registrados es 0, por lo que no hay evidencia pública de uso extendido ni de validación por la comunidad.
- El fichero `weights.provenance` está redactado en ruso, lo que puede dificultar su revisión por parte de usuarios que no dominen ese idioma.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de los idiomas soportados (chino e inglés).
- El paquete ZIP es "store-only" (sin compresión), por lo que el tamaño de descarga es de aproximadamente 1,47 GB.
- La licencia Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; deben cumplirse las obligaciones de la §4(b) por los ficheros modificados (`model.onnx` y `model.onnx.data`).

## Enlaces

- Hugging Face: https://huggingface.co/Aavola/fireredasr2-ctc-zh-en-onnx-fp16
- Modelo base: https://huggingface.co/FireRedTeam/FireRedASR2-AED
- Exportación de sherpa-onnx: https://huggingface.co/csukuangfj2/sherpa-onnx-fire-red-asr2-ctc-zh_en-2026-02-25/tree/5816c6e906b01242cb707fd989967a8db8b2a556
- Proyecto sherpa-onnx (k2-fsa): no se proporciona URL en la información disponible
