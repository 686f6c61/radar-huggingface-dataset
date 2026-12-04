# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie VAL-APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con 55.518.065.792 parametros totales segun los safetensors del repositorio y una designacion comercial de "35B-A3B" que indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. Esta variante concreta aplica una cuantizacion de imatrix y un proceso de abliteration (eliminacion de la direccion de rechazo) mediante la herramienta Heretic, orientado a reducir las negativas del modelo en casos de uso conversacional.

El modelo esta pensado para ejecucion local con llama.cpp y el ecosistema de herramientas del autor (V-Agent), y se distribuye en formato GGUF con un tamano de repositorio de 28,5 GB. La ficha se centra en la version MiniPlus V3 Abliterated, que segun la model card ocupa 24,90 GiB en su variante cuantizada. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada, aunque no se detallan en la informacion disponible.

La relevancia de esta publicacion es doble: por un lado, ofrece una via para ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva; por otro, documenta de forma explicita las metricas del proceso de abliteration (KL divergence, tasas de no rechazo y alcance quirurgico del modificador), lo que permite evaluar el coste de fidelidad frente al modelo original. No obstante, se trata de una publicacion con cero descargas y un unico "like" en el momento de la consulta, sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con componentes adicionales: DeltaNet SSM, hyperconnections (hc_*), embeddings PLE y NGRAM |
| Parametros totales | 55.518.065.792 (segun safetensors del repo) |
| Parametros activos | Aproximadamente 3.000 millones (designacion "A3B"); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; niveles concretos no especificados en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos. La model card del cuantizador menciona explicitamente 256 expertos enrutados ("all 256 routed experts"), ademas de componentes poco habituales en arquitecturas MoE convencionales: estados SSM de tipo DeltaNet, "hyperconnections" (hc_*) y embeddings PLE y NGRAM. Esta combinacion sugiere una arquitectura hibrida que mezcla atencion con mecanismos de estado recurrente, aunque la informacion disponible no detalla la disposicion exacta de las capas ni el numero de capas totales. El proceso de abliteration documenta intervenciones sobre atencion (attn.o_proj y linear_attn.out_proj), lo que confirma la presencia de capas de atencion lineal ademas de atencion estandar.

El entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detalla en la informacion proporcionada. La intervencion de IsValorum consiste en una cuantizacion con imatrix y una abliteration mediante Heretic, descrita como un "modificador quirurgico conservador del flujo residual" aplicado en BF16 nativo. Los detalles tecnicos reportados son: divergencia KL de 0,1515, pico quirurgico de 2,07 en attn.o_proj y linear_attn.out_proj (suelo de 1,07), intervencion minima en mlp.down_proj (0,01-0,06), normalizacion de filas completa y direccion ortogonalizada. Los 256 expertos enrutados, las hyperconnections, los embeddings PLE/NGRAM, los estados SSM de DeltaNet y los routers quedaron intactos segun la model card.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que implica capacidad de vision, aunque no se detalla la resolucion ni el formato de imagenes admitido.
- Razonamiento y generacion de codigo: inferido de la naturaleza del modelo base Qwen4, no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: mencionado indirectamente por la integracion con V-Agent, que ofrece servidores MCP para busqueda web, navegador autonomo y herramientas de escritorio; no se confirma que el modelo en si soporte agentes de forma nativa.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.
- Abliteration: reduccion de rechazos de aproximadamente el 80 % (20,0 % de aciertos de palabras clave residuales frente al 75,0 % de la linea base), lo que modifica el comportamiento conversacional por defecto.

## Casos de uso

- Ejecucion local de un MoE de gran tamano en hardware de consumo: gracias a la cuantizacion GGUF de 24,90 GiB, el modelo puede cargarse en equipos con 24-32 GB de VRAM o RAM unificada, lo que permite experimentar con un modelo de 55.500 millones de parametros totales sin infraestructura de centro de datos.
- Asistencia conversacional sin restricciones de rechazo: la abliteration reduce las negativas en aproximadamente un 80 %, lo que resulta util para investigacion sobre alineacion, pruebas de robustez y escenarios creativos o de rol donde el modelo base rechazaria peticiones.
- Procesamiento de documentos e imagenes en local: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo privado sin enviar datos a la nube, integrado con las herramientas de archivos de V-Agent.
- Automatizacion de escritorio con agentes: combinado con V-Agent y sus siete servidores MCP (busqueda web DuckDuckGo, navegador autonomo, comandos, descargas HTTP), el modelo puede orquestar tareas multi-paso en Windows 10/11 con aprobaciones por accion.
- Prototipado de pipelines RAG y generacion aumentada: la ventana de contexto no esta documentada, pero la naturaleza MoE con 3.000 millones de parametros activos permite throughput alto en llama.cpp para indexacion y resumen de corpus medianos.
- Investigacion sobre cuantizacion y abliteration: las metricas publicadas (KL divergence 0,1515, pico quirurgico 2,07, tasas de no rechazo) sirven como caso de estudio reproducible para evaluar el impacto de la cuantizacion imatrix y la modificacion de direcciones de rechazo en modelos MoE hibridos.
- Despliegue en entornos sin GPU dedicada: llama.cpp soporta ejecucion en CPU (Vulkan, CPU) a traves de V-Agent, lo que permite usar el modelo en portatiles o servidores sin acelerador, a costa de latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteration, que no son comparables con benchmarks de capacidad:

| Metrica | Valor |
|---|---|
| Reduccion de rechazos (KeywordRate) | ~80 % (20,0 % residual frente a 75,0 % linea base) |
| Divergencia KL | 0,1515 |
| Pico quirurgico (attn.o_proj / linear_attn.out_proj) | 2,07 (suelo 1,07) |
| Intervencion en mlp.down_proj | 0,01-0,06 |
| Normalizacion de filas | full |
| Direccion ortogonalizada | True |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,90 GiB para la variante MiniPlus V3 en su cuantizacion principal; la variante NanoPlus V3 ocupa 22,13 GiB. El repositorio completo pesa 28,5 GB, por lo que conviene disponer de al menos 32 GB de VRAM o memoria unificada para cargar comodamente los pesos y el contexto.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 5090 para la variante MiniPlus; A100 40 GB, H100 80 GB o L40S para despliegues con contexto largo o concurrencia. En GPUs de 16 GB no cabe la variante completa.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 5090 y GPUs con 24 GB o mas, asi como en equipos Apple Silicon con memoria unificada de 32 GB o superior.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion de escritorio del autor con cuatro motores locales: llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional). No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, se espera un throughput superior al de un modelo denso de 35.000 millones, pero no se aportan cifras medidas.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras variantes de la misma familia publicadas por IsValorum. No se dispone de datos de benchmarks para comparar con modelos de otros autores.

| Modelo | Parametros totales | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated (este) | 55.518.065.792 | no disponible | 24,90 GiB | Apache 2.0 | Abliterated, imatrix, V3 |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 (base) | 55.518.065.792 | no disponible | 24,90 GiB | Apache 2.0 | Sin abliteration |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 55.518.065.792 | no disponible | 22,13 GiB | Apache 2.0 | Cuantizacion mas agresiva |
| Qwen/Qwen4-35B-A3B (BF16 de referencia) | 55.518.065.792 | no disponible | 103,46 GiB | Apache 2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- La abliteration elimina parcialmente la direccion de rechazo, lo que puede aumentar la probabilidad de respuestas a peticiones que el modelo original rechazaria. No debe desplegarse en produccion orientada al publico sin filtros de seguridad externos.
- La divergencia KL de 0,1515 respecto al modelo base indica una desviacion no trivial en la distribucion de salida; puede degradar capacidades en tareas sensibles a la fidelidad del modelo original.
- No se han publicado benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion, por lo que el rendimiento real en tareas especificas es desconocido.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web a gran escala, es probable que herede sesgos del corpus original; no confirmado en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas de factualidad.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration puede entrar en conflicto con las politicas de uso aceptable del modelo original; conviene revisar los terminos de Qwen antes de un despliegue comercial.
- El repositorio tiene cero descargas y un unico "like", sin validacion independiente de la comunidad; la calidad de la cuantizacion no ha sido verificada por terceros.
- La dependencia de herramientas del autor (V-Agent) para el flujo recomendado puede introducir riesgos de cadena de suministro si no se verifica la integridad de los binarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3 sin abliterar: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus V3 sin abliterar: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus V3 abliterada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Fuente BF16 abliterada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Ultima release de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Pagina de apoyo del autor: https://ko-fi.com/isvalorum
