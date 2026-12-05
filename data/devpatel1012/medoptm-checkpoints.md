# devpatel1012/MedOptm-Checkpoints

## Resumen

MedOptm es un modelo de visión y lenguaje (VLM) compacto orientado al dominio médico y quirúrgico, desarrollado por el usuario devpatel1012. Combina un codificador visual congelado (CvT o CLIP-ViT-L/14-336) que proyecta tokens visuales mediante un proyector TokenPacker hacia el modelo de lenguaje Llama-3.2-1B, adaptado con LoRA. El modelo responde preguntas en lenguaje natural sobre imágenes médicas y quirúrgicas, una tarea de visual question answering (VQA).

El repositorio contiene dos variantes entrenadas sobre el mismo conjunto de datos curado de Surgical-VQA, que difieren únicamente en el codificador visual: MedOptm-CvT (fine-tuning completo de la última etapa del codificador CvT, orientado a máxima calidad) y MedOptm-ViT (adaptación del codificador CLIP-ViT mediante LoRA, orientado a eficiencia). Ambos son modelos de clase 1B con 1,58 mil millones de parámetros efectivos.

La relevancia del modelo reside en su relación calidad-tamaño: según la model card, MedOptm-CvT supera a LLaVA-Med 7B en ROUGE-L (0,289 frente a 0,219) con aproximadamente una quinta parte de los parámetros. El proyecto se publica como investigación y no para uso clínico, con los pesos entrenados distribuidos por separado de los pesos base congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: codificador visual (CvT o CLIP-ViT-L/14-336) + proyector TokenPacker + LLM Llama-3.2-1B con LoRA |
| Parametros totales | 1,58 B (clase 1B, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante, formato .pt) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.2 (derivado de Llama-3.2; la model card marca la confirmación como pendiente) |
| Formato de pesos | checkpoints PyTorch (.pt) con estado del modelo y del optimizador AdamW; no incluye pesos base congelados |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de un VLM de proyección: un codificador visual procesa la imagen, un proyector TokenPacker transforma las características visuales en tokens que se inyectan en el modelo de lenguaje Llama-3.2-1B, y este genera la respuesta en lenguaje natural. En la variante CvT se fine-tunea por completo la última etapa del codificador `microsoft/cvt-w24-384-22k`; en la variante ViT se adapta `openai/clip-vit-large-patch14-336` mediante LoRA con rango 16, alpha 32 y dropout 0,05, manteniendo congelada la base. El LLM se adapta con LoRA (rango 16, alpha 32 en la variante ViT; rango 64, alpha 256, dropout 0,10 en el preset `cvt_curated` de la variante CvT).

El entrenamiento se realizó en dos fases sobre el conjunto `devpatel1012/polished-vlm-dataset`. La fase 1 (archivos `*_alignment_*`) alinea el proyector sobre pares imagen-caption; la fase 2 (archivos `*_vqa_lora_*`) hace instruction tuning sobre datos de VQA añadiendo LoRA al LLM. El checkpoint final de inferencia es el `*_vqa_lora_best.pt` de la fase 2, que ya incorpora el proyector alineado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes médicas y quirúrgicas en lenguaje natural.
- Generación de texto descriptivo y respuestas conversacionales de un solo turno orientadas a imagen.
- Procesamiento multimodal imagen + texto mediante proyector TokenPacker.
- Especialización en vocabulario biomédico y quirúrgico (por ejemplo, colocación de tornillos pediculares).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): visión de imágenes; no se documentan otras.

## Casos de uso

- Investigación en VQA médica: servir como línea base ligera (1,58 B) para experimentos de comparación de codificadores visuales en tareas de pregunta-respuesta sobre imágenes biomédicas, aprovechando que el repositorio incluye dos variantes con idéntico entrenamiento y distinto encoder.
- Análisis de imágenes quirúrgicas en entornos de laboratorio: formular preguntas sobre instrumentos, localización anatómica o pasos de un procedimiento a partir de fotogramas, con la advertencia de que las respuestas no están validadas clínicamente.
- Descripción automática de figuras biomédicas: generar respuestas descriptivas sobre figuras de artículos o datasets, ya que el modelo se entrenó a partir de captions de figuras biomédicas.
- Evaluación de eficiencia computacional: desplegar la variante ViT (6,54 GB de VRAM pico, 619 GFLOPs por muestra, 68,7 tokens/s) como referencia para estudios de coste-calidad en pipelines de inferencia multimodal.
- Prototipado de asistentes de documentación médica: integrar el modelo en herramientas internas de anotación o preetiquetado de imágenes para revisión posterior por personal cualificado, nunca como decisión automática.
- Docencia y demostraciones de arquitecturas VLM: usar el código del repositorio y los checkpoints para ilustrar el flujo encoder-proyector-LLM con LoRA en un caso médico concreto.

## Benchmarks y rendimiento

Resultados en el split de test retenido de Surgical-VQA curado (mayor es mejor), según la model card:

| Modelo | Params | ROUGE-L | BLEU | METEOR | BERTScore-F1 |
|---|---|---|---|---|---|
| MedOptm-CvT (Curated) | 1,58 B | 0,289 | 0,114 | 0,324 | 0,877 |
| MedOptm-ViT (Curated) | 1,58 B | 0,282 | 0,112 | 0,298 | 0,875 |
| LLaVA-Med Mistral | 7,57 B | 0,219 | 0,025 | 0,267 | 0,869 |
| SmolVLM Instruct | 2,25 B | 0,147 | 0,015 | 0,155 | 0,864 |
| LLaVA-1.5 (general) | 7,06 B | 0,139 | 0,009 | 0,167 | 0,854 |

Eficiencia:

| Modelo | VRAM pico | GFLOPs / muestra | Tokens/s | ROUGE-L / GFLOP |
|---|---|---|---|---|
| MedOptm-CvT (Curated) | 10,28 GB | 1977 | 57,9 | 0,000146 |
| MedOptm-ViT (Curated) | 6,54 GB | 619 | 68,7 | 0,000455 |

La model card indica que las cifras de energía/FLOP son estimadas (consumo constante de GPU por tiempo de reloj), no medidas con medidor de potencia, y que la ventaja de CvT sobre LLaVA-Med 7B en ROUGE-L presenta intervalos de confianza del 95 % no solapados.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,28 GB pico con la variante CvT y 6,54 GB pico con la variante ViT, según las mediciones de la model card.
- GPU recomendadas: no se especifican modelos concretos; por los requisitos de VRAM, la variante ViT encaja en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti/4060 Ti de 8 GB o superiores) y la variante CvT requiere GPUs de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, A100, H100).
- Cabe en GPU de consumo: la variante ViT sí, con al menos 8 GB de VRAM; la variante CvT requiere al menos 12 GB.
- Opciones de despliegue: los checkpoints no son modelos HF autónomos; deben cargarse con el código del repositorio `Devpatel1012/MedOptm-VLM` (clases `ViTCustomVLM` o `CustomVLM`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 57,9 tokens/s con CvT y 68,7 tokens/s con ViT, según la model card.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ROUGE-L (Surgical-VQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedOptm-CvT | 1,58 B | no disponible | 0,289 | llama3.2 | Pesos en HF con código propio |
| MedOptm-ViT | 1,58 B | no disponible | 0,282 | llama3.2 | Pesos en HF con código propio |
| LLaVA-Med Mistral | 7,57 B | no disponible | 0,219 | no disponible en la información | Modelo de referencia médico |
| SmolVLM Instruct | 2,25 B | no disponible | 0,147 | no disponible en la información | Modelo compacto general |
| LLaVA-1.5 | 7,06 B | no disponible | 0,139 | no disponible en la información | Modelo general |

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card prohíbe explícitamente el uso clínico; las respuestas derivan de captions de figuras biomédicas y no han sido escritas ni revisadas por clínicos.
- Riesgo elevado de alucinación en contexto médico: el modelo puede generar respuestas incorrectas con apariencia plausible sobre anatomía, procedimientos o instrumentos.
- Solo inglés: no hay soporte multilingüe documentado.
- Licencia llama3.2 con confirmación pendiente en la propia model card (marcada como TODO), lo que introduce incertidumbre sobre las restricciones exactas de uso comercial del derivado.
- Los checkpoints almacenan solo las partes entrenadas (proyector, adaptadores LoRA y, en CvT, la etapa superior del encoder); requieren descargar los pesos base de Llama-3.2-1B y del encoder visual, y cargarse con el código del repositorio, lo que añade fricción de despliegue.
- Los archivos `.pt` incluyen el estado del optimizador AdamW, que infla su tamaño y debe eliminarse para inferencia; no se ofrecen pesos en safetensors ni GGUF.
- No hay información sobre sesgos demográficos, de contexto ni de composición del dataset de entrenamiento.
- El rendimiento se ha medido únicamente en un split curado de Surgical-VQA; no hay evidencia de generalización a otras modalidades de imagen médica.

## Enlaces

- Repositorio de checkpoints en Hugging Face: https://huggingface.co/devpatel1012/MedOptm-Checkpoints
- Código del proyecto (requerido para cargar los pesos): https://github.com/Devpatel1012/MedOptm-VLM
- Dataset de entrenamiento: https://huggingface.co/datasets/devpatel1012/polished-vlm-dataset
- Modelo base del lenguaje: https://huggingface.co/meta-llama/Llama-3.2-1B
- Codificador visual CvT: https://huggingface.co/microsoft/cvt-w24-384-22k
- Codificador visual CLIP-ViT: https://huggingface.co/openai/clip-vit-large-patch14-336
