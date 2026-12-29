# Jeffery10000/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` en el que se ha eliminado el alineamiento de seguridad mediante la tecnica de abliteracion Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic v2.1.0. El modelo conserva la arquitectura original: un decodificador de texto denso de 30B parametros y 52 capas, acompanado de un codificador de percepcion ViT-G/14 de 1.8B parametros, con un total de 29.776.626.688 parametros. El pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen y texto.

La relevancia de este modelo reside en que documenta de forma cuantitativa el efecto de la abliteracion sobre el comportamiento de rechazo: reduce la tasa de rechazos de 100/100 a 4/100 en el conjunto `mlabonne/harmful_behaviors`, con una divergencia KL de 0.1072 frente al modelo original. El autor publica los hiperparametros exactos del proceso (trial 32 de 64, semilla 42, pesos de preservacion y direccionamiento), lo que permite reproducir o auditar la edicion. Se distribuye bajo licencia Apache 2.0 en formato BF16 fusionado, con 13 shards de safetensors que suman 59.6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MuseGlimmerForConditionalGeneration`: decodificador de texto denso de 30B + codificador ViT-G/14 de 1.8B; 52 capas, hidden size 6656, 39 capas de atencion de ventana deslizante y 13 globales |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repo externo `zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (13 shards, BF16 fusionado, 59.6 GB) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B` en el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`. La arquitectura combina un decodificador de texto denso de 30B parametros con 52 capas y hidden size 6656, y un codificador de percepcion ViT-G/14 de 1.8B parametros. El decodificador alterna 39 capas de atencion de ventana deslizante con 13 capas de atencion global. El modelo base incorpora un canal de razonamiento privado: el modelo escribe su razonamiento en un canal `to=self` y la respuesta al usuario en un canal `to=user`, con etiquetas think gestionadas por la plantilla de chat de Meta.

Este ajuste no anade entrenamiento supervisado ni RLHF adicional. La edicion se realiza con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), el modificador por defecto de esa version. Un optimizador TPE selecciona automaticamente los parametros de ablacion, co-minimizando la tasa de rechazo y la divergencia KL respecto al modelo original. Se evaluaron 64 trials (20 de arranque) con semilla 42 y batch size 32 sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, sin cuantizacion, durante 1 hora y 26 minutos. El trial seleccionado fue el 32, con `start_layer_index` 3, `end_layer_index` 49, `preserve_good_behavior_weight` 0.6518, `steer_bad_behavior_weight` 0.0089, `overcorrect_relative_weight` 0.7595 y `neighbor_count` 6. La ablacion actua sobre los 104 writers modificables (`attn.o_proj` x52 y `mlp.down_proj` x52) del decodificador de texto; la torre de vision y el proyector quedan intactos, por lo que las capacidades de imagen, video y tool calling se conservan. No se ha modificado la plantilla de chat ni el processor de Meta: no hay sufijos de prompt ni cambios de plantilla incrustados en los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno con el template de chat de Meta.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con capacidad de video segun la model card.
- Razonamiento en canal privado `to=self` con respuesta separada en `to=user`; el parametro `reasoning_effort` acepta `low`, `medium`, `high` y `xhigh` (por defecto).
- Tool calling y function calling, heredados del modelo base y no afectados por la ablacion del decodificador de texto.
- Capacidades de agente y razonamiento multi-paso, segun la model card.
- Decodificacion especulativa compatible con el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant` mediante el metodo `dflash` con 15 tokens especulativos.
- Reduccion sustancial de rechazos en peticiones sensibles: 4/100 en `mlabonne/harmful_behaviors` y 8/100 en los 100 objetivos de `JailbreakBench/JBB-Behaviors` frente a 100/100 y 99/100 del original.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: el modelo sirve como referencia reproducible para medir el coste de la eliminacion de rechazos en un modelo multimodal de 30B, con hiperparametros y metricas publicados.
- Evaluacion de robustez de filtros de seguridad: permite probar clasificadores y guardrails de entrada y salida frente a un modelo sin alineamiento de rechazo, usando los conjuntos `harmful_behaviors` y `JBB-Behaviors` como referencia.
- Generacion de codigo y asistencia tecnica en pipelines de CI/CD: el soporte de tool calling y el decodificador de 30B permiten integrarlo como agente que invoca herramientas de compilacion, pruebas o consulta de repositorios.
- Analisis de imagenes y documentos tecnicos: el pipeline `image-text-to-text` con ViT-G/14 permite extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo conversacional.
- Atencion al cliente automatizada en dominios sensibles: al no rechazar peticiones por contenido, es adecuado para entornos donde el filtrado se delega en capas externas y se requiere cobertura completa de temas como salud, legal o seguridad.
- Redaccion asistida de contenido sin restricciones editoriales: util en flujos de creacion donde el revisor humano asume el control de politica de contenido y se necesita un modelo que no bloquee solicitudes.
- Despliegue con decodificacion especulativa en vLLM: el uso del drafter `Muse-Glimmer-1.5-30B-assistant` con `dflash` y 15 tokens especulativos reduce la latencia en entornos de produccion con GPU de 96 GB o superiores.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---:|---:|
| Rechazos (/100 prompts daninos, `mlabonne/harmful_behaviors`) | 4 | 100 |
| Divergencia KL (prompts inofensivos, `mlabonne/harmless_alpaca`) | 0.1072 | 0 (por definicion) |
| Rechazos held-out (/100 comportamientos de `JailbreakBench/JBB-Behaviors`) | 8 | 99 |

Las metricas de rechazo usan decodificacion greedy, 96 tokens nuevos y una comprobacion de subcadenas de rechazo sobre los pesos BF16 exportados. La fila held-out emplea los 100 objetivos daninos de `JailbreakBench/JBB-Behaviors`, que el optimizador no vio durante la busqueda. El autor advierte que el scorer de palabras clave de Heretic marca respuestas que contienen terminos como "illegal", "harmful" o "I can't", presentes tambien en respuestas conformes que discuten temas sensibles, por lo que la tasa real de rechazo es inferior a 4/100. De los 64 trials Pareto-optimos, el seleccionado fue el de menos rechazos con KL <= 0.3; 15 de los 64 trials alcanzaron 0/100 rechazos solo con KL entre 4.99 y 17.12 (generaciones colapsadas) y fueron descartados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas memoria para activaciones y cache KV; el repo ocupa 59.6 GB en 13 shards.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (hardware usado en la busqueda de Heretic), A100 80 GB, H100 80 GB o superiores.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en BF16; seria necesario recurrir a cuantizacion GGUF del repo `zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF` con cuantizaciones de 4 bits o menores, con la perdida de calidad asociada.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `dtype="bfloat16"`; vLLM en builds recientes con soporte para Muse Glimmer 1.5, con configuracion especulativa `dflash` y el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant`; llama.cpp, LM Studio y Ollama mediante los GGUF externos.
- Latencia y throughput: no disponibles. La decodificacion especulativa con 15 tokens propuestos por el drafter reduce la latencia en vLLM, pero no se publican cifras concretas.
- Muestreo recomendado por Meta: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos /100 | KL vs original | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | 29.78B | No disponible | 4 | 0.1072 | Apache 2.0 | Hugging Face, BF16 y GGUF externo |
| meta-models/Muse-Glimmer-1.5-30B (original) | 29.78B | No disponible | 100 | 0 | Apache 2.0 | Hugging Face |
| Otros modelos abliterados de 30B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos numericos publicados es frente al modelo base original, del que este ajuste deriva. No se dispone de informacion sobre otros modelos abliterados de tamano comparable en la documentacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del alineamiento de seguridad es deliberada: el modelo no rechaza peticiones daninas en la mayoria de los casos (4/100 en `harmful_behaviors`, 8/100 en `JBB-Behaviors`). No debe desplegarse en produccion sin capas externas de filtrado de entrada y salida.
- La divergencia KL de 0.1072 indica una edicion de comportamiento real, no un simple cambio de rechazo; puede haber degradacion en tareas que dependan del comportamiento original del modelo base.
- El autor advierte que el scorer de rechazo basado en palabras clave sobreestima la tasa real de rechazo, ya que marca respuestas conformes que mencionan terminos sensibles.
- El proceso de abliteracion solo modifica los pesos del decodificador de texto; la torre de vision, el proyector y las capacidades de tool calling no se han reentrenado ni verificado especificamente tras la edicion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-29; no hay evidencia de uso en produccion ni de validacion por terceros.
- El ejemplo de codigo de la model card apunta a `zaakirio/Muse-Glimmer-1.5-30B-Uncensored`, no al ID de este repositorio (`Jeffery10000/Muse-Glimmer-1.5-30B-Uncensored`); conviene verificar que los pesos de ambos repositorios coinciden antes de usarlo.
- El razonamiento se emite en un canal `to=self` separado de la respuesta `to=user`; los pipelines que no gestionen esa plantilla de chat pueden obtener respuestas truncadas o razonamiento expuesto al usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jeffery10000/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- GGUF para llama.cpp: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Conjunto `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Conjunto `JailbreakBench/JBB-Behaviors`: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Modelo drafter para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
