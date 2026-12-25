# ggufvault/Phi-4-reasoning-vision-15B-GGUF

## Resumen

Phi-4-reasoning-vision-15B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario ggufvault el 22 de diciembre de 2026. Se trata de un modelo vision-language de 15.120 millones de parametros (14.659.507.200 parametros en los metadatos del Hub) con arquitectura Phi4ForCausalLMV (denominada phi4-siglip) y una ventana de contexto maxima de 32.768 tokens. El modelo resuelve tareas de image-text-to-text: comprension de imagenes, OCR, analisis de graficos, razonamiento matematico sobre figuras y localizacion de elementos de interfaz (GUI grounding) para automatizacion de escritorio.

El repositorio ofrece cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el proyector multimodal mmproj necesario para el pipeline de vision. Esto permite ejecutar el modelo en local sobre Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin depender de infraestructura en la nube. La relevancia actual radica en que combina capacidad de razonamiento chain-of-thought con percepcion visual en un tamano de 15B que cabe en GPUs de consumo con cuantizacion agresiva, y ademas se distribuye bajo licencia MIT.

La ficha describe la version cuantizada; los datos de arquitectura, entrenamiento y benchmarks provienen del modelo base de Microsoft, ya que la model card del repositorio GGUF los reproduce textualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), vision-language transformer multimodal con proyector SigLIP |
| Parametros totales | 15,12B (14.659.507.200 parametros segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos, llama.cpp); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF + mmproj (proyector multimodal) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con --jinja |
| Tokens EOS / stop | `<\|im_end\|>`, `<\|im_start\|>` |
| Defaults de muestreo | temperature=0.8, top_p=0.95 |
| Tamano del repositorio | 48,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Phi4ForCausalLMV, tambien etiquetada como phi4-siglip, que acopla un codificador visual SigLIP a un decoder causal tipo transformer. El repositorio GGUF distribuye el proyector multimodal (mmproj) de forma separada, lo que permite cargar la vision en llama.cpp con el flag correspondiente. La ventana de contexto declarada es de 32.768 tokens, suficiente para prompts multimo­dales con varias imagenes o documentos largos.

La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset pivote ni si se aplico RLHF o DPO; estos datos corresponden al modelo base de Microsoft y no se reproducen en la informacion disponible. El autor si indica que el proceso de cuantizacion se calibro con un corpus denominado vlm_multimodal, con mezcla de sondas OCR/GUI/Chart, mas Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de maquetacion OCR, analisis de graficos, grounding por coordenadas y dialogo multimodal. La plantilla ChatML es "thinking-ready", lo que sugiere soporte de modo de razonamiento explicito mediante etiquetas think.

## Capacidades

- Generacion de texto multimodal: responde consultas sobre imagenes, diagramas, capturas de pantalla y documentos.
- OCR y extraccion de texto de imagenes (OCRBench reportado en 76 puntos).
- Analisis de graficos y tablas (ChartQA de 83,3).
- Razonamiento matematico sobre figuras (MathVista_MINI de 75,2 y MathVision_MINI de 36,2 en el modelo base).
- GUI grounding / computer-use: localizacion de elementos de interfaz mediante coordenadas (ScreenSpot_v2 de 88,2).
- Modo de razonamiento chain-of-thought activable y desactivable ("force thinking" / "force nothink"), con impacto medible en benchmarks.
- Conversacion multi-turno con plantilla ChatML.
- Despliegue en runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de endpoint compatible (tag endpoints_compatible).

## Casos de uso

- Automatizacion de escritorio y agentes de computer-use: el modelo puede devolver coordenadas de botones y campos a partir de una captura de pantalla, gracias a su rendimiento de 88,2 en ScreenSpot_v2. Se integraria en un bucle agente que observe pantalla, prediga accion y ejecute clic o tecleo.
- Digitalizacion y extraccion de documentos: con soporte OCR y ventana de 32.768 tokens, puede transcribir facturas, formularios o capturas de tablas y devolver JSON estructurado.
- Analisis de graficos financieros o cientificos: el score de 83,3 en ChartQA permite consultar series, tendencias y valores en figuras generadas por herramientas de BI.
- Tutoria matematica guiada por figuras: para resolver problemas de geometria o diagramas, el modo thinking activado eleva MathVerse_MINI de 44,9 a 53,1 en el modelo base.
- Atencion al cliente con soporte de adjuntos: el modelo puede razonar sobre capturas de error o imagenes enviadas por el usuario en conversaciones multi-turno con contexto largo.
- Evaluacion automatica de calidad visual en pipelines de CI: revisar capturas de regresion de interfaz, detectar diferencias de layout o leer valores en graficos de resultados.
- Asistente local offline para desarrolladores: distribucion via Ollama o LM Studio para consultar documentacion con capturas de pantalla sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base microsoft/Phi-4-reasoning-vision-15B (pre-cuantizacion). Se comparan con Kimi-VL-A3B-Instruct, gemma-3-12b-it y Qwen3-VL en variantes 8B y 32B, tanto en configuracion instruct como thinking:

| Benchmark | Phi-4-reasoning-vision-15B | Phi-4 force nothink | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K |
|---|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,7 | 84,6 | 80,4 | 83,0 |
| ChartQA_TEST | 83,3 | 76,5 | 87,0 | 39,0 | 83,2 |
| HallusionBench | 64,4 | 63,1 | 65,2 | 65,3 | 74,1 |
| MathVerse_MINI | 44,9 | 43,8 | 41,7 | 29,8 | 57,4 |
| MathVision_MINI | 36,2 | 34,2 | 28,3 | 31,9 | 50,0 |
| MathVista_MINI | 75,2 | 68,7 | 67,1 | 57,4 | 76,4 |
| MMMU_VAL | 54,3 | 52,0 | 52,0 | 50,0 | 64,6 |
| MMStar | 64,5 | 63,3 | 60,0 | 59,4 | 69,9 |
| OCRBench | 76,0 | 75,6 | 86,5 | 75,3 | 90,0 |
| ScreenSpot_v2 | 88,2 | 88,3 | 89,8 | 3,5 | 91,5 |

Comparativa del modo thinking forzado frente a modelos thinking (extracto):

| Benchmark | Phi-4 - force thinking | Kimi-VL-A3B-Thinking | Qwen3-VL-8B-Thinking-40K |
|---|---:|---:|---:|
| AI2D_TEST | 79,7 | 81,2 | 83,9 |
| ChartQA_TEST | 82,9 | 73,3 | 78,6 |
| MathVerse_MINI | 53,1 | 61,0 | 73,3 |
| MathVista_MINI | 74,1 | 78,6 | 79,5 |
| MMMU_VAL | 55,0 | 60,2 | 65,3 |
| OCRBench | 73,7 | 79,9 | 82,0 |
| ScreenSpot_v2 | 88,1 | 81,8 | 92,7 |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas en la informacion disponible; los valores son del modelo base a precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia (15,12B parametros): aproximadamente 16-18 GB con Q8_0, 12-14 GB con Q6_K, 10-12 GB con Q5_K_M y 9-10 GB con Q4_K_M, sumando overhead de contexto (32K tokens) y proyector mmproj.
- Gama profesional recomendada: A100 40GB, H100 80GB, L40S o RTX A6000 para maxima precision y contexto completo.
- Gama de consumo: cabe en RTX 4090 (24 GB) con cualquier cuantizacion; en RTX 4080 (16 GB) con Q5_K_M o Q4_K_M; en GPUs de 12 GB solo con Q4_K_M y contexto reducido.
- Ejecucion en CPU y memoria unificada: llama.cpp permite offload parcial en Apple Silicon con 24-32 GB de memoria unificada.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio indica compatibilidad con endpoints; no menciona vLLM ni TGI para el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU_VAL | OCRBench | ScreenSpot_v2 | Licencia | Formato local |
|---|---|---:|---:|---:|---:|---|---|
| Phi-4-reasoning-vision-15B (este) | 15,12B | 32K | 54,3 | 76,0 | 88,2 | MIT | GGUF (este repo) |
| Kimi-VL-A3B-Instruct | MoE, 3B activos aprox. | no disponible | 52,0 | 86,5 | 89,8 | no disponible | no disponible |
| gemma-3-12b-it | 12B | no disponible | 50,0 | 75,3 | 3,5 | no disponible | no disponible |
| Qwen3-VL-8B-Instruct-32K | 8B | 32K | 64,6 | 90,0 | 91,5 | no disponible | no disponible |

El modelo de este repositorio destaca en ChartQA y MathVista frente a los modelos instruct comparados, pero queda por detras de Qwen3-VL-8B en MMMU, OCRBench y grounding. Su ventaja practica es la licencia MIT y la disponibilidad de cuantizaciones GGUF listas para ejecucion local.

## Limitaciones y advertencias

- Idiomas: unicamente ingles; no hay evidencia de soporte multilingue en la model card.
- Contexto limitado a 32.768 tokens, inferior a los 40K que soportan algunas variantes de Qwen3-VL en las comparativas.
- Rendimiento inferior al estado del arte en OCRBench, MMMU y MathVerse frente a Qwen3-VL y Kimi-VL; ojo con tareas de lectura de texto en imagenes y razonamiento matematico complejo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo multimodal, puede inventar texto en imagenes ambiguas o coordenadas erroneas en grounding; se recomienda validacion en produccion.
- Cuantizacion: los benchmarks publicados corresponden al modelo base en precision original, no a los GGUF; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas sensibles como OCR o grounding fino.
- Advertencia sobre cuantizacion de corpus: la calibracion declarada incluyo bartowski v5 y OpenHermes-2.5, lo que introduce mensajes mayoritariamente de dominio general; la precision en dominios muy especializados no esta verificada.
- Licencia MIT del modelo base: permite uso comercial sin restricciones, pero conviene verificar condiciones del codificador SigLIP y del tokenizador heredados en la distribucion.
- Repositorio publicado por un tercero (ggufvault) no oficial; verificar checksums antes de despliegue en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Modelo base original: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linea Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
