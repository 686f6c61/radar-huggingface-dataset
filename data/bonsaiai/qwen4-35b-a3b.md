# bonsaiai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha concreta, publicada por el usuario bonsaiai, no es el modelo original en formato transformers, sino una conversion cuantizada y empaquetada especificamente para ejecutarse en unidades de procesamiento neuronal (NPU): la NPU AMD XDNA2 de los Ryzen AI (Strix Point y posteriores) y el Apple Neural Engine de los Mac con Core AI.

El paquete resuelve un problema muy concreto: permitir la inferencia local de un MoE de gran tamano en hardware de consumo sin GPU dedicada, apoyandose en la NPU y en una gestion agresiva de la memoria (expertos en 2-4 bits, parte de ellos leidos desde disco bajo demanda). Incluye ademas una tabla de embeddings n-gram y una atencion dispersa con indexador, lo que sugiere una arquitectura hibrida orientada a eficiencia.

Es relevante porque demuestra una via practica para llevar modelos de 35B a maquinas de 16 GB de memoria mediante cuantizacion extrema y offloading selectivo de expertos, algo que hasta ahora requeria GPUs de datacenter o cuantizaciones GGUF muy agresivas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (indexer) y embeddings n-gram |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Expertos en 2, 3 y 4 bits; MXFP4 a partir de 48 GB; caches KV en 4 u 8 bits; tabla n-gram en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai (IRON para AMD XDNA2, Core AI para Apple), safetensors para tablas y tokenizer; no compatible con transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mixtura de expertos con 35B parametros totales y 3B activos, segun la nomenclatura del nombre. La model card de esta conversion menciona dos elementos arquitectonicos destacables: una atencion dispersa con un indexer (cuyo computo se delega a la CPU en la variante AMD) y una tabla de embeddings n-gram de gran tamano (10,88 GB en el repositorio), que actua como mecanismo de recuperacion o memoria asociativa adicional. Cada capa contiene 256 expertos, de los cuales solo 48 residen en memoria en la configuracion de 16 GB, leyendose el resto desde disco cuando son seleccionados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite explicitamente a la ficha del modelo original de Qwen para esos datos. La innovacion tecnica principal de este paquete es el esquema de cuantizacion y offloading: expertos ponderados por la importancia de sus entradas, caches KV cuantizadas y compilacion anticipada por chip en Apple (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning_effort: low, high, xhigh); el modelo razona primero y responde despues.
- Razonamiento multi-paso y tareas de agente, segun las capacidades del modelo base Qwen4-35B-A3B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Contexto largo de hasta 131072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecucion local en NPU sin GPU dedicada, con gestion de memoria por debajo de 16 GB en las configuraciones minimas.

## Casos de uso

- Asistente de escritorio local en portatiles con Ryzen AI: el modelo se ejecuta en la NPU XDNA2 con 9,1 GB de memoria en maquinas de 16 GB, permitiendo un asistente privado sin conexion a la nube.
- Procesamiento de documentos largos: con 131072 tokens de contexto, se pueden analizar contratos, informes o bases de codigo completas en una sola pasada sin fragmentacion.
- Desarrollo asistido en Mac: la exportacion Core AI aprovecha el Neural Engine de los chips M1 a M5, con 8 GB de memoria en configuraciones de 16 GB, para autocompletado y generacion de codigo en local.
- Razonamiento con esfuerzo variable: el parametro reasoning_effort permite usar el modo low para tareas rutinarias y xhigh para problemas complejos, ajustando el coste computacional al caso.
- Investigacion en eficiencia de inferencia: el paquete sirve como banco de pruebas para estudiar cuantizacion de expertos, offloading a disco y atencion dispersa en hardware de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre NPU, los datos no salen del dispositivo, lo que encaja en sectores regulados como sanidad o legal.
- Prototipado de agentes con contexto largo: la ventana de 131072 tokens permite mantener historiales extensos de herramientas y observaciones en bucles de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 8 GB en Mac con Core AI (16 GB de maquina); 9,1 GB en AMD XDNA2 (16 GB de maquina).
- GPU dedicadas: no aplica; el paquete esta disenado para NPU, no para CUDA.
- Hardware compatible: AMD Ryzen AI con NPU XDNA2 (Strix Point y posteriores) en Linux (Windows mediante XRT, no verificado) y Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o posterior).
- Configuraciones por memoria: en AMD, expertos en 2 bits con 16 GB, 3 bits con 24 GB y 4 bits desde 48 GB; en Apple, 2 bits con 16 GB, 3 bits con 24-32 GB y MXFP4 desde 48 GB.
- Descarga: 29,01 GB en AMD XDNA2 y 26,5 GB en Apple Neural Engine.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat -m Qwen4-35B-A3B`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bonsaiai) | 35B | 3B | 131072 | Apache 2.0 | NPU AMD XDNA2 y Apple Neural Engine via bonsaiai |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | 131072 | Apache 2.0 | GPU via transformers/vLLM |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada; la unica referencia solida es el modelo base original, del que esta version hereda arquitectura y licencia pero cambia por completo el formato y el hardware objetivo.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo funcionan con el runtime bonsaiai; no se pueden cargar en transformers, llama.cpp, ONNX ni vLLM, y el config.json no es un config de transformers.
- Dependencia de hardware especifico: requiere NPU AMD XDNA2 o Apple Neural Engine con Core AI; no se ejecuta en GPUs NVIDIA ni en CPUs convencionales.
- Rendimiento degradado por cuantizacion extrema: los expertos en 2 bits y las caches KV en 4 bits pueden introducir perdida de calidad frente al modelo original, especialmente en tareas de razonamiento fino.
- Latencia por lectura desde disco: en configuraciones de 16 GB, 208 de los 256 expertos por capa se leen desde disco bajo demanda, lo que puede provocar picos de latencia y depende de la velocidad del almacenamiento.
- Soporte de Windows no verificado: la propia model card indica que la ruta XRT en Windows no se ha comprobado.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta conversion; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada cuantizada, se mantiene la misma licencia y conviene conservar los avisos de atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
