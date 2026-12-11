# flowmind-app/parakeet-tdt-0.6b-v2-onnx

## Resumen

parakeet-tdt-0.6b-v2-onnx es una conversión al formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v2, publicada por el usuario flowmind-app como espejo del repositorio original de istupakov. El modelo subyacente es un NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) desarrollado por NVIDIA, con aproximadamente 0,6 mil millones de parámetros, especializado en transcripción de audio en inglés.

La relevancia de esta ficha radica en que el modelo original se distribuye en formato NeMo (.nemo), lo que obliga a depender del framework NeMo para su ejecución. Esta conversión a ONNX permite ejecutar la inferencia sin ese framework, a través de la librería onnx-asr, lo que simplifica el despliegue en entornos ligeros, aplicaciones de escritorio o servicios sin GPU. El repositorio de flowmind-app es una copia byte a byte del de istupakov, alojada para que la aplicación FlowMind no dependa de repositorios de terceros.

Se trata, por tanto, de un artefacto de distribución más que de un modelo nuevo: no aporta pesos entrenados por el autor del repo, sino una reempaquetación del modelo de NVIDIA bajo la misma licencia CC-BY-4.0. Su valor está en la portabilidad y en la facilidad de integración en pipelines de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (modelo "En" segun la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (model.onnx) y vocab.txt |

## Arquitectura y entrenamiento

El modelo base es un NeMo Conformer, una arquitectura híbrida que combina capas convolucionales y mecanismos de auto-atención para el procesamiento de secuencias de audio. Sobre el encoder Conformer se sitúa un decodificador TDT (Token-and-Duration Transducer), que predice simultáneamente el token de salida y su duración, lo que permite un alineamiento más eficiente que los transductores tradicionales y mejora la velocidad de decodificación.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste fino con RLHF o DPO (poco habituales en modelos ASR). Tampoco se especifican innovaciones adicionales más allá del propio decodificador TDT. Lo que sí se documenta es el proceso de exportación: se carga el modelo original con NeMo (`ASRModel.from_pretrained("nvidia/parakeet-tdt-0.6b-v2")`), se exporta a ONNX mediante `model.export(...)` y se genera un `vocab.txt` a partir del vocabulario del tokenizador, añadiendo el token especial `<blk>`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés.
- Decodificación TDT, que combina predicción de tokens y duraciones para una transcripción eficiente.
- Ejecución mediante la librería onnx-asr, con soporte declarado para CPU (`onnx-asr[cpu,hub]`).
- Carga directa desde el Hub con `onnx_asr.load_model("nemo-parakeet-tdt-0.6b-v2")`.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación avanzada, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio en inglés a texto con un tamaño de 0,6B parámetros, adecuado para ejecutarse en local sin depender de servicios en la nube.
- Subtitulado automático de vídeos en inglés: al ejecutarse vía ONNX, puede integrarse en pipelines de procesamiento por lotes de archivos WAV sin necesidad de GPU dedicada.
- Aplicaciones de escritorio con privacidad: al no requerir el framework NeMo ni conexión a internet, permite transcribir audio en el propio dispositivo del usuario.
- Integración en asistentes de voz: la decodificación TDT ofrece baja latencia, lo que facilita la transcripción en tiempo casi real en flujos conversacionales.
- Herramientas de accesibilidad: generación de transcripciones para personas con dificultades auditivas en contenido hablado en inglés.
- Procesamiento de centros de llamadas: transcripción por lotes de grabaciones en inglés para análisis posterior, con despliegue en contenedores ligeros basados en ONNX Runtime.
- Investigación en ASR: punto de partida para comparativas de rendimiento entre la implementación NeMo y la exportación ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6B parámetros, la inferencia en FP32 requeriría del orden de 2,4 GB solo para pesos, aunque el tamaño real depende de la precisión de exportación (no documentada).
- GPU recomendadas: no especificadas en la información. Por tamaño, cualquier GPU con al menos 4-8 GB de memoria sería suficiente en teoría, pero no hay datos confirmados.
- CPU: la model card indica instalación con `onnx-asr[cpu,hub]`, lo que sugiere que la inferencia en CPU es un escenario soportado.
- Despliegue: onnx-asr (con ONNX Runtime); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v2-onnx (este) | ~0,6B | Ingles | ONNX | CC-BY-4.0 | Hugging Face (espejo de flowmind-app) |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | Ingles | NeMo (.nemo) | CC-BY-4.0 | Hugging Face (NVIDIA) |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | Ingles | ONNX | CC-BY-4.0 | Hugging Face (original de la conversion) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con otras alternativas ASR (por ejemplo, Whisper), por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para inglés; no se documenta soporte multilingüe.
- Al ser una copia sin modificar del repositorio de istupakov, cualquier limitación del modelo original de NVIDIA se hereda íntegramente.
- No se documentan sesgos específicos, pero al ser un modelo ASR entrenado con corpus no especificados, puede presentar peor rendimiento en acentos, dialectos o audio con ruido no representados en el entrenamiento.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio de baja calidad.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar a NVIDIA y respetar los términos de la licencia original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un espejo reciente sin validación comunitaria documentada.
- No se especifican los tipos de cuantización ni la precisión de exportación ONNX, lo que dificulta estimar con precisión los requisitos de memoria.
- La fecha de creación indicada (2026-12-11) resulta anómala respecto a la información disponible; conviene verificar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/flowmind-app/parakeet-tdt-0.6b-v2-onnx
- Repositorio original de la conversión ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
