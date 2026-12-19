# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4

## Resumen

Qwen3.8-27B-Abliterated-MTP-INT4 es una variante comunitaria del modelo Qwen3.8-27B de Qwen, publicada por GCSA-AiLab. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida (capas Gated DeltaNet combinadas con capas de atencion con compuerta), capacidad nativa de comprension de imagen y video, y soporte de prediccion multitoken (MTP) para decodificacion especulativa. Esta version concreta aplica una cuantizacion INT4 mediante compressed-tensors y un proceso de "abliteration" (eliminacion de rechazos) sobre el checkpoint original.

El modelo resuelve tareas multimodales de texto, imagen y video con una ventana de contexto nativa de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN. La cuantizacion INT4 reduce el peso en disco del repositorio a aproximadamente 18,1 GiB, lo que facilita su despliegue en hardware con VRAM limitada frente al checkpoint original en precision completa. Es relevante ahora porque combina contexto muy largo, vision y decodificacion especulativa en un formato cuantizado compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta; 64 capas; soporte MTP |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | INT4 (compressed-tensors) |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards INT4 + `model-mtp-bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros y 64 capas. Su arquitectura combina bloques de tres capas Gated DeltaNet con una capa de atencion con compuerta, un diseno hibrido que busca reducir el coste de atencion en contextos largos manteniendo capacidad de recuperacion de informacion. Incluye soporte de prediccion multitoken (MTP), utilizado para decodificacion especulativa y aceleracion de la generacion.

La variante de GCSA-AiLab aplica dos modificaciones sobre el checkpoint original: cuantizacion INT4 con compressed-tensors y un proceso de abliteration orientado a reducir los rechazos del modelo. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El repositorio conserva un shard adicional en bf16 (`model-mtp-bf16.safetensors`) referenciado por el indice de pesos aunque la decodificacion especulativa este desactivada.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas.
- Comprension nativa de imagenes y video (pipeline image-text-to-text): lectura de diagramas tecnicos, documentos y preguntas sobre video.
- Planificacion multi-paso y revision de pasos siguientes a partir de resultados de herramientas.
- Soporte de tool calling y function calling (salida de texto, codigo o peticiones de llamada a herramientas).
- Esfuerzo de razonamiento ajustable por peticion.
- Capacidades multilingues.
- Decodificacion especulativa mediante MTP.
- Etiquetas think para modos de razonamiento, segun la model card del modelo base.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede responder preguntas sobre diagramas, graficos y tablas dentro de documentos extensos gracias a su ventana de 262.144 tokens.
- Comprension de video para revision de contenido: permite hacer preguntas sobre secuencias de video y extraer descripciones o comprobaciones concretas.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto largo e imagenes adjuntas, con esfuerzo de razonamiento ajustable segun la complejidad de la consulta.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines que requieran llamadas a funciones, con cuantizacion INT4 para reducir coste de inferencia.
- Agentes de automatizacion multi-paso: planifica y revisa sus pasos a partir de resultados de herramientas, adecuado para flujos que consultan APIs o bases de datos.
- Analisis de informes financieros o tecnicos: compara graficos con texto de informes y localiza discrepancias, como el ejemplo de la model card sobre etiquetas de crecimiento interanual frente a intermensual.
- Despliegue en hardware de VRAM limitada: la cuantizacion INT4 (18,1 GiB en disco) permite servir el modelo en GPUs de gama alta de consumo o profesionales con menos memoria que el checkpoint original.

## Benchmarks y rendimiento

Resultados historicos publicados en la model card para el checkpoint Abliterix FP8 servido con vLLM (no corresponden necesariamente a esta variante INT4):

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT | 1,5% | Primeros 150 prompts; la metrica no esta definida en la fuente |

La model card advierte que estos resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks especificos para esta version INT4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,103 GiB en disco; el uso real de memoria depende del runtime y de la longitud de contexto. Con contexto largo (262.144 tokens) la KV cache incrementa sustancialmente el consumo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos INT4, encaja en GPUs con 24 GB o mas de VRAM, aunque el contexto largo puede requerir GPUs profesionales.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el peso en disco (18,1 GiB) es compatible con GPUs de 24 GB, pero la KV cache para contexto largo puede exceder ese margen.
- Opciones de despliegue: vLLM (mencionado en los tags y en la model card), transformers (libreria declarada). Se requiere un runtime que soporte `qwen3_5` e INT4 con compressed-tensors.
- Latencia y throughput estimados: no disponible. La model card recomienda verificar respuestas con MTP desactivado y comparar velocidad con MTP activado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-INT4 | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face (48 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Abliterated-MTP-Archive (FP8) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face |

La diferencia principal frente al base es la cuantizacion INT4 y el proceso de abliteration; frente a la variante FP8 del archivo, esta version reduce el peso en disco a costa de posible perdida de precision. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica menor alineacion de seguridad; debe revisarse antes de uso en produccion con usuarios finales.
- La metrica de rechazos de la model card (1,5% en StrongREJECT) no esta definida y no puede interpretarse como tasa de rechazo.
- Los resultados de benchmarks publicados corresponden al checkpoint FP8, no a esta variante INT4; el rendimiento puede degradarse por la cuantizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La ventana de 1.000.000 tokens requiere YaRN y depende del runtime y la memoria; el contexto usable real puede ser menor.
- Las imagenes requieren los componentes de vision del runtime; no todos los motores de inferencia los soportan.
- El shard `model-mtp-bf16.safetensors` debe mantenerse aunque no se use decodificacion especulativa, porque el indice de pesos lo referencia.
- No se documenta la composicion del dataset de entrenamiento ni sesgos conocidos.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivo (FP8 y documentacion tecnica): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
