# laolida-w/GAR-v2-4B

## Resumen

GAR-v2-4B es un modelo multimodal de tipo image-text-to-text desarrollado por el autor laolida-w (repositorio asociado a MSALab-PKU) y presentado en el trabajo *Grasp Any Region v2: Generalist Multimodal Region Experts at Scale*. El modelo está especializado en comprensión de regiones: recibe una imagen junto con máscaras binarias que delimitan áreas concretas y genera descripciones o respuestas de preguntas centradas en esas regiones. Resuelve el problema del razonamiento visual localizado, donde un modelo generalista tiende a describir la imagen completa en lugar de la zona de interés.

Técnicamente se construye sobre el backbone Qwen3.5-4B, al que se añaden un módulo de embedding de máscaras como prompt y un mecanismo de replay de características alineadas a regiones de interés (RoI) con rejilla de 16×16. Cuenta con 4.540.230.144 parámetros totales (unos 4,54 mil millones) en pesos safetensors y un repositorio de 9,1 GB. Se distribuye con licencia Apache 2.0, lo que permite uso comercial.

Su relevancia actual radica en que aborda una tarea poco cubierta por los modelos multimodales convencionales (region grounding y captioning a nivel de máscara) con un tamaño contenido que puede desplegarse en hardware moderado. No obstante, la model card reporta una caída de 20,2 puntos en el promedio de 11 benchmarks generales respecto al modelo base, lo que indica un intercambio claro entre especialización en regiones y capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-4B, con mask prompt embedding y replay de características RoI-aligned 16×16 |
| Parametros totales | 4.540.230.144 (~4,54 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código propio de runtime, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text. Sobre esa base, GAR-v2-4B incorpora dos componentes propios: un módulo de embedding de máscaras que codifica las regiones binarias de entrada como tokens de prompt, y un mecanismo de replay de características alineadas a RoI con resolución de rejilla 16×16, que inyecta en el modelo representaciones espaciales de la región seleccionada. El resultado es un modelo que condiciona su generación a la máscara proporcionada, en lugar de a la imagen completa.

El paquete incluye su propio runtime (`gar_runtime: gar_model.GARModel`), cargado mediante la clase `GARHF` o el plugin `vllm_gar_qwen35`, y no es compatible con `AutoModel` genérico. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación como decodificación especulativa o atención lineal más allá del mecanismo de RoI replay.

## Capacidades

- Comprensión de regiones visuales: recibe una imagen y una o varias máscaras binarias y responde sobre la zona delimitada.
- Descripción detallada de regiones (region captioning, evaluado en GAR-Cap).
- Respuesta a preguntas visuales localizadas (GAR-VQA).
- Razonamiento visual de tipo conversacional multi-turno (pipeline image-text-to-text).
- Soporte de prompts con marcadores de región (por ejemplo, `<Prompt0>`) que referencian máscaras concretas.
- Capacidad multimodal de imagen y texto; no se documentan capacidades de audio ni de vídeo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no documentado.

## Casos de uso

- Anotación asistida de datasets de visión: dado un conjunto de imágenes con máscaras de segmentación, el modelo genera descripciones textuales de cada región para construir pares imagen-máscara-texto en pipelines de etiquetado.
- Inspección industrial y control de calidad: se delimita con una máscara el componente a revisar y el modelo describe su estado o responde preguntas sobre defectos visibles en esa área concreta.
- Análisis de imágenes médicas o científicas: con máscaras sobre lesiones o estructuras delimitadas, el modelo puede generar descripciones textuales de la región seleccionada para apoyar la revisión por parte de especialistas.
- Accesibilidad y descripción selectiva: en aplicaciones de lectura de imágenes, el usuario selecciona una zona y el modelo describe solo esa región, evitando descripciones genéricas de toda la escena.
- Comercio electrónico y catálogos: con máscaras sobre productos o partes de productos, generar fichas descriptivas centradas en el artículo delimitado dentro de una imagen con varios objetos.
- Robótica y agentes visuales: integrado como módulo de percepción que responde preguntas sobre regiones concretas del campo de visión, útil en tareas de manipulación guiada por instrucciones.
- Documentos y capturas de pantalla: delimitar un área de un formulario o interfaz y extraer una descripción o respuesta sobre ese fragmento concreto.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Benchmark | Resultado |
|---|---|
| GAR-VQA | 71,9 |
| GAR-Cap | 75,0 |
| DLC-Bench | 68,3 |
| ParaDLC | 57,6 |
| Ferret-Bench | 45,4 |
| MDVP Macro | 114,7 |
| Promedio 11 benchmarks generales (Δ respecto al base) | 59,9 (−20,2) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas numéricas directas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente bf16/fp16 dado el tamaño de 9,1 GB en safetensors): en torno a 9-10 GB solo para pesos, más memoria para activaciones y el procesamiento de imágenes y máscaras; se recomienda al menos 16 GB de VRAM para un margen cómodo.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y tarjetas con 16 GB o más, siempre que se use el runtime propio del paquete.
- Opciones de despliegue: el paquete incluye `inference/hf_inference.py` (cliente autónomo sin vLLM) y un plugin `vllm_gar_qwen35` para servir con vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI, y el modelo no es compatible con `AutoModel` genérico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAR-v2-4B | ~4,54 mil millones | No disponible | Comprensión de regiones con máscaras | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 mil millones | No disponible | Multimodal generalista | Según modelo base | Hugging Face |
| Ferret (referencia de region understanding) | No disponible | No disponible | Region grounding | No disponible | No disponible |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de comparación documentado es el propio modelo base Qwen3.5-4B, frente al que GAR-v2-4B pierde 20,2 puntos de media en benchmarks generales a cambio de especializarse en regiones.

## Limitaciones y advertencias

- Degradación de capacidades generales: la model card reporta una caída de 20,2 puntos en el promedio de 11 benchmarks generales respecto al backbone, por lo que no es adecuado como modelo multimodal de propósito general.
- Dependencia de máscaras: requiere máscaras binarias de entrada; sin una segmentación previa de calidad, el rendimiento se degrada.
- Riesgo de alucinación: como todo modelo generativo, puede describir elementos no presentes en la región delimitada; no se documentan medidas específicas de mitigación.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del idioma o idiomas de entrenamiento, que no se especifican.
- Longitud de contexto no documentada: limita la planificación de conversaciones largas o imágenes de alta resolución con muchas regiones.
- Integración restringida: no funciona con `AutoModel` genérico ni con herramientas estándar como llama.cpp u Ollama; requiere el runtime propio o el plugin de vLLM, lo que añade fricción en producción.
- Sesgos: no se documentan análisis de sesgos; al heredar el backbone, es probable que arrastre los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B del que deriva.

## Enlaces

- Hugging Face: https://huggingface.co/laolida-w/GAR-v2-4B
- Página del proyecto: https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/
- Paper: https://arxiv.org/abs/2612.03255
- Colección: https://huggingface.co/collections/laolida-w/grasp-any-region-v2-6b002a71be1352a0fb2ccbd4
