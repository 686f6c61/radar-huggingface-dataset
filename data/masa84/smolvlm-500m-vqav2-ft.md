# Masa84/SmolVLM-500M-VQAv2-FT

## Resumen

SmolVLM-500M-VQAv2-FT es un ajuste fino del modelo vision-lenguaje SmolVLM-500M-Instruct de Hugging Face, publicado por el usuario Masa84. El modelo parte de la arquitectura Idefics3 (transformador multimodal con un encoder visual SigLIP y un decoder de lenguaje de 500 millones de parámetros) y ha sido especializado mediante QLoRA para responder preguntas visuales con respuestas muy cortas, siguiendo el formato del conjunto de datos VQAv2.

El ajuste se realizó sobre tan solo 1000 muestras de VQAv2, con un único epoch y en una sola GPU T4. Los pesos LoRA se fusionaron en la base fp16, por lo que el modelo se carga como un transformers estándar sin dependencias adicionales. El objetivo declarado es adaptar el formato de respuesta del modelo base (que tiende a frases largas) al estilo conciso que exigen benchmarks como VQAv2, donde una respuesta de una o dos palabras es la norma.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de bajo coste sobre un modelo pequeño; por otro, sus propios resultados muestran que el ajuste mejora el formato pero no el conocimiento visual, con una precisión media que apenas sube de 55,7 a 56,1 puntos en la batería oficial de lmms-eval. Es, por tanto, un caso útil para entender los límites del fine-tuning con datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Idefics3 (encoder visual SigLIP + decoder de lenguaje transformer) |
| Parametros totales | 507.482.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16 (pesos publicados); el entrenamiento uso base 4-bit NF4 con doble cuantizacion, pero los pesos finales son fp16 fusionados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Idefics3 del SmolVLM-500M-Instruct: un encoder visual SigLIP que proyecta parches de imagen a tokens y un decoder de lenguaje transformer de 500 millones de parámetros que consume la secuencia multimodal. El pipeline declarado es image-text-to-text y la etiqueta de la librería es `idefics3`, lo que confirma la familia arquitectónica.

El ajuste fino se realizó con QLoRA: base cuantizada en 4 bits NF4 con doble cuantización y cómputo en fp16, LoRA con r=8, alpha=16 y dropout 0,05 aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Los datos fueron 1000 muestras de `merve/vqav2-small` con el prompt "Answer briefly." y como objetivo el campo `multiple_choice_answer`. Se entrenó 1 epoch con batch efectivo 8, learning rate 2e-4 con scheduler coseno, 10 pasos de warmup, precisión fp16 y una única GPU T4. Los pesos LoRA se fusionaron en la base fp16, de modo que el artefacto publicado es un modelo denso convencional sin adaptadores separados.

## Capacidades

- Respuesta a preguntas visuales (VQA) con respuestas muy cortas, de una palabra o frase breve.
- Comprensión de imágenes y texto combinados en un único prompt conversacional (formato chat template).
- Generación de texto condicionada a imagen, orientada a tareas de reconocimiento y descripción simple.
- Capacidad de lectura de texto en imágenes (OCR básico), heredada del modelo base y reflejada en las evaluaciones de TextVQA y OCRBench.
- Razonamiento visual de un solo paso; no se documenta razonamiento multi-paso ni modo thinking.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles; el modelo es de un solo turno orientado a respuesta corta.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Moderación y etiquetado de imágenes a escala: el modelo responde en una o dos palabras, lo que abarata el postprocesado y permite clasificar grandes lotes con un modelo de 500M en GPU modesta.
- Extracción de atributos visuales en pipelines de datos: dado un catálogo de productos, responder "¿de qué color es?" o "¿qué objeto aparece?" con respuestas normalizadas que se insertan directamente en una base de datos.
- Accesibilidad ligera: describir brevemente el contenido de una imagen para lectores de pantalla en aplicaciones donde el presupuesto de cómputo es mínimo y basta una etiqueta corta.
- Asistencia en tareas de inventario o inspección: preguntas cerradas sobre presencia o estado de objetos en fotografías, con respuestas de una palabra que se validan por reglas.
- Prototipado rápido de sistemas VQA: al cargarse como transformers estándar y pesar 1 GB, sirve para validar un pipeline completo (preprocesado, prompt, evaluación) antes de invertir en un modelo mayor.
- Evaluación comparativa de técnicas de ajuste: el modelo y su model card documentan un experimento QLoRA reproducible en una T4, útil como referencia docente o para calibrar expectativas sobre fine-tuning con 1000 muestras.
- Filtrado de datos sintéticos: usar sus respuestas cortas como señal débil para descartar imágenes o pares pregunta-respuesta mal formados en un dataset mayor.

## Benchmarks y rendimiento

Resultados de la model card (fp16, decodificación greedy, evaluados con métricas oficiales de lmms-eval; "Lite" = subconjuntos de 500 preguntas):

| Benchmark | Split | Metrica | Base (propio) | Fine-tuned | Delta | IC 95% |
|---|---|---|---|---|---|---|
| VQAv2 | val Lite (500) | VQA acc | 64,2 | 61,3 | -2,9 | ±2,8 |
| GQA | testdev-balanced Lite (500) | exact match | 53,6 | 51,2 | -2,4 | ±3,6 |
| TextVQA | val Lite (500) | VQA acc | 56,0 | 59,2 | +3,2 | ±3,4 |
| DocVQA | val Lite (500) | ANLS | 60,4 | 66,2 | +5,8 | ±2,8 |
| ChartQA | test Lite (500) | relaxed acc | 51,0 | 51,4 | +0,4 | ±3,1 |
| AI2D | test Lite (500) | MC acc | 48,4 | 49,8 | +1,4 | ±3,5 |
| MMBench-EN | dev Lite (500) | MC acc | 65,0 | 64,6 | -0,4 | ±2,9 |
| OCRBench | full (1000) | OCRBench | 57,7 | 58,5 | +0,8 | ±2,1 |
| MMStar | val full (1500) | MC acc | 34,2 | 32,5 | -1,7 | ±2,1 |
| ScienceQA-IMG | test full (2017) | MC acc | 66,9 | 66,2 | -0,6 | ±1,5 |

Media: base 55,7 frente a fine-tuned 56,1 (+0,3). La model card advierte que las puntuaciones absolutas quedan por debajo de las publicadas por Hugging Face por diferencias de configuración de evaluación, y que la mejora en DocVQA se debe al formato de respuesta (el base termina con punto, lo que penaliza ANLS; sin ese punto, base 68,3 frente a fine-tuned 66,0).

Evaluación adicional con prompts propios sobre subconjuntos pequeños:

| Benchmark | Prompt | N | Base acc | Fine-tuned acc | Base relaxed | Fine-tuned relaxed |
|---|---|---|---|---|---|---|
| VQAv2 held-out | standard | 300 | 64,3 | 62,7 | 64,7 | 63,0 |
| VQAv2 held-out | train-style | 300 | 0,3 | 66,0 | 50,0 | 67,0 |
| TextVQA val | standard | 200 | 52,3 | 59,2 | 54,3 | 60,3 |
| TextVQA val | train-style | 200 | 12,7 | 58,0 | 56,2 | 61,7 |

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1 GB para los pesos (507M parámetros) más overhead de activaciones y KV cache; un entorno de 4-6 GB es suficiente para inferencia con imágenes de resolución moderada.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Entrenamiento documentado en una única T4 con QLoRA 4-bit, lo que confirma que el ajuste es viable en hardware de gama media.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (ruta oficial de la model card); vLLM, llama.cpp u Ollama no están documentados para esta variante en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masa84/SmolVLM-500M-VQAv2-FT | 507M | no disponible | VQA corto (fine-tune) | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM-500M-Instruct | 500M | no disponible | VLM instructivo general | apache-2.0 | Hugging Face |
| SmolVLM-256M-Instruct | 256M | no disponible | VLM instructivo general | apache-2.0 | Hugging Face |
| SmolVLM-2.2B-Instruct | 2,2B | no disponible | VLM instructivo general | apache-2.0 | Hugging Face |

La comparación directa con el modelo base es la más informativa: el fine-tune gana en formato de respuesta corta (VQAv2 con prompt train-style: 0,3 → 66,0 de accuracy) y en TextVQA y DocVQA, pero pierde ligeramente en VQAv2 estándar, GQA, MMBench y MMStar. Frente a las variantes mayores de la familia SmolVLM, el 500M ofrece menor capacidad absoluta pero menor huella de memoria.

## Limitaciones y advertencias

- Entrenado con solo 1000 muestras de VQAv2, por lo que favorece respuestas extremadamente cortas y puede degradar tareas que requieren explicaciones.
- La mejora media es de +0,3 puntos, dentro del ruido estadístico según la propia model card; no debe interpretarse como una mejora general del conocimiento visual.
- El ajuste se realizó solo en inglés; no se documenta soporte multilingüe.
- Hereda los sesgos y limitaciones del SmolVLM-500M-Instruct, incluida la tendencia a la alucinación en imágenes ambiguas o de baja calidad.
- Riesgo de sobreajuste al formato de prompt de entrenamiento ("Answer briefly."); con prompts distintos el rendimiento cambia notablemente (ver diferencias standard vs. train-style).
- La licencia apache-2.0 permite uso comercial, pero se recomienda evaluar el modelo en datos propios antes de desplegarlo en producción.
- Las evaluaciones publicadas usan subconjuntos Lite y muestras pequeñas; las puntuaciones absolutas no son directamente comparables con las de la model card oficial de Hugging Face.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Masa84/SmolVLM-500M-VQAv2-FT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/merve/vqav2-small
- Dataset de evaluación TextVQA: https://huggingface.co/datasets/lmms-lab/textvqa
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/bee.jpg
