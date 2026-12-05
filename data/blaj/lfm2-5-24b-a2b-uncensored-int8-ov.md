# blaj/LFM2.5-24B-A2B-Uncensored-int8-ov

## Resumen

LFM2.5-24B-A2B-Uncensored-int8-ov es una conversión a OpenVINO IR en cuantización INT8 del modelo pottokao/LFM2.5-24B-A2B-Uncensored, que a su vez es una variante "abliterated" (sin censura) del LiquidAI/LFM2.5-24B-A2B. El artefacto lo publica el usuario blaj y está pensado para ejecución en hardware Intel (CPU y GPU Arc) mediante el runtime OpenVINO, no para PyTorch o CUDA.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 24.000 millones de parámetros totales y aproximadamente 2.000 millones activos por token (de ahí el sufijo A2B), distribuido en 40 capas y 64 expertos. La conversión usa compresión weight-only asimétrica por canal con la política estándar `--weight-format int8` de Optimum Intel y NNCF, generando un único fichero de pesos de 24.011.072.674 bytes.

Es relevante para quien necesite desplegar un MoE de gran tamaño en infraestructura Intel sin GPU NVIDIA, aceptando las limitaciones del grafo exportado: la revisión es stateful y no soporta paged attention ni continuous batching con OpenVINO 2026.4. La licencia es la LFM Open License v1.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (lfm2_moe), 40 capas, 64 expertos |
| Parametros totales | 24 000 millones (aproximado, segun nomenclatura 24B) |
| Parametros activos | 2000 millones (aproximado, segun nomenclatura A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only, asimetrica por canal (NNCF/Optimum Intel) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | OpenVINO IR (stateful: input_ids, attention_mask, beam_idx) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 40 capas y 64 expertos, según los tags y la descripción del repositorio. El checkpoint convertido es el ya fusionado de pottokao/LFM2.5-24B-A2B-Uncensored; no se aplica ningún adaptador durante la exportación. La conversión la realizaron Optimum Intel y NNCF en ventanas de memoria acotada, uniendo los fragmentos en los límites de grafo de Optimum y renumerando globalmente las cachés de convolución y atención.

El modelo base es una variante "abliterated" del LFM2.5-24B-A2B de LiquidAI, lo que implica que se ha eliminado o atenuado el comportamiento de rechazo mediante técnicas de modificación de pesos. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo RLHF o DPO en la información proporcionada. La verificación del artefacto se limitó a un fixture de pesos reales con dos capas de atención, convolución, MLPs densos y dispersos, los 64 expertos y el vocabulario completo, comparando con el CLI de Optimum en payloads comprimidos, histogramas de kernels GPU y 12 casos de logits cacheados.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags conversational).
- Razonamiento y generación de código, heredados del modelo base LFM2.5 (no verificado en esta conversión).
- Comportamiento sin censura ("uncensored"/"abliterated"): menor tendencia a rechazar peticiones, con los riesgos asociados.
- Ejecución en hardware Intel mediante OpenVINO (CPU y GPU Arc).
- Compatibilidad con el tokenizer y detokenizer nativos incluidos en el repositorio.
- Soporte de decodificación stateful con cachés de atención y convolución.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en estaciones de trabajo Intel sin GPU NVIDIA: el artefacto OpenVINO IR permite ejecutar un MoE de 24B en CPU Intel o GPU Arc usando el runtime OpenVINO, sin necesidad de CUDA.
- Prototipado de chatbots sin restricciones de contenido: la variante abliterated reduce los rechazos, útil para investigación sobre alineación y para entornos controlados donde se requiere explorar respuestas sin filtros.
- Evaluación de cuantización INT8 en MoE: sirve como referencia para comparar calidad y latencia frente a la revisión INT4 con paged attention del mismo autor.
- Investigación sobre seguridad y robustez: permite estudiar el comportamiento de un modelo sin censura en tareas de red teaming y análisis de sesgos.
- Generación de texto por lotes en infraestructura Intel: con decodificación stateful y sin continuous batching, adecuado para cargas offline o de baja concurrencia.
- Pruebas de compatibilidad de OpenVINO: útil para validar pipelines de Optimum Intel y NNCF con grafos MoE de 40 capas.
- Fine-tuning posterior sobre el checkpoint fusionado: al incluirse el tokenizer y las configuraciones de chat y generación, puede servir de base para adaptaciones, aunque el formato IR no es directamente entrenable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se midieron la generación ni el throughput en GPU para esta release; solo se realizó una verificación estructural y de logits sobre un fixture reducido.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero de pesos INT8 ocupa 24.011.072.674 bytes (unos 22,4 GiB), por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y cachés.
- GPU recomendadas: GPU Intel Arc (tag `arc`); no se documenta soporte para A100, H100 ni RTX 4090 con este artefacto, que está orientado a OpenVINO.
- CPU: ejecutable en CPU Intel con suficiente RAM (preferiblemente 32 GiB o más para el modelo completo).
- Cabe en GPU consumer: no confirmado; en GPU Arc de gama alta podría requerir offloading por la memoria disponible.
- Opciones de despliegue: runtime OpenVINO con grafos stateful; no usar paged attention ni continuous batching con esta revisión (bug de compatibilidad con OpenVINO 2026.4 que colapsa las posiciones rotatorias de LFM).
- Latencia y throughput: no medidos para esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/LFM2.5-24B-A2B-Uncensored-int8-ov | 24B totales / ~2B activos | no disponible | OpenVINO IR INT8 | LFM Open License v1.0 | Stateful, sin paged attention |
| blaj/LFM2.5-24B-A2B-Uncensored-int4-ov (revision paged-attention) | 24B totales / ~2B activos | no disponible | OpenVINO IR INT4 | LFM Open License v1.0 | Incluye fix de paged attention probado |
| pottokao/LFM2.5-24B-A2B-Uncensored | 24B totales / ~2B activos | no disponible | safetensors (probable) | LFM Open License v1.0 | Checkpoint fuente sin cuantizar |
| LiquidAI/LFM2.5-24B-A2B | 24B totales / ~2B activos | no disponible | safetensors (probable) | LFM Open License v1.0 | Modelo original alineado |

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": puede generar contenido dañino, ofensivo o ilegal; no apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta conversión.
- Bug de compatibilidad con OpenVINO 2026.4: la reescritura de paged attention puede colapsar las posiciones rotatorias de LFM a una sola fila; no seleccionar continuous batching ni paged attention con este grafo.
- Sin mediciones de generación ni throughput en GPU para esta release; el rendimiento real es desconocido.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia LFM Open License v1.0: revisar los términos antes de uso comercial; no es una licencia permisiva estándar.
- El formato OpenVINO IR limita el despliegue a ecosistema Intel/OpenVINO; no es directamente usable en vLLM, llama.cpp o TGI.
- El repositorio ocupa 72,1 GB, muy por encima del tamaño del fichero de pesos, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int8-ov
- Modelo base (checkpoint fuente): https://huggingface.co/pottokao/LFM2.5-24B-A2B-Uncensored
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Revisión INT4 con paged attention: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int4-ov/tree/paged-attention
- Licencia LFM Open License v1.0: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int8-ov/blob/main/LICENSE
