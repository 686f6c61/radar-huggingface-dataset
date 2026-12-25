# lingyuliu/uacd

## Resumen

UACD (Uncertainty-Aware Consistency Distillation) es un método de destilación para generación de vídeo en pocos pasos, desarrollado por investigadores de la Xi'an Jiaotong University, la Hefei University of Technology y la University of Macau. El repositorio de Hugging Face `lingyuliu/uacd` contiene los pesos LoRA resultantes de aplicar este método sobre el modelo de vídeo Wan de 50 pasos, con el objetivo de reducir el coste de muestreo a 4 pasos manteniendo la calidad perceptual.

El problema que aborda es la inestabilidad local de la restricción de consistencia en destilación: en regiones con alta variación temporal (sombras de follaje en movimiento, agua fluyendo) la supervisión de consistencia resulta demasiado restrictiva. UACD propone una medida sin parámetros de esa inestabilidad, construyendo dos trayectorias de consistencia guiadas por el profesor con perturbaciones independientes, y reweighta la penalización de consistencia de forma adaptativa mediante un peso exponencial.

El modelo se distribuye como adaptador LoRA en formato safetensors para la librería `diffusers`, con aproximadamente 1.539 millones de parámetros en los pesos almacenados y un tamaño de repositorio de 3,1 GB. Es relevante ahora porque la generación de vídeo con modelos de difusión tiene un coste de inferencia muy alto (decenas de pasos de muestreo), y la destilación a 4 pasos con calidad competitiva en VBench 2.0 abre la puerta a despliegues prácticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusión de vídeo (Wan, 50 pasos) |
| Parametros totales | 1.539.041.408 (pesos almacenados en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

UACD no es un modelo base sino un procedimiento de destilación de consistencia aplicado con adaptación LoRA parameter-efficient sobre el modelo Wan de 50 pasos. La innovación central es un mecanismo de ponderación por incertidumbre: se generan dos trayectorias de consistencia guiadas por el profesor con perturbaciones independientes, y las predicciones del estudiante en el punto final de ambas trayectorias forman un objetivo de consenso. La discrepancia entre la predicción directa del estudiante y ese objetivo actúa como proxy de incertidumbre, y se aplica un peso exponencial que reduce adaptativamente la penalización de consistencia en las regiones espacio-temporales con mayor incertidumbre.

Para preservar la calidad perceptual bajo una reducción agresiva de pasos, el entrenamiento integra adversarial training en el espacio de características junto con alineamiento semántico. El resultado es un estudiante de 4 pasos destilado de un profesor de 50 pasos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este contexto de difusión).

## Capacidades

- Generación de vídeo en 4 pasos de muestreo, partiendo de un profesor de 50 pasos.
- Destilación de consistencia con ponderación por incertidumbre espacio-temporal.
- Adaptación LoRA parameter-efficient sobre el modelo Wan.
- Adversarial training en espacio de características con alineamiento semántico para preservar calidad perceptual.
- Integración con la librería `diffusers` mediante formato safetensors.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni modos especiales (thinking, visión, audio) en la documentación proporcionada.

## Casos de uso

- Generación de vídeo interactiva de baja latencia: al reducir el muestreo de 50 a 4 pasos, el modelo permite prototipado y edición de vídeo casi en tiempo real en aplicaciones donde la espera de decenas de pasos es inviable.
- Creación de contenido para redes sociales: generación rápida de clips cortos a partir de prompts de texto, con calidad perceptual preservada gracias al adversarial training en espacio de características.
- Iteración creativa en herramientas de diseño: los artistas pueden evaluar muchas variaciones en poco tiempo porque cada generación requiere solo 4 pasos de muestreo.
- Investigación en destilación de modelos de difusión: el método UACD y sus pesos LoRA sirven como referencia reproducible para estudiar ponderación por incertidumbre en consistencia.
- Despliegue en infraestructura con GPU limitada: el menor número de pasos reduce el coste computacional por generación, haciendo viable la inferencia en GPUs de gama media.
- Generación de vídeo en pipelines de producción con requisitos de throughput: la reducción de pasos multiplica el número de vídeos generados por unidad de tiempo en servidores de inferencia.
- Benchmarking y evaluación comparativa: el modelo reporta resultados en VBench 2.0 y puede usarse como baseline en estudios de generación de vídeo en pocos pasos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| VBench 2.0 (mean score) | 0.556 | Generación en 4 pasos; estado del arte según el paper |
| User study | Preferido sobre métodos competidores | Según el abstract del paper |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Wan sobre el que se aplica el LoRA y del número de pasos (4 en este caso).
- GPU recomendadas: no disponible; el modelo base Wan de 50 pasos y el tamaño del repositorio (3,1 GB) sugieren GPUs con capacidad de memoria suficiente para modelos de difusión de vídeo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `diffusers` (formato safetensors); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión de vídeo).
- Latencia y throughput estimados: no disponible; la reducción a 4 pasos frente a 50 pasos implica una mejora teórica de aproximadamente 12,5x en pasos de muestreo, pero no se reportan cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UACD (lingyuliu/uacd) | 1.539.041.408 (LoRA) | no disponible | VBench 2.0: 0.556 (4 pasos) | no disponible | Hugging Face, diffusers |
| Wan (profesor, 50 pasos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Métodos competidores de destilación | no disponible | no disponible | Inferiores en user study según el paper | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio antes de usarlo en producción.
- El modelo es un adaptador LoRA, no un modelo autónomo: requiere el modelo base Wan para funcionar.
- El repositorio tiene solo 33 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se dispone de información sobre sesgos, riesgo de alucinación (en el sentido de artefactos visuales) ni limitaciones de idioma.
- La evaluación se limita a VBench 2.0 y un user study; no hay datos de robustez en dominios fuera de distribución.
- Al ser un método de destilación a 4 pasos, es esperable una pérdida de calidad frente al profesor de 50 pasos en escenas con alta variación temporal, aunque el método está diseñado precisamente para mitigarla.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/lingyuliu/uacd
- Paper (arXiv): https://arxiv.org/abs/2609.39132
- Project Page: https://uacd.github.io/UACD/
