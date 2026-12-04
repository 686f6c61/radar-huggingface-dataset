# IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF es un artefacto de cuantizacion en formato GGUF publicado por IsValorum sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una exportacion en precision BF16 (882 tensores, 40 bloques, sin MTP) del modelo original tras aplicarle un proceso de "abliteration" mediante la herramienta Heretic, que modifica quirurgicamente el flujo residual para reducir la tasa de rechazos (refusals) del modelo. El resultado declarado es una reduccion de rechazos de aproximadamente el 80%, con una divergencia KL de 0,1515 respecto al modelo original.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (mixture of experts) de Qwen, con 55.518.065.792 parametros totales segun los safetensors reportados, y pipeline image-text-to-text, lo que indica capacidades multimodales de vision. La variante aqui documentada conserva esa naturaleza multimodal pero incorpora la modificacion de comportamiento del abliteration.

La relevancia de este artefacto es doble: por un lado sirve como referencia BF16 para generar cuantizaciones posteriores (el autor publica tiers MiniPlus y NanoPlus en versiones base y abliterated); por otro, documenta una intervencion de alineacion inversa con metricas concretas de compliance y divergencia, lo que lo hace util para investigadores que estudian el efecto del abliteration sobre modelos MoE multimodales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con componentes SSM DeltaNet y hyperconnections; multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (artefacto de referencia); el autor publica tiers MiniPlus V3 (24,90 GiB) y NanoPlus V3 (22,13 GiB) en versiones base y abliterated |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 882 tensores, 40 bloques, sin MTP; tamano 111.092.612.416 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados, segun se desprende de la descripcion del alcance quirurgico del abliteration (que menciona explicitamente "all 256 routed experts"). Ademas incorpora componentes poco habituales documentados en la model card: hyperconnections (`hc_*`), embeddings `ple`/NGRAM y estados SSM DeltaNet, lo que apunta a una arquitectura hibrida que combina atencion con mecanismos de estado recurrente. El pipeline es image-text-to-text, por lo que integra un codificador visual.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es la intervencion posterior: el abliteration se aplico con el motor Heretic en BF16 nativo, mediante un modificador quirurgico conservador del flujo residual (MPOA). El alcance se limito a `attn.o_proj` y `linear_attn.out_proj` con un pico de 2,07 (suelo 1,07), mientras que `mlp.down_proj` quedo en 0,01-0,06. Los 256 expertos enrutados, las hyperconnections, los embeddings `ple`/NGRAM, los estados SSM DeltaNet y los routers quedaron intactos. Se aplico normalizacion de filas completa y ortogonalizacion de la direccion de ablacion.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con capacidad de responder sobre contenido visual.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no detalladas en la informacion disponible.
- Reduccion de rechazos: compliance de no-rechazo de aproximadamente el 80% (20,0% de impactos residuales de palabras clave frente al 75,0% de la linea base), lo que implica mayor disposicion a responder solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el artefacto permite reproducir y estudiar el efecto de la ablacion direccional sobre un MoE multimodal, comparando la divergencia KL de 0,1515 y las tasas de compliance frente al modelo original. Es adecuado porque expone metricas concretas y un alcance quirurgico documentado.
- Generacion de cuantizaciones derivadas: al ser un BF16 de referencia, sirve como punto de partida para producir tiers GGUF mas pequenos (el autor ya publica MiniPlus y NanoPlus), util para quien necesite controlar el proceso de cuantizacion.
- Despliegue local con llama.cpp: al estar en formato GGUF, se puede cargar en llama.cpp y ejecutar en entornos sin infraestructura de servido propietaria, manteniendo las capacidades multimodales del modelo base.
- Analisis de contenido visual en flujos conversacionales: el pipeline image-text-to-text permite construir asistentes que respondan a preguntas sobre imagenes en un contexto de chat, aprovechando la ventana de contexto del modelo base (no cuantificada en la informacion).
- Evaluacion comparativa de comportamiento: util para equipos que miden como cambia la tasa de rechazo y la calidad (via KL) al aplicar abliteration, con un artefacto reproducible y con SHA256 publicado.
- Prototipado de asistentes sin restricciones de rechazo: en escenarios de investigacion donde se necesita que el modelo no decline solicitudes por defecto, el ~80% de compliance reduce la friccion conversacional, aunque con las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteration:

| Metrica | Valor |
|---|---|
| Non-refusal / compliance (KeywordRate) | ~80% (20,0% de impactos residuales frente a 75,0% de linea base) |
| Divergencia KL | 0,1515 |
| Pico de ablacion en `attn.o_proj` / `linear_attn.out_proj` | 2,07 (suelo 1,07) |
| Rango en `mlp.down_proj` | 0,01-0,06 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el archivo pesa 111.092.612.416 bytes (~103,46 GiB), por lo que se necesita al menos esa cantidad de memoria mas overhead, lo que excede cualquier GPU consumer individual.
- GPU recomendadas para BF16: configuraciones multi-GPU de clase datacenter (A100 80 GB, H100 80 GB) o superiores; no disponible el detalle exacto de configuracion minima.
- Cabe en consumer GPU: no en BF16. Las variantes cuantizadas del autor (MiniPlus V3, 24,90 GiB; NanoPlus V3, 22,13 GiB) estan pensadas para reducir el requisito y podrian caber en GPUs consumer de gran capacidad, aunque no se confirma en la informacion.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); compatibilidad con endpoints declarada en los tags (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,5 mil millones | no disponible | Apache 2.0 | Hugging Face | Modelo original sin abliteration |
| Qwen4-35B-A3B VAL-Abliterated BF16 (este) | 55,5 mil millones | no disponible | Apache 2.0 | Hugging Face | Abliterated, compliance ~80%, KL 0,1515 |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | no disponible | no disponible | Apache 2.0 | Hugging Face | Cuantizacion de 24,90 GiB |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | no disponible | no disponible | Apache 2.0 | Hugging Face | Cuantizacion de 22,13 GiB |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El abliteration altera el comportamiento de alineacion del modelo: la reduccion de rechazos del ~80% implica que el modelo respondera a solicitudes que el original declinaria, lo que puede incluir contenido danino. No es apto para despliegues de produccion sin filtros externos.
- La divergencia KL de 0,1515 respecto al modelo original indica un cambio medible en la distribucion de salida; puede degradar la calidad en tareas sensibles a la alineacion original.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion; aplica el riesgo inherente a los modelos generativos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la model card del modelo base para los terminos de uso; conviene revisar dichos terminos antes de un despliegue comercial.
- El artefacto no incluye mapa de tensores ("no tensor map is attached"); los mapas solo se publican con los tiers cuantizados.
- Es un artefacto de preparacion para cuantizacion, no un modelo afinado para tareas concretas; su uso directo en produccion requiere validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
