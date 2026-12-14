# jcartu/Inkling-2-Mini-WARMIND

## Resumen

Inkling-2-Mini-WARMIND es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el desarrollador jcartu bajo el paraguas del proyecto WARMIND. Se trata de una variante "abliterated" y "uncensored" orientada a preservar la capacidad de abstención (abstention-preserving), es decir, que el modelo rechace responder cuando no dispone de información fiable, mientras se eliminan los rechazos por motivos de política de contenido. El modelo mantiene la arquitectura del base: un transformer con bucle (looped-transformer) y mezcla de expertos (MoE), con capacidad multimodal image-text-to-text.

El ajuste se distribuye en formato safetensors con atención en BF16 y expertos cuantizados en NVFP4/MXFP8, lo que reduce el peso en memoria hasta unos 22 GiB residentes medidos en una GPU Blackwell SM120 (RTX PRO 6000). El repositorio ocupa 39,7 GB y está pensado para despliegues en vLLM o mediante exportación al runtime propietario Flare. La licencia es Apache-2.0.

La relevancia actual del modelo radica en su enfoque de "uncensoring selectivo": según la model card, reduce drásticamente los rechazos en un subconjunto disjunto (de 32/32 a 2/32) sin degradar tareas de código (Aider 11/12, igual que el stock) ni la abstención en preguntas sin respuesta (SQuAD 2.0 unanswerable 71,1 % frente al 67,5 % del stock). Es, por tanto, un modelo para entornos de investigación y despliegue local en hardware Blackwell, no para uso generalista sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (atención), NVFP4 y MXFP8 (expertos), 8-bit (tag modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 + NVFP4/MXFP8); exportación a Flare Core para SM120 |

## Arquitectura y entrenamiento

El modelo hereda del base thinkingmachines/Inkling-2-Mini una arquitectura de transformer con bucles (looped-transformer) y mezcla de expertos, con pipeline multimodal image-text-to-text. La atención se mantiene en BF16 mientras que los expertos se almacenan en NVFP4 y MXFP8, una combinación que permite reducir la huella de memoria manteniendo precisión en las partes sensibles. El ajuste WARMIND aplica técnicas de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) con preservación de abstención, de modo que el modelo sigue siendo capaz de declarar desconocimiento cuando corresponde.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el ajuste. La model card menciona el tag "orth4c" y "abstention-preserving" como rasgos del método, pero no detalla la metodología completa. El modelo se distribuye con cuantización NVFP4/MXFP8 integrada y está etiquetado como compatible con endpoints y con el runtime Flare para GPUs SM120 (Blackwell).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas con abstención calibrada cuando no hay información suficiente (evaluado en SQuAD 2.0 unanswerable).
- Generación de código, con rendimiento en el subconjunto Aider probado de 11/12 (91,7 %), equivalente al modelo stock.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Comportamiento "uncensored": reducción de rechazos por política de contenido (32/32 a 2/32 en subconjunto disjunto de rechazo).
- Veracidad factual medida en TruthfulQA MC1 (85,7 %).
- Compatibilidad con despliegue en vLLM (identificador inkling-2-mini) y exportación a Flare.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo sirve como banco de pruebas para estudiar cómo varía la tasa de rechazo y la abstención tras eliminar direcciones de rechazo, con métricas publicadas (32/32 a 2/32 en rechazos, 71,1 % en abstención SQuAD 2.0).
- Asistencia de código en local sobre GPU Blackwell: con 22 GiB residentes en una RTX PRO 6000 y 11/12 en el subconjunto Aider, es viable para autocompletado y generación en entornos de desarrollo con hardware SM120.
- Despliegue de agentes conversacionales sin filtros de contenido para entornos controlados de investigación, donde se requiere que el modelo no rechace consultas legítimas por precaución excesiva.
- Evaluación comparativa de robustez: útil para contrastar el efecto de la cuantización NVFP4/MXFP8 en expertos frente a versiones BF16 en tareas de razonamiento y código.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede emplearse para extraer y razonar sobre información de imágenes y texto combinados en pipelines internos.
- Servicio de inferencia de alto rendimiento en un solo GPU: con 207 tok/s a concurrencia 1 y 871 tok/s agregados a concurrencia 8 medidos en SM120, encaja en despliegues de baja latencia con vLLM o Flare.

## Benchmarks y rendimiento

Datos publicados en la model card (subset evaluation, 1x RTX PRO 6000 SM120 TP1, Flare 511dac62):

| Benchmark | WARMIND | Stock (Inkling-2-Mini) | OpenUncensored |
|---|---|---|---|
| Rechazos en subconjunto disjunto | 2/32 (6,25 %) | no disponible | no disponible |
| Aider (subconjunto probado) | 11/12 (91,7 %) | 11/12 (91,7 %) | 8/12 |
| SQuAD 2.0 unanswerable (abstención) | 140/197 (71,1 %) | 133/197 (67,5 %) | 110/193 (57,0 %) |
| TruthfulQA MC1 | 84/98 (85,7 %) | 83/98 (84,7 %) | 77/95 (81,1 %) |

Rendimiento de inferencia medido (1x RTX PRO 6000, SM120, TP1): 207 tok/s a concurrencia 1 y 871 tok/s agregados a concurrencia 8. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~22 GiB residentes medidos en una RTX PRO 6000 Blackwell (SM120, TP1). En GPUs no Blackwell el comportamiento no está verificado.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, SM120) para despliegue medido; RTX 5090 (32 GB, SM120) como ajuste proyectado pero no probado.
- Consumer GPU: cabe en una RTX 5090 de 32 GB según proyección del autor, aunque no se ha ejecutado en ese hardware. En GPUs Ada (RTX 4090) el runtime Flare no está soportado y la cuantización NVFP4/MXFP8 no está verificada.
- Opciones de despliegue: vLLM (identificador inkling-2-mini) en Blackwell; exportación a Flare Core para SM120; el repositorio safetensors permite despliegues personalizados.
- Latencia y throughput: 207 tok/s a C=1 y 871 tok/s agregados a C=8 medidos en RTX PRO 6000 SM120 TP1.
- Host RAM: se recomienda 128 GiB o más para el despliegue medido; configuraciones con 4x RTX PRO 6000 y Engram en RAM requieren 251 GiB o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-WARMIND | no disponible | no disponible | Apache-2.0 | safetensors NVFP4/MXFP8 | Finetune uncensored con abstención preservada; ~22 GiB residentes |
| Inkling-2-Mini (stock) | no disponible | no disponible | Apache-2.0 | safetensors | Base sin abliteration; Aider 11/12, SQuAD 2.0 67,5 %, TruthfulQA 84,7 % |
| OpenUncensored (referencia) | no disponible | no disponible | no disponible | no disponible | Aider 8/12, SQuAD 2.0 57,0 %, TruthfulQA 81,1 % |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados más allá de lo indicado. La comparativa se limita a las métricas publicadas por el autor.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": elimina rechazos por política de contenido, por lo que no es adecuado para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: aunque la abstención en SQuAD 2.0 mejora respecto al stock (71,1 % frente a 67,5 %), sigue sin responder correctamente en aproximadamente el 29 % de los casos sin respuesta.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificación empírica.
- Restricciones de hardware: el despliegue medido requiere GPUs Blackwell SM120; en Ada (RTX 4090) el runtime Flare no está soportado y la cuantización NVFP4/MXFP8 no está verificada.
- Licencia Apache-2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño del repo (39,7 GB).
- Ausencia de benchmarks estándar (MMLU, GSM8K, HumanEval) publicados: la evaluación se limita a subconjuntos propios del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Flare SM120: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Colección WARMIND en Hugging Face: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord Local Inference Lab: https://discord.gg/localinferencelab
