# draven123/sn92-gen-r2-k18

## Resumen

`draven123/sn92-gen-r2-k18` es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario draven123. Se distribuye en formato safetensors bajo la librería transformers y está etiquetado con la familia `gemma4`, lo que sugiere que deriva de la arquitectura Gemma de Google, aunque el autor del repositorio no es el desarrollador original de dicha familia. El modelo cuenta con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) y un tamaño de repositorio de 62,6 GB, coherente con pesos en precisión de 16 bits.

Las etiquetas del repositorio incluyen `reax` y `bittensor-sn92`, lo que apunta a que se trata de un checkpoint entrenado o ajustado en el contexto de la subred 92 de Bittensor, una red descentralizada de cómputo e incentivos para modelos de IA. La pipeline declarada es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo derivado de una familia conocida (Gemma), con un tamaño de 31B que lo sitúa en la gama alta de modelos abiertos, y con un origen vinculado a un ecosistema (Bittensor) poco documentado en las fichas habituales. No se dispone de model card pública, benchmarks ni documentación técnica en la información proporcionada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia: gemma4; presumiblemente transformer multimodal, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; se desconoce si existen GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información técnica publicada sobre la arquitectura interna, los datos de entrenamiento, el número de tokens procesados ni el proceso de alineación (RLHF, DPO u otros). La etiqueta `gemma4` sugiere una base de la familia Gemma, y la pipeline `image-text-to-text` indica que incorpora un codificador visual acoplado a un decodificador de lenguaje, pero no hay confirmación en la información proporcionada sobre la variante exacta, la estrategia de fusión multimodal ni la longitud de contexto.

Las etiquetas `reax` y `bittensor-sn92` indican que el checkpoint procede de un proceso de entrenamiento o ajuste dentro de la subred 92 de Bittensor. Este tipo de repositorios suelen ser artefactos de experimentos de la red, con poca documentación asociada. No se han identificado innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): el modelo acepta pares imagen-texto y produce respuestas textuales.
- Conversación multi-turno: la etiqueta `conversational` sugiere soporte de diálogo, aunque no se detalla el formato de prompt.
- Procesamiento de imágenes: al ser un modelo multimodal, puede describir, analizar o responder preguntas sobre imágenes de entrada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse a través de la infraestructura de Inference Endpoints de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción automática de imágenes: el modelo puede generar descripciones textuales de imágenes en pipelines de catalogación o accesibilidad, aprovechando su naturaleza image-text-to-text.
- Respuesta a preguntas visuales (VQA): útil en asistentes que reciben una imagen y una pregunta del usuario y necesitan una respuesta en lenguaje natural.
- Extracción de información de documentos escaneados: combinando OCR previo con el modelo multimodal para interpretar y resumir el contenido visual.
- Moderación de contenido visual: análisis de imágenes con texto generado para clasificar o etiquetar contenido en plataformas.
- Prototipado en el ecosistema Bittensor: al proceder de la subred 92, puede emplearse como checkpoint de referencia o punto de partida en experimentos de dicha red.
- Investigación en modelos multimodales: como artefacto de 31B con licencia Apache 2.0, sirve para estudiar el comportamiento de derivados de Gemma en tareas visión-lenguaje.
- Asistentes conversacionales con entrada visual: integrado en un backend de chat que acepte imágenes del usuario y mantenga contexto multi-turno (siempre que se valide la ventana de contexto real, no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para comodidad.
- VRAM estimada en cuantización 8 bits: ~31-35 GB, viable en una A100 40GB o dos RTX 4090.
- VRAM estimada en cuantización 4 bits: ~16-20 GB, viable en una RTX 4090 (24 GB) o RTX 3090, siempre que existan pesos cuantizados (no confirmados en el repo).
- GPU recomendadas: A100 80GB, H100 80GB para fp16; A100 40GB o multi-GPU consumer para 8 bits.
- ¿Cabe en GPU consumer? En fp16 no en una sola GPU consumer; en 4 bits podría caber en una RTX 4090, sujeto a disponibilidad de cuantizaciones.
- Opciones de despliegue: transformers (nativo), TGI e Inference Endpoints (etiqueta `endpoints_compatible`); vLLM y llama.cpp no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| draven123/sn92-gen-r2-k18 | ~31,3B | No disponible | Apache 2.0 | Gated en HF |
| Gemma 2 27B (Google) | 27B | 8K (estándar) | Gemma license | Abierto en HF |
| Qwen2.5-VL 32B (Alibaba) | ~32B | 128K (según variante) | Apache 2.0 | Abierto en HF |
| Llama 3.2 90B Vision (Meta) | 90B | 128K | Llama license | Gated en HF |

La comparación es orientativa: no hay datos de rendimiento del modelo de draven123, por lo que no puede establecerse una comparación cuantitativa. En tamaño, se sitúa en la franja de 27-32B, comparable a Gemma 2 27B y Qwen2.5-VL 32B, aunque estos últimos cuentan con documentación y benchmarks públicos.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre arquitectura, datos de entrenamiento ni alineación, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no puede estimarse la fiabilidad en tareas de razonamiento o factualidad.
- Idiomas no declarados: se desconoce si el modelo está entrenado para castellano u otros idiomas distintos del inglés.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin validación empírica.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Origen experimental: las etiquetas de Bittensor sugieren un artefacto de investigación más que un modelo listo para producción; conviene auditar su comportamiento antes de desplegarlo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar que los pesos derivados de Gemma no arrastren restricciones adicionales de la licencia original.
- Sin cuantizaciones oficiales confirmadas: el despliegue en hardware consumer puede requerir cuantización manual.

## Enlaces

- Hugging Face: https://huggingface.co/draven123/sn92-gen-r2-k18
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
