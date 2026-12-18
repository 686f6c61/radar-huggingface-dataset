# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K es una cuantizacion GGUF en precision Q6_K de un derivado comunitario del modelo Qwen3.8-27B, publicado por GCSA-AiLab. El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas desarrollado por Qwen, con arquitectura hibrida que combina capas Gated DeltaNet y capas de atencion con compuerta, y que incorpora comprension nativa de imagen y video. Esta variante concreta anade dos modificaciones sobre el original: un ajuste experimental de "abliteracion" orientado a reducir el comportamiento de rechazo, y soporte de multi-token prediction (MTP) para decodificacion especulativa.

La relevancia de esta ficha radica en que empaqueta un modelo multimodal de 27B en un formato GGUF de 20,566 GiB (21,142 GiB con el proyector de vision), lo que permite ejecutarlo en llama.cpp sobre hardware de consumo con GPU de 24 GB o en configuraciones con offload parcial a CPU. El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN, lo que lo sitúa en la gama alta de ventanas de contexto para modelos de su tamano.

Es importante senalar que se trata de un derivado no oficial, destinado a investigacion de comportamiento de modelos y evaluacion autorizada, no a un despliegue de produccion sin validacion previa de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; 64 capas; soporte de multi-token prediction (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q6_K (esta variante); BF16 disponible para MTP en el repositorio hermano |
| Idiomas soportados | Multilingue (sin listado explicito de idiomas en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal + proyector de vision `mmproj` + fichero MTP separado) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas en la que cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta. Este diseno hibrido busca reducir el coste computacional de la atencion clasica en contextos muy largos manteniendo capacidad de recuperacion de informacion. El modelo incorpora ademas multi-token prediction (MTP), una tecnica que entrena cabezas adicionales para predecir varios tokens futuros y que aqui se utiliza como mecanismo de decodificacion especulativa para acelerar la generacion.

La variante publicada por GCSA-AiLab aplica un proceso de "abliteracion" (ajuste experimental sobre el comportamiento de rechazo) sobre un checkpoint FP8 del modelo original, y posteriormente lo cuantiza a Q6_K. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Tampoco se detalla el metodo exacto de abliteracion empleado. El fichero MTP se distribuye por separado y el proyector de vision debe coincidir con la precision del modelo principal.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo denso de 27B.
- Comprension nativa de imagenes y video (pipeline `image-text-to-text`), incluyendo lectura de diagramas tecnicos y documentos.
- Soporte de tool calling y function calling, con planificacion de pasos y revision de los mismos a partir de resultados de herramientas.
- Razonamiento multi-paso y comportamiento de agente.
- Esfuerzo de razonamiento ajustable por peticion (reasoning effort configurable).
- Capacidades multilingues (sin listado detallado de idiomas).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo conversacional.

## Casos de uso

- Analisis de documentos tecnicos con imagen: el modelo puede recibir diagramas, graficos o capturas de informes y responder preguntas cruzando la informacion visual con texto, gracias a su pipeline image-text-to-text y a su ventana de 262.144 tokens que permite incluir documentos extensos junto a las imagenes.
- Revision de codigo asistida por vision: a partir de capturas de pantalla de errores, trazas o interfaces, el modelo puede generar parches o explicaciones, integrandose en flujos de desarrollo donde el contexto visual es relevante.
- Agentes con uso de herramientas: su soporte de tool calling y planificacion multi-paso permite construir agentes que consulten APIs, ejecuten busquedas y revisen sus siguientes pasos segun los resultados, con el MTP activado para reducir latencia.
- Procesamiento de video para resumenes y QA: el modelo acepta video como entrada y puede responder preguntas sobre su contenido, util en tareas de catalogacion, extraccion de eventos o generacion de subtitulos descriptivos.
- Analisis de informes financieros o tecnicos largos: con contexto de hasta 1.000.000 tokens mediante YaRN, es adecuado para tareas de recuperacion y sintesis sobre corpus extensos en una sola pasada.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: al estar en GGUF Q6_K (20,566 GiB), puede ejecutarse en llama.cpp con offload parcial, lo que lo hace viable para prototipos y evaluacion en equipos de investigacion sin infraestructura de servidor.
- Investigacion sobre comportamiento de rechazo: la naturaleza "abliterated" del checkpoint lo hace util como material de estudio en evaluaciones autorizadas sobre sesgos de rechazo y salvaguardas, siempre con validacion previa.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint FP8 independiente Qwen3.8-27B Abliterix servido con vLLM, no a esta cuantizacion Q6_K concreta. La model card advierte que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5% | La model card no define la metrica, por lo que no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks para esta variante Q6_K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 20,566 GiB en disco y 21,142 GiB con el proyector de vision; el uso real de memoria depende del runtime y de la longitud de contexto, por lo que con contexto largo se superaran esos valores.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con 24 GB (RTX 3090, RTX 4090) para contexto moderado con offload parcial a CPU.
- Cabe en consumer GPU: si, en GPUs de 24 GB con contexto reducido y offload parcial; en GPUs de 16 GB requerira offload significativo a CPU y penalizacion de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints; el checkpoint FP8 original se sirvio con vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda comparar la generacion con MTP desactivado y activado sobre los mismos prompts para medir la ganancia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (original) | ~27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache-2.0 | Hugging Face, oficial |
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K (esta ficha) | ~27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache-2.0 | Hugging Face, derivado comunitario |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | ~27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache-2.0 | Hugging Face, derivado comunitario |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos frente a modelos de otros proveedores de tamano similar.

## Limitaciones y advertencias

- Es un derivado no oficial publicado por GCSA-AiLab; no cuenta con el respaldo del proveedor del modelo base.
- Incluye ajustes experimentales sobre el comportamiento de rechazo que pueden alterar las salvaguardas del modelo original; es obligatorio validar las salidas y las medidas de seguridad en el entorno de uso previsto.
- Una menor tasa de rechazo no implica mayor precision ni capacidades equivalentes; los resultados de evaluacion del checkpoint FP8 no son extrapolables automaticamente a esta cuantizacion Q6_K.
- Riesgo de alucinacion y de respuestas inexactas, especialmente en tareas de recuperacion sobre contextos muy largos.
- La cuantizacion Q6_K puede introducir degradacion respecto al modelo en BF16 o FP8, no cuantificada en la informacion disponible.
- La ventana de 1.000.000 tokens requiere YaRN y no es la configuracion nativa; el rendimiento en ese regimen no esta documentado.
- El uso de imagenes exige el proyector de vision correspondiente a esta precision; mezclar proyectores de distintas precisiones puede degradar los resultados.
- El fichero MTP es opcional y se distribuye por separado; su activacion debe validarse frente a la generacion sin MTP.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige conservar los avisos de copyright y la atribucion al redistribuir; las dependencias de inferencia tienen sus propios terminos.
- No se especifica la lista de idiomas soportados ni datos de sesgo; debe evaluarse en el idioma y dominio concretos antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio hermano en BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Archivo de evaluacion tecnica: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Ficheros fuente (commit e738f3fd): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a
- Fichero MTP Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q6_K/mtp-Qwen3.8-27B-BF16.gguf
