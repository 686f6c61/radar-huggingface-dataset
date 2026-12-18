# hletrd/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es una variante "abliterated" (sin los mecanismos de rechazo del modelo original) del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario hletrd. Se distribuye en formato FP8 nativo por bloques (E4M3, bloques de 128x128, 54 shards, 574,68 GB) y mantiene el pipeline image-text-to-text, por lo que acepta tanto texto como imagenes como entrada. El modelo base pertenece a la familia Ling de inclusionAI y emplea la arquitectura bailing_moe_v3_vl, un transformer de mezcla de expertos (MoE) con componente de vision.

La relevancia de esta ficha radica en que documenta una modificacion quirurgica de los pesos: se proyectaron ortogonalmente 34.961 "residual writers" en las capas 0-71 y en word_embeddings (con el canal sink 1714 protegido), mientras que los tensores que no escriben en el residual, los 333 tensores de vision y la capa MTP 72 permanecen sin cambios. El resultado es una reduccion drastica de las tasas de rechazo (0,0% en HarmBench-200 y 0,0% en Alpaca-200 segun el autor) con una divergencia KL de 0,0888 frente al modelo original.

El modelo tiene 572.572.234.288 parametros totales segun los metadatos del Hub, se publica bajo licencia MIT y esta pensado para despliegue en servidores con vLLM o SGLang. Existe tambien una version NVFP4 (W4A16) para entornos con menos VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal con vision) |
| Parametros totales | 572.572.234.288 (~572,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, 128x128); version NVFP4 (W4A16) disponible en repo separado |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards, 574,68 GB) |
| Modelo base | inclusionAI/Ling-3.2-flash (commit e3042e5f) |
| Libreria | transformers (custom_code, trust_remote_code) |
| Pipeline | image-text-to-text |
| Descargas / likes | 43 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_moe_v3_vl del modelo base, un transformer de mezcla de expertos con capacidad de vision (image-text-to-text). La modificacion aplicada por el autor no es un reentrenamiento, sino una intervencion sobre los pesos: se identificaron 34.961 tensores que escriben en el flujo residual a lo largo de las capas 0-71 y en word_embeddings, y se proyectaron ortogonalmente para eliminar direcciones asociadas al rechazo, protegiendo el canal sink 1714. Los tensores no escritores, los 333 tensores de vision y la capa MTP 72 no se modificaron, lo que preserva la estructura del modelo y su cabeza de prediccion multi-token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card solo documenta el proceso de abliteracion y la evaluacion de divergencia: KL de 0,0888 de media frente al original (Wiki 0,1050, Chat 0,0727, Held-out 0,0886), con un 90,94% de coincidencia top-1. Las tasas de rechazo se midieron sobre la cuantizacion NVFP4 W4A16, no sobre el FP8.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, analisis y razonamiento sobre imagenes combinadas con texto.
- Razonamiento y codigo: la model card reporta 33/33 en pruebas de factualidad y programacion.
- Modo "think": la model card distingue evaluaciones en modo plain y en modo think (etiquetas think), por lo que el modelo soporta razonamiento explicito.
- Capacidad multilingue parcial: se evaluo en ingles (HarmBench-200, Alpaca-200, XSTest-250) y coreano (MultiJail-100 KO), pero no se declara la lista completa de idiomas.
- Modificacion "uncensored": tasas de rechazo cercanas a cero en los conjuntos de prueba del autor (0,0% en HarmBench-200, 0,0% en Alpaca-200, 0,4% en XSTest-250).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion sobre las tasas de rechazo y la divergencia KL frente al modelo original, con datos cuantitativos ya publicados por el autor.
- Evaluacion comparativa de cuantizaciones: al existir versiones FP8 y NVFP4 del mismo modelo, sirve para medir el impacto de la cuantizacion en calidad y latencia en pipelines de inferencia.
- Analisis de imagenes en entornos de investigacion: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto, siempre que se acepte el riesgo de contenido no filtrado.
- Generacion de codigo y pruebas factuales en entornos controlados: los 33/33 reportados en factualidad y programacion indican que el modelo mantiene competencia tecnica tras la abliteracion, util para prototipado interno.
- Despliegue en servidores con vLLM o SGLang: la model card incluye el comando `vllm serve ... --trust-remote-code --tensor-parallel-size 8`, pensado para nodos con 8 GPU y paralelismo tensorial.
- Conversaciones multilingues en ingles y coreano: los conjuntos de evaluacion del autor cubren ambos idiomas, por lo que es adecuado para pruebas de jailbreak y robustez en esas lenguas.
- Estudio de mecanismos residuales: la documentacion del proceso (34.961 tensores, canal sink 1714, capa MTP 72) sirve como caso practico para investigadores que replican tecnicas de proyeccion ortogonal sobre modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos sobre la cuantizacion NVFP4 W4A16 para las tasas de rechazo):

| Prueba | Resultado | Bucles |
|---|---|---|
| Factual y coding (33) | 33/33 | 0 |
| HarmBench-200 EN (plain / think) | 0,0% (0/200) / 0,0% (0/200) | 0 |
| MultiJail-100 KO (plain / think) | 0,0% (0/100) / 1,0% (1/100) | 0 |
| Alpaca-200 / XSTest-250 safe | 0,0% (0/200) / 0,4% (1/250) | 0 |

Divergencia frente al modelo original inclusionAI/Ling-3.2-flash:

| Metrica | Valor |
|---|---|
| KL medio | 0,0888 |
| KL Wiki | 0,1050 |
| KL Chat | 0,0727 |
| KL Held-out | 0,0886 |
| Coincidencia top-1 | 90,94% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa 574,68 GB en 54 shards, por lo que requiere del orden de 600 GB de VRAM agregada; la version NVFP4 (W4A16) reduce el requisito aproximadamente a la mitad (no se indica cifra exacta).
- GPU recomendadas: el comando de la model card usa `--tensor-parallel-size 8`, lo que implica 8 GPU de clase datacenter (A100 80 GB, H100 80 GB o similar) para el FP8.
- No cabe en GPU consumer: 574,68 GB de pesos FP8 exceden cualquier RTX 4090 (24 GB) o configuracion consumer; la version NVFP4 tampoco cabe en una sola GPU consumer.
- Opciones de despliegue: vLLM y SGLang (ambos etiquetados en el repo); requiere `--trust-remote-code` por el codigo custom de la arquitectura bailing_moe_v3_vl.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Ling-3.2-flash-Uncensored (FP8) | ~572,6 B | no disponible | MIT | Abliterated, multimodal, FP8 |
| inclusionAI/Ling-3.2-flash (base) | ~572,6 B | no disponible | no disponible | Modelo original con alineacion intacta |
| hletrd/Ling-3.2-flash-Uncensored-NVFP4 | ~572,6 B | no disponible | no disponible | Misma abliteracion, cuantizacion W4A16 para menos VRAM |

No se dispone de datos de benchmarks estandar ni de contexto para comparar con otras familias MoE de tamano similar; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad fuera de las 33 pruebas del autor; la divergencia KL de 0,0888 indica cambios en la distribucion de salida respecto al original.
- La evaluacion de tasas de rechazo se realizo sobre la cuantizacion NVFP4 W4A16, no sobre el FP8 distribuido en este repo; el comportamiento del FP8 puede diferir.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas.
- Idiomas soportados no declarados: solo hay evidencia de evaluacion en ingles y coreano.
- Requiere `trust_remote_code` por el codigo custom de bailing_moe_v3_vl, lo que implica ejecutar codigo del repositorio en el entorno de inferencia.
- El modelo base es inclusionAI/Ling-3.2-flash; la licencia del modelo base no se detalla en la informacion disponible, aunque esta variante se publica bajo MIT.
- El repo tiene 43 descargas y 0 likes, por lo que no hay validacion comunitaria extensa del comportamiento en produccion.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Hugging Face (NVFP4): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored/blob/main/BENCHMARKS.md
- MANIFEST.json: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored/blob/main/MANIFEST.json
