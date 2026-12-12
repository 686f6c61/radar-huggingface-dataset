# IsValorum/Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF es una cuantizacion en formato GGUF de precision BF16 del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario IsValorum. Se trata de un artefacto de referencia pensado para la familia VAL-APEX, que agrupa distintas versiones cuantizadas (MiniPlus, NanoPlus, MicroPlus) del mismo modelo base. El repositorio incluye una unica variante BF16 sin perdida de precision respecto al original, orientada a servir como punto de comparacion y como fuente para generar cuantizaciones posteriores.

El modelo base es una variante "abliterated" de Swift-Qwen4-35B-A3B, es decir, una version en la que se ha aplicado una tecnica de ablacion direccional sobre determinados tensores para reducir los rechazos del modelo ante ciertas peticiones. En concreto, segun la model card, el artefacto se construye mediante un transplante de delta direccional nativo BF16 (`W_swift + (W_ablit - W_base)`) sobre 32 tensores abliterated: 7 de `attn_output`, 20 de `ssm_out` y 5 de `ffn_down_shexp`. La presencia de tensores `ssm_out` y `ffn_down_shexp` sugiere una arquitectura hibrida con componentes de espacio de estados (SSM) y mezcla de expertos (MoE).

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a su uso con llama.cpp. El repositorio tiene 111,1 GB de tamano y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM y MoE (inferido de los tensores `ssm_out` y `ffn_down_shexp`); 40 bloques, sin MTP |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unica variante en este repo); la familia incluye MiniPlus V3, NanoPlus V3 y MicroPlus V3 en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (882 tensores, 40 bloques) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo que se deduce de los nombres de tensores. La presencia de tensores `ssm_out` apunta a componentes de espacio de estados (state space models) combinados con atencion, y `ffn_down_shexp` sugiere una capa de mezcla de expertos con expertos compartidos en la parte feed-forward. El modelo tiene 40 bloques y 882 tensores en total, sin modulo MTP (multi-token prediction).

El proceso de creacion del artefacto no es un entrenamiento, sino una modificacion de pesos: se parte de ukisai/Swift-Qwen4-35B-A3B y se le aplica un transplante de delta direccional calculado a partir de la diferencia entre un modelo abliterated (Qwen4-35B-A3B-VAL-Abliterated-BF16) y su base. Este delta se aplica sobre 32 tensores especificos (7 `attn_output`, 20 `ssm_out`, 5 `ffn_down_shexp`). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Entrada multimodal image-text-to-text: el modelo acepta imagenes ademas de texto.
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible, pero plausibles dado el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta poblado.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Comportamiento "abliterated": reduccion de rechazos ante ciertas peticiones, segun la tecnica aplicada.

## Casos de uso

- Referencia de calidad para cuantizaciones: al ser un GGUF BF16 sin perdida de precision respecto al original (salvo la modificacion abliterated), sirve como punto de comparacion para medir la degradacion de las variantes MiniPlus, NanoPlus y MicroPlus en tareas de evaluacion.
- Generacion de cuantizaciones derivadas: el archivo BF16 puede usarse como fuente para producir cuantizaciones de menor precision (Q8, Q6, Q4, etc.) con llama.cpp, ya que conserva la maxima fidelidad de pesos.
- Despliegue local en llama.cpp: al estar en formato GGUF, se integra directamente en llama.cpp para inferencia en CPU o GPU, adecuado para entornos donde no se dispone de infraestructura de servido tipo vLLM.
- Procesamiento de imagenes y texto: el pipeline image-text-to-text permite tareas como descripcion de imagenes o respuesta a preguntas sobre contenido visual, aunque la informacion disponible no detalla el rendimiento en estas tareas.
- Investigacion sobre tecnicas de abliteracion: util para estudiar el efecto del transplante de delta direccional sobre los tensores `attn_output`, `ssm_out` y `ffn_down_shexp` comparando con el modelo base sin modificar.
- Experimentacion con arquitecturas hibridas SSM/MoE: el modelo permite explorar el comportamiento de una arquitectura con componentes de espacio de estados y mezcla de expertos en tareas de generacion, aunque sin datos publicados de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 103,46 GiB solo para los pesos (111.092.612.992 bytes), mas overhead de contexto y cache KV; en la practica requiere multiples GPU de alta capacidad.
- GPU recomendadas para BF16: configuraciones multi-GPU con A100 80 GB (al menos 2), H100 80 GB (al menos 2) o similares; no cabe en una sola GPU consumer.
- GPU consumer: no cabe en ninguna GPU consumer en BF16. Las variantes MiniPlus V3 (14,39 GiB), NanoPlus V3 (11,58 GiB) y MicroPlus V3 (9,94 GiB) de la misma familia si caben en GPUs consumer de 12-16 GB o superiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cuales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16 (este) | 55,5 mil millones | no disponible | Apache 2.0 | GGUF BF16 | Variante abliterated, 103,46 GiB |
| ukisai/Swift-Qwen4-35B-A3B | 55,5 mil millones | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin abliterar |
| VAL-APEX MiniPlus V3 | no disponible | no disponible | Apache 2.0 | GGUF | 14,39 GiB, misma familia |
| VAL-APEX NanoPlus V3 | no disponible | no disponible | Apache 2.0 | GGUF | 11,58 GiB, misma familia |
| VAL-APEX MicroPlus V3 | no disponible | no disponible | Apache 2.0 | GGUF | 9,94 GiB, misma familia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- La tecnica de abliteracion elimina o reduce los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado, danoso o no alineado con politicas de seguridad. No se recomienda su uso en produccion sin capas de moderacion adicionales.
- El modelo base y sus derivados pueden presentar sesgos heredados del dataset de entrenamiento original, del cual no se dispone informacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual para esta variante.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El repositorio no declara idiomas soportados; el rendimiento en castellano no esta verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El proceso de transplante de delta direccional sobre 32 tensores es una modificacion no estandar; no se han publicado evaluaciones que confirmen que el modelo conserva las capacidades del base tras la modificacion.
- El tamano de 103,46 GiB en BF16 limita su despliegue a infraestructura multi-GPU de gama alta.
- La licencia Apache 2.0 permite uso comercial, pero la condicion de modelo abliterated puede entrar en conflicto con los terminos de uso de servicios downstream que exijan filtros de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante MiniPlus V3 base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus V3 abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus V3 abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
