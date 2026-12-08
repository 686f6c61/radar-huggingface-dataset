# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-9B realizada por el autor hletrd (con tecnologia Xylolabs) para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo base es un transformer multimodal de 9.653.104.368 parametros desarrollado por el equipo Qwen, orientado a tareas de agentes multimodales nativos (image-text-to-text). Esta version concreta aplica cuantizacion de bloque en punto flotante (block floating point, BFP) con formato bfloat4_b en las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16/float32.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 10.000 millones de parametros en hardware NPU de Tenstorrent con un peso empaquetado de 7,962 GB en BFP4, lo que reduce drasticamente los requisitos de memoria frente a los 33,2 GB del repositorio completo. La cuantizacion BFP4 reporta una divergencia KL media de 0,03473 frente a BF16 sobre 16.312 posiciones de texto en ingles y coreano, mientras que la variante BFP8 baja a 0,00074.

El modelo esta publicado bajo licencia Apache 2.0, heredada del modelo base, y se distribuye en formato safetensors con metadatos de cuantizacion en JSON. La model card indica que los pesos estan pensados para el stack tt-metal/ttnn/tt-forge, aunque tambien incluye un ejemplo de ejecucion con transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atencion, DeltaNet y MLP; cuantizacion block floating point para Tensix |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); resto en bf16/float32 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con indice model.safetensors.index.json y metadatos quant4.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer con modulos de atencion, DeltaNet y MLP, segun se desprende de las capas cuantizadas en esta version (attention, DeltaNet y MLP en bfloat4_b/bfloat8_b). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base referencia el blog del equipo Qwen titulado "Qwen3.5: Towards Native Multimodal Agents", lo que sugiere un entrenamiento orientado a capacidades de agente multimodal, pero no se aportan cifras concretas.

La innovacion tecnica de esta version es la cuantizacion block floating point (BFP) desarrollada por Xylolabs mediante el repositorio tensix-bfp-gptq, que empaqueta los pesos en formatos bfloat4_b y bfloat8_b nativos de ttnn para su uso en NPUs Tensix. El proceso incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) que permiten comprobar el round-trip de los valores empaquetados contra los originales. La evaluacion de calidad se realiza mediante divergencia KL sobre 16.312 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun el pipeline_tag del modelo base.
- Razonamiento y capacidades de agente multimodal nativo, segun el titulo del paper de Qwen3.5.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas; la evaluacion KL cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en hardware Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo esta empaquetado especificamente para Wormhole y Blackhole, por lo que se usaria en entornos con estas aceleradoras para inferencia de un modelo de 9,6 mil millones de parametros con solo 7,962 GB de pesos en BFP4.
- Investigacion en cuantizacion BFP: util para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo, comparando la KL media reportada (0,03473 en BFP4 frente a 0,00074 en BFP8) y validando metodologias de empaquetado.
- Prototipado de asistentes multimodales: al ser un modelo image-text-to-text, puede emplearse para construir prototipos de asistencia visual y conversacional en entornos de laboratorio con hardware Tensix.
- Evaluacion de stacks tt-metal/ttnn: sirve como caso de prueba para validar la integracion de modelos Qwen en el ecosistema Tenstorrent, incluyendo los demos de text_demo.py.
- Inferencia con transformers en GPU: aunque optimizado para Tensix, la model card incluye un ejemplo de ejecucion con AutoModelForCausalLM y device_map="auto", lo que permite usarlo como checkpoint cuantizado en entornos estandar para pruebas de calidad.
- Benchmarking de cuantizacion: util para comparar la degradacion de un modelo de 9,6B parametros bajo BFP4/BFP8 frente a referencias como Q4_K_M, usando las metricas KL publicadas.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 7,962 | 11,422 |
| KL media frente a BF16 | 0,03473 | 0,00074 |
| Posiciones evaluadas | 16.312 (WikiText-2 test + Wikipedia coreano, plantilla chat y texto plano) | 16.312 (mismas condiciones) |
| Limite de KL media | 1,5x referencia Q4_K_M | 1,5x referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso empaquetado BFP4 ocupa 7,962 GB y el BFP8 11,422 GB, a lo que habria que sumar activaciones y overhead del runtime.
- GPU recomendadas: no se indican; el modelo esta orientado a NPUs Tensix (Wormhole, Blackhole) de Tenstorrent.
- Cabe en consumer GPU: no confirmado; por tamano de pesos (7,962 GB en BFP4) podria caber en GPUs con 12-16 GB de VRAM, pero no se aporta validacion.
- Opciones de despliegue: ttnn/tt-metal (v0.81.1 segun la model card), tt-forge, y transformers estandar (AutoModelForCausalLM con dtype bfloat16 y device_map auto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (este) | 9.653.104.368 | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face (192 descargas) |
| Qwen/Qwen3.5-9B (base) | 9.653.104.368 | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Tenstorrent-Tensix (repo original) | 9.653.104.368 | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la unica metrica comparativa publicada es la KL media frente a BF16 y la referencia Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03473 frente a BF16, lo que implica degradacion de calidad respecto al modelo original; BFP8 reduce esta divergencia a 0,00074.
- El modelo esta optimizado para hardware Tensix; su uso en GPUs estandar mediante transformers no esta validado en la model card mas alla del ejemplo de carga.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE para los cambios introducidos por la cuantizacion.
- La model card advierte de que los pesos BFP4/BFP8 requieren el stack tt-metal v0.81.1 y scripts de empaquetado especificos; un uso incorrecto puede producir resultados inconsistentes.
- El repositorio completo ocupa 33,2 GB; descargar solo la carpeta bfp4 (7,962 GB) o bfp8 (11,422 GB) segun necesidad.
- No se han publicado resultados de benchmarks de tareas, por lo que no es posible evaluar el rendimiento en MMLU, HumanEval u otras pruebas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio original Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/LICENSE
