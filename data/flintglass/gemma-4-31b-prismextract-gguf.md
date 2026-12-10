# flintglass/Gemma-4-31B-PrismExtract-GGUF

## Resumen

Flintglass Gemma-4-31B-PrismExtract es un modelo de extracción de información estructurada construido sobre la familia Gemma 4 de Google y ajustado por el usuario flintglass. Su propósito específico es convertir texto libre en JSON que cumpla un esquema predefinido (JSON-Schema), una tarea crítica en pipelines de datos empresariales donde la salida debe ser parseable y validable de forma automática. El modelo base cuenta con 30.697.345.596 parámetros (aproximadamente 31B), lo que lo sitúa en la gama alta de modelos abiertos desplegables en una sola GPU de 24 GB tras cuantización.

La versión publicada en este repositorio es una cuantización GGUF verificada con llama.cpp, pensada para inferencia local y despliegue en entornos sin infraestructura de GPU dedicada. Se ofrecen dos variantes (Q4_K_M y Q5_K_M) que equilibran precisión y huella de memoria. El autor reporta métricas notables en tareas de extracción: 96,33 % de validación con una mejora de 9,00 puntos, 97,29 % en el conjunto "Hard", 97,74 % de Schema EM en un test sintético con esquemas no vistos y 100 % de JSON válido.

El modelo es relevante ahora porque cubre un nicho concreto —la extracción estructurada fiable— donde los LLM generalistas suelen fallar por salidas malformadas o campos inventados. Al estar publicado bajo licencia Apache 2.0 y en formato GGUF, es directamente utilizable en producción con llama.cpp u Ollama sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según modelo base) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~18 GB), Q5_K_M (~21 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo base pertenece a la familia Gemma 4 y de que el repositorio contiene cuantizaciones GGUF verificadas con llama.cpp. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La especialización declarada es la extracción conforme a JSON-Schema y la invariancia matemática ("Math-Invariant Extractor"), lo que sugiere un ajuste fino orientado a producir salidas estructuradas válidas y numéricamente consistentes.

No se han publicado en la información disponible detalles sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. El repositorio es una cuantización del modelo base `flintglass/Gemma-4-31B-PrismExtract`, por lo que las decisiones de arquitectura y entrenamiento corresponden a ese modelo original.

## Capacidades

- Extracción de información a JSON conforme a un esquema proporcionado (JSON-Schema).
- Generación de JSON válido de forma consistente (100 % de validez reportada por el autor).
- Generalización a esquemas no vistos (97,74 % de Schema EM en test sintético).
- Manejo de invariancia matemática en los datos extraídos (normalización de importes, totales y cifras).
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponible en la información.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como `vendor`, `total` o `fecha`, y devuelve JSON validable. Es adecuado por su entrenamiento específico en extracción con esquemas y su alta tasa de JSON válido.
- Procesamiento de formularios y documentos empresariales: digitalización de contratos, albaranes o partes de trabajo convirtiendo texto libre en registros estructurados listos para bases de datos.
- Enriquecimiento de pipelines ETL: inserción de un paso de extracción estructurada entre la ingesta de texto y el almacenamiento, con salida que cumple el esquema del destino sin post-procesado manual.
- Automatización de atención al cliente: extracción de entidades (pedido, importe, motivo) de conversaciones multi-turno para enrutar tickets o rellenar CRM, aprovechando la etiqueta conversacional del modelo.
- Validación de datos financieros: normalización de importes y totales gracias a la invariancia matemática declarada, útil en conciliación de facturas y auditoría.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (~18 GB) puede ejecutarse en una GPU de 24 GB o en Apple Silicon de 32 GB, lo que permite procesar datos sensibles sin enviarlos a la nube.
- Generación de datasets sintéticos estructurados: uso del modelo para producir pares texto-JSON conformes a esquemas en la construcción de corpus de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Validación (Val) | 96,33 % (+9,00 pts) |
| Conjunto "Hard" | 97,29 % |
| Schema EM en test sintético con esquemas no vistos | 97,74 % |
| JSON válido | 100,0 % |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: ~18 GB para Q4_K_M y ~21 GB para Q5_K_M (tamaños de archivo indicados por el autor; la VRAM real depende del contexto y del backend).
- GPU recomendadas: una GPU con 24 GB de VRAM (por ejemplo, RTX 4090 o A10G) para Q4_K_M; para Q5_K_M conviene 24 GB con margen o GPUs de 32 GB o más (A100, H100) si se usa contexto largo.
- Compatibilidad con GPU de consumo: sí, Q4_K_M está pensado para GPU de 24 GB y Apple Silicon de 32 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponible en la información.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, el modelo se sitúa en la categoría de modelos abiertos de ~31B parámetros con licencia Apache 2.0 y pesos GGUF, desplegables en una sola GPU de 24 GB tras cuantización; cualquier comparación con alternativas concretas requeriría datos que no se han publicado aquí.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al derivar de un modelo base generalista, puede heredar sesgos de este.
- Alucinación: aunque el autor reporta 100 % de JSON válido, la validez sintáctica no garantiza que los valores extraídos sean correctos; conviene validar contra el esquema y aplicar comprobaciones semánticas.
- Contexto: la longitud máxima de contexto no se especifica, lo que impide planificar su uso con documentos largos sin pruebas previas.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Gemma 4 de Google, que pueden añadir restricciones adicionales.
- Producción: las métricas reportadas son del autor y no han sido verificadas de forma independiente; conviene evaluarlas en el dominio concreto antes de desplegar.
- El repositorio contiene únicamente cuantizaciones GGUF; para uso con transformers es necesario acudir al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
