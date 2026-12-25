# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF

## Resumen

Esta ficha cubre la version cuantizada en GGUF del modelo Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, publicada por el usuario ggufvault el 22 de diciembre de 2026. Se trata de una conversion a formatos K-Quant (Q6_K, Q5_K_M, Q4_K_M y Q8_0) realizada con llama.cpp sobre el modelo huihui-ai, que a su vez deriva de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled. El resultado es un modelo multimodal de tipo image-text-to-text, con arquitectura Dense Qwen3_5ForConditionalGeneration y alrededor de 4,66 mil millones de parametros segun la model card (los metadatos del Hub reportan 4.326.350.848 pesos completos).

El interes practico de esta publicacion es que permite ejecutar un modelo con capacidades de razonamiento y vision en equipos de consumo, mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin necesidad de GPU de datacenter. El modelo original incorpora datos de destilacion de razonamiento de Claude 4.6 Opus sobre la base Qwen 3.5 4B, y la variante abliterated elimina las capas de rechazo del modelo, lo que implica implicaciones legales y de seguridad que conviene valorar. La licencia declarada es Apache 2.0, y el tamano del repositorio completo es de 10,4 GB (sumando todas las cuantizaciones disponibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (Dense, tipo transformer multimodal) |
| Parametros totales | 4,66B segun model card; 4.326.350.848 pesos completos en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); versiones ponderadas iMatrix IQ disponibles en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration en configuracion Dense, con capacidades multimodales image-text-to-text. El linaje es Qwen3.5 4B -> destilacion de razonamiento estilo Claude 4.6 Opus (Jackrong) -> variante abliterated (huihui-ai) -> cuantizacion GGUF (ggufvault). La variante de Jackrong aplica tecnicas de destilacion de razonamiento, lo que explica la presencia de modo chain-of-thought en la plantilla de chat y las mejoras sobre el modelo base en benchmarks de razonamiento como GPQA Diamond.

La cuantizacion utiliza el metodo Static K-Quant de llama.cpp, calibrado con el corpus bartowski_v6 Hybrid (chat, herramientas, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que busca preservar el rendimiento en conversacion multi-turno, function calling, matematicas con razonamiento y generacion de codigo tras el proceso de cuantizacion. La plantilla de chat es ChatML (Qwen), con soporte de thinking y bloque `tools` para llamadas a funciones, compatible con `--jinja` y con tokens de parada `<|im_end|>` e `<|im_start|>`. No se detallan los datos exactos de entrenamiento (volumen de tokens, composicion completa del corpus, uso de RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno.
- Razonamiento explicito (chain-of-thought) mediante etiquetas think en la plantilla de chat.
- Capacidades de vision: entrada de imagen junto con texto (pipeline image-text-to-text); incluye archivo mmproj separado para el codificador visual.
- Function calling y tool calling con el formato XML `<tools>` y `<tool_call>` embebido en la plantilla Jinja.
- Razonamiento multi-paso con soporte de `multi_step_tool` en la plantilla de chat (detecta respuestas de herramienta en `<tool_response>`).
- Soporte de destilacion de razonamiento de Claude 4.6 Opus, orientada a tareas de matematicas, logica y resolucion de problemas.
- Variante abliterated (sin rechazo) que reduce las negativas del modelo a solicitudes sensibles.
- Compatible con entornos de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local con vision en estacion de trabajo: el modelo acepta imagenes y texto, por lo que puede describir capturas, analizar diagramas o extraer informacion de imagenes sin salir del equipo, usando cuantizacion Q4_K_M o Q5_K_M con llama.cpp.
- Agente de codigo y tool calling en local: la plantilla ChatML incluye soporte nativo de `<tools>` y `<tool_call>`, lo que permite conectar el modelo a funciones de IDE o CLI para generar parches, refactorizar y consultar herramientas en pipelines de desarrollo.
- Razonamiento matematico asistido: la destilacion con datos GSM8K y el modo chain-of-thought permiten resolver problemas de aritmetica y logica paso a paso; es util en entornos educativos sin infraestructura cloud.
- Prototipado de agentes en equipos sin GPU dedicada: al usar Q4_K_M, puede ejecutarse en CPUs modernas o en GPUs de consumo (por ejemplo, 8 GB de VRAM), lo que facilita iterar sobre prompts de sistema y definiciones de herramientas.
- Chat conversacional desplegado en Open WebUI o LM Studio: permite ofrecer un asistente personal con historial y soporte visual sin depender de APIs externas.
- Evaluacion de alineamiento y seguridad: al ser una variante abliterated, resulta util para investigadores que estudian el efecto de eliminar mecanismos de rechazo y comparar comportamientos frente al modelo base, siempre dentro de un marco etico y legal.
- Generacion de codigo asistida con cuantizacion Q6_K: util cuando se busca maximizar fidelidad al modelo original en tareas de Python o analisis de datos, calibrando el comercio entre calidad y huella de VRAM.

## Benchmarks y rendimiento

Los datos publicados provienen de la model card del modelo de destilacion previo (Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled), antes de cuantizar y abliterar:

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion GGUF (Q6_K, Q5_K_M, Q4_K_M) ni mediciones de perdida de calidad tras la cuantizacion. Tampoco hay resultados publicados de MMLU, HumanEval o GSM8K para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 en torno a 4,6-5 GB; Q6_K en torno a 3,8-4,1 GB; Q5_K_M en torno a 3,3-3,6 GB; Q4_K_M en torno a 2,7-3,1 GB; a esto hay que sumar el mmproj para vision (tamano no disponible) y el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: por tamano y cuantizacion, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y tambien en GPUs profesionales como A100 o H100 (sobradas para este tamano). La cuantizacion Q4_K_M permite incluso usarlo en GPUs de 6-8 GB con contexto moderado.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 6 GB o mas; tambien en Apple Silicon (M1/M2/M3 con memoria unificada) y en CPUs x86 modernas con 8-16 GB de RAM a velocidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. El pipeline tambien es compatible con transformers, pero los archivos GGUF se orientan a llama.cpp.
- Latencia y throughput: no disponible; dependen del hardware, la cuantizacion y la longitud de contexto. En llama.cpp con Q4_K_M y GPU de gama media se espera una tasa de decodificacion de decenas de tokens por segundo, pero no hay cifras publicadas para este modelo concreto.
- Aviso: el repositorio completo ocupa 10,4 GB; conviene descargar solo el archivo de cuantizacion deseado y el mmproj correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated (GGUF, este modelo) | 4,66B | no disponible | GPQA Diamond 38,88 (referencia pre-cuantizacion) | Apache 2.0 | GGUF en HF, Ollama/LM Studio/llama.cpp |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated (modelo base sin cuantizar) | 4,66B | no disponible | Mismos datos del linaje | Apache 2.0 | Safetensors en HF |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | ~4B | no disponible | GPQA Diamond 38,88; ARC-C 66,38 | no disponible | Safetensors en HF |
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF | 4,66B | no disponible | no disponible | Apache 2.0 | GGUF con cuantizaciones ponderadas iMatrix |

No hay datos publicados que comparen directamente este modelo con alternativas de otros creadores (por ejemplo, Llama o Gemma de tamano similar en GGUF), mas alla del linaje descrito.

## Limitaciones y advertencias

- Sesgos y contenido: las variantes abliterated eliminan los mecanismos de rechazo del modelo base; pueden generar contenido sensible, ilegal o dañino sin filtros. Su uso en produccion requiere moderacion externa y marcos legales y eticos claros.
- Alucinacion: al ser un modelo de 4B con destilado de razonamiento, mantiene un riesgo apreciable de alucinacion, especialmente en contextos largos, tareas facticas y matematicas complejas, y tras cuantizaciones agresivas (Q4_K_M).
- Perdida por cuantizacion: no hay mediciones publicadas del degradado de calidad de Q6_K, Q5_K_M o Q4_K_M respecto al modelo original; en tareas de vision y razonamiento, Q4_K_M puede perder mas precision que Q6_K.
- Idioma: no se especifica la lista de idiomas soportados; el modelo base Qwen tiende a ser fuerte en ingles y chino, pero no hay confirmacion para castellano en la informacion disponible.
- Contexto: la longitud de contexto no se indica en la ficha; no asumir ventanas grandes sin comprobar el campo correspondiente en el GGUF.
- Vision: la inferencia multimodal requiere cargar el archivo mmproj; no todos los clientes GGUF gestionan imagenes de forma transparente.
- Licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede chocar con politicas de proveedores y con regulacion de contenido generado, especialmente en la U E; conviene revisar el marco normativo aplicable.
- Entrenamiento: no hay detalles de datos de entrenamiento (tokens, origen, filtros de seguridad, alineamiento); la trazabilidad del modelo es limitada, lo que afecta a evaluaciones de riesgo.
- Produccion: no se recomienda su uso directo en atencion al cliente o sistemas criticos sin una capa de evaluacion de seguridad y de calidad; la falta de benchmarks post-cuantizacion complica la seleccion de la variante adecuada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Repositorio con cuantizaciones iMatrix ponderadas: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Modelo base (abliterated, sin cuantizar): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Modelo de destilacion previo: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Pagina del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
