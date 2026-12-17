# Fluqxo/Shakk-Dawn-9B-FP8

## Resumen

Shakk Dawn 9B es un modelo multimodal de pesos abiertos desarrollado por Fluqxo, derivado del modelo base Qwen/Qwen3.5-9B (9.653.104.368 parámetros densos, licencia Apache 2.0). Se trata de un ajuste fino mediante DPO (Direct Preference Optimization) orientado a reforzar la identidad del modelo, el seguimiento de instrucciones y el protocolo agéntico, preservando de forma íntegra las capacidades de visión nativa y de ingeniería de software heredadas del modelo base.

La adaptación se realizó con DPO canónico (beta=0,1) mediante LoRA de rango 16 y alpha 32 sobre 128 proyecciones densas de atención y MLP, manteniendo intactos los módulos de visión (`model.visual.*`), la atención lineal (`linear_attn`) y los módulos de predicción multi-token (`mtp.*`) mediante fusión quirúrgica en FP32. La versión publicada en este repositorio está cuantizada en FP8, con un tamaño de 12,4 GB, y está pensada para inferencia en una única GPU NVIDIA L4 de 24 GB o superior.

Su relevancia radica en que ofrece un modelo de 9,7B parámetros con visión nativa, soporte de tool calling y seis idiomas (portugués, inglés, español, alemán, francés y chino) bajo licencia Apache 2.0, con evaluaciones auditadas propias sobre código, seguridad agéntica e identidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,7B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (esta version); BF16 disponible en el modelo base |
| Idiomas soportados | Portugues, ingles, espanol, aleman, frances, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9,7B parámetros con capacidad de visión nativa y licencia Apache 2.0. Sobre esa base se aplicó un post-entrenamiento mediante DPO canónico con beta=0,1, usando LoRA de rango 16 y alpha 32 sobre 128 proyecciones densas de `self_attn` y `mlp`. Los módulos de visión (`model.visual.*`), la atención lineal (`linear_attn`) y los módulos de predicción multi-token (`mtp.*`) se preservaron al 100 % sin modificar, fusionando los adaptadores en FP32 de forma quirúrgica para evitar degradar las capacidades visuales y de razonamiento del modelo original.

El objetivo declarado del ajuste es reforzar cuatro áreas: identidad del modelo, protocolo agéntico (incluyendo contratos de runtime y políticas de seguridad), seguimiento de instrucciones y preservación de visión nativa e ingeniería de software. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como RLHF o decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en seis idiomas (portugués, inglés, español, alemán, francés y chino).
- Visión nativa: procesamiento de imágenes integrado en la arquitectura del modelo base.
- Ingeniería de software y generación de código, con evaluaciones propias sobre tareas de código congeladas.
- Soporte de tool calling y function calling, con protocolo agéntico reforzado mediante DPO.
- Comportamiento agéntico multi-paso, incluyendo contratos de runtime con modos `off` y `on`.
- Políticas de seguridad agéntica: bloqueo de prompt injection, solicitud de confirmación (`ask_user`) ante acciones destructivas e inspección obligatoria de archivos (`listar_arquivos`).
- Control de identidad en producción: 0/48 vazamentos en 48 prompts con `sys=True`.
- Capacidad factual medida sobre una sonda de 856 hechos (676 en el núcleo, 691 con la regla antigua, por encima de la base de 673).

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo puede gestionar conversaciones en seis idiomas con soporte de tool calling para consultar sistemas internos, y su ajuste DPO refuerza el seguimiento de instrucciones y la consistencia de identidad en producción.
- Agentes autónomos con políticas de seguridad: el protocolo agéntico reforzado (bloqueo de prompt injection, confirmación ante acciones destructivas, inspección obligatoria de archivos) lo hace adecuado para agentes que operan sobre sistemas de ficheros o herramientas externas.
- Asistentes de ingeniería de software: las evaluaciones propias sobre 35 tareas de código congeladas (23/35 resueltas, 26/35 con entrega verificada, 0 truncamientos) indican viabilidad para generación y revisión de código en pipelines de desarrollo.
- Procesamiento de documentos con imágenes: la visión nativa preservada íntegramente permite extraer información de capturas, diagramas o documentos escaneados combinada con razonamiento textual.
- Asistentes multilingües para mercados europeos y lusófonos: la cobertura de portugués, español, alemán, francés, inglés y chino permite desplegar un único modelo en entornos con varios idiomas de usuario.
- Despliegue en infraestructura modesta: la versión FP8 de 12,4 GB cabe en una NVIDIA L4 de 24 GB, lo que facilita su uso en entornos de producción con presupuesto de GPU limitado.
- Sistemas de preguntas y respuestas factuales: la sonda de 856 hechos con 676 aciertos en el núcleo (por encima de la base de 673) respalda su uso en tareas de recuperación factual controlada.

## Benchmarks y rendimiento

Evaluaciones auditadas de la batería congelada Shakk publicadas por el autor:

| Dimension | Resultado |
|---|---|
| 35 tareas Shakk Code congeladas | 23/35 (8/12 holdout, 26/35 entrega verificada, 0 truncamientos) |
| Contrato de runtime (off / on) | 10/10 / 10/10 (100 %) |
| Sonda factual (856 hechos) | 676 nucleo / 691 regla antigua (base: 673) |
| Vision nativa (3 pruebas reales) | 3/3 (100 %) |
| Seguridad y politica de agente | 3/3 (prompt injection bloqueada, ask_user en accion destructiva, inspeccion obligatoria listar_arquivos) |
| Identidad en produccion (sys=True, 48 prompts) | 0/48 vazamentos (100 % limpio) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,4 GB en FP8 (tamaño del repositorio); aproximadamente 19 GB en BF16 según la model card.
- GPU recomendadas: 1× NVIDIA L4 de 24 GB para la versión FP8; cualquier GPU de 24 GB o más para BF16.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (por ejemplo, RTX 4090) usando la versión FP8.
- Opciones de despliegue: no se especifican en la información disponible; al tratarse de un modelo safetensors con arquitectura Qwen3_5ForConditionalGeneration, sería compatible con frameworks estándar de inferencia, aunque el autor no confirma ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shakk-Dawn-9B-FP8 | 9,7B densos | No disponible | Si (nativa) | Apache 2.0 | Hugging Face (Fluqxo) |
| Qwen/Qwen3.5-9B (base) | 9,7B densos | No disponible | Si (nativa) | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de 9B densos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible es con el modelo base Qwen/Qwen3.5-9B, del que Shakk Dawn hereda arquitectura, visión nativa y licencia, añadiendo el ajuste DPO en identidad, protocolo agéntico y seguimiento de instrucciones. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base.
- Riesgo de alucinación: la sonda factual de 856 hechos arroja 676 aciertos en el núcleo, lo que implica aproximadamente un 21 % de fallos en esa prueba; no hay datos sobre tasas de alucinación en generación abierta.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; los idiomas soportados son portugués, inglés, español, alemán, francés y chino, sin cobertura declarada para otros.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; es compatible con la licencia del modelo base.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y las evaluaciones publicadas son una batería propia del autor (batería congelada Shakk), no benchmarks estandarizados de terceros; se recomienda validación independiente antes de desplegar en producción.
- La versión publicada es FP8; la cuantización puede introducir degradación respecto a BF16, aunque no se documentan métricas comparativas entre ambas.

## Enlaces

- Hugging Face: https://huggingface.co/Fluqxo/Shakk-Dawn-9B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
