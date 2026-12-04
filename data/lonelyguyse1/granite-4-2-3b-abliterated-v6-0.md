# Lonelyguyse1/granite-4.2-3b-abliterated-v6-0

## Resumen

Granite 4.2 3B abliterated v6 es una variante del modelo `ibm-granite/granite-4.2-3b` de IBM a la que se le ha eliminado deliberadamente la alineacion de seguridad mediante la tecnica de abliteration. El autor de la adaptacion es el usuario de Hugging Face Lonelyguyse1, que ha publicado esta version como un checkpoint intermedio de un proceso iterativo de eliminacion de rechazos (refusal removal) usando la herramienta Heretic.

El modelo conserva la arquitectura y los pesos del Granite 4.2 3B original (3.659.737.600 parametros segun los safetensors del repositorio) pero modifica las activaciones de un rango de capas intermedias para suprimir el comportamiento de rechazo. En concreto, la intervencion abarca desde la capa 14 hasta la 39, con pesos de preservacion de comportamiento correcto de 0,5597 y de direccionamiento del comportamiento no deseado de 0,0038.

Es relevante ahora como ejemplo de la familia de modelos "uncensored" derivados de modelos empresariales abiertos, y como caso de estudio de las tecnicas de abliteration y su impacto en el comportamiento del modelo. El propio autor indica que este checkpoint fue superado por una version posterior (v7) y que no se han publicado mediciones de rendimiento especificas para esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 4.2 3B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards, ~7,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.2-3b` de IBM, un transformer decoder-only de aproximadamente 3,66 mil millones de parametros. La model card de esta variante no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados, por lo que esos datos deben consultarse en la ficha del modelo base.

La innovacion tecnica de esta version no esta en el entrenamiento sino en el post-procesado: se ha aplicado abliteration mediante Heretic, una herramienta que identifica y neutraliza las direcciones de activacion asociadas al comportamiento de rechazo. El autor amplio la busqueda de capas mas alla del limite por defecto de Heretic (que suele ser `layer_count // 2`), estableciendo el rango de intervencion entre las capas 14 y 39, con `neighbor_count` de 7. Los hiperparametros del trial 29 exportado son: `preserve_good_behavior_weight` 0,5597, `steer_bad_behavior_weight` 0,0038 y `overcorrect_relative_weight` 0,3249.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa especificas para esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Granite 4.2 3B.
- Comportamiento de rechazo suprimido de forma deliberada: el modelo no aplica las negativas de seguridad del modelo original.
- Plantilla de chat ChatML, tomada del archivo `chat_template.jinja` del propio repositorio.
- Capacidades de razonamiento, codigo y matematicas: no verificadas para esta variante concreta; deben asumirse las del modelo base, sin garantia.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como la abliteration afecta al comportamiento de rechazo y que trade-offs introduce en comparacion con el modelo base.
- Analisis de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a modelos sin alineacion.
- Evaluacion de tecnicas de edicion de pesos: como checkpoint intermedio documentado (trial 29 con hiperparametros concretos), permite reproducir y comparar el efecto de distintos rangos de capas y pesos.
- Generacion creativa sin restricciones de rechazo: en entornos controlados donde se necesita que el modelo no decline peticiones por motivos de politica.
- Experimentos de destilacion o fine-tuning posterior: al estar en safetensors bf16 y licencia Apache 2.0, puede servir como punto de partida para adaptaciones.
- Docencia sobre modelos abiertos y sus derivados: ejemplo practico de como un modelo empresarial abierto puede ser modificado y redistribuido bajo la misma licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que este checkpoint no fue evaluado por separado y que no se reclaman cifras de refusal counts, KL ni GSM8K para esta version; remite a la ficha de la version v7 para datos medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,3 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 10-12 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para produccion en bf16; RTX 4090, RTX 3090 o RTX 4080 para uso local en bf16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits, y en 12 GB o mas en bf16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers, siempre que se configure la plantilla ChatML correctamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lonelyguyse1/granite-4.2-3b-abliterated-v6-0 | 3,66 B | no disponible | apache-2.0 | Checkpoint intermedio, sin benchmarks propios |
| Lonelyguyse1/granite-4.2-3b-abliterated (v7) | 3,66 B (heredado) | no disponible | apache-2.0 | Version posterior del mismo autor, con KL reducido de 0,308 a 0,079 y mediciones propias |
| ibm-granite/granite-4.2-3b | 3,66 B (heredado) | no disponible | apache-2.0 | Modelo base original con alineacion de seguridad intacta |

## Limitaciones y advertencias

- La alineacion de seguridad se ha eliminado de forma deliberada; el modelo puede generar contenido que el modelo base rechazaria. El usuario es responsable del uso.
- Es un checkpoint intermedio y superado por la version v7 del mismo autor; no se recomienda para produccion frente a esa version.
- No dispone de benchmarks propios: no hay evidencia publicada de su rendimiento en MMLU, HumanEval, GSM8K ni en tasas de rechazo.
- La abliteration puede degradar capacidades generales del modelo base; el autor reporta un KL de 0,308 en esta version, superior al 0,079 de la v7, lo que sugiere mayor desviacion respecto al modelo original.
- Sesgos conocidos: no documentados en la informacion disponible; los del modelo base tampoco se detallan en esta ficha.
- Riesgo de alucinacion: no cuantificado para esta variante.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion conlleva riesgos legales y reputacionales que deben evaluarse segun la jurisdiccion y el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated-v6-0
- Version posterior (v7): https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
