# ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF

## Resumen

Phi-4-reasoning-vision-15B-i1-GGUF es la version cuantizada en formato GGUF de microsoft/Phi-4-reasoning-vision-15B, un modelo vision-language de 15.120 millones de parametros (14.659.507.200 segun los metadatos del Hub) desarrollado originalmente por Microsoft y cuantizado por el usuario ggufvault con el metodo iMatrix de llama.cpp. El modelo resuelve tareas de comprension de imagen y texto: OCR, analisis de graficos y tablas, razonamiento matematico sobre figuras y localizacion de elementos de interfaz (GUI grounding) para automatizacion de escritorio.

La relevancia de esta publicacion es practica: permite ejecutar un VLM de 15B con ventana de contexto de 32.768 tokens en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, usando cuantizaciones IQ4_NL e IQ4_XS calibradas especificamente con un corpus multimodal (probes de OCR, GUI y graficos) en lugar de un dataset generico de texto. La arquitectura es Phi4ForCausalLMV con vision encoder phi4-siglip, licencia MIT y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), transformer multimodal image-text-to-text |
| Parametros totales | 15,12B (14.659.507.200 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/Phi-4-reasoning-vision-15B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para el encoder de vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Phi4ForCausalLMV con un encoder de vision phi4-siglip acoplado a un decoder de lenguaje de la familia Phi-4-reasoning. El pipeline declarado es image-text-to-text, con plantilla de chat ChatML (denominada "Qwen / Thinking-Ready" en la model card) lista para modo razonamiento y compatible con `--jinja` en llama.cpp. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son temperature=0.8 y top_p=0.95.

La cuantizacion i1-GGUF se genero con llama.cpp y el metodo iMatrix (perfil tensor-protected `kaggle_27b_q8`), calibrada con el corpus `vlm_multimodal`, compuesto por probes de OCR, GUI y graficos, Bartowski v5 y teknium/OpenHermes-2.5. El objetivo declarado de la calibracion es preservar el rendimiento en prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagen y texto.
- OCR y extraccion de texto en imagenes y documentos.
- Analisis de graficos, tablas y diagramas (ChartQA, AI2D).
- Razonamiento matematico sobre figuras (MathVista, MathVerse, MathVision).
- GUI grounding y computer use: localizacion de elementos de interfaz (ScreenSpot-V2).
- Cadena de pensamiento con etiquetas think, activable o forzable a desactivarse.
- Plantilla de chat ChatML compatible con modo thinking y con `--jinja`.
- Soporte de function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.
- Multilingue: solo ingles.

## Casos de uso

- Digitalizacion de documentos: extraccion de texto e interpretacion de layout en facturas, formularios y escaneos, aprovechando el rendimiento en OCRBench (76) y la ventana de 32.768 tokens para documentos largos.
- Automatizacion de escritorio (computer use): localizacion de botones y campos en capturas de pantalla mediante GUI grounding (88,2 en ScreenSpot-V2) para pilotar agentes RPA.
- Analisis de informes con graficos: interpretacion de graficos de barras, lineas y tablas en informes financieros o cientificos (83,3 en ChartQA).
- Asistencia educativa en matematicas: resolucion guiada de problemas visuales con explicacion paso a paso (75,2 en MathVista MINI), activando el modo thinking.
- Despliegue local sin nube: inferencia en estaciones de trabajo o portatiles con GPU de consumo usando IQ4_XS o IQ4_NL, manteniendo los datos en local por la licencia MIT y el formato GGUF.
- Integracion en asistentes de escritorio: uso a traves de Ollama, LM Studio u Open WebUI como backend de vision para conversaciones multi-turno con capturas de pantalla.
- Prototipado rapido en entornos CI o notebooks sin GPU de datacenter: carga directa en llama.cpp o Jan con los ficheros GGUF ligeros de 4 bits.

## Benchmarks y rendimiento

Resultados declarados por el modelo base (copiados de microsoft/Phi-4-reasoning-vision-15B, referencia previa a la cuantizacion; no se han publicado mediciones de esta version cuantizada):

| Benchmark | Phi-4-reasoning-vision-15B | Phi-4-r-v-15B force nothink | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct (32K) | Qwen3-VL-32B-Instruct (32K) |
|---|---:|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,7 | 84,6 | 80,4 | 83,0 | 85,0 |
| ChartQA_TEST | 83,3 | 76,5 | 87,0 | 39,0 | 83,2 | 84,0 |
| HallusionBench | 64,4 | 63,1 | 65,2 | 65,3 | 74,1 | 74,9 |
| MathVerse_MINI | 44,9 | 43,8 | 41,7 | 29,8 | 57,4 | 64,2 |
| MathVision_MINI | 36,2 | 34,2 | 28,3 | 31,9 | 50,0 | 60,5 |
| MathVista_MINI | 75,2 | 68,7 | 67,1 | 57,4 | 76,4 | 81,8 |
| MMMU_VAL | 54,3 | 52,0 | 52,0 | 50,0 | 64,6 | 70,6 |
| MMStar | 64,5 | 63,3 | 60,0 | 59,4 | 69,9 | 74,3 |
| OCRBench | 76,0 | 75,6 | 86,5 | 75,3 | 90,0 | 88,5 |
| ScreenSpot_v2 | 88,2 | 88,3 | 89,8 | 3,5 | 91,5 | 93,9 |

En modo thinking (segunda tabla de la model card, frente a variantes Thinking de Kimi-VL y Qwen3-VL), Phi-4-reasoning-vision-15B obtiene 84,8 en AI2D, 83,3 en ChartQA, 75,2 en MathVista, 54,3 en MMMU y 88,2 en ScreenSpot_v2. Su punto fuerte relativo es GUI grounding y OCR, mientras que queda por detras de Qwen3-VL-32B en razonamiento matematico y MMMU.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-10 GB con cuantizacion IQ4_XS/IQ4_NL de 4 bits (mas el mmproj de vision), y aproximadamente 16-18 GB en Q8_0. El repositorio completo ocupa 17,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4 bits con contexto largo; A100 40/80 GB o H100 para precisiones superiores y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB (RTX 3060 12 GB en IQ4_XS con contexto reducido, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (incluye mmproj para vision), Ollama, LM Studio, Jan, Open WebUI; modo servidor compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU_VAL | ScreenSpot_v2 | Licencia | Formato local |
|---|---|---:|---:|---:|---|---|
| Phi-4-reasoning-vision-15B (esta version GGUF) | 15,12B | 32.768 | 54,3 | 88,2 | MIT | GGUF (IQ4_NL/IQ4_XS) |
| gemma-3-12b-it | 12B | no disponible | 50,0 | 3,5 | no disponible | GGUF disponible habitualmente |
| Qwen3-VL-8B-Instruct | 8B | 4K/32K | 64,6 (32K) | 91,5 (32K) | no disponible | GGUF disponible habitualmente |
| Kimi-VL-A3B-Instruct | MoE (activos no disponibles) | no disponible | 52,0 | 89,8 | no disponible | no disponible |

Frente a gemma-3-12b-it, Phi-4-reasoning-vision-15B es mucho mas fuerte en GUI grounding (88,2 frente a 3,5) y OCR; frente a Qwen3-VL-8B y 32B queda por detras en MMMU y matematicas visuales, aunque mantiene ventaja en ChartQA con modo thinking y en ScreenSpot_v2 en modo no-thinking.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue declarada.
- Los benchmarks de la model card corresponden al modelo base sin cuantizar; el rendimiento real de IQ4_NL e IQ4_XS puede degradarse, especialmente en OCR y grounding de coordenadas.
- Riesgo de alusionacion en OCR de documentos de baja calidad y en lectura de graficos con ejes densos.
- El modo thinking consume mas tokens de contexto y aumenta la latencia; debe probarse forzar nothink para tareas simples.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de Microsoft (microsoft/Phi-4-reasoning-vision-15B) y sus datos de entrenamiento.
- No hay mediciones publicadas de esta cuantizacion especifica: faltan evaluaciones de latencia, throughput y calidad tras iMatrix.
- El repositorio no incluye K-quants estaticos (Q8_0, Q6_K, Q4_K_M); hay que acudir al repo hermano ggufvault/Phi-4-reasoning-vision-15B-GGUF.
- Errores conocidos del modelo base:嗅觉 de HallusionBench (64,4) indica susceptibilidad a ilusiones visuales y preguntas capciosas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linea upstream: https://huggingface.co/microsoft/Phi-4-reasoning
- Repo hermano con K-quants estaticos: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
