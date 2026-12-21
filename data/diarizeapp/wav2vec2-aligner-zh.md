# diarizeapp/wav2vec2-aligner-zh

## Resumen

`diarizeapp/wav2vec2-aligner-zh` es una exportación ONNX Runtime de un modelo wav2vec2-large adaptado a chino mandarín para alineamiento forzado (forced alignment) basado en CTC. El modelo original es `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`, un wav2vec2 large preentrenado con XLSR-53 y afinado para reconocimiento de voz en chino; esta versión lo empaqueta en un único grafo ONNX cuantizado a INT8 (solo las operaciones MatMul) junto con el vocabulario y un fichero de metadatos con el contrato de ejecución y las métricas de paridad.

Su propósito es servir de componente de alineamiento temporal dentro de la herramienta `diarize`: dado un audio y una transcripción, devuelve las marcas de tiempo a nivel de token o palabra. La relevancia práctica está en que reduce el peso del modelo a 370,9 MB y acelera la inferencia en CPU ARM64 casi al doble respecto a la referencia en FP32 (4.233,1 ms frente a 8.127,1 ms en una sonda de 5,0 s), manteniendo una coincidencia de argmax del 100 % y una similitud coseno de logits de 0,99902.

El repositorio completo ocupa 4,3 GB, aunque el artefacto de inferencia publicado en el bundle es únicamente el ONNX INT8. La licencia es Apache 2.0 y los idiomas declarados en los metadatos de Hugging Face no están disponibles (la model card indica chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 large (transformer encoder sobre representaciones convolucionales, cabeza CTC) |
| Parametros totales | no disponible (el modelo base es wav2vec2-large-xlsr-53; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | INT8 (solo operaciones MatMul), exportacion ONNX Runtime |
| Idiomas soportados | chino mandarin (zh-CN) segun la model card; campo de idiomas no disponible en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`, 370,9 MB) + `vocab.json` (3.503 tokens, `blank_id=0`, `word_sep_id=4`) + `metadata.json` |

## Arquitectura y entrenamiento

El modelo es un wav2vec2 large con preentrenamiento XLSR-53 (multilingue, 53 idiomas) y ajuste posterior para reconocimiento de voz en chino mandarín, originalmente publicado por jonatasgrosman. Sobre esa base, `diarizeapp` ha realizado una exportación a ONNX Runtime con cuantización INT8 restringida a las multiplicaciones de matrices, lo que preserva el resto del grafo en precisión original. El bundle incluye el vocabulario de 3.503 tokens con `blank_id=0` y `word_sep_id=4`, y un `metadata.json` que documenta el contrato de ejecución y las métricas de paridad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (en un modelo CTC de ASR no sería esperable). La innovación técnica destacable es la propia exportación verificada: la model card reporta paridad frente a PyTorch FP32 con similitud coseno de logits de 0,99902 y coincidencia de argmax del 100,00 %, además de un benchmark nativo en ARM64 CPU.

## Capacidades

- Alineamiento forzado (forced alignment) basado en CTC: dado un audio y su transcripción, produce marcas temporales por token o palabra.
- Reconocimiento de voz en chino mandarín como capacidad subyacente del modelo base.
- Inferencia en CPU mediante ONNX Runtime, con soporte nativo en ARM64.
- Vocabulario cerrado de 3.503 tokens con token blank y separador de palabra definidos en `vocab.json`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio generativo ni multilingüismo más allá del chino.

## Casos de uso

- Subtitulado y sincronización de transcripciones en chino: el modelo alinea un texto ya transcrito con el audio para generar marcas de tiempo por palabra, apto para pipelines de subtítulos SRT/VTT.
- Diarización de hablantes con marcas temporales finas: integrado en `diarize`, permite asignar segmentos de texto a cada hablante con precisión temporal.
- Indexación y búsqueda de audio: al disponer de timestamps por palabra, se pueden construir índices navegables sobre grabaciones largas (reuniones, entrevistas, clases).
- Análisis de calidad de pronunciación en aprendizaje de idiomas: la alineación token a token permite comparar la duración esperada frente a la observada en cada sílaba o carácter.
- Edición de audio basada en texto: localizar y cortar fragmentos concretos de una grabación a partir de la transcripción alineada.
- Despliegue en dispositivos de borde o servidores ARM64 sin GPU: la exportación INT8 y el benchmark en CPU ARM64 (4.233,1 ms para 5,0 s de audio) lo hacen viable en entornos sin acelerador.
- Procesado por lotes en backend: al ser un grafo ONNX único con ONNX Runtime, se integra en servicios Python o C++ sin dependencia de PyTorch en producción.

## Benchmarks y rendimiento

La model card publica métricas de paridad y un benchmark nativo en ARM64 CPU sobre una sonda de 5,0 s:

| Build | Similitud coseno de logits vs PyTorch FP32 | Coincidencia de argmax | p50 en ARM64 CPU | Tamano |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 8.127,1 ms | no disponible |
| INT8 solo MatMul (`wav2vec2_aligner_int8.onnx`) | 0,99902 | 100,00 % | 4.233,1 ms | 370,9 MB |

No se han publicado resultados de benchmarks de precisión (WER, CER, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto está pensado para ejecución en CPU con ONNX Runtime. El fichero INT8 ocupa 370,9 MB, por lo que en GPU el consumo sería del orden de ese tamaño más las activaciones.
- GPU recomendadas: no documentadas. Al ser un modelo de ~300 M de parámetros en wav2vec2 large, cabría en cualquier GPU consumer con varios GB de VRAM, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: ONNX Runtime (principal y documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo CTC de audio.
- Latencia y throughput estimados: 4.233,1 ms de mediana (p50) en ARM64 CPU para una sonda de 5,0 s con la build INT8; 8.127,1 ms con la referencia FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-zh` | no disponible (base wav2vec2-large) | no disponible | Paridad 0,99902 coseno vs FP32; 100 % argmax; 4.233,1 ms p50 en ARM64 CPU (sonda 5 s) | Apache 2.0 | ONNX en Hugging Face |
| `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn` | no disponible | no disponible | Modelo base de referencia en PyTorch; sin métricas publicadas en la información disponible | Apache 2.0 (modelo base) | PyTorch en Hugging Face |
| Otras alternativas de forced alignment para chino (p. ej. MMS de Meta o WhisperX) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo específico para chino mandarín: no debe esperarse un rendimiento correcto en otros idiomas, pese a que el preentrenamiento base sea XLSR-53 multilingüe.
- Orientado a alineamiento forzado: requiere una transcripción previa; no es un sistema de ASR completo listo para transcribir audio arbitrario sin texto de referencia.
- Riesgo de alucinación y errores de alineación: en pasajes con ruido, solapamiento de hablantes o transcripciones incorrectas, las marcas temporales pueden desviarse.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre corpus de chino estándar, puede degradarse con acentos regionales o variedades no estándar.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; conviene verificar las condiciones del modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`.
- El repositorio ocupa 4,3 GB aunque el artefacto de inferencia pesa 370,9 MB; hay que descargar solo los ficheros necesarios del bundle.
- No hay información sobre el pipeline de Hugging Face ni sobre el campo de idiomas en los metadatos; la integración debe hacerse a través de ONNX Runtime directamente y no mediante la API de transformers.
- Ausencia de benchmarks de precisión (WER/CER) publicados: la validación debe hacerse en el dominio concreto de uso antes de llevar el modelo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-zh
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
- Paper de wav2vec 2.0: no disponible en la información proporcionada
- Paper de XLSR-53: no disponible en la información proporcionada
- Repositorio de `diarize`: no disponible en la información proporcionada
- Documentación de ONNX Runtime: no disponible en la información proporcionada
