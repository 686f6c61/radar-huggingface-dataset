# ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF

## Resumen

Phi-4-reasoning-vision-15B-i1-GGUF es la cuantización GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo original es un modelo de lenguaje y visión (image-text-to-text) de 14.659.507.200 parámetros de pesos completos (15,12 mil millones según la model card), construido sobre la arquitectura Phi4ForCausalLMV (phi4-siglip) y con una ventana de contexto máxima de 32.768 tokens.

El modelo está diseñado para razonamiento multimodal con cadena de pensamiento, reconocimiento óptico de caracteres (OCR), análisis de gráficos y grounding de elementos de interfaz gráfica (GUI), lo que lo hace relevante para casos de computer-use y automatización de agentes. Esta publicación concreta ofrece cuantizaciones iMatrix IQ4_NL e IQ4_XS generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con archivos separados mmproj para el componente de visión.

La relevancia actual estriba en que permite ejecutar un modelo de razonamiento visual de ~15B en hardware de consumo con cuantización de 4 bits, manteniendo capacidades de grounding de GUI (88,2 en ScreenSpot-V2) y OCR (76 en OCRBench) que en modelos de su tamaño son competitivas frente a alternativas como Gemma-3-12B o Kimi-VL-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip) |
| Parametros totales | 14.659.507.200 (15,12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix; Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / mmproj) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Phi4ForCausalLMV, una variante multimodal del transformer Phi-4 que incorpora un codificador visual tipo SigLIP (de ahí la etiqueta phi4-siglip). El modelo combina el procesamiento de texto e imagen en un único flujo de árbol de decisión autoregresivo con plantilla ChatML y soporte de modo de razonamiento (etiquetas think). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo original; la información proporcionada solo menciona el linaje upstream (microsoft/Phi-4-reasoning) y la plantilla de chat de 2.619 caracteres.

Esta publicación GGUF no reentrena el modelo, sino que lo cuantiza con iMatrix ponderado (perfil kaggle_27b_q8) usando un corpus de calibración denominado vlm_multimodal, compuesto por sondas de OCR/GUI/gráficos, Bartowski v5 y teknium/OpenHermes-2.5. El purpose declarado de la calibración es preservar la calidad en prompts de layout OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. El repo incluye el archivo mmproj necesario para el codificador visual.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- Razonamiento con cadena de pensamiento, activable o desactivable (modo thinking y force nothink).
- Reconocimiento óptico de caracteres (OCR) y comprensión de layout de documentos.
- Análisis de gráficos (ChartQA) y razonamiento matemático sobre imágenes.
- Grounding de GUI (ScreenSpot-V2): detección de coordenadas de elementos de interfaz para computer-use.
- Comprensión de imagen general (AI2D, MMMU, MMStar).
- Conversación multi-turno mediante plantilla ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte para tool calling y function calling: no disponible en la información; no se menciona explícitamente.

## Casos de uso

- Automatización de agentes de computer-use: el modelo puntúa 88,2 en ScreenSpot-V2, lo que permite localizar botones, campos de texto y menús por coordenadas en pantallas reales para automatizar flujos de escritorio o web.
- Procesamiento de documentos con OCR: con 76 en OCRBench, el modelo puede extraer texto y estructura de facturas, formularios y capturas de pantalla, sirviendo como extractor local en pipelines de digitalización.
- Análisis de gráficos empresariales: con 83,3 en ChartQA, el modelo puede responder preguntas sobre gráficos de barras, líneas o tablas en informes para asistir a equipos de análisis sin depender de APIs externas.
- Asistente de matemáticas visuales: con 75,2 en MathVista, puede resolver problemas matemáticos presentados en imágenes (diagramas geométricos, ecuaciones), útil en plataformas educativas.
- Verificación visual de QA en CI: el modelo puede comparar capturas de pantalla de aplicaciones antes y después de un despliegue para detectar regresiones visuales en pipelines de CI/CD.
- Chat multimodal local en escritorio: con cuantización IQ4 en 4 bits, cabe en GPUs de consumo y puede integrarse en LM Studio u Ollama para preguntas sobre imágenes en entornos con requisitos de privacidad.
- Extracción de información de interfaces para documentos: a partir de capturas de aplicaciones, el modelo puede describir el contenido y producir documentación técnica de una UI.

## Benchmarks y rendimiento

En la model card figuran los resultados del modelo base (no cuantizado) copiados de microsoft/Phi-4-reasoning-vision-15B:

| Benchmark | Phi-4-reasoning-vision-15B | force nothink | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K |
|---|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,7 | 84,6 | 80,4 | 83 |
| ChartQA_TEST | 83,3 | 76,5 | 87 | 39 | 83,2 |
| HallusionBench | 64,4 | 63,1 | 65,2 | 65,3 | 74,1 |
| MathVerse_MINI | 44,9 | 43,8 | 41,7 | 29,8 | 57,4 |
| MathVision_MINI | 36,2 | 34,2 | 28,3 | 31,9 | 50 |
| MathVista_MINI | 75,2 | 68,7 | 67,1 | 57,4 | 76,4 |
| MMMU_VAL | 54,3 | 52 | 52 | 50 | 64,6 |
| MMStar | 64,5 | 63,3 | 60 | 59,4 | 69,9 |
| OCRBench | 76 | 75,6 | 86,5 | 75,3 | 90 |
| ScreenSpot_v2 | 88,2 | 88,3 | 89,8 | 3,5 | 91,5 |

| Benchmark | Phi-4-reasoning-vision-15B | force thinking | Kimi-VL-A3B-Thinking | gemma3-12b-it | Qwen3-VL-8B-Thinking-40K |
|---|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 79,7 | 81,2 | 80,4 | 83,9 |
| ChartQA_TEST | 83,3 | 82,9 | 73,3 | 39 | 78,6 |
| HallusionBench | 64,4 | 63,9 | 70,6 | 65,3 | 73 |
| MathVerse_MINI | 44,9 | 53,1 | 61 | 29,8 | 73,3 |
| MathVision_MINI | 36,2 | 36,2 | 50,3 | 31,9 | 50,7 |
| MathVista_MINI | 75,2 | 74,1 | 78,6 | 57,4 | 79,5 |
| MMMU_VAL | 54,3 | 55 | 60,2 | 50 | 65,3 |
| MMStar | 64,5 | 63,9 | 69,6 | 59,4 | 72,3 |
| OCRBench | 76 | 73,7 | 79,9 | 75,3 | 82 |
| ScreenSpot_v2 | 88,2 | 88,1 | 81,8 | 3,5 | 92,7 |

No se han publicado resultados de benchmarks para la versión cuantizada i1-GGUF en la información disponible; los anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- El repo ocupa 17,7 GB, lo que incluye los archivos GGUF IQ4_NL e IQ4_XS más el mmproj para visión.
- VRAM estimada para inferencia: aproximadamente 9-11 GB para IQ4_NL/IQ4_XS del modelo de ~15B con overhead de contexto; el mmproj añade varios cientos de MB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) para cuantizaciones de 4 bits con contexto amplio; A100/H100 para despliegue en servidor con lotes y contexto completo de 32K.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantización IQ4 (posible en 12 GB con contexto reducido).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado (base) |
|---|---|---|---|---|
| Phi-4-reasoning-vision-15B | 15,12B | 32.768 | MIT | ScreenSpot-V2 88,2; OCRBench 76; ChartQA 83,3 |
| Gemma-3-12B-it | 12B | no disponible | no disponible | ScreenSpot-V2 3,5; ChartQA 39; OCRBench 75,3 |
| Kimi-VL-A3B-Instruct | ~A3B | no disponible | no disponible | OCRBench 86,5; ChartQA 87; ScreenSpot-V2 89,8 |
| Qwen3-VL-8B-Instruct-32K | 8B | 32K | no disponible | MMMU 64,6; OCRBench 90; ScreenSpot-V2 91,5 |

El modelo se sitúa por delante de Gemma-3-12B en grounding de GUI y gráficos, por detrás de Kimi-VL y Qwen3-VL en OCR y MMMU, y con una ventaja clara en licencia MIT frente a alternativas si sus licencias no fuesen permisivas para uso comercial. La versión cuantizada permite ejecución local, mientras que muchos de los modelos comparables no tienen GGUF oficiales de este tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse en inglés y probablemente con datos web, es esperable sesgo hacia contenidos en inglés y hacia distribuciones de entrenamiento típicas.
- Riesgo de alucinación: presente en tareas de razonamiento visual y matemáticas, con caída notable en MathVision_MINI (36,2 en modo normal) y MathVerse_MINI (44,9).
- Limitaciones de contexto o idioma: solo inglés (en); ventana de 32.768 tokens, reducida frente a modelos con 128K+ en tareas de múltiples imágenes.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero es responsabilidad del usuario verificar las licencias de los datasets de calibración y del modelo base.
- Caveats de producción: la cuantización IQ4 puede degradar ligeramente la precisión respecto al modelo base; los benchmarks publicados son del modelo base sin cuantizar, no de esta versión. Requiere el archivo mmproj para visión y no está verificado un soporte completo de tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linaje upstream: https://huggingface.co/microsoft/Phi-4-reasoning
- Versión de cuantizaciones K-Quants: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
