# HYDRACODEX/Ajax-9B-MLX-8bit

## Resumen

Ajax-9B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-9B, publicada por el usuario HYDRACODEX bajo el identificador `HYDRACODEX/Ajax-9B-MLX-8bit`. El modelo esta orientado a Macs con Apple silicon y se distribuye en formato MLX (`safetensors`), con un adaptador adicional (`ajax-adapter`, 0.35 GB) que la model card indica como necesario siempre. La model card vincula el modelo a un proyecto denominado Ajax-9B (con enlaces a la cuenta pewdsiepie) y lo describe como diseñado especificamente para la aplicacion Odysseus y sus herramientas.

El modelo hereda la arquitectura y las capacidades de su base, Qwen3.5-9B, con etiquetas que destacan uso como agente y tool-use. La cuantizacion a 8 bits reduce el tamaño de los pesos a 10.4 GB (`model.safetensors`), dentro de un repositorio de 11.4 GB, lo que permite ejecutarlo en equipos Apple silicon con memoria unificada suficiente. El contexto, los idiomas soportados y los resultados de benchmarks no estan disponibles en la informacion proporcionada.

Es relevante porque combina una cuantizacion MLX de bajo coste de despliegue con un adaptador especializado para un stack de agentes concreto (Odysseus), un patron cada vez mas habitual para llevar modelos de tool calling a portatiles Apple. La licencia Apache 2.0 facilita su reutilizacion, aunque la model card desaconseja explícitamente su uso fuera de Odysseus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLX (inferida de `library_name: mlx`), basada en Qwen/Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | No disponibles (etiqueta de 9B en el nombre; el recuento de parametros del repo no esta verificado, no se usa para inferir tamaño ni VRAM) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 10.4 GB; adaptador `ajax-adapter` de 0.35 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentacion proporcionada: no se detalla si es transformer denso, MoE u otra variante, ni el numero de capas, cabezas o dimensiones. Lo unico confirmado es que se trata de una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-9B en formato MLX, con un adaptador LoRA-like (`ajax-adapter`) que la model card indica como obligatorio para su uso.

Respecto al entrenamiento, no se aporta informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras). La model card si menciona que el modelo fue entrenado especificamente para las herramientas de Odysseus, lo que sugiere un proceso de ajuste orientado a tool-use y agentes. Un elemento tecnico destacable es la decodificacion especulativa con draft model: el comando de ejemplo usa `--draft-model . --draft-kind mtp --draft-block-size 3`, es decir, prediccion multi-token (MTP) con bloques de 3 tokens.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B (nivel no verificado en informacion disponible).
- Uso de herramientas (tool-use / function calling): etiqueta explicita `tool-use` y orientacion a las herramientas de Odysseus.
- Comportamiento como agente: etiqueta `agent`, orientado a flujos multi-paso con llamadas a herramientas.
- Decodificacion especulativa con MTP (`--draft-kind mtp`, `--draft-block-size 3`) para acelerar la generacion.
- Servicio local en Mac Apple silicon mediante `mlx-vlm==0.8.6` y un servidor (`serve_ajax.py`) que expone el modelo por HTTP.
- Capacidades de vision: la dependencia `mlx-vlm` sugiere soporte multimodal, pero no hay detalle disponible en la model card.
- Capacidades multilingues: no disponible.
- No disponible informacion sobre modo de pensamiento (etiquetas think), audio u otras capacidades especiales.

## Casos de uso

- Automatizacion de agente local en Mac: ejecutar el modelo con Odysseus para tareas que requieren llamadas a herramientas sobre archivos, shell o APIs, aprovechando el adaptador entrenado especificamente para ese conjunto de herramientas.
- Asistente de programacion en local: usar el modelo como backend de un asistente que invoque herramientas de edicion y ejecucion de codigo sin enviar datos a la nube, apropiado por su licencia Apache 2.0 y ejecucion en Apple silicon.
- Servicio de tool calling para pipelines ligeros: exponer el servidor `serve_ajax.py` en `127.0.0.1:8080` y conectar un orquestador que requiera function calling en entornos de desarrollo sin GPU dedicada.
- Prototipado rapido de agentes con decodificacion especulativa: aprovechar el draft MTP para reducir la latencia en bucles de razonamiento multi-paso, util cuando se itera sobre prompts de agente.
- Inferencia offline en portatiles Apple: ejecutar el modelo 8-bit (10.4 GB de pesos) en un Mac con memoria unificada suficiente para tareas de clasificacion, resumen o generacion asistida sin conexion.
- Pruebas de integracion en CI para aplicaciones basadas en agentes: levantar el servidor local en runners macOS y validar el comportamiento de tool calling de forma reproducible, gracias a la libreria MLX y a la licencia permisiva.
- Evaluacion de adaptadores: servir como referencia para comparar el rendimiento del adaptador `ajax-adapter` frente a otras versiones o cuantizaciones del modelo base Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que `model.safetensors` es "8-bit, not scored", sin datos de MMLU, HumanEval, GSM8K u otras metricas, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 10.4 GB (`model.safetensors`) mas 0.35 GB del adaptador; el total del repositorio es de 11.4 GB. Para inferencia se debe sumar la memoria de activaciones, cache de contexto y modelo draft (el comando usa el propio directorio como draft, por lo que no requiere un modelo aparte).
- Hardware recomendado: Macs con Apple silicon y memoria unificada suficiente (orientado a 16 GB o mas, aunque el dato exacto no esta disponible); no se garantiza funcionamiento en GPU NVIDIA/AMD, ya que el formato es MLX.
- GPU consumer: no es una build CUDA; su uso en RTX u otras GPU no esta soportado por la libreria MLX. En Apple silicon se puede ejecutar en chips M-series con memoria unificada suficiente.
- Opciones de despliegue: `mlx-vlm==0.8.6` con `serve_ajax.py` (servidor HTTP en `127.0.0.1:8080`), o a traves de la aplicacion Odysseus con su Ajax Router. No hay informacion sobre soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se menciona el uso de decodificacion especulativa MTP con bloque de 3 tokens, que puede reducir la latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ajax-9B-MLX-8bit | No disponible (nombre 9B) | No disponible | MLX safetensors 8-bit | Apache 2.0 | Cuantizacion para Mac Apple silicon con adaptador orientado a Odysseus |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | Safetensors | No disponible en la informacion | Modelo original del que deriva esta cuantizacion |
| Ajax-9B (pewdsiepie) | No disponible | No disponible | No disponible | No disponible | Version referenciada en la model card; no se dispone de sus fichas |
| Otras cuantizaciones MLX de Qwen3.5-9B | No disponible | No disponible | MLX | No disponible | No hay datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La model card indica que el modelo fue entrenado especificamente para las herramientas de Odysseus y desaconseja su uso en otras aplicaciones; el comportamiento fuera de ese stack puede degradarse.
- Requiere el adaptador `ajax-adapter` de 0.35 GB; omitirlo puede invalidar el modelo.
- No hay datos publicados de benchmarks ("8-bit, not scored"), por lo que el rendimiento real no esta verificado.
- No se informa sobre sesgos conocidos, riesgo de alucinacion ni capacidades multilingues.
- La cuantizacion a 8 bits puede introducir perdida de calidad frente al modelo base, aunque no se cuantifica.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamaño de pesos ni VRAM a partir de el.
- Compatibilidad restringida a MLX / Apple silicon (`mlx-vlm==0.8.6`), sin soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache 2.0 permisiva para uso comercial, pero las restricciones de uso recomendado de la model card (solo Odysseus) deben valorarse antes de integrarlo en produccion.
- El repositorio muestra 0 descargas y 0 likes y fue creado el 2027-01-01, por lo que no hay evidencia de uso o validacion por la comunidad; el autor del repo (HYDRACODEX) difiere de la cuenta referenciada en la model card (pewdsiepie), lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/HYDRACODEX/Ajax-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ajax-9B (referenciado en la model card): https://huggingface.co/pewdsiepie/Ajax-9B
- Ajax Router (referenciado en la model card): https://huggingface.co/pewdsiepie/Ajax-Router
- Repositorio Odysseus: https://github.com/odysseus-dev/odysseus
- Logotipo oscuro: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit/resolve/main/assets/ajax-logo-dark.png
- Logotipo claro: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit/resolve/main/assets/ajax-logo-white.png
