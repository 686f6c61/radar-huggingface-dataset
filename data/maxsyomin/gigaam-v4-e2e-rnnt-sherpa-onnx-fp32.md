# maxsyomin/gigaam-v4-e2e-rnnt-sherpa-onnx-fp32

## Resumen

`maxsyomin/gigaam-v4-e2e-rnnt-sherpa-onnx-fp32` es una exportación a ONNX del modelo de reconocimiento automático del habla GigaAM-v4 de ai-sage, preparada específicamente para su uso con el runtime sherpa-onnx en modo offline transducer (`nemo_transducer`). El modelo realiza transcripción de voz en ruso e inglés con puntuación y capitalización integradas, y se distribuye como un conjunto de tres grafos ONNX (encoder, decoder y joiner) más un fichero de tokens.

La relevancia de esta ficha radica en que permite desplegar un ASR end-to-end de calidad en entornos sin GPU y sin dependencias de Python pesadas, usando el motor sherpa-onnx (C++/ONNX Runtime). Al mantener todos los pesos en FP32, se prioriza la fidelidad numérica frente al tamaño, lo que da como resultado un repositorio de aproximadamente 1 GB.

El modelo base es GigaAM-v4 de ai-sage, y esta exportación ha sido adaptada por maxsyomin a partir del script oficial de exportación de sherpa-onnx v2.0.4, modificado para cargar checkpoints en Safetensors y omitir la cuantización INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer end-to-end (RNN-T) con encoder, decoder y joiner; exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; entrada esperada de 16 kHz mono, 64 bins mel) |
| Tipos de cuantizacion | FP32 (todos los grafos ONNX almacenan pesos en FP32); el checkpoint original contiene pesos FP16 y FP32; la cuantizacion INT8 se omite en esta exportacion |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura corresponde a un reconocimiento de voz end-to-end de tipo RNN Transducer (RNN-T), con tres componentes separados: un encoder que procesa las características acústicas (64 bins mel a 16 kHz), un decoder (red de predicción) que modela el historial de tokens y un joiner que combina ambas representaciones para emitir tokens. La exportación divide el modelo en tres ficheros ONNX independientes, lo que permite al runtime sherpa-onnx ejecutar la decodificación transducer de forma offline.

El modelo base, GigaAM-v4 de ai-sage, incorpora un head end-to-end con puntuación y capitalización, según indica la model card. La exportación a ONNX se realizó adaptando el script oficial `export-onnx-rnnt-v4-punct.py` de sherpa-onnx v2.0.4 para cargar el checkpoint en Safetensors y desactivar la cuantización INT8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO o ajuste supervisado adicional; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla offline en ruso e inglés.
- Puntuación y capitalización automáticas integradas en la salida (head E2E con puntuación).
- Decodificación transducer (RNN-T) end-to-end, sin necesidad de modelos de lenguaje externos para el reconocimiento básico.
- Ejecución offline mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Entrada de audio mono a 16 kHz con 64 bins mel.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento; no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso e inglés: el modelo procesa audio offline a 16 kHz y devuelve texto con puntuación y mayúsculas, lo que reduce el postprocesado necesario en actas automáticas.
- Subtitulado y generación de transcripciones para vídeo: al ejecutarse con sherpa-onnx en C++, puede integrarse en pipelines de procesamiento de medios sin GPU ni entorno Python.
- Dictado y entrada de voz en aplicaciones de escritorio: la exportación ONNX permite empaquetar el reconocedor dentro de aplicaciones nativas en macOS, Windows o Linux con baja huella de dependencias.
- Atención al cliente con transcripción de llamadas: el soporte de ruso e inglés cubre centros de contacto bilingües, y la puntuación integrada facilita el análisis posterior del texto.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones o contenido audiovisual en dispositivos locales.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al usar ONNX Runtime en CPU, se puede desplegar en infraestructura estándar para transcribir grandes volúmenes de grabaciones.
- Integración en asistentes de voz locales: el modelo puede actuar como capa ASR en asistentes que requieran privacidad y funcionamiento sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 1 GB en FP32, por lo que el uso de memoria en CPU/GPU será del orden de ese tamaño más las activaciones del encoder.
- GPU recomendadas: no disponible; al ser una exportación ONNX para sherpa-onnx, está pensada para ejecución en CPU, aunque ONNX Runtime puede usar GPU si se configura.
- Cabe en GPU de consumo: no disponible; el tamaño de 1 GB en FP32 sugiere que podría caber en GPUs de consumo con suficiente memoria, pero no se proporcionan datos de prueba.
- Opciones de despliegue: sherpa-onnx v2.0.4 (probado en macOS), usando el modo offline transducer `nemo_transducer` con `encoder.onnx`, `decoder.onnx`, `joiner.onnx` y `tokens.txt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con alternativas como Whisper o Vosk. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no se ha documentado cobertura de otros idiomas.
- Requiere audio mono a 16 kHz y 64 bins mel; entradas con otras frecuencias de muestreo o canales requerirán remuestreo y conversión previa.
- Al mantenerse en FP32, el repositorio ocupa aproximadamente 1 GB, mayor que una versión cuantizada a INT8; esto puede ser relevante en dispositivos con almacenamiento o memoria limitados.
- No se han publicado benchmarks ni métricas de error (WER/CER) en la información disponible, por lo que el rendimiento real en producción no está cuantificado.
- Riesgo de alucinación y sesgos: no disponible; no se documentan sesgos conocidos ni comportamiento en audio ruidoso o con acentos.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base ai-sage/GigaAM-v4 y del script de exportación de sherpa-onnx.
- La exportación fue probada únicamente con sherpa-onnx v2.0.4 en macOS; no hay garantía de compatibilidad con otras versiones o plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/maxsyomin/gigaam-v4-e2e-rnnt-sherpa-onnx-fp32
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Checkpoint base referenciado: https://huggingface.co/ai-sage/GigaAM-v4/tree/9fe3ebf50c9e0cce5eed60d546938632238b6a96
- Script de exportación sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/v2.0.4/scripts/nemo/GigaAM/export-onnx-rnnt-v4-punct.py
