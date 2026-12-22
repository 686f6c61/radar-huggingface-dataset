# ggufvault/Arch-Router-1.5B-GGUF

## Resumen

Arch-Router-1.5B-GGUF es la version cuantizada en formato GGUF del modelo katanemo/Arch-Router-1.5B, un modelo de 1.543.714.304 parametros (~1,54 B) basado en la arquitectura Qwen2ForCausalLM y derivado a su vez de Qwen/Qwen2.5-1.5B-Instruct. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el metodo de cuantizacion estatica K-Quants, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo esta especializado en enrutamiento (routing) y modelado de preferencias: su proposito es decidir, dado un prompt y un conjunto de dominios o rutas candidatas, cual es la opcion mas adecuada. Esto lo convierte en una pieza util dentro de arquitecturas de enrutamiento de consultas hacia modelos especializados, sistemas multi-agente o pipelines de clasificacion de intenciones, donde se necesita un componente ligero y rapido que no consuma los recursos de un LLM grande.

Su relevancia practica radica en la combinacion de tamano reducido (1,54 B), ventana de contexto de 32.768 tokens y disponibilidad en GGUF cuantizado, lo que permite ejecutarlo en hardware de consumo y en entornos sin GPU dedicada. La licencia es "other", por lo que conviene revisar los terminos del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (tambien existe el modelo base en safetensors en katanemo/Arch-Router-1.5B) |

Datos adicionales de la model card: plantilla de chat ChatML embebida en cada GGUF (2.507 caracteres, copiada de katanemo/Arch-Router-1.5B), tokens de parada `<|im_end|>` y `<|im_start|>`, y valores de muestreo por defecto `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.1`. El fichero Q8_0 ocupa 1,65 GB y el repositorio completo 1,6 GB.

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer causal decoder-only con normalizacion RMSNorm, atencion con query/key/value y RoPE, y GQA (grouped-query attention), heredada de Qwen2.5-1.5B-Instruct. El modelo base katanemo/Arch-Router-1.5B parte de Qwen2.5-1.5B-Instruct y se especializa mediante ajuste fino para tareas de enrutamiento y preferencias, de ahi las etiquetas "routing" y "preference" del repositorio.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del repositorio GGUF se centra en el proceso de cuantizacion y en el formato de prompt, no en el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Enrutamiento de consultas: seleccion entre dominios o rutas candidatas segun el prompt, que es la funcion principal del modelo.
- Modelado de preferencias: comparacion y eleccion entre opciones presentadas en el prompt.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con JSON de nombre y argumentos, y respuestas en `<tool_response>`.
- Soporte de conversaciones multi-turno con historial de mensajes y roles system/user/assistant/tool.
- Ventana de contexto de 32.768 tokens, adecuada para prompts con listas largas de rutas o ejemplos.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo recibe el prompt del usuario y una lista de dominios o modelos especializados, y devuelve la ruta mas adecuada. Su tamano de 1,54 B permite ejecutarlo como componente previo de bajo coste antes de invocar un LLM grande.
- Clasificacion de intenciones en atencion al cliente: con 32.768 tokens de contexto puede recibir el historial de conversacion y las categorias disponibles, y decidir a que departamento o flujo derivar la consulta.
- Seleccion de herramientas en agentes: gracias al soporte de tool calling en formato ChatML, puede elegir que funcion invocar y con que argumentos en pipelines de agentes con varias herramientas registradas.
- Sistemas de recomendacion basados en preferencias: el modelo compara opciones descritas en el prompt y selecciona la mas alineada con los criterios indicados, util en ranking de respuestas o seleccion de variantes.
- Despliegue local en estaciones de trabajo sin GPU: los ficheros Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp u Ollama para prototipos y pruebas de enrutamiento.
- Filtrado previo en pipelines RAG: decidir si una consulta debe ir a busqueda documental, a una base de datos estructurada o a un modelo generativo, reduciendo llamadas innecesarias a modelos mayores.
- Evaluacion de calidad de respuestas: usar el modelo como juez ligero para elegir entre dos respuestas candidatas segun criterios de preferencia definidos en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,65 GB para Q8_0, en torno a 1,2-1,4 GB para Q6_K, 1,0-1,2 GB para Q5_K_M y 0,9-1,0 GB para Q4_K_M, mas el overhead de la ventana de contexto (el KV cache crece con los 32.768 tokens).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo esta claramente orientado a hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio incluye plantilla ChatML embebida para facilitar la integracion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de 1,54 B y la cuantizacion Q8_0, se espera una generacion muy rapida en GPU y viable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Arch-Router-1.5B-GGUF (este) | 1,54 B | 32.768 | Enrutamiento y preferencias | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| katanemo/Arch-Router-1.5B | 1,54 B | 32.768 | Enrutamiento y preferencias | other | safetensors (modelo base) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Instrucciones generales | Apache 2.0 (segun el modelo original) | safetensors y GGUF de terceros |

La comparativa se limita a estos tres porque la informacion disponible solo identifica el modelo base y su linaje directo. No se dispone de datos de rendimiento comparado entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo original, que no se detallan aqui.
- Riesgo de alucinacion: presente como en cualquier LLM de 1,54 B; en tareas de enrutamiento puede seleccionar rutas inexistentes o mal justificadas si el prompt no restringe las opciones.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente como ingles; el rendimiento en castellano no esta garantizado ni documentado. La ventana de 32.768 tokens es amplia pero el KV cache consume memoria adicional en prompts largos.
- Restricciones de licencia: la licencia es "other", no Apache 2.0 ni MIT; es imprescindible revisar los terminos de katanemo/Arch-Router-1.5B y de Qwen2.5-1.5B-Instruct antes de cualquier uso comercial.
- Caveat de produccion: el repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, y ha sido creado por un usuario de terceros (ggufvault), no por katanemo; conviene validar la calidad de la cuantizacion frente al modelo base antes de usarlo en produccion.
- La model card solo documenta el fichero Q8_0 con enlace directo; el resto de cuantizaciones aparecen en la tabla pero la informacion disponible esta truncada, por lo que deben verificarse los nombres exactos de fichero en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Fichero Q8_0: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF/resolve/main/Arch-Router-1.5B-Q8_0.gguf
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
