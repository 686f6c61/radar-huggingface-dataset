# jrjoaorenato/TextBridge-CT2CXR

## Resumen

TextBridge-CT2CXR es un modelo de visión-lenguaje de tipo CLIP desarrollado por João Renato Ribeiro Manesco y colaboradores (SIBGRAPI 2026) que alinea un codificador de radiografías de tórax (CXR-CLIP con backbone ResNet-50) con un codificador de tomografía computarizada (CT-CLIP) en un espacio de embeddings compartido. El objetivo es transferir conocimiento privilegiado de TC al codificador de radiografía mediante un puente de texto entre informes de TC y de CXR, un puente de imagen entre TC y CXR, y un discriminador de dominio con gradient reversal contra radiografías reales del conjunto RANZCR.

El modelo resuelve un problema concreto de adaptación de dominio en imagen médica: las radiografías de tórax son abundantes pero tienen anotaciones escasas, mientras que los estudios de TC cuentan con informes radiológicos ricos. Al entrenar conjuntamente ambos codificadores con pérdidas contrastivas imagen-texto, el codificador de CXR aprende representaciones alineadas con texto clínico sin necesitar etiquetas densas en CXR. En inferencia solo se emplea la rama CXR, que produce embeddings de 512 dimensiones L2-normalizados para clasificación zero-shot y fine-tuning.

Es relevante ahora porque demuestra que la información privilegiada de una modalidad (TC) puede mejorar el rendimiento zero-shot de otra (CXR) en un dominio con escasez de anotaciones, con resultados medidos en el benchmark BRAX (AUC 0.6416 en zero-shot y 0.7503 tras fine-tuning). El checkpoint liberado incluye también la rama CT-CLIP, lo que abre la puerta a comparaciones CT-texto y CT-CXR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: CXR-CLIP (ResNet-50) + CT-CLIP, con puentes de texto e imagen y discriminador de dominio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen-texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch float; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (prompts de texto en inglés en los ejemplos) |
| Licencia | other (sujeta además a las licencias de CT-CLIP, CXR-CLIP y CT-RATE) |
| Formato de pesos | PyTorch dict (`mctrx_full_da.pt`, 2.3 GB) con claves `cxr_model`, `ct_model`, `temperatures`, `discriminator`, `epoch`, `metrics`, `args` |

## Arquitectura y entrenamiento

El modelo sigue un esquema CLIP de dos torres. La rama CXR utiliza CXR-CLIP con backbone ResNet-50 y proyecciones a un espacio de 512 dimensiones; la rama CT utiliza CT-CLIP. Ambas ramas se entrenan de forma conjunta sobre el conjunto CT-RATE con cuatro términos de pérdida contrastiva con temperaturas aprendidas: contraste imagen-texto en CXR, contraste imagen-texto en CT, un puente de texto entre informes de TC y de CXR, y un puente de imagen entre TC y CXR. Adicionalmente, un discriminador de dominio con gradient reversal se enfrenta a radiografías reales del conjunto RANZCR para favorecer la adaptación de dominio de las representaciones de CXR.

El entrenamiento aprovecha la información privilegiada de TC: los informes de TC son más ricos y estructurados que las anotaciones disponibles en CXR, y el puente de texto obliga al codificador de CXR a alinearse con esa señal. El checkpoint liberado corresponde a la configuración "Full Bridge + DA" (con puentes completos y adaptación de dominio). Los argumentos exactos de preentrenamiento y de fine-tuning en BRAX se publican en `pretrain_config.json` y `finetune_brax_config.json`. No se documenta el número de tokens ni la composición detallada del dataset más allá de CT-RATE y RANZCR.

## Capacidades

- Clasificación zero-shot de imágenes de radiografía de tórax mediante similitud coseno entre embeddings de imagen y prompts de texto.
- Codificación de imágenes CXR en vectores de 512 dimensiones L2-normalizados (`encode_image`).
- Codificación de prompts textuales clínicos en el mismo espacio de 512 dimensiones (`encode_text`).
- Carga de imágenes en PNG, JPG o DICOM mediante `load_cxr_image_as_tensor`.
- Fine-tuning supervisado sobre conjuntos etiquetados de CXR (evaluado en BRAX).
- Comparaciones cross-modales CT-texto y CT-CXR gracias a que la rama CT-CLIP se entrena en el mismo espacio de embeddings (el artículo lo deja como dirección futura).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio médico ni audio.

## Casos de uso

- Triaje zero-shot de radiografías en investigación: el modelo permite puntuar una CXR frente a una lista de hallazgos textuales ("pleural effusion", "cardiomegaly", "no acute cardiopulmonary abnormality") sin entrenamiento adicional, usando la similitud coseno entre `encode_image` y `encode_text`.
- Etiquetado asistido de grandes volúmenes de CXR sin anotaciones: al funcionar en modo zero-shot, puede priorizar estudios para revisión radiológica en proyectos de investigación con datasets no etiquetados.
- Inicialización para fine-tuning en tareas de clasificación de CXR: el checkpoint sirve como punto de partida cuando se dispone de un conjunto etiquetado pequeño, como demuestra la mejora en BRAX (AUC de 0.6416 a 0.7503).
- Recuperación de estudios por texto: los embeddings de 512 dimensiones permiten indexar radiografías y recuperar las más similares a una descripción clínica dada.
- Investigación en adaptación de dominio multimodal: el modelo y su código permiten reproducir el esquema de puentes de texto e imagen y el discriminador de dominio para estudiar transferencia entre modalidades.
- Análisis comparativo CT-CXR: la rama CT-CLIP incluida en el checkpoint permite explorar comparaciones entre estudios de TC y CXR en el mismo espacio de embeddings, como línea de investigación abierta por los autores.
- Reproducción de resultados de benchmark: los scripts `test_zeroshot.py` y las configuraciones publicadas permiten reproducir las métricas de BRAX en un entorno de investigación.

## Benchmarks y rendimiento

Resultados publicados en el benchmark BRAX:

| Modo | AUC | mAP |
|---|---|---|
| Zero-shot | 0.6416 | 0.6744 |
| Fine-tuned | 0.7503 | 0.7752 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas frente a otros modelos en la model card.

## Requisitos de hardware

- El checkpoint `mctrx_full_da.pt` ocupa 2.3 GB en disco, lo que sugiere un modelo de tamaño moderado (coherente con backbones ResNet-50 y CT-CLIP); no se especifica el número exacto de parámetros.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint, la rama CXR debería caber en GPUs consumer con 8-12 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: no se indican modelos concretos; el código usa `torch.device("cuda" if torch.cuda.is_available() else "cpu")`, por lo que funciona en CPU y en cualquier GPU CUDA.
- Cabe en GPU consumer: previsiblemente sí para la rama CXR (ResNet-50), pero no se documenta VRAM medida.
- Opciones de despliegue: el modelo se carga con el código del repositorio GitHub companion (`CXRClipBackbone`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextBridge-CT2CXR | no disponible | no aplica (imagen-texto) | BRAX zero-shot AUC 0.6416; fine-tuned AUC 0.7503 | other (con licencias de CT-CLIP, CXR-CLIP y CT-RATE) | Hugging Face + GitHub |
| CXR-CLIP | no disponible | no aplica | no disponible en la información | no disponible | GitHub (Soombit-ai/cxr-clip) |
| CT-CLIP | no disponible | no aplica | no disponible en la información | no disponible | GitHub (ibrahimethemhamamci/CT-CLIP) |

TextBridge-CT2CXR se construye sobre CXR-CLIP y CT-CLIP y añade los puentes de texto e imagen y el discriminador de dominio; los datos numéricos de los modelos base no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no es un dispositivo médico y que no debe usarse para toma de decisiones clínicas.
- Licencia "other": los pesos derivan de CT-CLIP y CXR-CLIP y de CT-RATE, cuyas licencias también aplican; es necesario revisar cada una antes de cualquier uso, incluido el comercial.
- Riesgo de alucinación en clasificación zero-shot: las puntuaciones de similitud coseno pueden asignar alta probabilidad a hallazgos ausentes si el prompt está mal formulado; no se documentan calibraciones.
- Sesgos conocidos: no se documentan sesgos demográficos ni de adquisición, aunque el entrenamiento depende de CT-RATE y RANZCR y hereda sus sesgos.
- Limitaciones de idioma: los ejemplos usan prompts en inglés; no se documenta soporte multilingüe.
- Limitaciones de dominio: el modelo está especializado en radiografía de tórax y TC de tórax; no se documenta generalización a otras modalidades o regiones anatómicas.
- Dependencia del código companion: la carga del modelo requiere el repositorio GitHub y sus dependencias de terceros (`setup_third_party.sh`), no un pipeline estándar de transformers.
- La rama CT-CLIP incluida en el checkpoint no se evalúa en el artículo; su uso cross-modal es una dirección futura no validada.

## Enlaces

- Hugging Face: https://huggingface.co/jrjoaorenato/TextBridge-CT2CXR
- Repositorio de código: https://github.com/jrjoaorenato/TextBridge-CT2CXR
- Artículo (DOI): https://doi.org/10.1109/SIBGRAPI72550.2026.11799134
- CT-CLIP: https://github.com/ibrahimethemhamamci/CT-CLIP
- CXR-CLIP: https://github.com/Soombit-ai/cxr-clip
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
