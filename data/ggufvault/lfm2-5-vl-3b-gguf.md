# ggufvault/LFM2.5-VL-3B-GGUF

## Resumen

LFM2.5-VL-3B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LFM2.5-VL-3B de LiquidAI, publicada por el usuario ggufvault. El modelo base es un modelo de vision-lenguaje de aproximadamente 3.120 millones de parametros (segun la model card; los metadatos del Hub registran 2.697.198.592 parametros en los pesos) orientado a despliegue en el borde, capaz de procesar imagenes y texto para tareas de image-text-to-text y conversacion.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) acompanadas de proyector multimodal (mmproj). La model card declara mejoras sustanciales del LFM2.5-VL-3B frente al LFM2-VL-3B, especialmente en grounding visual (RefCOCO, BLINK, MuirBench) y en uso de herramientas (ToolSandBox, BFCLv4).

El modelo soporta ocho idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano) y se distribuye bajo licencia "other", por lo que deben revisarse los terminos concretos antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (lfm2_vl), modelo multimodal de vision-lenguaje |
| Parametros totales | Aproximadamente 3.120 millones segun la model card (metadatos del Hub: 2.697.198.592) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Estaticas K-quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M; i-quants separadas (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repo i1-GGUF |
| Idiomas soportados | Arabe (ar), chino (zh), ingles (en), frances (fr), aleman (de), hindi (hi), indonesio (id), italiano (it) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para la parte visual |

Datos adicionales: tamano del repositorio 9,5 GB; plantilla de chat ChatML (Qwen / Thinking-Ready), lista para `--jinja`, copiada de LiquidAI/LFM2.5-VL-3B; parametros de muestreo por defecto del modelo base: temperature=0.2, top_k=50, repetition_penalty=1.0; tokens de parada `<|im_start|>` y `<|im_end|>`.

## Arquitectura y entrenamiento

La arquitectura declarada es `Lfm2VlForConditionalGeneration` (tipo `lfm2_vl`), la familia multimodal de LiquidAI derivada de su linaje LFM2.5 (modelo base de referencia: LiquidAI/LFM2.5-2.6B-Base). La distribucion GGUF separa los pesos del modelo de lenguaje y el proyector multimodal (`mmproj`), de modo que llama.cpp puede procesar entrada de imagen y texto dentro del mismo grafo.

Esta publicacion no contiene informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se describe el proceso de cuantizacion: cuantizacion estatica con llama.cpp sobre un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, codigo y cadena de razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca cubrir de forma estratificada conversacion multi-turno, function/tool calling, matematicas con cadena de razonamiento y fragmentos de codigo. Como innovacion tecnica destacable, el repositorio ofrece ademas i-quants ponderadas con iMatrix en el repo `ggufvault/LFM2.5-VL-3B-i1-GGUF`.

## Capacidades

- Comprension conjunta de imagen y texto (pipeline image-text-to-text) para descripcion, respuestas y analisis visual.
- Grounding visual y localizacion de objetos: los datos de RefCOCO y ScreenSpot-v2 indican capacidad de referir y localizar elementos en imagenes y en interfaces de usuario.
- Razonamiento visual y lectura de graficos: los resultados en MathVista y ChartQA sugieren capacidad para interpretar graficos y resolver problemas matematicos sobre imagenes.
- OCR: evaluado en OCRBenchv2, con 47,5 puntos segun la model card.
- Uso de herramientas y function calling: la model card muestra el formato de prompt con bloque `<tools>` y `<tool_call>`, y reporta resultados en ToolSandBox y BFCLv4.
- Conversacion multi-turno con plantilla ChatML y soporte de system prompt.
- Multilingue en ocho idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Compatibilidad con modo de razonamiento: la plantilla de chat se describe como Thinking-Ready, lo que sugiere soporte de etiquetas think.
- Despliegue en el borde: orientado a modelos cuantizados de 3B para ejecucion local.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo puede recibir capturas de pantalla, fotos de producto o facturas y responder en conversaciones multi-turno, con la plantilla ChatML y la capacidad de funcion/tool calling para consultar sistemas internos.
- Automatizacion de agentes GUI y grounding de elementos: con un resultado de 80,7 en ScreenSpot-v2, es adecuado para localizar botones o campos en capturas de interfaz dentro de pipelines de automatizacion, siempre que la latencia y el hardware permitan la inferencia.
- Analisis documental y extraccion de datos en OCR: con 47,5 en OCRBenchv2, puede extraer texto y campos de tickets, formularios o recibos en un flujo local, utiles cuando no se quiere enviar imagenes a la nube.
- Lectura de graficos y tablas en informes: ChartQA de 81,3 y MathVista de 68,5 lo hacen util para resumir graficas o responder preguntas sobre paneles visuales en herramientas de analitica.
- Asistente visual en escritorio o dispositivos de borde: los GGUF Q4_K_M y Q5_K_M con mmproj se pueden ejecutar en Ollama o LM Studio sobre portatiles, permitiendo un asistente que mire la pantalla o imagenes locales sin conexion a un servicio externo.
- Verificacion de calidad de imagenes en pipelines de codigo: el soporte de codigo en el corpus de calibracion y el formato ChatML con tool calling facilitan integrar descripciones y chequeos visuales dentro de flujos automatizados.
- Soporte multilingue en producto: con ocho idiomas declarados, puede atender consultas con imagenes y texto en ingles, frances, aleman, italiano, arabe, chino, hindi e indonesio desde un mismo despliegue local.

## Benchmarks y rendimiento

Los numeros siguientes proceden de la model card del modelo base LiquidAI/LFM2.5-VL-3B y son referencias previas a la cuantizacion; corresponden al modelo no cuantizado.

| Benchmark | LFM2.5-VL-3B (3,1B) | LFM2-VL-3B (3,1B) | Gemma4 E4B (8B) | InternVL 3.5 4B (4,7B) | Qwen3.5-4B (4,7B) |
|---|---|---|---|---|---|
| ScreenSpot-v2 (avg) | 80,7 | no disponible | 50,9 | 84,2 | 78,5 |
| RefCOCO (Macro Prec@1) | 87,9 | 57,1 | 72,1 | 88,9 | 86,6 |
| BLINK | 61,5 | 50,2 | 56,4 | 57,4 | 65,0 |
| MuirBench | 58,3 | 34,9 | 48,9 | 53,4 | 67,0 |
| ToolSandBox | 59,5 | 26,4 | 61,6 | no disponible | 65,0 |
| BFCLv4 | 32,5 | 20,5 | 40,0 | no disponible | 53,6 |
| MME | 73,1 | 73,0 | 68,1 | 80,8 | 79,5 |
| MMStar | 63,3 | 57,7 | 61,9 | 65,3 | 73,3 |
| RealWorldQA | 73,1 | 71,1 | 61,8 | 68,6 | 76,2 |
| CountBenchQA | 87,3 | 92,2 | 80,1 | 82,5 | 86,9 |
| MMMB | 83,0 | 81,9 | 80,5 | 81,5 | 83,4 |
| MM-IF Eval | 60,6 | 51,4 | 66,7 | 54,6 | 63,8 |
| MathVista | 68,5 | 68,5 | 52,9 | 59,1 | 69,7 |
| MMMU Pro | 30,5 | 28,7 | 39,1 | 31,6 | 60,9 |
| ChartQA | 81,3 | 80,4 | 41,9 | 86,5 | 84,2 |
| OCRBenchv2 | 47,5 | 43,9 | 48,7 | 49,2 | 58,8 |
| POPE | 88,7 | 89,2 | 86,9 | 88,9 | 86,0 |

No se han publicado resultados de benchmarks de esta version GGUF cuantizada en la informacion disponible; los valores anteriores son del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; como referencia orientativa, un modelo de aproximadamente 3B en Q4_K_M suele requerir del orden de 2 a 3 GB de memoria de pesos, y Q8_0 en torno a 3 a 4 GB, a lo que se anade el coste del proyector visual y la cache del contexto. Estos calculos son estimaciones y no figuran en la ficha del autor.
- GPU recomendadas: no disponible. Al ser un GGUF de 3B, debe poder ejecutarse en GPU de consumo como RTX 3060/4060/4090, pero el autor no publica una lista de GPU verificadas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB de VRAM o mas, segun la cuantizacion elegida; no hay datos verificados en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun se indica en la model card; los archivos estaticos K-quant y el archivo mmproj estan preparados para `llama.cpp` con `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B (modelo base) | 3,1B | no disponible | ScreenSpot-v2 80,7, RefCOCO 87,9, ChartQA 81,3 | other | Hugging Face (LiquidAI/LFM2.5-VL-3B) |
| LFM2.5-VL-3B-GGUF (esta ficha) | 3,1B (3,12B segun model card) | no disponible | Sin benchmarks propios; hereda los del base antes de cuantizar | other | Hugging Face (ggufvault/LFM2.5-VL-3B-GGUF) |
| LFM2-VL-3B | 3,1B | no disponible | Version anterior de la familia, con valores inferiores en la mayoria de benchmarks visuales | no disponible | LiquidAI |
| Gemma4 E4B | 8B | no disponible | ToolSandBox 61,6, BFCLv4 40,0, MMMU Pro 39,1 | no disponible | Referencia de la model card |
| Qwen3.5-4B | 4,7B | no disponible | Varios benchmarks superiores, pero mayor tamano | no disponible | Referencia de la model card |

La comparativa con Gemma4 E4B, InternVL 3.5 4B y Qwen3.5-4B procede de las tablas de la model card del modelo base. La ventaja principal de esta publicacion GGUF es la disponibilidad para ejecucion local; los modelos cuantizados no cuentan con resultados propios publicados.

## Limitaciones y advertencias

- La model card no describe sesgos conocidos ni el comportamiento etico del modelo base.
- Riesgo de alucinacion: no hay datos especificos para este modelo; como en cualquier VLM de 3B, las respuestas sobre imagenes pueden contener detalles inventados, especialmente en MMMU Pro, donde el valor de 30,5 es bajo.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones largas o documentos extensos con garantias.
- Rendimiento por idioma: los benchmarks publicados parecen centrarse en ingles; no hay evaluaciones por idioma para arabe, chino, frances, aleman, hindi, indonesio o italiano.
- Licencia "other": no se especifican los terminos en la informacion proporcionada; es necesario consultar la licencia del modelo base antes de un uso comercial.
- La cuantizacion introduce degradacion frente al modelo original; los benchmarks publicados corresponden al modelo base y no a los archivos GGUF.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- La arquitectura requiere `custom_code` en transformers para la version original; en llama.cpp debe comprobarse que la version instalada soporte `lfm2_vl` y el mmproj.
- Diferencia de conteo de parametros entre la model card (3,12B) y los metadatos del Hub (2.697.198.592), que puede afectar al calculo de VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-VL-3B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Linaje base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- I-quants ponderadas: https://huggingface.co/ggufvault/LFM2.5-VL-3B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca citados: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
