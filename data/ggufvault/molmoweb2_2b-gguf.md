# ggufvault/molmoweb2_2B-GGUF

## Resumen

molmoweb2_2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal allenai/molmoweb2_2B, publicado por ggufvault. Se trata de un modelo de 2,21 mil millones de parámetros (1.881.825.088 pesos según los metadatos del Hub) orientado a tareas de agente web, uso de ordenador y automatización de navegador, con entrada imagen-texto y salida de texto.

El modelo deriva de la línea Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration. Su relevancia actual radica en que permite ejecutar localmente un agente visual de navegación en hardware de consumo, gracias a las cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M generadas con llama.cpp, junto con el fichero mmproj necesario para el procesamiento de imagen.

La ficha corresponde a una redistribución cuantizada, no al modelo original: las figuras de rendimiento proceden de la model card de allenai/molmoweb2_2B y son de referencia previa a la cuantización. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformador multimodal imagen-texto) |
| Parametros totales | 2,21B (1.881.825.088 pesos en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para visión |

## Arquitectura y entrenamiento

El modelo base es allenai/molmoweb2_2B, construido sobre la línea Qwen/Qwen3.5-2B con la clase de arquitectura Qwen3_5ForConditionalGeneration. Es un modelo multimodal que acepta imagen y texto como entrada (pipeline image-text-to-text) y genera texto, con una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think), copiada del modelo original y lista para `--jinja`.

El entrenamiento del modelo base se realizó sobre los conjuntos allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding, e incluye varias etapas documentadas en su model card: Stage 1 SFT, Stage 2 SFT y RL. La cuantización de esta ficha se calibró con un corpus multimodal denominado `vlm_multimodal` (mezcla de pruebas OCR/GUI/gráficos, Bartowski v5 y teknium/OpenHermes-2.5), orientado a prompts de maquetación OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto a partir de instrucciones en inglés.
- Comprensión de imágenes: OCR, interpretación de maquetación, análisis de gráficos.
- Grounding visual con coordenadas, orientado a localizar elementos en capturas de pantalla.
- Automatización de navegador y agentes web (etiquetas web-agent, computer-use, browser-automation).
- Diálogo conversacional multimodal mediante plantilla ChatML.
- Soporte de modo de razonamiento mediante etiquetas think en la plantilla de chat.
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Automatización de navegador en local: el modelo puede recibir capturas de pantalla y decidir la siguiente acción (clic, escritura, navegación) sin depender de API externas, adecuado para entornos con requisitos de privacidad.
- Extracción de datos de interfaces: OCR y grounding de coordenadas permiten extraer campos de formularios o tablas en capturas de aplicaciones web.
- Análisis de gráficos y paneles: interpretación de gráficos y elementos visuales en informes para generar resúmenes textuales.
- Agentes de escritorio o computer-use: integración en flujos que requieren leer el estado de una pantalla y ejecutar acciones paso a paso.
- Asistentes de accesibilidad: descripción de contenido visual de una página o aplicación y guía de interacción para el usuario.
- Pruebas de regresión de interfaces: generación de pasos de interacción sobre capturas para validar flujos de usuario en pipelines de QA.
- Prototipado de agentes web en hardware de consumo: ejecución con cuantización Q4_K_M en GPU de gama media para experimentación y desarrollo.

## Benchmarks y rendimiento

Las cifras siguientes proceden de la model card de allenai/molmoweb2_2B y son de referencia previa a la cuantización. La model card de esta ficha no publica benchmarks propios de la versión GGUF.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (outcome) | Odysseys (rubric avg) |
|:--|:--|--:|--:|--:|--:|--:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 0,8 | 5,5 |
| Fara-7B | 7B | 73,5 | no disponible | 26,6 | 24,1 | no disponible |
| GUI-Owl-1.5 | 8B | 78,1 | no disponible | no disponible | no disponible | no disponible |
| Fara1.5-4B | 4B | 80,8 | 46,9 | 49,1 | 27,4 | 54,1 |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 47,3 | 74,4 |

| Modelo | WebTailBench-Refusals (tasa de rechazo) | SafeArena (puntuación normalizada) |
|:--|--:|--:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | no disponible |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | no disponible |
| MolmoWeb2-2B (RL) | 93,4 | no disponible |
| MolmoWeb2-4B (Stage 2 SFT) | 92,5 | 32,2 |
| MolmoWeb2-9B (RL) | 88,9 | 32,4 |
| MolmoWeb2-27B (RL) | 95,5 | 58,2 |
| Fara1.5-4B | 92,5 | 28,6 |
| Fara1.5-27B | 93,1 | 47,3 |

No se han publicado en esta ficha resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: para 2,21B parámetros, aproximadamente 2,5-3 GB en Q8_0, 2-2,5 GB en Q6_K, 1,8-2,2 GB en Q5_K_M y 1,5-2 GB en Q4_K_M, además del margen para el mmproj y la caché KV (valores estimados, no publicados en la model card).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones inferiores; A100 y H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas actuales desde 4 GB; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card no menciona vLLM ni TGI para esta versión GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebVoyager | Licencia | Disponibilidad |
|:--|:--|:--|--:|:--|:--|
| molmoweb2_2B-GGUF (esta ficha) | 2,21B | no disponible | no disponible en cuantizado (2B base: 29,7 en Qwen3.5-2B) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-2B | 2B | no disponible | 29,7 | no disponible en la información | no disponible en la información |
| Qwen3.5-4B | 4B | no disponible | 55,6 | no disponible en la información | no disponible en la información |
| Fara1.5-4B | 4B | no disponible | 80,8 | no disponible en la información | no disponible en la información |
| GLM-5.3-Flash | 320B | no disponible | 95,4 | no disponible en la información | no disponible en la información |

La comparativa debe leerse con cautela: los valores de Qwen3.5-2B, Qwen3.5-4B, Fara1.5-4B y GLM-5.3-Flash provienen de la tabla de la model card del modelo base y corresponden a evaluaciones con agentes y modelos auxiliares distintos (por ejemplo, Online-Mind2Web con o4-mini, GPT-6 Luna o GPT-6 Luna como evaluador), no a la inferencia directa de esta versión GGUF.

## Limitaciones y advertencias

- Idioma: solo inglés; el rendimiento en otros idiomas no está soportado oficialmente.
- La versión GGUF es una redistribución cuantizada de terceros (ggufvault); no se publican benchmarks del modelo cuantizado, por lo que puede existir degradación respecto al modelo base.
- Riesgo de alucinación en tareas de grounding y OCR no cuantificado en esta ficha.
- Sesgos del modelo base no documentados en la información disponible.
- Las capacidades de agente web y computer-use implican riesgo de acciones no deseadas si se le concede control real del navegador; requiere supervisión y límites.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia del modelo base allenai/molmoweb2_2B y de sus datasets (MolmoWebMix2) antes de producción.
- La longitud de contexto no está declarada en la información disponible.
- El repo ocupa 7,0 GB, por lo que la descarga completa de todas las cuantizaciones es pesada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Cuantizaciones i1: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Línea Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
