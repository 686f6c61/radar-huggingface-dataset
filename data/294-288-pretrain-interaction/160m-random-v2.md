# 294-288-pretrain-interaction/160M-random-v2

## Resumen

El modelo 160M-random-v2 es un checkpoint de investigación de preentrenamiento publicado por el usuario 294-288-pretrain-interaction en Hugging Face. Se trata de un modelo de lenguaje de arquitectura GPT-NeoX con aproximadamente 160 millones de parámetros, entrenado sobre datos en inglés y distribuido como estado de entrenamiento completo en PyTorch, no como un export listo para `from_pretrained` de Transformers.

El propósito del artefacto no es el despliegue en producción, sino la reproducibilidad de experimentos de preentrenamiento. El repositorio incluye el modelo, el estado del optimizador AdamW, el planificador (scheduler), el RNG por rango y los contadores de inyección, lo que permite reanudar o auditar trayectorias de entrenamiento concretas. La model card describe una campaña de condiciones experimentales (MCG, M, C, G en distintas configuraciones de rango) con objetivos de 16B tokens estables por condición.

Es relevante ahora porque documenta una metodología de entrenamiento con schedule WSD (warmup-stable-decay) uniforme y evaluación sobre un banco congelado de 1536 objetivos, con resultados publicados en JSON y CSV. Su tamaño de repositorio, 305,7 GB, refleja que contiene múltiples estados de entrenamiento completos, no solo pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder, segun tags del repositorio) |
| Parametros totales | aproximadamente 160M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud usada en la evaluacion no generativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | estado de entrenamiento PyTorch (modelo, AdamW, scheduler, RNG), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer decoder autorregresivo, con un tamaño de aproximadamente 160 millones de parámetros. La model card no detalla el número de capas, dimensión oculta ni cabezas de atención, por lo que esos datos no están disponibles en la información proporcionada.

El entrenamiento se enmarca en una campaña de investigación sobre schedules de learning rate WSD (warmup-stable-decay) uniformes. Cada condición experimental apunta a 16B tokens estables, y cada ancla de 1B tokens cuenta con un cooldown independiente de 100M tokens solo de fondo. Se conservan controles históricos de learning rate constante, mientras que los nuevos controles están desactivados. La evaluación no generativa usa 512 tokens sobre un banco congelado de 1536 objetivos (512 por cada conjunto M, C y G), en modo plano y con trigger, publicando la NLL bruta y los efectos de trigger tras cada trayectoria completa. Los resultados se comparan contra líneas base Clean emparejadas por receta, con la advertencia de que usan una ejecución numérica distinta y no constituyen una reproducción bit a bit.

## Capacidades

- Generación de texto autorregresiva en inglés, propia de un transformer decoder de 160M parámetros.
- Evaluación de verosimilitud (NLL) sobre objetivos congelados de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés según la etiqueta de idioma del repositorio.
- Uso principal como artefacto de investigación reproducible, no como modelo de inferencia de propósito general.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: el repositorio incluye modelo, AdamW, scheduler y RNG, lo que permite reanudar exactamente una trayectoria de entrenamiento concreta para auditar resultados.
- Estudio de schedules WSD: sirve para analizar el efecto del warmup, la fase estable y el cooldown sobre la NLL en un banco de evaluación congelado de 1536 objetivos.
- Investigación sobre cooldown y estabilidad: las anclas de 1B tokens con cooldown de 100M permiten aislar el impacto del decaimiento final en modelos pequeños.
- Análisis de efectos de trigger: la evaluación publica NLL plana y con trigger, útil para estudiar cómo ciertas inyecciones afectan la pérdida en objetivos M, C y G.
- Comparación de líneas base: los CSV de resultados Clean permiten contrastar condiciones experimentales contra recetas emparejadas.
- Docencia y formación en preentrenamiento: un modelo de 160M con estados completos es manejable para ilustrar el ciclo completo de entrenamiento y evaluación.
- Auditoría de reproducibilidad: los contadores de inyección y el RNG por rango permiten verificar la procedencia de cada ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a archivos JSON y CSV con resultados de NLL sobre el banco congelado, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de 160M parámetros en fp32 ocupa aproximadamente 0,64 GB solo en pesos, pero el repositorio contiene estados de entrenamiento completos (optimizador incluido) que elevan el requisito muy por encima del de inferencia.
- GPU recomendadas: no disponible. Para entrenamiento o reanudación, el estado de AdamW triplica aproximadamente la huella de los pesos; para inferencia, una GPU consumer moderna sería suficiente en teoría, aunque el formato no es directamente cargable.
- Cabe en GPU consumer: los pesos del modelo sí cabrían en cualquier GPU con 4 GB o más, pero el formato de checkpoint de entrenamiento no está pensado para inferencia directa.
- Opciones de despliegue: no disponibles. El autor indica explícitamente que no son exports de `from_pretrained` de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no pueden cargarlos sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| 160M-random-v2 | aproximadamente 160M | 512 tokens (evaluacion) | no disponible | estado PyTorch de entrenamiento | Hugging Face, 0 descargas |
| GPT-NeoX-20B | 20B | 2048 tokens | Apache 2.0 | safetensors | publico |
| Pythia-160M | 160M | 2048 tokens | Apache 2.0 | safetensors | publico |
| OPT-125M | 125M | 2048 tokens | OPT-175B License | safetensors | publico |

La comparación con Pythia-160M y OPT-125M es la más directa por tamaño, pero ambos son modelos finales listos para inferencia, mientras que 160M-random-v2 es un artefacto de investigación con estados de entrenamiento. No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para producción: el autor advierte que son estados de entrenamiento PyTorch, no exports de Transformers, por lo que no se pueden cargar con `from_pretrained` sin trabajo adicional.
- Licencia no especificada: no hay información sobre permisos de uso comercial, lo que impide asumir ningún derecho de explotación.
- Idiomas: solo inglés, sin capacidades multilingües documentadas.
- Contexto corto: la evaluación se realiza con 512 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinación: inherente a un modelo de 160M parámetros con datos de preentrenamiento no detallados; no se documentan mitigaciones.
- Sesgos: no se documenta ningún análisis de sesgos ni composición del dataset de entrenamiento.
- Reproducibilidad parcial: las líneas base Clean usan una ejecución numérica distinta y no son una reproducción bit a bit, según la propia model card.
- Cobertura incompleta: la campaña puede cubrir solo un prefijo de la cola de condiciones; las condiciones ausentes no deben considerarse completas.
- Tamaño del repositorio: 305,7 GB, lo que supone un coste de almacenamiento y descarga considerable para un modelo de 160M parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction/160M-random-v2
- Resultados ajustados por Clean (JSON): https://huggingface.co/294-288-pretrain-interaction/160M-random-v2/blob/main/analysis/random-clean-adjusted.json
- CSV primario de 512 tokens: https://huggingface.co/294-288-pretrain-interaction/160M-random-v2/resolve/main/analysis/random-clean-adjusted-primary.csv
- CSV primario Clean: https://huggingface.co/294-288-pretrain-interaction/160M-random-v2/resolve/main/analysis/clean-primary.csv
- Guía de entrenamiento, evaluación y handoff: https://github.com/294-288-pretrain-interaction/pretrain_interaction/blob/yihan/random-wsd-v2/campaign/RANDOM160_MODAL.md
- Repositorio fuente: https://github.com/294-288-pretrain-interaction/pretrain_interaction/tree/6d3bdfc380c6e56cff3bd010e0a844a650991865
