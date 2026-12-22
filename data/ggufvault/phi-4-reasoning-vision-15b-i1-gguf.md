# ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF

## Resumen

Phi-4-reasoning-vision-15B-i1-GGUF es una versión cuantizada en formato GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario ggufvault. El modelo original es un vision-language model de 15.120 millones de parámetros (14.659.507.200 pesos según los metadatos del Hub) con arquitectura Phi4ForCausalLMV (denominada phi4-siglip), ventana de contexto de 32.768 tokens y licencia MIT.

Esta edición i1-GGUF emplea cuantización con iMatrix ponderada mediante llama.cpp, con perfiles IQ4_NL e IQ4_XS, e incluye el fichero mmproj necesario para el procesamiento de imagen. El objetivo es permitir el despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gran formato.

Su relevancia radica en que combina razonamiento multimodal (chain-of-thought sobre imágenes), OCR, análisis de gráficas y grounding de interfaces gráficas (ScreenSpot-V2 de 88,2) en un paquete de 15B parámetros ejecutable en hardware de consumo, algo poco habitual en modelos con estas capacidades de visión y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), transformer multimodal vision-language |
| Parametros totales | 15,12B (14.659.507.200 pesos según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (GGUF con iMatrix ponderada) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para visión |
| Modelo base | microsoft/Phi-4-reasoning-vision-15B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), embebida en el GGUF |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de generacion | temperature=0.8, top_p=0.95 |
| Tamano del repo | 17,7 GB |
| Corpus de calibracion | vlm_multimodal (VLM OCR/GUI/Chart Probes + Bartowski v5 + teknium/OpenHermes-2.5) |
| Parametros de calibracion | --chunks 40, --chunk 512 (~20.480 tokens) |

## Arquitectura y entrenamiento

La arquitectura es Phi4ForCausalLMV, también referenciada como phi4-siglip, un transformer multimodal que combina un codificador visual SigLIP con un backbone de lenguaje de la familia Phi-4. El modelo acepta entradas image-text-to-text, es decir, imágenes junto con texto, y produce respuestas textuales con capacidad de razonamiento explícito (thinking mode).

El modelo original fue desarrollado por Microsoft sobre la línea Phi-4-reasoning, e incorpora entrenamiento orientado a razonamiento multimodal con cadenas de pensamiento. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento ni la composición exacta del dataset original, por lo que esos datos deben consultarse en la ficha del modelo base. La cuantización i1-GGUF se realizó con llama.cpp usando iMatrix ponderada y un corpus de calibración específico para visión (OCR, gráficas, grounding de GUI y diálogo multimodal), con protección de tensores mediante el perfil kaggle_27b_q8.

Una innovación destacable es la preservación del fichero mmproj, que permite mantener el codificador visual operativo en el pipeline de llama.cpp, algo imprescindible para que las cuantizaciones GGUF de un VLM no pierdan la capacidad de procesar imágenes.

## Capacidades

- Generación de texto multimodal: responde a prompts que combinan imagen y texto.
- Razonamiento visual con chain-of-thought: soporta modo thinking (etiquetas think) para tareas de matemáticas y análisis visual complejo.
- OCR y comprensión de documentos: lectura de texto en imágenes, layout de documentos.
- Análisis de gráficas y charts: interpretación de gráficos y tablas.
- GUI grounding y computer-use: localización de elementos de interfaz (ScreenSpot-V2 de 88,2), útil para agentes que operan interfaces.
- Razonamiento matemático visual: MathVista, MathVerse, MathVision.
- Soporte de conversación multi-turno con plantilla ChatML.
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente para inglés.
- Compatible con endpoints y runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos enviadas por el usuario y responder en conversaciones multi-turno con hasta 32K tokens de contexto, útil para soporte técnico que requiere interpretar imágenes.
- Agentes de computer-use y automatización de escritorio: gracias a su capacidad de GUI grounding (ScreenSpot-V2 de 88,2), puede localizar botones y elementos de interfaz para pipelines de automatización de tareas sobre aplicaciones.
- Procesamiento de documentos con OCR: extracción de texto y estructura de facturas, formularios o documentos escaneados en flujos de digitalización, aprovechando OCRBench de 76.
- Análisis de gráficas en informes: interpretación de charts y tablas en dashboards o reportes para generar resúmenes automáticos, con ChartQA de 83,3.
- Tutoría y resolución de problemas matemáticos visuales: el modo thinking permite resolver ejercicios con diagramas o figuras, con MathVista de 75,2.
- Despliegue local en estaciones de trabajo sin GPU de datacenter: al estar cuantizado en IQ4_NL/IQ4_XS, puede ejecutarse en equipos con GPU de consumo mediante llama.cpp u Ollama, facilitando prototipos de visión por computador sin coste de API.
- Evaluación de calidad de imágenes y control visual en pipelines de CI: integración en herramientas que verifican capturas de pantalla de aplicaciones o resultados de renderizado.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base microsoft/Phi-4-reasoning-vision-15B antes de la cuantización, según la información proporcionada en la model card del repositorio cuantizado.

| Benchmark | Phi-4-reasoning-vision-15B | Phi-4-reasoning-vision-15B (force nothink) | Phi-4-reasoning-vision-15B (force thinking) |
|---|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,7 | 79,7 |
| ChartQA_TEST | 83,3 | 76,5 | 82,9 |
| HallusionBench | 64,4 | 63,1 | 63,9 |
| MathVerse_MINI | 44,9 | 43,8 | 53,1 |
| MathVision_MINI | 36,2 | 34,2 | 36,2 |
| MathVista_MINI | 75,2 | 68,7 | 74,1 |
| MMMU_VAL | 54,3 | 52,0 | 55,0 |
| MMStar | 64,5 | 63,3 | 63,9 |
| OCRBench | 76,0 | 75,6 | 73,7 |
| ScreenSpot_v2 | 88,2 | 88,3 | 88,1 |

Comparación con modelos similares (datos del modelo base, extraídos de la model card):

| Benchmark | Phi-4-reasoning-vision-15B | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K | Qwen3-VL-32B-Instruct-32K |
|---|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,6 | 80,4 | 83,0 | 85,0 |
| ChartQA_TEST | 83,3 | 87,0 | 39,0 | 83,2 | 84,0 |
| HallusionBench | 64,4 | 65,2 | 65,3 | 74,1 | 74,9 |
| MathVista_MINI | 75,2 | 67,1 | 57,4 | 76,4 | 81,8 |
| MMMU_VAL | 54,3 | 52,0 | 50,0 | 64,6 | 70,6 |
| MMStar | 64,5 | 60,0 | 59,4 | 69,9 | 74,3 |
| OCRBench | 76,0 | 86,5 | 75,3 | 90,0 | 88,5 |
| ScreenSpot_v2 | 88,2 | 89,8 | 3,5 | 91,5 | 93,9 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_NL/IQ4_XS en la información disponible; los valores anteriores son la referencia del modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_NL/IQ4_XS sobre 15,12B parámetros, el peso del modelo ronda los 8-9 GB; sumando el mmproj y la caché KV para 32K de contexto, se recomienda un mínimo de 12-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti Super (16 GB) para contexto completo; para contextos reducidos puede funcionar en GPUs de 12 GB. En datacenter, A100/H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con cuantización IQ4_XS; en 12 GB con contexto recortado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota: el repositorio pesa 17,7 GB, lo que incluye múltiples ficheros de cuantización; cada descarga individual será menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Phi-4-reasoning-vision-15B (i1-GGUF) | 15,12B | 32K | MIT | GGUF en HF (este repo) | Razonamiento multimodal, OCR, GUI grounding |
| Kimi-VL-A3B-Instruct | no disponible (MoE A3B) | no disponible | no disponible | HF | Mejor OCRBench (86,5) y ScreenSpot (89,8), peor MathVista (67,1) |
| gemma-3-12b-it | 12B | no disponible | no disponible | HF | Mucho peor en ChartQA (39,0) y ScreenSpot (3,5); mejor en HallusionBench (65,3) |
| Qwen3-VL-8B-Instruct-32K | 8B | 32K | no disponible | HF | Mejor en MMMU (64,6), MMStar (69,9) y OCRBench (90,0); peor en ScreenSpot (91,5 es mejor, revisar) |
| Qwen3-VL-32B-Instruct-32K | 32B | 32K | no disponible | HF | Mejor en casi todos los benchmarks, pero 2x parámetros |

En resumen, Phi-4-reasoning-vision-15B destaca en ChartQA (83,3) y mantiene un ScreenSpot_v2 competitivo (88,2) con solo 15B parámetros, mientras que los Qwen3-VL de 32B superan en MMMU y MMStar a costa de duplicar el tamaño.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan análisis de sesgos en la información disponible; como todo VLM entrenado con datos web, puede heredar sesgos de género, raza o cultura.
- Alucinación: como modelo generativo multimodal, puede producir descripciones inexactas de imágenes, especialmente en OCR de baja resolución o gráficas ambiguas.
- Cuantización: los benchmarks reportados son del modelo base sin cuantizar; la cuantización IQ4_NL/IQ4_XS puede degradar ligeramente la precisión, especialmente en tareas de OCR y grounding fino.
- Contexto: 32K tokens es suficiente para muchas tareas, pero inferior a modelos con 128K o más; además, el coste de atención crece con el contexto.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Phi-4-reasoning-vision-15B, ya que la licencia del cuantizado no sustituye a la del original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad; se recomienda verificar la integridad de los ficheros antes de usarlo en producción.
- Dependencia de mmproj: para usar la capacidad de visión es imprescindible cargar el fichero mmproj junto al GGUF; sin él, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Línea Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración: https://huggingface.co/datasets/ggufvault/brand-assets (referenciado en la model card)
