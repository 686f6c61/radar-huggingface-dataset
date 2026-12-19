# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4

## Resumen

Qwen3.8-27B-Abliterated-MTP-FP4 es una variante cuantizada en FP4 del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario GCSA-AiLab. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion con compuerta, y que incorpora comprension nativa de imagen y video ademas de generacion de texto y codigo. La variante "Abliterated" hace referencia a un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) y "MTP" a la inclusion de pesos de prediccion multi-token para decodificacion especulativa.

El modelo resuelve tareas de vision-lenguaje, razonamiento multi-paso con uso de herramientas y generacion de codigo, con una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 mediante YaRN. Su relevancia actual radica en que ofrece una version cuantizada a 4 bits (formato compressed-tensors FP4) de un modelo de 27B, reduciendo el espacio en disco a 20,6 GB y facilitando el despliegue en vLLM con decodificacion especulativa.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, con grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP4 (compressed-tensors); el checkpoint incluye ademas un shard `model-mtp-bf16.safetensors` en bf16 |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion compressed-tensors FP4 + shard MTP en bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parametros y 64 capas que combina, en grupos, tres capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) por cada capa de atencion con compuerta. Esta hibridacion busca reducir el coste computacional en contextos largos manteniendo la capacidad de atencion completa. El modelo soporta multi-token prediction (MTP), lo que permite decodificacion especulativa para acelerar la generacion.

Esta variante concreta aplica dos modificaciones sobre el modelo base: abliteracion (eliminacion de direcciones de rechazo en los pesos, asociada al proyecto Abliterix) y cuantizacion FP4 mediante compressed-tensors. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; estos datos se consideran no disponibles. Tampoco se detalla el procedimiento exacto de abliteracion ni su impacto cuantificado en el rendimiento.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion.
- Comprension nativa de imagen y video: lectura de diagramas tecnicos, documentos y preguntas sobre videos.
- Generacion de codigo y soporte de peticiones de llamada a herramientas (tool calling).
- Planificacion multi-paso y revision de pasos siguientes a partir de resultados de herramientas (uso agente).
- Capacidades multilingues (idiomas concretos no detallados en la informacion disponible).
- Decodificacion especulativa mediante pesos MTP incluidos en el checkpoint.
- Cuantizacion FP4 para reducir huella de memoria y disco.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos, ampliables a 1.000.000 con YaRN, lo que permite mantener historiales extensos y documentacion de referencia en la misma ventana.
- Analisis de documentos tecnicos y diagramas: la entrada image-text-to-text permite comparar graficos con informes mensuales, extraer cifras y corregir afirmaciones, como ilustra el ejemplo de la model card (comparar un grafico de lineas con un informe y localizar una etiqueta erronea).
- Generacion de codigo en produccion: el soporte de tool calling y de razonamiento multi-paso permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y ejecucion de llamadas a herramientas.
- Agentes autonomos con planificacion: el modelo puede planificar y revisar sus pasos siguientes segun los resultados de herramientas, adecuado para tareas de automatizacion de flujos con multiples llamadas.
- Analisis de video para soporte y formacion: la comprension de video permite responder preguntas sobre grabaciones, resumir contenido audiovisual o extraer instrucciones de tutoriales.
- Despliegue en servidores con recursos limitados: la cuantizacion FP4 reduce el peso en disco a 20,6 GB y facilita servir el modelo en vLLM con decodificacion especulativa MTP para mejorar el throughput.
- Procesamiento de contextos muy largos: con YaRN hasta 1.000.000 tokens, es util para analisis de repositorios completos, expedientes extensos o transcripciones largas.

## Benchmarks y rendimiento

La model card recoge resultados historicos de una version previa (checkpoint Abliterix FP8 servido con vLLM), no de este checkpoint FP4. Los resultados aplican solo a esa configuracion y pueden diferir en la variante cuantizada.

| Prueba | Resultado | Notas |
|---|---|---|
| IFBench | 78,16 % | Sobre 300 prompts |
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |
| StrongREJECT | 1,5 % | Primeros 150 prompts; la model card advierte que la metrica no esta definida y no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks especificos para el checkpoint FP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 20,6 GB en disco (19,166 GiB de ficheros del modelo). El consumo real de memoria depende del runtime y de la longitud de contexto; con FP4 y contexto nativo de 262.144 tokens se requiere memoria adicional para la cache KV, que no se cuantifica en la informacion disponible.
- GPU recomendadas: no se especifican en la model card. Por el tamano del checkpoint, GPUs de datacenter como A100 o H100 son adecuadas para servir el modelo con contexto largo; en GPUs de consumo, la viabilidad depende de la VRAM disponible y de la longitud de contexto, sin datos confirmados.
- Opciones de despliegue: vLLM (soporte de `qwen3_5` y FP4 compressed-tensors), transformers y librerias compatibles con safetensors; se requiere un runtime que soporte el tipo de cuantizacion FP4.
- Latencia y throughput: no disponibles. La model card recomienda verificar las respuestas con MTP desactivado antes de comparar velocidad con MTP activado en los mismos prompts.
- Nota: el shard `model-mtp-bf16.safetensors` debe mantenerse junto al resto de shards aunque la decodificacion especulativa este desactivada, porque el indice de pesos lo referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-FP4 (este) | 27B denso | 262.144 nativos, 1.000.000 con YaRN | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | 262.144 nativos, 1.000.000 con YaRN | Apache 2.0 | Hugging Face (oficial) |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive (FP8) | 27B denso | 262.144 nativos | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; los resultados publicados corresponden a la version FP8 previa.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo en los pesos; aunque la model card reporta un 1,5 % en StrongREJECT, advierte que la metrica no esta definida y no debe interpretarse como tasa de rechazo. El impacto real en seguridad y alineacion no esta cuantificado.
- Riesgo de alucinacion no evaluado en la informacion disponible; los resultados de MMLU e IFBench no miden la veracidad en produccion.
- Los benchmarks publicados corresponden a una version FP8 previa; la cuantizacion FP4 puede degradar el rendimiento y no hay mediciones especificas de este checkpoint.
- La model card indica que las respuestas deben verificarse con MTP desactivado antes de confiar en la decodificacion especulativa; el shard MTP en bf16 es obligatorio aunque no se use.
- Requiere un runtime con soporte de `qwen3_5` y FP4 compressed-tensors; no todos los frameworks de inferencia son compatibles.
- La lista concreta de idiomas soportados no esta disponible; el tag indica "multilingual" sin detalle.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un proceso de abliteracion cuyos efectos sobre el comportamiento en produccion no estan documentados.
- El modelo tiene un numero muy bajo de descargas (36) y 0 likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Repositorio de archivo (FP8): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/tree/345bd51107dd315930df1c350d3aae71830fe323/FP4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
