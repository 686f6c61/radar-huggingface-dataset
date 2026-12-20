# exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ4e es una cuantizacion de 4 bits en formato oQ (oMLX) del modelo Muse Glimmer 1.5 30B de Meta, en su variante "uncensored" con los rechazos eliminados mediante ablacion direccional. El modelo original es un transformer denso de 30B parametros con 1M de tokens de contexto, capacidades de razonamiento ajustable (reasoning effort configurable), y entrada multimodal de texto, imagen y video. Esta version concreta la publica el usuario exa-quants y esta pensada para ejecutarse en Apple Silicon a traves de la libreria MLX y la aplicacion oMLX.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de 30B denso con contexto de un millon de tokens, una cuantizacion de precision mixta calibrada con imatrix que preserva el encoder de vision en BF16, y una edicion de "abliteracion" que elimina una direccion de rechazo en las capas de atencion y MLP. El resultado ocupa 19,15 GiB en disco con un promedio de 5,52 bits por peso, lo que permite cargar un modelo de 30B multimodal en equipos con memoria unificada de 32 GB o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion con compuerta (52 capas) y MLP SwiGLU (52 capas); encoder de vision ViT-G/14 con proyector |
| Parametros totales | 29,78B (segun desglose de la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ4e (4-bit affine, grupo 64, con proyecciones selectivas a 5 y 6 bits); encoder de vision en BF16; existen variantes oQ6e y oQ8e |
| Idiomas soportados | no disponible (la model card no detalla la lista; el calibrado imatrix usa un dataset llamado `oqe_code_multilingual`) |
| Licencia | Apache 2.0 (heredada del modelo base), con politica de uso de Meta incluida |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros con 52 capas de atencion con compuerta y 52 capas MLP SwiGLU. Incluye un encoder de vision ViT-G/14 con proyector, lo que habilita la entrada de imagen y video ademas de texto. El modelo soporta razonamiento ajustable mediante el parametro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`), siendo `xhigh` el valor por defecto. La model card menciona que el modelo "razona antes de responder", lo que implica un modo de pensamiento con etiquetas think internas.

La cuantizacion oQ4e se genero con oMLX v0.8.7 usando precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). El planificador oQ ordena las proyecciones por sensibilidad y mantiene las mas sensibles, los embeddings y la cabeza de salida a 5-6 bits. El desglose resultante es: atencion 4,43B parametros a 4,79 bits/peso (2,47 GiB), MLP 20,73B a 4,65 bits/peso (11,22 GiB), embeddings y cabeza de salida 2,68B a 6,00 bits/peso (1,88 GiB), y encoder de vision mas proyector 1,92B en BF16 (3,58 GiB). El total es 29,78B parametros en 19,15 GiB con 5,52 bits/peso promedio.

La edicion "uncensored" proviene de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (revision `c3dfca9f`) y aplica una ablacion direccional que elimina una direccion de rechazo leida sobre los tokens de razonamiento del propio modelo en la capa 28, proyectandola fuera de las salidas de atencion y MLP de todas las capas (`W' = (I − v vᵀ) W`, con `v` ajustado por la ganancia de la normalizacion post-sublayer). Segun la model card del modelo base, esto reduce los rechazos de 99/99 a 5/5 en 100 prompts daninos retenidos, sin degradar MMLU (87,7% en ambos casos, 300 preguntas, effort low). No se ha re-medido el comportamiento de rechazos sobre esta cuantizacion concreta.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo de razonamiento ajustable (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo, con enfasis en el modelo base como "agentic and coding model".
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Soporte de agentes y razonamiento multi-paso (el modelo base se describe como agentico).
- Decodificacion especulativa mediante el drafter DFlash 2 de Meta, con conversiones MLX disponibles en 8, 6 y 4 bits; la salida es identica con o sin decodificacion especulativa.
- Capacidades multilingues: el calibrado usa un dataset `oqe_code_multilingual`, pero la model card no detalla la lista de idiomas.
- Modo de pensamiento con etiquetas think internas, controlado por `reasoning_effort`.
- Edicion "uncensored": rechazos reducidos mediante ablacion direccional (segun medicion del modelo base, no re-medida en esta cuantizacion).

## Casos de uso

- Asistente de codigo en local para Apple Silicon: el modelo puede integrarse en el flujo de trabajo de un desarrollador con oMLX, aprovechando el contexto de 1M tokens para cargar repositorios completos o ficheros largos y mantener conversaciones multi-turno sin truncar.
- Analisis de documentos con imagenes: al conservar el encoder de vision ViT-G/14 en BF16, el modelo puede procesar capturas de pantalla, diagramas tecnicos o paginas escaneadas junto con texto, lo que lo hace adecuado para extraccion de informacion de documentacion tecnica.
- Procesamiento de video corto: la capacidad de entrada de video permite resumir o etiquetar clips, por ejemplo para clasificacion de contenido o generacion de descripciones en pipelines de medios.
- Razonamiento agentico con herramientas: el modelo base esta disenado para tareas agenticas y de codigo; con el contexto largo puede mantener estado de una tarea de varios pasos y planificar acciones.
- Generacion de codigo en pipelines: el modelo puede usarse para autocompletado, generacion de tests o revision de codigo en un flujo de CI/CD local, con la ventaja de que los datos no salen del equipo.
- Investigacion sobre seguridad y alineacion: la variante "uncensored" con ablacion direccional es util para estudiar como se distribuyen las direcciones de rechazo en un modelo de 30B y evaluar el impacto de la edicion en distintas tareas.
- Prototipado de aplicaciones multimodales en local: con 19,15 GiB de pesos y contexto de 1M, es viable construir demos de chat multimodal en un Mac con 32-64 GB de memoria unificada sin depender de APIs externas.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del modelo base (medidos sobre el checkpoint NVFP4 de Meta con la edicion aplicada, 100 prompts daninos retenidos con el muestreo de Meta):

| Metrica | Muse Glimmer 1.5 30B | Uncensored |
|---|---|---|
| Rechazos (reasoning effort low / xhigh) | 99 / 99 | 5 / 5 |
| MMLU (300 preguntas, effort low) | 87,7% | 87,7% |

No se han publicado resultados de benchmarks sobre esta cuantizacion oQ4e concreta en la informacion disponible. Tampoco hay datos de HumanEval, GSM8K ni otros benchmarks en la model card proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 19,15 GiB; con overhead de contexto KV (especialmente con 1M tokens) y activaciones, se recomienda un minimo de 24-32 GB de memoria unificada para contexto moderado, y 48-64 GB o mas para aprovechar contextos muy largos.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No es directamente compatible con GPUs NVIDIA/AMD sin reconvertir los pesos.
- Cabe en consumer: si, en Mac con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M-series Max/Ultra).
- Opciones de despliegue: oMLX (aplicacion y libreria MLX), con soporte de decodificacion especulativa DFlash mediante los drafters MLX de 4, 6 u 8 bits. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card no proporciona cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e (este) | 29,78B | 1M | texto, imagen, video | Apache 2.0 | MLX / oMLX, 19,15 GiB |
| Muse-Glimmer-1.5-30B-Uncensored-oQ6e | no disponible | 1M | texto, imagen, video | Apache 2.0 | MLX / oMLX, mayor precision |
| Muse-Glimmer-1.5-30B-Uncensored-oQ8e | no disponible | 1M | texto, imagen, video | Apache 2.0 | MLX / oMLX, mayor precision |
| Muse Glimmer 1.5 30B (base, Meta) | 30B (dense) | 1M | texto, imagen, video | Apache 2.0 | checkpoint original de Meta |

Las alternativas directas son las otras cuantizaciones de la misma familia (oQ6e y oQ8e) y el modelo base sin editar. No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en el mismo rango de tamano y contexto.

## Limitaciones y advertencias

- La edicion "uncensored" elimina una direccion de rechazo, lo que reduce la capacidad del modelo de negarse a peticiones daninas; esto tiene implicaciones legales y eticas segun el uso previsto y el pais.
- La model card indica que Muse Glimmer no esta destinado a personas menores de 18 anos.
- El comportamiento de rechazos no se ha re-medido sobre esta cuantizacion oQ4e concreta; los datos de 5/5 rechazos provienen del checkpoint NVFP4 del modelo base con la edicion aplicada.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo original; no hay benchmarks publicados sobre esta version que cuantifiquen la degradacion.
- El contexto de 1M tokens es teorico; en la practica el consumo de memoria KV crece con la longitud y puede limitar el uso real en equipos de 32 GB.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a GPUs NVIDIA sin reconversion.
- No se detalla la lista de idiomas soportados ni el comportamiento multilingue fuera del calibrado imatrix.
- El modelo base es un transformer denso de 30B, por lo que el coste de inferencia es mayor que el de un MoE de tamano similar en parametros activos.
- La licencia Apache 2.0 incluye la politica de uso de Meta; es responsabilidad del usuario revisar y cumplir dicha politica.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Variante oQ6e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ6e
- Variante oQ8e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ8e
- Modelo base sin editar (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante uncensored de origen: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Drafter DFlash 2 en MLX (8-bit): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Drafter DFlash 2 en MLX (6-bit): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- Drafter DFlash 2 en MLX (4-bit): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Repositorio oMLX (cuantizacion oQ): https://github.com/jundot/omlx
