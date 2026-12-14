# jrjoaorenato/TextBridge-CT2CXR

## Resumen

TextBridge-CT2CXR es un modelo de visión-lenguaje de tipo CLIP para imagen médica, desarrollado por jrjoaorenato (João Renato Ribeiro Manesco y colaboradores) y presentado en el congreso SIBGRAPI 2026. Su propósito es alinear un codificador de radiografías de tórax (CXR-CLIP con backbone ResNet-50) con un codificador de tomografías computarizadas (CT-CLIP) en un mismo espacio de embeddings, de modo que el codificador de CXR herede conocimiento "privilegiado" procedente de TC durante el preentrenamiento.

El modelo resuelve un problema clásico de la imagen médica: la escasez de pares imagen-texto de alta calidad en radiografía de tórax frente a la abundancia de datos de TC con informes asociados. Mediante un puente textual (informe de TC ↔ informe de CXR), un puente de imagen (TC ↔ CXR) y un discriminador de dominio con gradient reversal frente a radiografías reales (RANZCR), el codificador de CXR aprende representaciones más transferibles. En inferencia solo se necesita la rama CXR, que produce embeddings L2-normalizados de 512 dimensiones para imagen y texto.

Es relevante porque demuestra que la información de una modalidad más rica (TC) puede transferirse a una modalidad más accesible (radiografía) sin necesidad de disponer de TC en producción, y porque publica el checkpoint completo junto con el código de reproducción y los resultados en el benchmark BRAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (CXR-CLIP con ResNet-50) alineado con CT-CLIP; incluye puente textual, puente de imagen y discriminador de dominio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch, 2,3 GB) |
| Idiomas soportados | no disponible (los prompts de texto son en inglés según los ejemplos de la model card) |
| Licencia | other (licencia personalizada; se heredan además las licencias de CT-CLIP, CXR-CLIP y CT-RATE) |
| Formato de pesos | PyTorch (`.pt`, diccionario con claves `cxr_model`, `ct_model`, `temperatures`, `discriminator`, `epoch`, `metrics`, `args`) |
| Dimension de embedding | 512 (L2-normalizado) |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo es un CLIP dual-encoder adaptado a imagen médica. La rama de radiografía de tórax emplea CXR-CLIP con backbone ResNet-50; la rama de TC emplea CT-CLIP. Ambas se entrenan conjuntamente sobre el dataset CT-RATE con cuatro términos de pérdida contrastiva (imagen-texto) cuyas temperaturas se aprenden durante el entrenamiento y se almacenan en el checkpoint.

Sobre esa base se añaden tres mecanismos de transferencia: un puente textual que relaciona informes de TC con informes de CXR, un puente de imagen que relaciona volúmenes de TC con radiografías, y un discriminador de dominio con gradient reversal entrenado contra radiografías reales del dataset RANZCR. El objetivo es que el codificador de CXR no sobreajuste a las características de CT-RATE y generalice mejor a radiografías reales. En inferencia solo se carga la entrada `cxr_model` del checkpoint; la rama CT permanece en el mismo espacio de embeddings y permite, según el autor, comparaciones CT-texto y CT-CXR como dirección futura de trabajo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación zero-shot de radiografías de tórax mediante similitud coseno entre embeddings de imagen y de texto (prompts en inglés).
- Codificación de imágenes CXR en embeddings de 512 dimensiones L2-normalizados, con soporte de entrada PNG, JPG y DICOM.
- Codificación de texto (prompts clínicos) en el mismo espacio de embeddings.
- Evaluación con modo de prompt `ensemble_paired` para combinar prompts emparejados.
- Fine-tuning supervisado sobre BRAX con hiperparámetros publicados (`finetune_brax_config.json`).
- Capacidad potencial de comparación CT-texto y CT-CXR al compartir espacio de embeddings ambas ramas (no evaluada en el paper).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje zero-shot de radiografías en investigación: dado un conjunto de prompts diagnósticos ("pleural effusion", "cardiomegaly", "no acute cardiopulmonary abnormality"), el modelo puntúa cada imagen por similitud coseno y permite priorizar estudios sin entrenamiento adicional.
- Etiquetado asistido de datasets de radiografía: usar los prompts como consultas para preetiquetar grandes volúmenes de CXR y reducir el coste de anotación manual antes de un fine-tuning supervisado.
- Recuperación de imágenes por texto en un PACS de investigación: indexar embeddings de radiografías y recuperar estudios similares a una consulta textual o a una imagen de referencia.
- Fine-tuning con pocas etiquetas: partir del checkpoint preentrenado y ajustar sobre un dataset pequeño (como BRAX) para tareas de clasificación supervisada, aprovechando la transferencia desde TC.
- Estudio de transferencia entre modalidades: comparar embeddings de TC y de CXR en el mismo espacio para analizar qué información de TC es recuperable desde una radiografía.
- Evaluación reproducible de métodos de adaptación de dominio: servir como línea base pública con código, configuraciones y scripts de evaluación para comparar nuevas técnicas de puente textual o de dominio.
- Investigación en prompts clínicos: analizar el efecto de distintos conjuntos de prompts (incluido `ensemble_paired`) en el rendimiento zero-shot sobre BRAX.

## Benchmarks y rendimiento

Resultados publicados en el benchmark BRAX:

| Metodo | AUC | mAP |
|---|---|---|
| Zero-shot | 0,6416 | 0,6744 |
| Fine-tuned | 0,7503 | 0,7752 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en BRAX ni en otros benchmarks (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 2,3 GB; en inferencia solo se carga la rama CXR (ResNet-50 + codificador de texto), por lo que el uso de memoria es moderado y cabe con holgura en GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA disponible; el código selecciona `cuda` si está disponible y `cpu` en caso contrario. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4-8 GB de VRAM o más, dado que solo se usa la rama CXR; no se publica una cifra exacta.
- Opciones de despliegue: carga mediante PyTorch con el código del repositorio companion (`CXRClipBackbone`, `load_weights`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / embedding | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextBridge-CT2CXR | CXR-CLIP (ResNet-50) + CT-CLIP, puentes y discriminador de dominio | Embedding de 512 dim | BRAX zero-shot AUC 0,6416; fine-tuned AUC 0,7503 | other | Hugging Face + GitHub |
| CXR-CLIP | CLIP dual-encoder para radiografía de tórax | no disponible | no disponible | no disponible | Repositorio público (Soombit-ai) |
| CT-CLIP | CLIP dual-encoder para TC | no disponible | no disponible | no disponible | Repositorio público (ibrahimethemhamamci) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no es un dispositivo médico y que no debe usarse para toma de decisiones clínicas.
- Licencia "other" con restricciones no detalladas; además se heredan las licencias de CT-CLIP, CXR-CLIP y CT-RATE, que pueden imponer condiciones adicionales al uso comercial.
- Los prompts de ejemplo están en inglés; no se documenta soporte multilingüe.
- El rendimiento zero-shot en BRAX (AUC 0,6416) es modesto y mejora sustancialmente con fine-tuning (AUC 0,7503), por lo que el uso en producción requeriría ajuste supervisado.
- Riesgo de sesgo de dominio: el entrenamiento usa CT-RATE y RANZCR; la generalización a otras poblaciones, equipos o protocolos de adquisición no está evaluada.
- El modelo no es generativo: no produce informes ni texto, solo embeddings; no debe esperarse razonamiento ni explicaciones.
- Las capacidades CT-texto y CT-CXR se describen como dirección futura y no están evaluadas en el paper.
- Requiere el código del repositorio companion y dependencias de terceros (`setup_third_party.sh`) para cargar el checkpoint; no es un modelo autocontenido en `transformers`.
- No se publican parámetros totales, datos de entrenamiento ni latencias, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrjoaorenato/TextBridge-CT2CXR
- Código: https://github.com/jrjoaorenato/TextBridge-CT2CXR
- Paper (DOI): https://doi.org/10.1109/SIBGRAPI72550.2026.11799134
- CT-CLIP: https://github.com/ibrahimethemhamamci/CT-CLIP
- CXR-CLIP: https://github.com/Soombit-ai/cxr-clip
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
