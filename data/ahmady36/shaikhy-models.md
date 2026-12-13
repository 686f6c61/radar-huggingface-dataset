# ahmady36/shaikhy-models

## Resumen

Shaikhy models es una exportación a ONNX con cuantización INT8 del modelo obadx/muaalem-model-v3_2, un sistema de reconocimiento de voz especializado en recitación coránica y evaluación de reglas de tajweed. El modelo original es obra del desarrollador obadx y este artefacto lo publica ahmady36 para su uso en producción dentro de la plataforma Shaikhy (shaikhy.com), donde se emplea para dar retroalimentación sobre la recitación del Corán. El repositorio contiene un único fichero de pesos de 876 MB (1,5 GB de tamaño total del repo), lo que sugiere una arquitectura de reconocimiento de voz de tamaño medio.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje generalista ni de un modelo fundacional, sino de un artefacto de despliegue derivado de un modelo de voz para un dominio muy especifico (recitación coránica con tajweed). No se dispone de información sobre arquitectura interna, número de parámetros, contexto ni datos de entrenamiento más allá de lo que indica la model card del export. La licencia MIT del modelo base se mantiene en esta exportación.

La información publicada es muy escasa: la model card solo documenta el fichero ONNX, su hash SHA-256 y la atribución al modelo base. Cualquier dato técnico adicional (arquitectura, parámetros, entrenamiento, benchmarks) debe considerarse no disponible en esta ficha y requeriría consultar la model card del modelo base obadx/muaalem-model-v3_2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento de voz; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (exportacion ONNX cuantizada) |
| Idiomas soportados | no disponible (dominio: recitacion coranica en arabe) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero `muaalem_tajweed_int8_fastattn.onnx`, 876.441.104 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base obadx/muaalem-model-v3_2 en la documentación proporcionada. El artefacto publicado es una exportación a ONNX con cuantización INT8, según indican los tags del repositorio (`onnx`, `int8`, `speech`, `quran`, `tajweed`). El nombre del fichero (`muaalem_tajweed_int8_fastattn.onnx`) sugiere el uso de atención optimizada ("fastattn"), pero no se detalla en qué consiste ni qué variante de transformer u otra arquitectura subyace.

Tampoco hay información sobre datos de entrenamiento, número de tokens o horas de audio, composición del dataset, ni sobre si se aplicaron técnicas de ajuste fino supervisado o preferencias. El modelo está orientado al dominio de la recitación coránica y la evaluación de tajweed, según la model card, pero no se documentan detalles del pipeline de entrenamiento.

## Capacidades

- Reconocimiento de voz orientado a recitación coránica.
- Evaluación de reglas de tajweed (retroalimentación sobre la recitación), según indica la model card.
- Ejecución mediante runtime ONNX con pesos cuantizados a INT8.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del dominio coránico en árabe.
- No se documentan modos especiales (thinking, visión, audio de entrada general).

## Casos de uso

- Retroalimentación de recitación coránica: el modelo se integra en la plataforma Shaikhy para evaluar la recitación del usuario y señalar errores de tajweed, tal como indica la model card.
- Aplicaciones educativas de aprendizaje del Corán: un sistema podría usar el modelo para detectar desviaciones en la pronunciación y generar correcciones guiadas para estudiantes.
- Despliegue en servidores con runtime ONNX: al ser un artefacto ONNX INT8, puede servirse con ONNX Runtime en infraestructura CPU o GPU sin necesidad de frameworks de deep learning completos.
- Aplicaciones móviles o de borde: el tamaño del fichero (876 MB) y la cuantización INT8 permiten plantear despliegues en entornos con recursos limitados, aunque la viabilidad depende del runtime y del hardware concreto.
- Verificación automatizada de recitaciones en plataformas de contenido religioso: el modelo podría emplearse para preclasificar o marcar recitaciones que requieran revisión humana.
- Integración en pipelines de evaluación de calidad de audio coránico: combinado con un frontend de captura de audio, el modelo puede alimentar métricas de tajweed para revisión por parte de profesores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de pesos ocupa 876 MB, por lo que el consumo de memoria será al menos de ese orden, pero no se documenta el pico real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del fichero sugiere que podría caber en GPUs de consumo con suficiente memoria, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (dado el formato del artefacto); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (reconocimiento de voz para recitación coránica con tajweed) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está especializado en recitación coránica y tajweed; no debe esperarse un comportamiento generalista de ASR ni de generación de texto.
- Información técnica incompleta: no se documentan arquitectura, parámetros, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad fuera del caso de uso previsto.
- Riesgo de alucinación o de falsos positivos/negativos en la detección de errores de tajweed: no se documentan métricas de precisión ni de error.
- Sesgos: no se documentan sesgos conocidos; al estar entrenado para un dominio religioso concreto, su comportamiento fuera de ese dominio es incierto.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base obadx/muaalem-model-v3_2 y mantener la atribución exigida.
- Inmutabilidad de ficheros: la model card indica que los ficheros son inmutables y que las nuevas versiones se publican con nuevos nombres, por lo que conviene fijar el commit en los enlaces de descarga.
- Uso en producción: sin benchmarks ni documentación de latencia, cualquier despliegue productivo requiere una evaluación propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmady36/shaikhy-models
- Modelo base: https://huggingface.co/obadx/muaalem-model-v3_2
- Plataforma Shaikhy: https://shaikhy.com
