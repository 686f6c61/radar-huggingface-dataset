# goodmai/Qwen3.8-27B-3bit-PVTuned-MLX

## Resumen

Qwen3.8-27B-3bit-PVTuned-MLX es un checkpoint cuantizado a 3 bits en formato MLX affine del modelo Qwen/Qwen3.5-27B, refinado mediante PV-Tuning con la herramienta Basalt del autor goodmai. El modelo está pensado exclusivamente para Apple Silicon y se distribuye como pesos MLX safetensors, con un peso en disco de 11,77 GB y un total de 12,7 GB en el repositorio.

El objetivo del autor es ofrecer una version de 3 bits que reduzca el espacio ocupado frente a una cuantizacion de 4 bits manteniendo una calidad cercana a la del modelo teacher. La model card reporta una perplejidad de 4,652 en WikiText-2 (16k, 4×4096) frente a 4,702 de una cuantizacion 3-bit RTN y 4,130 del teacher GPTQ de 4 bits, y una precision de 293/300 (97,7%) en una evaluacion denominada System One.

El contexto del modelo base y los datos de entrenamiento no se detallan en la informacion disponible. El modelo se publica bajo licencia Apache 2.0 y tiene un uso muy bajo en Hugging Face (53 descargas, 0 likes), lo que sugiere que se trata de una publicacion reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-27B; cuantizacion MLX affine de 3 bits) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits MLX affine con PV-Tuning (grupo de 64 segun el comando de reproduccion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Qwen/Qwen3.5-27B. Lo que si se detalla es el proceso de ajuste del checkpoint: se parte de una cuantizacion 3-bit MLX affine y se aplica PV-Tuning (Basalt PV-Tuning, referencias #410 / #486) contra las log-probabilidades de un teacher top-64, con un mecanismo de rollback monotono basado en KL sobre un conjunto held-out. El comando de reproduccion indicado es `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --quantize affine:3:64 --experimental-pv-tune --out ./out`, lo que confirma que el teacher es una cuantizacion GPTQ de 4 bits y que el grupo de cuantizacion es 64.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el uso de PV-Tuning para mitigar la perdida de calidad habitual en cuantizaciones de 3 bits, medida a traves de la perplejidad en WikiText-2 y de la evaluacion System One.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.5-27B.
- Soporte de tool calling y function calling a traves del servidor Basalt, que expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Capacidades de agente y razonamiento multi-paso mediante la integracion con MCP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con Basalt en Apple Silicon (macOS 27+, Swift 6.4) sin dependencias de Python, lo que permite desplegar un chat privado en un Mac con 24 GB de memoria unificada.
- Integracion en pipelines de agentes via MCP: el servidor Basalt expone `basalt serve --mcp`, de modo que el modelo puede actuar como backend de herramientas y flujos multi-paso en un entorno local.
- Sustitucion de API compatibles con OpenAI o Anthropic: al exponer `/v1/*` y `/v1/messages`, el modelo puede colocarse detras de clientes existentes que esperan esas interfaces, sin cambiar el codigo de integracion.
- Prototipado y evaluacion de cuantizaciones: el checkpoint sirve como referencia reproducible para comparar 3-bit affine con PV-Tuning frente a 3-bit RTN y 4-bit GPTQ en tareas de lenguaje, usando el comando de reproduccion documentado.
- Despliegue en equipos con memoria unificada limitada: con 11,77 GB de pesos, el modelo cabe en Macs de 24 GB (como el M4 Pro citado en la model card) donde una version de 4 bits o de mayor tamano no cabria con comodidad.
- Generacion de texto offline en entornos sin GPU dedicada: al estar orientado a Apple Silicon, permite inferencia local en portatiles y equipos de escritorio Mac sin depender de CUDA.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Metodo | 3-bit MLX Affine + Basalt PV-Tuning (#410 / #486) |
| Huella de pesos | 11,77 GB |
| WikiText-2 16k PPL (4×4096) | 4,652 (vs 3-bit RTN 4,702; teacher 4-bit GPTQ 4,130) |
| System One Accuracy (N=300) | 293/300 (97,7%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 11,77 GB de pesos en disco; la model card cita mediciones en Apple M4 Pro con 24 GB de memoria unificada, por lo que se recomienda al menos 24 GB para inferencia con margen.
- GPU recomendadas: Apple Silicon (M4 Pro 24 GB como referencia medida); no se documentan requisitos para GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; no hay datos sobre ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Basalt v0.11.0 / v0.23.0 (macOS 27+, Swift 6.4, sin Python) con `basalt serve --model goodmai/Qwen3.8-27B-3bit-PVTuned-MLX --rest`; tambien disponible el lanzador de un clic en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-3bit-PVTuned-MLX | no disponible (base 27B) | no disponible | WikiText-2 PPL 4,652; System One 97,7% | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B 3-bit RTN | no disponible (base 27B) | no disponible | WikiText-2 PPL 4,702 | no disponible | referenciado en la model card |
| Qwen3.8-27B GPTQ 4-bit (teacher) | no disponible (base 27B) | no disponible | WikiText-2 PPL 4,130 | no disponible | mlx-community |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de calidad medible: la perplejidad en WikiText-2 es 4,652 frente a 4,130 del teacher de 4 bits (aproximadamente un 12,6% peor), aunque mejora respecto a 3-bit RTN (4,702).
- El modelo esta restringido a Apple Silicon y a la libreria MLX; no es directamente desplegable en entornos CUDA ni en frameworks como vLLM o llama.cpp.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene un uso muy bajo en Hugging Face (53 descargas, 0 likes) y no se han publicado evaluaciones independientes; conviene validarlo en el caso de uso concreto antes de llevarlo a produccion.
- La model card esta parcialmente en ruso y contiene botones y enlaces de lanzamiento; parte de la documentacion tecnica (contexto, idiomas, datos de entrenamiento) no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-3bit-PVTuned-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-3bit-PVTuned-MLX&role=chat
- Web de Basalt: https://bas-alt.vercel.app
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
