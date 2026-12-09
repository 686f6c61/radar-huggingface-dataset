# Atlas3D/JEV-27B-VL-GGUF

## Resumen

JEV-27B-VL-GGUF es la distribucion en formato GGUF del modelo multimodal autotrust/JEV-27B-VL, publicada por Atlas3D para su uso con llama.cpp. El modelo no es un generador de texto convencional: esta disenado como un "decision model" que emite respuestas estructuradas (falso/verdadero para preguntas de si/no, digitos del 0 al 5 para puntuaciones y letras para eleccion multiple) a traves de un endpoint nativo `/v1/systemone`. Incorpora una cabeza de decision con sesgo propio y temperaturas calibradas, lo que lo aleja del uso tipico de chat.

Con 26.895.998.464 parametros (unos 26,9 mil millones) y una base declarada en Qwen/Qwen3.8-27B, el modelo combina un transformer denso con un proyector de vision (mmproj) que le permite procesar entradas de imagen y texto. La relevancia de esta publicacion concreta es doble: por un lado, ofrece builds cuantizados que permiten ejecutar el modelo en GPUs antiguas como la V100 (sm_70), que no pueden cargar checkpoints FP8/FP4; por otro lado, documenta con detalle la perdida de fidelidad de cada cuantizacion respecto al bf16 de referencia.

El repositorio ocupa 100,5 GB e incluye variantes BF16 (54 GB), Q8_0 (29 GB) y Q4_K_M (17 GB), ademas de dos proyectores de vision. Requiere un parche sobre llama.cpp upstream (contra el commit `bed0a85`) porque el tipo de decision `jev` aun no esta integrado en el codigo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.8-27B) con proyector de vision y cabeza de decision |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue de la model card; maximo no especificado |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (mas proyectores mmproj en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en otros formatos |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento del modelo base mas alla de indicar que autotrust/JEV-27B-VL se construye sobre Qwen/Qwen3.8-27B. La innovacion principal reside en la cabeza de decision: en lugar de generar texto libre, el modelo produce una lectura propia restringida (falso/verdadero, digitos 0-5 o letras), con un sesgo de cabeza de decision y temperaturas calibradas para cada tipo de pregunta. Esta cabeza se expone mediante el endpoint `/v1/systemone` de llama.cpp, que acepta un estado (`state`) y un conjunto de preguntas con su tipo (`choice`, etc.), instrucciones y criterios.

La parte de vision se implementa mediante un proyector separado (mmproj) que se carga junto al modelo principal en llama-server. La publicacion GGUF es una conversion y cuantizacion del checkpoint original, no un reentrenamiento; el autor documenta que la fidelidad de la cabeza de decision se midio contra el servidor vLLM de referencia (`serve_decide.py`) en bf16 sobre las mismas peticiones registradas. El parche `llama.cpp-jev.patch` anade la clase de conversion, las claves de metadatos GGUF y la logica de lectura del servidor.

## Capacidades

- Decision binaria (falso/verdadero) para preguntas de si/no con respuesta estructurada.
- Puntuacion ordinal en una escala de 0 a 5 mediante digitos.
- Eleccion multiple entre opciones identificadas por letras.
- Procesamiento de entradas imagen-texto a traves del proyector de vision.
- Exposicion de la cabeza de decision con sesgo y temperaturas calibradas por tipo de pregunta.
- Integracion con llama.cpp mediante endpoint nativo `/v1/systemone`.
- Compatibilidad con GPUs antiguas (sm_70, V100) al evitar checkpoints FP8/FP4.
- Generacion de texto libre: tecnicamente posible, pero no evaluada ni recomendada por el autor.

## Casos de uso

- Clasificacion automatizada de contenido: el modelo puede recibir un estado y una pregunta de eleccion multiple y devolver la letra de la opcion seleccionada, util para triaje de tickets o moderacion con criterios fijos.
- Verificacion de condiciones en pipelines: dada una imagen y una pregunta de si/no, el modelo emite verdadero/falso de forma determinista, adecuado para controles de calidad en lineas de produccion.
- Puntuacion de calidad o riesgo: la escala 0-5 permite asignar una nota ordinal a un par imagen-texto, por ejemplo para priorizar revisiones humanas.
- Evaluacion de documentos con vision: al combinar entrada de imagen y texto, puede responder preguntas de si/no sobre capturas, formularios o graficos dentro de los 4096 tokens de contexto configurados.
- Despliegue en infraestructura antigua: organizaciones con V100 pueden ejecutar el modelo en Q8_0 (33,6 GB de VRAM) sin necesidad de GPUs con soporte FP8/FP4.
- Sistemas de decision con latencia baja: con unos 80 ms por decision en Q8_0 sobre RTX PRO 6000 Blackwell, encaja en flujos que requieren muchas decisiones secuenciales.
- Enrutamiento y seleccion de herramientas: la salida por letras permite elegir entre opciones predefinidas en un agente, siempre que las opciones se presenten como criterios de eleccion.

## Benchmarks y rendimiento

La model card solo publica la fidelidad de la cabeza de decision frente al bf16 de referencia en vLLM, sobre 309 decisiones registradas. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Build | Tamano | Coincidencia con bf16 (309 decisiones) | Cambio maximo de probabilidad | VRAM en uso (contexto 4k) |
|---|---|---|---|---|
| BF16 | 54 GB | 99,4% (307/309) | 0,017 | 56,6 GB |
| Q8_0 (recomendado) | 29 GB | 99,0% (306/309) | 0,023 | 33,6 GB |
| Q4_K_M | 17 GB | 92,9% (287/309) | 0,102 | 22,7 GB |

Latencia medida: aproximadamente 80 ms por decision con Q8_0 en RTX PRO 6000 Blackwell, en modo secuencial y con cache de prompt desactivada. No se han medido resultados en hardware V100 real.

## Requisitos de hardware

- VRAM estimada: 56,6 GB (BF16), 33,6 GB (Q8_0) y 22,7 GB (Q4_K_M) con contexto de 4096 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (medido), A100/H100 por capacidad de VRAM, y V100 (sm_70) para los builds compilados con CUDA 12.x.
- GPUs de consumo: Q4_K_M (22,7 GB) apunta a tarjetas de clase 24 GB como la RTX 4090; Q8_0 no cabe en consumer de 24 GB.
- Despliegue: llama.cpp con `llama-server` y el parche `llama.cpp-jev.patch`; requiere `--mmproj` para vision, `--flash-attn on` y `--jinja`. El modelo base usa vLLM con `serve_decide.py`.
- Latencia: unos 80 ms por decision en Q8_0 sobre RTX PRO 6000 Blackwell; throughput agregado no disponible.
- Nota: CUDA 13 elimino sm_70, por lo que los builds para V100 deben compilarse con CUDA 12.x.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de decision, y la model card no ofrece alternativas. Se compara aqui con el modelo base y con la referencia de precision.

| Modelo | Parametros | Contexto | Fidelidad de decision | Licencia | Formato |
|---|---|---|---|---|---|
| JEV-27B-VL-GGUF Q8_0 | 26,9 B | 4096 (configurado) | 99,0% vs bf16 | Apache-2.0 | GGUF |
| JEV-27B-VL-GGUF Q4_K_M | 26,9 B | 4096 (configurado) | 92,9% vs bf16 | Apache-2.0 | GGUF |
| autotrust/JEV-27B-VL (bf16) | 26,9 B | no disponible | referencia | Apache-2.0 | safetensors/vLLM |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no aplica (sin cabeza de decision) | no disponible | no disponible |

## Limitaciones y advertencias

- Q4_K_M pierde precision: aproximadamente 1 de cada 14 decisiones difiere del bf16; el autor recomienda Q8_0 cuando la VRAM lo permite.
- Requiere un llama.cpp parcheado; el tipo `jev` no esta en upstream, lo que complica el mantenimiento y las actualizaciones.
- La evaluacion publicada es un test estrecho de la cabeza de decision; la generacion de texto libre no se ha medido.
- No se han medido resultados en V100 reales, solo la compilacion.
- El contexto de los ejemplos es de 4096 tokens; no se documenta el maximo soportado.
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el parche modifica llama.cpp (MIT) y debe conservarse el aviso de licencia.
- El modelo esta pensado para decisiones estructuradas; usarlo como chatbot de proposito general no esta respaldado por los datos del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-GGUF
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Modelo base de referencia (vision, decider): https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B
- Modelo fundacional citado: https://huggingface.co/Qwen/Qwen3.8-27B
- Preguntas abiertas y llamadas a prior art: https://nulspec.com/questions/
