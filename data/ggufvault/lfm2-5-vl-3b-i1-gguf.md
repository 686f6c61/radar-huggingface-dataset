# ggufvault/LFM2.5-VL-3B-i1-GGUF

## Resumen

LFM2.5-VL-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM2.5-VL-3B, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje de tipo image-text-to-text disenado para despliegue en el borde (edge), con 3,12B parametros y arquitectura `Lfm2VlForConditionalGeneration` (familia `lfm2_vl`). Esta edicion i1-GGUF emplea cuantizacion ponderada con matrices de importancia (iMatrix) generada con llama.cpp, lo que permite ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI en equipos de consumo.

El modelo resuelve tareas de comprension de imagenes, OCR, localizacion visual, seguimiento de instrucciones multimodales y uso de herramientas (tool calling) con una huella de memoria reducida gracias a las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M. Es relevante ahora porque ofrece una alternativa compacta y desplegable localmente frente a modelos de vision de mayor tamano, con cifras de referencia competitivas en ScreenSpot-v2, RefCOCO, ChartQA o POPE frente a modelos de 2 a 8B.

El repositorio incluye tambien un proyector multimodal (mmproj) necesario para el procesamiento de imagenes y una plantilla de chat de tipo ChatML compatible con razonamiento. La licencia es "other", no una licencia abierta estandar, por lo que conviene revisar los terminos del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (lfm2_vl) |
| Parametros totales | 3,12B (2.697.198.592 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/LFM2.5-VL-3B-GGUF |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Lfm2VlForConditionalGeneration` (`lfm2_vl`) de LiquidAI, una familia de modelos disenados para el borde con capacidad multimodal de entrada de imagen y texto y salida de texto. La variante aqui publicada es una cuantizacion i1-GGUF producida por ggufvault mediante llama.cpp con matrices de importancia ponderadas, protgiendo tensores relevantes segun el perfil `vlm_mmproj_sota` con el corpus de referencia `bartowski_v6`. Se incluye un proyector multimodal (mmproj) imprescindible para el procesado de imagenes.

El proceso de calibracion emplea el corpus GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir conversacion multiturno, llamada a funciones/herramientas, razonamiento matematico de tipo chain-of-thought y fragmentos de codigo. La plantilla de chat es ChatML (estilo Qwen, compatible con razonamiento) y los valores por defecto de generacion son `temperature=0.2`, `top_k=50` y `repetition_penalty=1.0`. No se especifica en la informacion disponible la composicion detallada del dataset de entrenamiento original ni si hubo fases de RLHF o DPO.

## Capacidades

- Comprension de imagenes y generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Localizacion visual y referencia de objetos (RefCOCO), analisis de interfaces (ScreenSpot-v2) y comprension de escenas (BLINK, MMStar).
- OCR y lectura de documentos (OCRBenchv2), comprension de graficos (ChartQA) y tareas matematicas visuales (MathVista).
- Seguimiento de instrucciones multimodales (MM-IF Eval) y conteo de objetos (CountBenchQA).
- Uso de herramientas y llamadas a funciones: ToolSandBox y BFCLv4 evaluados; la plantilla de chat incluye formato de tool/function calling.
- Soporte de razonamiento mediante etiquetas think (plantilla ChatML "Thinking-Ready").
- Capacidad multilingue en arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Compatible con despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI con `--jinja`.

## Casos de uso

- Analisis de documentos escaneados y facturas: el modelo puede extraer texto y estructurar informacion a partir de imagenes gracias a sus prestaciones de OCR (47,5 en OCRBenchv2) y comprension de graficos (81,3 en ChartQA).
- Accesibilidad y descripcion de imagenes: generar descripciones textuales de fotografias en una aplicacion de asistencia visual, con soporte para ocho idiomas.
- Automatizacion de interfaces y agentes GUI: localizacion de elementos en pantalla (80,7 en ScreenSpot-v2) y uso de herramientas (BFCLv4) permiten construir agentes que interactuen con aplicaciones de escritorio o web.
- Asistencia en entornos de desarrollo locales: integracion con LM Studio, Ollama o llama.cpp para analizar capturas de codigo, diagramas o errores dentro del flujo de trabajo de un programador.
- Atencion al cliente multimodal: gestion de conversaciones con imagenes de producto o capturas de error, con la plantilla ChatML y soporte de llamadas a funciones para consultar APIs.
- Analisis de imagenes medicas o tecnicas de bajo riesgo: clasificacion y descripcion preliminar de imagenes en entornos donde la privacidad exige ejecucion local sin enviar datos a la nube.
- Educacion y conteo/razonamiento visual: apoyo a tareas de Matematicas visuales (MathVista) y conteo de objetos en escenas.
- Procesado en el borde: despliegue en dispositivos con recursos limitados aprovechando cuantizaciones IQ4_NL, IQ4_XS o IQ3_M, con el proyector mmproj incluido.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a las cifras de referencia del modelo base sin cuantizar copiadas de la model card de LiquidAI/LFM2.5-VL-3B; no son mediciones especificas del GGUF cuantizado.

| Benchmark | LFM2.5-VL-3B (3.1B) | LFM2-VL-3B (3.1B) | Gemma4 E2B (5.1B) | Gemma4 E4B (8B) | InternVL 3.5 4B (4.7B) | Qwen3.5-2B (2.3B) | Qwen3.5-4B (4.7B) |
|---|---|---|---|---|---|---|---|
| ScreenSpot-v2 (avg) | 80,7 | - | 31,1 | 50,9 | 84,2 | 66,5 | 78,5 |
| RefCOCO (Macro Prec@1) | 87,9 | 57,1 | 67,3 | 72,1 | 88,9 | 78,5 | 86,6 |
| BLINK | 61,5 | 50,2 | 51,8 | 56,4 | 57,4 | 59,3 | 65,0 |
| MuirBench | 58,3 | 34,9 | 40,7 | 48,9 | 53,4 | 49,0 | 67,0 |
| ToolSandBox | 59,5 | 26,4 | 56,5 | 61,6 | n/a | 47,7 | 65,0 |
| BFCLv4 | 32,5 | 20,5 | 33,2 | 40,0 | n/a | 33,9 | 53,6 |
| MME | 73,1 | 73,0 | 54,9 | 68,1 | 80,8 | 76,4 | 79,5 |
| MMStar | 63,3 | 57,7 | 57,9 | 61,9 | 65,3 | 67,9 | 73,3 |
| RealWorldQA | 73,1 | 71,1 | 56,2 | 61,8 | 68,6 | 71,4 | 76,2 |
| CountBenchQA | 87,3 | 92,2 | 70,8 | 80,1 | 82,5 | 83,2 | 86,9 |
| MMMB | 83,0 | 81,9 | 75,7 | 80,5 | 81,5 | 73,6 | 83,4 |
| MM-IF Eval | 60,6 | 51,4 | 64,5 | 66,7 | 54,6 | 52,1 | 63,8 |
| MathVista | 68,5 | 68,5 | 62,1 | 52,9 | 59,1 | 68,8 | 69,7 |
| MMMU Pro | 30,5 | 28,7 | 34,5 | 39,1 | 31,6 | 43,5 | 60,9 |
| ChartQA | 81,3 | 80,4 | 43,5 | 41,9 | 86,5 | 78,3 | 84,2 |
| OCRBenchv2 | 47,5 | 43,9 | 44,7 | 48,7 | 49,2 | 48,0 | 58,8 |
| POPE | 88,7 | 89,2 | 84,0 | 86,9 | 88,9 | 88,7 | 86,0 |

No se han publicado resultados de benchmarks en la informacion disponible para la version cuantizada i1-GGUF concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,6 GB en total; un peso IQ4 de un modelo de 3,12B suele situarse en torno a 2 a 2,5 GB, e IQ3_M en torno a 1,7 a 2 GB, a lo que se anade la memoria del proyector multimodal (mmproj) y del contexto activo.
- GPU recomendadas: adecuado para GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 8/16 GB o RTX 4090; tambien es viable en GPU de datacenter (A100, H100) si se requiere el procesamiento por lotes, aunque el modelo esta pensado para el borde.
- Cabe en GPU de consumo: si, gracias a las cuantizaciones IQ4_NL, IQ4_XS (unos 2 a 2,5 GB) e IQ3_M (unos 2 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de la libreria transformers con `custom_code` segun los tags del repositorio. La plantilla requiere `--jinja`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-3B-i1-GGUF (este repo) | 3,12B | no disponible | other | GGUF cuantizado iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Version cuantizada para edge; proyector mmproj incluido |
| LFM2.5-VL-3B (original) | 3,1B | no disponible | other (modelo base) | Pesos completos en Hugging Face | Cifras de referencia usadas en benchmarks |
| LFM2-VL-3B | 3,1B | no disponible | other | Pesos completos | Generacion anterior; peor en RefCOCO (-30,8), MuirBench (-23,4) y ToolSandBox (-33,1) |
| Qwen3.5-2B | 2,3B | no disponible | no disponible | Pesos completos | Mejor en MMStar, RealWorldQA y MMMU Pro, pero peor en ScreenSpot-v2 y ToolSandBox |
| Gemma4 E4B | 8B | no disponible | no disponible | Pesos completos | Mejor en BFCLv4 y MMMU Pro, pero mucho peor en ChartQA y ScreenSpot-v2 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, es probable que herede sesgos de genero, raza o cultura en vision y texto.
- Riesgo de alucinacion: como modelo multimodal de 3B, puede generar descripciones o datos incorrectos en imagenes complejas, graficos o documentos densos; conviene validar sus salidas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada en la informacion disponible; el soporte multilingue se limita a los ocho idiomas listados (ar, zh, en, fr, de, hi, id, it). El rendimiento en idiomas menores puede degradarse.
- Restricciones de licencia: la licencia es "other" y el modelo base tambien lo es; es necesario revisar los terminos del modelo base antes de cualquier uso comercial o redistribution. No se ofrece una licencia abierta estandar.
- Caveat de produccion: las cifras de benchmarks corresponden al modelo sin cuantizar; la cuantizacion IQ3_M puede degradar el rendimiento respecto a IQ4_XS o IQ4_NL. Es imprescindible incluir el proyector mmproj y aplicar la plantilla ChatML con `--jinja`. Los tokens de parada son `<|im_end|>` e `<|im_start|>`.
- Soporte nativo en frameworks: el tag `custom_code` indica que no todos los runtimes de transformers reconocen la arquitectura; puede requerir actualizacion de llama.cpp o transformers.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/ggufvault/LFM2.5-VL-3B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Modelo antecesor de la linea: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Repositorio alternativo con K-Quants estandar: https://huggingface.co/ggufvault/LFM2.5-VL-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
