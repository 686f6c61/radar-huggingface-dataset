# hhhsda/ThoraCLIP-8B

## Resumen

ThoraCLIP-8B es un modelo CLIP especializado en vídeo quirúrgico torácico, desarrollado por el usuario hhhsda y publicado en Hugging Face. Su propósito es alinear representaciones de vídeo quirúrgico con texto descriptivo, habilitando tareas de recuperación vídeo-texto (video-text retrieval) y reconocimiento de fases quirúrgicas (surgical phase recognition) en el dominio de la cirugía torácica. El modelo se distribuye con pesos en formato safetensors y está pensado para integrarse en pipelines de análisis automatizado de intervenciones.

El nombre sugiere una arquitectura tipo CLIP (contrastive language-image pretraining) adaptada a vídeo, con un tamaño aproximado de 8 mil millones de parámetros, aunque el repositorio ocupa solo 1,5 GB, lo que resulta inconsistente con ese número de parámetros en precisión completa y apunta a una posible cuantización o a un tamaño efectivo menor. La información pública disponible es muy limitada: no se detallan la arquitectura exacta, el dataset de entrenamiento ni los resultados de benchmarks.

El acceso al modelo está restringido (gated): es necesario aceptar condiciones adicionales en Hugging Face antes de descargarlo. La licencia declarada es la dinov3-license, lo que condiciona su uso comercial y de redistribución. Por su especialización, resulta relevante para equipos de investigación en cirugía asistida por ordenador y análisis de vídeo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP adaptado a vídeo (contrastive video-text); detalles no disponibles |
| Parámetros totales | ~8B según el nombre; no confirmado en la model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dinov3-license |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La información pública no especifica la arquitectura interna más allá de la etiqueta CLIP y el dominio de aplicación (vídeo quirúrgico torácico). Por la nomenclatura, se trata de un modelo de alineación contrastiva entre modalidades vídeo y texto, probablemente con un encoder visual (posiblemente basado en ViT o en un backbone tipo DINOv3, dada la licencia) y un encoder de texto, entrenados con un objetivo tipo InfoNCE. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas concretas (atención lineal, decodificación especulativa, agregación temporal de frames, etc.). El tamaño del repositorio (1,5 GB) sugiere pesos comprimidos o un subconjunto de parámetros, lo que conviene verificar antes de planificar el despliegue.

## Capacidades

- Recuperación vídeo-texto (video-text retrieval) en el dominio de cirugía torácica.
- Reconocimiento de fases quirúrgicas (surgical phase recognition) a partir de vídeo.
- Alineación multimodal vídeo-texto para búsqueda semántica sobre grabaciones quirúrgicas.
- Generación de texto: no disponible (el modelo es de representación/contraste, no generativo).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): visión (vídeo); no se documentan otras.

## Casos de uso

- Indexación y búsqueda de vídeo quirúrgico: generar embeddings de fragmentos de vídeo y permitir búsquedas por descripción textual ("disección del lóbulo superior") en archivos de operaciones torácicas.
- Etiquetado automático de fases quirúrgicas: clasificar segmentos de vídeo en fases (incisión, disección, anastomosis) para auditoría y formación de residentes.
- Documentación quirúrgica asistida: alinear automáticamente clips con informes textuales para reducir el trabajo manual de anotación.
- Control de calidad y análisis retrospectivo: detectar desviaciones del protocolo comparando la secuencia de fases reconocida con la esperada.
- Formación y simulación: construir sistemas de recuperación de ejemplos clínicos relevantes a partir de consultas en lenguaje natural para residentes de cirugía torácica.
- Investigación en visión médica: servir como encoder preentrenado especializado para fine-tuning en tareas downstream (detección de instrumentos, segmentación de tejidos) dentro del dominio torácico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,5 GB, lo que sugiere que la inferencia podría caber en GPUs de consumo (8-16 GB) si los pesos están cuantizados, pero no se confirma.
- GPU recomendadas: no disponibles; para un modelo de ~8B en precisión completa se requerirían GPUs de 24 GB o superiores (RTX 4090, A100, H100), aunque esto no está verificado.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 3090/4090 si se confirma un tamaño efectivo menor o cuantización; no disponible.
- Opciones de despliegue: PyTorch nativo; compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada (el modelo no es generativo, por lo que estas herramientas podrían no aplicar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de CLIP especializados en vídeo quirúrgico torácico con los que establecer una comparación fiable de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para cirugía torácica; su rendimiento fuera de ese dominio es incierto.
- Información pública mínima: no hay model card detallada, benchmarks ni descripción del dataset, lo que dificulta evaluar su calidad y reproducibilidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en entornos automatizados.
- Licencia dinov3-license: impone condiciones específicas; es imprescindible revisar los términos antes de cualquier uso comercial o redistribución.
- Riesgo de sesgo: al desconocerse la composición del dataset, no se puede evaluar el sesgo respecto a tipos de intervención, demografía de pacientes o centros hospitalarios.
- Riesgo de alucinación: en tareas de recuperación/alineación, puede producir correspondencias vídeo-texto incorrectas; requiere validación humana en contextos clínicos.
- No es un modelo generativo: no debe emplearse para generar texto ni para tareas de razonamiento general.
- Uso clínico: no debe utilizarse como único criterio en decisiones médicas sin supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/hhhsda/ThoraCLIP-8B
- Licencia DINOv3: no disponible en la información proporcionada (referenciada como dinov3-license)
- Paper, blog, repositorio o demo: no disponibles
