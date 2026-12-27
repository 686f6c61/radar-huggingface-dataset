# ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, un modelo de 4,66B de parametros derivado de Qwen/Qwen3.5-4B mediante una fusion ("merge") de dieciseis dominios especializados. Lo publica el usuario ggufvault en Hugging Face y esta pensado para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve tareas de imagen-texto a texto (pipeline image-text-to-text) con especial enfasis en OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal, segun la mezcla de calibracion declarada. Su base arquitectonica es Qwen3_5ForConditionalGeneration y ofrece plantilla de chat ChatML compatible con modo de razonamiento ("thinking-ready") y con llamadas a herramientas.

Es relevante ahora porque permite desplegar un VLM de tamano contenido (4,66B) en hardware de consumo con cuantizaciones estaticas K-quant (Q6_K, Q5_K_M, Q4_K_M), manteniendo mejoras notables frente al modelo base en benchmarks de razonamiento y vision reportadas por el autor del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 4.326.350.848 en metadatos del Hub; la model card declara 4,66B |
| Parametros activos | No aplica: no se indica que sea MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Estaticas K-quant: Q6_K, Q5_K_M, Q4_K_M (con mmproj); variantes iQuant/imatriz en repositorio separado i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | other |
| Formato de pesos | GGUF (con archivo mmproj para vision); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto y genera texto, con un proyector multimodal (mmproj) necesario para la parte de vision en GGUF. El checkpoint es el resultado de una fusion de dieciseis dominios a partir de Qwen/Qwen3.5-4B, orientada a combinar capacidades generales de LLM y MLLM con dominios verticales (medicina, comercio electronico, analisis espacial, OCR, matematicas y codigo).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion, realizada por ggufvault, emplea metodos estaticos de llama.cpp con una mezcla de calibracion llamada "vlm_multimodal" (VLM Vision / OCR / GUI Calibration Mix), compuesta por sondas de OCR/GUI/graficos VLM, Bartowski v5 y teknium/OpenHermes-2.5, con el proposito de optimizar OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. La plantilla de chat ChatML (Qwen / Thinking-Ready) se copia del modelo base y es compatible con `--jinja`; el texto de la model card queda truncado antes de completar la plantilla Jinja.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Comprension de imagenes: pipeline image-text-to-text con soporte de vision mediante mmproj.
- OCR y analisis de documentos, graficos y capturas de interfaz grafica (GUI), segun la mezcla de calibracion.
- Grounding de coordenadas (referencias espaciales sobre imagenes).
- Razonamiento en modo "thinking" (plantilla ChatML compatible con etiquetas think).
- Matematicas y codigo, con mejoras reportadas en MATH-500 y LiveCodeBench frente al base.
- Soporte de llamadas a herramientas (tool calling / function calling) mediante bloques `<tool_call>` en el prompt.
- Dialogo multimodal y multi-turno con rol de sistema.
- Contadores internos de imagenes y videos en la plantilla Jinja (render_content con image_count y video_count).

## Casos de uso

- Digitalizacion de documentos con OCR: el modelo puede extraer texto y estructura de facturas, formularios o scans, aprovechando la calibracion especifica en OCR y layout para reducir errores en produccion.
- Analisis de graficos e informes: interpretar graficos de barras, lineas o tablas incrustadas en imagenes y generar resumenes textuales o valores numericos, un caso cubierto por la mezcla de calibracion de chart probes.
- Automatizacion de interfaces (GUI grounding): localizar elementos en capturas de pantalla y devolver coordenadas utiles para agentes de automatizacion RPA o testing visual.
- Asistente multimodal local para escritorio: integrado en Ollama o LM Studio, permite consultas sobre imagenes y documentos sin enviar datos a la nube, con cuantizaciones Q4_K_M aptas para GPU de consumo.
- Atencion al cliente con imagenes: el modelo acepta mensajes de sistema y conversaciones multi-turno, por lo que puede gestionar tickets que incluyan capturas o fotos del producto, siempre que el contexto disponible sea suficiente (no se especifica la ventana).
- Analisis de imagen medica o de dominio vertical: los benchmarks reportados (VQA-RAD, MedMCQA) indican cierta capacidad en dominios especializados, util para triaje o asistencia documental con supervision humana.
- Generacion de codigo asistida por capturas: a partir de una imagen de interfaz o diagrama, describir o proponer codigo, aprovechando las mejoras en LiveCodeBench y MATH-500.

## Benchmarks y rendimiento

Resultados reportados por el autor del modelo base (cifras previas a la cuantizacion, copiadas de inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1):

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Promedio comun (7 benchmarks) | 67,04 | 73,92 | +6,88 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| MATH-500 (16K thinking) | 50,40 | 79,00 | +28,60 |
| LiveCodeBench (16K thinking) | 28,00 | 30,86 | +2,86 |
| Promedio especialista (15 benchmarks) | 58,53 | 67,03 | +8,50 |

No se han publicado en la informacion disponible resultados de benchmarks medidos directamente sobre los archivos GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada: para ~4,3-4,66B parametros en Q4_K_M cabe en torno a 3-4 GB de VRAM (mas el proyector mmproj); Q5_K_M alrededor de 3,5-4,5 GB; Q6_K alrededor de 4-5 GB. Estimacion orientativa segun el tamano de pesos, no confirmada en la model card.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090 o superiores para mayor margen de contexto y KV cache; A10G, L4, A100 y H100 para despliegues de servidor.
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB o mas para Q4_K_M y 8 GB o mas para Q6_K, asumiendo contexto moderado y sin otros procesos consumiendo VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor compatible con endpoints (el repo incluye el tag endpoints_compatible); con `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponible; no se proporcionan mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (GGUF de ggufvault) | ~4,3B (declarado 4,66B) | No disponible | MMMU 56,33; MMLU 83,02; GSM8K 94,01 (modelo base) | other | Hugging Face, GGUF (Q6_K, Q5_K_M, Q4_K_M) y i1-GGUF |
| Qwen/Qwen3.5-4B | ~4B (linea ascendente) | No disponible | Inferior en los benchmarks reportados frente al merge | No disponible | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4,3-4,66B | No disponible | Mismo rendimiento pre-cuantizacion que este GGUF | other | Hugging Face (pesos originales) |
| Otros VLM de tamano 4B (p. ej. variantes Qwen-VL de 4B) | ~4B | No disponible | No disponible en la informacion | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria en contexto o throughput.

## Limitaciones y advertencias

- Riesgo de alucinacion: como VLM de 4B, puede inventar texto en OCR o describir elementos inexistentes en imagenes; se recomienda validacion en tareas criticas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Idiomas: la model card declara soporte de ingles, chino y multilingue, pero no se detalla cobertura ni calidad para espanol u otros idiomas; el rendimiento fuera de en/zh no esta garantizado.
- Contexto: la longitud de contexto no se especifica; benchmarks como MATH-500 y LiveCodeBench se evaluan a 16K en modo thinking, pero no confirman el limite real de la ventana.
- Licencia "other": no es una licencia estandar; antes de uso comercial hay que consultar los terminos del modelo base (inclusionAI y, en ultima instancia, Qwen/Qwen3.5-4B) para verificar compatibilidad y atribucion.
- Cuantizacion: las cuantizaciones K-quant introducen perdida de precision respecto a los pesos originales; el impacto exacto en OCR y grounding no esta medido en la informacion disponible.
- Archivo mmproj: la parte de vision requiere cargar el proyector mmproj; algunos runtimes (llama.cpp, Ollama, LM Studio) deben configurarse para ello.
- La plantilla Jinja embebida aparece truncada en la model card; conviene verificar su integridad en el archivo GGUF (campo tokenizer.chat_template).
- Compatibilidad de plantilla: los bloques `<tool_call>` exigen un parser de tool calling en el runtime; sin el, las llamadas a herramientas pueden no ejecutarse correctamente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Linea ascendente Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante i1-GGUF (iQuant con imatrix): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
