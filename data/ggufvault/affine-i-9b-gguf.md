# ggufvault/Affine-I-9B-GGUF

## Resumen
Affine-I-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Affine-I-9B, desarrollado por affine-sn120 (subred 120 de Bittensor) y publicada por ggufvault el 20 de diciembre de 2026. El modelo parte de un linaje derivado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 9.410 millones de parametros. Su proposito es ofrecer capacidades de razonamiento, programacion, uso de herramientas y comprension de imagen y video en un tamano que cabe en GPU de consumo.

La relevancia de esta publicacion es practica: traduce el modelo base a cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp, con el objetivo de habilitar despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio incluye la plantilla de chat Jinja2 (ChatML con soporte para etiquetas think) y la configuracion de muestreo del modelo base, lo que reduce el trabajo de integracion.

Al tratarse de una conversion cuantizada, las cifras de rendimiento disponibles proceden del modelo base MiMo-V2.6-Distill-Qwen-9B y no del GGUF en si. La licencia MIT y la disponibilidad de ficheros mmproj para el componente de vision facilitan su evaluacion como modelo de agente multimodal en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con modulo de vision mmproj) |
| Parametros totales | 9,41 B (metadatos del Hub: 8.953.803.264) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el tag long-context no indica cifra) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variante i1 con IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF embebido en repo de transformers; mmproj para vision |
| Modelo base | affine-sn120/Affine-I-9B (linaje XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) |
| Plantilla de chat | ChatML (Qwen, compatible con thinking), Jinja2 integrada |
| Parametros de generacion por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repositorio | 22,0 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una familia transformer multimodal que procesa texto junto con imagenes, video y audio mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>`, entre otros). El componente de vision se distribuye como fichero mmproj, tipico en los despliegues GGUF con llama.cpp y LM Studio. No se especifica en la informacion disponible si emplea atencion lineal, atencion completa o una mezcla, ni la ventana de contexto efectiva.

El proceso de cuantizacion utiliza K-quants estaticos generados con llama.cpp. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el fin de cubrir chat multiturno, uso de herramientas, matematicas con cadena de razonamiento y codigo. No se detallan en esta ficha los datos de preentrenamiento, RLHF o DPO del modelo base, ya que la informacion disponible solo referencia sus resultados de SFT.

## Capacidades
- Generacion de texto y razonamiento de tipo cadena de pensamiento mediante etiquetas think y plantilla ChatML preparada para thinking.
- Programacion y tareas de ingenieria de software, con mejoras notables en SWE Verified y SWE Pro segun el modelo base.
- Comprension multimodal: entrada de imagen, video y audio a traves de tokens especiales en la plantilla y fichero mmproj.
- Soporte de tool calling / function calling con bloques `<tool_call>` y formato JSON para herramientas.
- Uso en agentes multietapa y automatizacion: Terminal Bench, Toolathlon y AutomationBench evaluados en el modelo base.
- Capacidades de ciberseguridad (MiMo Cyber mini) y automatizacion de oficina (OfficeQA, JobBench).
- Compatibilidad directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multiturno con plantilla ChatML y parametros de muestreo ajustados (temperature 0.6, top_p 0.95), lo que reduce la deriva en respuestas; la ventana de contexto exacta no esta publicada.
- Asistente de programacion local: puede integrarse en LM Studio u Ollama para autocompletar, revisar y refactorizar codigo, dado su entrenamiento y calibracion con `python_code_instructions_18k_alpaca`.
- Agente de automatizacion de terminales: los resultados de Terminal Bench del modelo base (37,1 frente a 27,0 de Qwen3.5-9B) lo hacen adecuado para ejecutar comandos y tareas de shell en pipelines controlados.
- Analisis de documentos e imagenes tecnicos: la capacidad de vision con fichero mmproj permite extraer informacion de capturas, diagramas o documentos escaneados en local.
- Automatizacion de oficina y tareas estructuradas: los resultados en OfficeQA y JobBench del modelo base indican utilidad para procesar formularios, correos y tareas administrativas con herramientas externas.
- Investigacion de seguridad ofensiva y defensiva: la mejora en MiMo Cyber mini (31,3 frente a 5,7) sugiere aplicacion en analisis de logs y deteccion de anomalias, siempre con supervision humana.
- Despliegue en entornos sin conexion: al estar en GGUF y licencia MIT, puede ejecutarse en estaciones de trabajo sin GPU dedicada de datacenter para prototipado de agentes.

## Benchmarks y rendimiento
Los siguientes resultados corresponden al modelo base MiMo-V2.6-Distill-Qwen-9B (SFT) antes de la cuantizacion, segun la model card:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Vision | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado resultados de benchmarks especificos para los ficheros GGUF cuantizados en la informacion disponible. Debe tenerse en cuenta que las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente estas cifras.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB para Q4_K_M, 6,5-7,5 GB para Q5_K_M y 7,5-8,5 GB para Q6_K, considerando el peso de los ficheros y una ventana de contexto moderada; debe anadirse la memoria del fichero mmproj si se usa vision.
- GPU recomendadas: RTX 4090 o RTX 4080 para Q6_K sin problemas; RTX 3090/4070 Ti para Q5_K_M; GPUs consumer de 8 GB como RTX 4060 pueden usar Q4_K_M con contexto reducido.
- GPU de datacenter: A100, H100 y L40S permiten mayor contexto y batching, aunque el modelo es pequeno para explotarlas al maximo.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090, 4070 y configuraciones de 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; para el modelo base sin cuantizar, transformers con `library_name: transformers`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affine-I-9B-GGUF (esta ficha) | 9,41 B | No disponible | Hereda cifras de MiMo-V2.6-Distill-Qwen-9B: SWE Verified 61,1; Terminal Bench 37,1 | MIT | GGUF en Hugging Face |
| Qwen3.5-9B | No disponible | No disponible | SWE Verified 60,0; Terminal Bench 27,0; MiMo General 28,5 | No disponible | Referencia en la model card del base |
| MiMo-V2.6-Distill-Qwen-9B | No disponible | No disponible | SWE Pro 44,6; MiMo Code 51,6; MiMo Cyber 31,3 | No disponible | Hugging Face (XiaomiMiMo) |
| ggufvault/Affine-I-9B-i1-GGUF | 9,41 B (base) | No disponible | Variante con iQuants IQ4_NL, IQ4_XS, IQ3_M | MIT | Hugging Face (repositorio hermano) |

La comparativa directa con otros modelos de 9B multimodal en GGUF no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- El riesgo de alucinacion es el habitual en modelos de 9B; las cifras de benchmarks no garantizan fiabilidad en dominios abiertos.
- La longitud de contexto no esta documentada, pese al tag `long-context`; debe validarse empiricamente antes de usarlo en produccion con prompts largos.
- Los idiomas soportados no estan disponibles; no asumir rendimiento igual en castellano que en ingles.
- Las cifras de benchmarks provienen del modelo base sin cuantizar; las versiones Q4_K_M y Q5_K_M pueden mostrar degradacion.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base y del linaje XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B antes de un despliegue comercial.
- El componente de vision requiere cargar el fichero mmproj en llama.cpp/LM Studio; sin el, el modelo solo procesa texto.
- El uso en tareas de ciberseguridad y automatizacion de terminales debe ir acompanado de supervision humana y controles de permisos.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante i1 (iQuants): https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
