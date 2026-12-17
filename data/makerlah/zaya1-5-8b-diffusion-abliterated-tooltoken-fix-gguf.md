# makerlah/ZAYA1.5-8B-Diffusion-abliterated-ToolToken-Fix-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-ToolToken-Fix-GGUF es una modificacion comunitaria en formato GGUF del modelo ZAYA 1.5 8B Diffusion Abliterated de Luvette, a su vez derivado de la arquitectura ZAYA de Zyphra. Con aproximadamente 8.840 millones de parametros, se distribuye cuantizado en Q4_K_M (unos 5,61 GB) y esta pensado para inferencia autoregresiva con llama.cpp. La intervencion de makerlah no altera los pesos: corrige metadatos del tokenizador para que los tokens especiales de tool calling se reconozcan correctamente.

El cambio principal afecta a 6.406 entradas de tipo de token: 6.402 tokens anadidos pasan de `NORMAL` a `USER_DEFINED` y cuatro tokens de llamada y respuesta de herramientas de ZAYA reciben el mismo tratamiento. Los marcadores de imagen conservan el tipo `CONTROL` y los de razonamiento (etiquetas think) mantienen `USER_DEFINED`. El objetivo es habilitar function calling estructurado en llama.cpp, tanto por la API Chat Completions como por la API Responses.

Su relevancia es practica: los modelos abliterated (con las capas de rechazo suprimidas) suelen presentar problemas de tokenizacion al convertirse a GGUF, y esta correccion permite usar el modelo en flujos de agentes locales con Codex CLI o servidores OpenAI-compatibles sin tocar los pesos. La licencia es Apache 2.0 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZAYA 1 (familia Zyphra); inferencia autoregresiva en llama.cpp (el modo diffusion drafting no esta habilitado en este build) |
| Parametros totales | 8.840.069.624 (aproximadamente 8,84B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor usa `--ctx-size 12288` |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,61 GB, repo de 5,6 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura ZAYA 1 de Zyphra, con aproximadamente 8,84B de parametros. La model card no documenta detalles de la arquitectura interna (tipo de atencion, capas, dimensiones) ni datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO no estan disponibles. Tampoco se especifica el proceso de abliteration aplicado por Luvette sobre el modelo original, mas alla de que la variante se denomina "Diffusion Abliterated".

La innovacion de esta ficha no es de entrenamiento sino de metadatos. El GGUF original marcaba como `NORMAL` un conjunto de 6.402 tokens anadidos, lo que impedia que llama.cpp los tratase como tokens especiales definidos por el usuario. Makerlah los reclasifica como `USER_DEFINED`, junto con cuatro tokens de tool call y tool response de ZAYA. Los marcadores de imagen siguen siendo `CONTROL` y los de razonamiento (etiquetas think) siguen siendo `USER_DEFINED`. No hubo reentrenamiento ni fine-tuning: los pesos no se modificaron intencionadamente. El modelo se ejecuta en modo autoregresivo estandar; el modo de drafting por difusion de ZAYA no esta activo en este build de llama.cpp.

## Capacidades

- Generacion de texto conversacional en modo autoregresivo con llama.cpp.
- Function calling estructurado mediante tokens especiales de herramienta, tras la correccion de metadatos; probado con la API Chat Completions y la API Responses de llama.cpp.
- Integracion con agentes: la model card reporta pruebas con Codex CLI para ejecucion de comandos de terminal y lectura de ficheros.
- Razonamiento con marcadores de tipo thinking (etiquetas think) presentes en el tokenizador como `USER_DEFINED`.
- Capacidad multimodal parcial: existen marcadores de imagen de tipo `CONTROL` en el tokenizador, aunque la model card no documenta soporte de vision funcional.
- Variante abliterated: las capas de rechazo del modelo base estan suprimidas, lo que amplia el rango de respuestas generadas.
- Capacidades multilingues: no disponibles (no se declaran idiomas en los metadatos).

## Casos de uso

- Agentes de terminal locales: con Codex CLI 0.178.0 y llama.cpp build 13409, el autor verifico ejecucion de comandos y lectura de ficheros; el modelo es adecuado porque los tokens de tool call se reconocen correctamente tras el parche de metadatos.
- Servidor OpenAI-compatible para function calling: levantando `llama-server` con `--jinja` y definiciones de funciones en la peticion, se obtienen llamadas estructuradas compatibles con clientes OpenAI; util para prototipar agentes sin depender de APIs en la nube.
- Asistente de codigo en local: el modelo puede generar y revisar codigo en un entorno de desarrollo con GPU consumer, dado su tamano de 8,84B en Q4_K_M (5,61 GB), que cabe en tarjetas de 8-12 GB de VRAM.
- Automatizacion de tareas de sistema: con el soporte de tool calling y la ejecucion de comandos verificada en Codex CLI, puede encadenar lectura de ficheros y comandos de shell en pipelines locales de automatizacion.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la supresion de capas de rechazo pueden ejecutar esta variante en llama.cpp con cuantizacion Q4_K_M y comparar respuestas frente al modelo original.
- Despliegue en entornos sin conexion: al ser un GGUF de 5,61 GB con licencia Apache 2.0, puede distribuirse en maquinas aisladas para conversacion y llamadas a herramientas sin salida a Internet.
- Chat multi-turno con contexto amplio: el ejemplo oficial configura `--ctx-size 12288` con `--parallel 1`, adecuado para conversaciones con historial largo en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas funcionales (reconocimiento de tokens con `llama-tokenize`, function calling por Chat Completions y Responses, y ejecucion de comandos y lectura de ficheros con Codex CLI) en Debian 13, llama.cpp build 13409 y Codex CLI 0.178.0, sin metricas numericas de calidad ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 5,61 GB; con overhead de contexto (el ejemplo usa 12.288 tokens) se estima un consumo en torno a 6-8 GB de VRAM, aunque no se publican mediciones.
- GPU recomendadas: no disponibles en la model card; por tamano, tarjetas consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080) deberian ser suficientes para Q4_K_M, y GPUs de datacenter (A100, H100) para mayor paralelismo o contexto.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en Q4_K_M; no hay datos oficiales de consumo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--ctx-size 12288`, `--parallel 1`, `--temp 0.6`, `--top-p 0.95`), APIs Chat Completions y Responses de llama.cpp, y clientes OpenAI-compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor advierte que los resultados pueden variar segun la version de llama.cpp y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated-ToolToken-Fix-GGUF (este) | 8,84B | no disponible (ejemplo con 12.288) | GGUF Q4_K_M | Apache 2.0 | Metadatos de tool tokens corregidos; pesos sin cambios |
| ZAYA1.5-8B-Diffusion-abliterated-GGUF (Luvette) | 8,84B (mismo base) | no disponible | GGUF | Apache 2.0 | GGUF original con tokens anadidos marcados como `NORMAL` |
| Modelo ZAYA 1.5 8B original (Zyphra) | aproximadamente 8B | no disponible | no disponible | no disponible | Arquitectura base sin abliteration; documentacion en el repo de Zyphra |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La correccion de metadatos no garantiza un tool calling perfecto; el soporte depende del servidor de inferencia, el formato de API, el cliente y el esquema de herramientas.
- El modo de drafting por difusion de ZAYA no esta habilitado en este build GGUF de llama.cpp; solo funciona la inferencia autoregresiva.
- Los resultados pueden variar entre versiones de llama.cpp y hardware; las pruebas del autor son de un entorno concreto y no implican compatibilidad universal.
- Al ser una variante abliterated, las capas de rechazo estan suprimidas: el modelo puede producir contenido que el modelo original rechazaria; requiere filtros y politicas de uso en produccion.
- No se declaran idiomas soportados ni datos de sesgo; no hay evaluaciones de seguridad publicadas.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio es una modificacion comunitaria independiente, no un lanzamiento oficial de Luvette ni de Zyphra; para documentacion y licencia del modelo original hay que consultar el repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se publican comparativas de calidad frente al modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/makerlah/ZAYA1.5-8B-Diffusion-abliterated-ToolToken-Fix-GGUF
- Modelo original de Luvette: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF
