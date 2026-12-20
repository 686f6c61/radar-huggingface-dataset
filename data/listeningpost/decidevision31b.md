# listeningpost/decidevision31b

## Resumen

decidevision31b es un modelo multimodal de decisión tipada desarrollado por Listening Post, construido como un fine-tune de google/gemma-4-31B-it (Apache-2.0). Resuelve tareas de selección entre opciones sobre entradas imagen-texto (VQA, grounding, OCR, moderación, navegación web), devolviendo una decisión tipada con log-odds en lugar de texto libre. Con 31.273.088.876 parámetros en BF16 y un pipeline image-text-to-text, está pensado para evaluación reproducible mediante el kit decision-index.

Su relevancia actual radica en tres innovaciones técnicas: atención cross-image sin ceguera (ventana deslizante ampliada de 1.024 a 4.096 tokens en las 50 capas de atención local, más atención global bidireccional en las 10 capas globales), composición en espacio de pesos de adaptadores multimodales entrenados solo con datos verificados por humanos y programas, y una segunda pasada de inversión de orden de opciones activada por incertidumbre (umbral 0,65) sobre el ~7,5% de peticiones con menor confianza.

El modelo reporta un índice público Decision Index Vision 0.3 de 78,79 sobre 12.210 peticiones completas, con latencia mediana de 306,9 ms en una RTX PRO 6000 Blackwell (96 GB) y 63,0 GB de VRAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-31B-it), con 50 capas de atención local y 10 capas de atención global; adaptadores vision_tower + embed_vision + language_model |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sliding_window=4096 en capas locales; longitud total de contexto no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0 (etiqueta Hub: other) |
| Formato de pesos | safetensors (62,6 GB en el repo) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y aplica weight-space programming: combina adaptadores multimodales complementarios (vision_tower, embed_vision y language_model) directamente en pesos BF16 limpios. La innovación principal es Cross-Image Unblinded Attention con attention_mode="unblind_vis": las 50 capas de atención local amplían su ventana de 1.024 a 4.096 tokens tanto en entrenamiento como en inferencia, de modo que las primeras imágenes e instrucciones no se pierden en peticiones multi-imagen, y se habilita atención bidireccional entre todos los tokens visuales además de atención global prefijo-bidireccional en las 10 capas globales.

El entrenamiento se realizó estrictamente sobre corpus verificados por humanos y por programas, decontaminados mediante SHA-256 y dHash perceptual de 64 bits con umbral <= 6 frente a las 12.210 filas de Vision 0.3. En inferencia se aplica Uncertainty-Gated Option-Order Reversal (two_pass_thresh=0.65): reutiliza las características ya calculadas de la torre de visión para una segunda pasada rápida con el orden de opciones invertido y log-odds, solo en el ~7,5% de peticiones con menor confianza. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decisión multimodal tipada sobre pares imagen-texto: selección entre opciones con salida de log-odds.
- Razonamiento visual y espacial (CV-Bench, BLINK, RealWorldQA).
- Comprensión de gráficos y documentos (CharXiv, InfographicVQA).
- Extracción de información de documentos (KIE sobre CORD y FUNSD).
- Navegación y grounding de interfaz web (Mind2Web).
- Correspondencia imagen-texto y composición (Winoground).
- Moderación de contenido multimodal (Hateful Memes).
- Razonamiento multimodal de nivel universitario (MMMU-Pro visión).
- Atención multi-imagen sin pérdida de contexto temprano gracias a la ventana ampliada.
- Segunda pasada de verificación por incertidumbre con inversión de orden de opciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Evaluación reproducible de modelos de decisión visual: el kit oficial decision-index permite ejecutar la pipeline vision con engine lp_vision_engine:LPVisionEngine y reproducir el índice 78,79 sobre las 12.210 peticiones, útil para comparativas controladas entre checkpoints.
- Extracción de campos en documentos (KIE): con 95,54% de precisión bruta en CORD+FUNSD, el modelo puede clasificar y extraer pares clave-valor de facturas y formularios en pipelines de digitalización.
- Comprensión de infografías y gráficos: 98,77% en InfographicVQA y 88,53% en CharXiv lo hacen adecuado para responder preguntas sobre figuras técnicas y reportes visuales.
- Moderación de memes y contenido mixto: 80,96% en Hateful Memes permite integrarlo como clasificador de decisión en sistemas de revisión de contenido imagen-texto.
- Automatización de agentes web: 93,22% en Mind2Web sirve para seleccionar la siguiente acción o elemento de interfaz en tareas de navegación automatizada.
- Verificación de correspondencia imagen-texto: 94,25% en Winoground permite filtrar descripciones o emparejar imágenes con enunciados en catálogos y bases de datos.
- Razonamiento visual en entornos de baja latencia: con mediana de 306,9 ms en una RTX PRO 6000 Blackwell, es viable en servicios interactivos de decisión sobre imágenes.
- Peticiones multi-imagen: la ventana de 4.096 tokens en capas locales evita que instrucciones e imágenes iniciales se pierdan en comparaciones entre varias imágenes.

## Benchmarks y rendimiento

| Benchmark | Peticiones | Precision bruta | Skill corregido por azar |
|---|---:|---:|---:|
| CV-Bench | 2.038 | 87,14% | 78,79 |
| BLINK | 961 | 78,25% | 66,33 |
| RealWorldQA | 589 | 79,80% | 66,98 |
| CharXiv | 532 | 88,53% | 84,71 |
| InfographicVQA | 244 | 98,77% | 98,36 |
| Mind2Web | 973 | 93,22% | 90,96 |
| Winoground | 800 | 94,25% | 88,50 |
| KIE (CORD+FUNSD) | 2.465 | 95,54% | 92,65 |
| Moderation (Hateful Memes) | 1.213 | 80,96% | 61,91 |
| R-Bench-M | 665 | 61,20% | 53,44 |
| MMMU-Pro vision | 1.730 | 55,78% | 49,28 |
| Public Vision Index 0.3 | 12.210 | — | 78,79 (78,7937; 1-pass 78,46) |

Latencia medida en 1× NVIDIA RTX PRO 6000 Blackwell (96 GB), bs=1, 200 peticiones estratificadas proporcionalmente: mediana 306,9 ms, media 380,4 ms, p80 464,4 ms (todas por debajo de 1.000 ms). VRAM pico: 63,0 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 63,0 GB pico en BF16 según la medición del autor en RTX PRO 6000 Blackwell.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), validada por el autor; GPUs con menos de 63 GB de VRAM no están documentadas.
- Cabe en consumer GPU: no disponible; el peso del repo es de 62,6 GB y la VRAM pico reportada de 63,0 GB supera la de GPUs de consumo habituales.
- Opciones de despliegue: el autor documenta reproducción con el kit decision-index (pip install torch con índice cu128, hf download del checkpoint y decision-index vision pipeline con engine lp_vision_engine:LPVisionEngine). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: mediana 306,9 ms, media 380,4 ms, p80 464,4 ms a bs=1; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decidevision31b | 31,3B | sliding_window=4096 (contexto total no disponible) | Decision Index Vision 0.3: 78,79 | mitnc-1.0 | Hugging Face (listeningpost/decidevision31b) |
| google/gemma-4-31B-it | 31B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de decisión visual de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor declara entrenamiento con corpus verificados por humanos y programas, pero no detalla análisis de sesgo.
- Riesgo de alucinación: no cuantificado; el modelo emite decisiones tipadas con log-odds, pero no se reportan tasas de error fuera de los benchmarks publicados.
- Rendimiento más bajo en MMMU-Pro visión (55,78% bruto, 49,28 de skill) y R-Bench-M (61,20% bruto, 53,44 de skill), sensiblemente inferior al resto de tareas.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; la ventana de 4.096 tokens aplica a las capas locales y la longitud total de contexto no se especifica.
- Restricciones de licencia: licencia mitnc-1.0 (etiqueta Hub "other"); el autor la describe como commercial-safe y el modelo base es Apache-2.0, pero no se incluye el texto completo de la licencia en la información disponible, por lo que conviene revisar el archivo LICENSE antes de uso comercial.
- Requisitos de hardware elevados: 63,0 GB de VRAM pico en BF16 impiden el despliegue en GPUs de consumo sin cuantización, y no se publican pesos cuantizados.
- La segunda pasada de inversión de orden de opciones solo se activa en el ~7,5% de peticiones con menor confianza (umbral 0,65), por lo que el resto de decisiones se toman en una sola pasada.
- El modelo está orientado a decisión entre opciones; no se documentan capacidades de generación libre, tool calling ni agentes multi-paso.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/decidevision31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia (archivo LICENSE del repo): https://huggingface.co/listeningpost/decidevision31b/blob/main/LICENSE
- Kit de reproducción decision-index: no disponible como enlace directo en la información proporcionada (se menciona el comando `decision-index vision pipeline` en la model card)
- Paper, blog o demo adicionales: no disponible
