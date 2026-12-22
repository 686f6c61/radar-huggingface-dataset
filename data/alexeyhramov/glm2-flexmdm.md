# alexeyhramov/gLM2-FlexMDM

## Resumen

gLM2-FlexMDM es un modelo de lenguaje genómico desarrollado por Alexey Hramov que adapta el modelo gLM2-clean (un transformer de 650M de parámetros preentrenado sobre el corpus metagenómico OMG) a un esquema de difusión enmascarada de longitud flexible (FlexMDM). El modelo resultante tiene 793,6 millones de parámetros y se ha reentrenado por completo sobre el dataset OMG_screened, incorporando una entrada de tiempo de ruido y una cabeza de longitud de hueco que permiten al modelo insertar tokens nuevos además de desenmascarar los existentes.

La relevancia de este modelo radica en su aplicación a biología computacional y genómica: en lugar de generar secuencias token a token, emplea un proceso de difusión que puede elegir la longitud de la secuencia generada, lo que resulta útil para tareas de diseño y edición de secuencias genómicas. El modelo usa FlashAttention-2 para la atención y se distribuye bajo licencia Apache 2.0 en formato safetensors con código personalizado para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusión enmascarada de longitud flexible (FlexMDM) sobre gLM2-clean |
| Parametros totales | 793.589.761 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias genómicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gLM2-clean, un transformer de 650M de parámetros para modelado de lenguaje genómico, y lo readapta a un esquema FlexMDM (Any-order flexible length masked diffusion, arXiv:2509.01025). Siguiendo el procedimiento de retrofit de FlexMDM sobre un modelo de lenguaje enmascarado preentrenado, se añaden a las capas de gLM2 una entrada de tiempo de ruido y una cabeza de predicción de longitud de hueco. Con ello, el modelo puede tanto desenmascarar tokens existentes como insertar tokens nuevos y decidir la longitud de lo que genera, lo que lo diferencia de un modelo de difusión enmascarada de longitud fija.

El reentrenamiento se ha realizado sobre todos los parámetros del modelo con el dataset OMG_screened (derivado del corpus Open MetaGenomic, OMG). La atención se implementa con FlashAttention-2 (arXiv:2307.08691) para mejorar el rendimiento y el particionado de trabajo. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de características y modelado de secuencias genómicas y metagenómicas.
- Generación de secuencias mediante difusión enmascarada con longitud flexible (inserción y desenmascarado de tokens).
- Predicción de la longitud de la secuencia generada mediante la cabeza de gap-length.
- Procesamiento de secuencias biológicas en cualquier orden (any-order masked diffusion).
- No se ha documentado soporte de tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Diseño de secuencias genómicas: el modelo puede generar secuencias de longitud variable gracias a su cabeza de gap-length, útil para proponer candidatos en pipelines de diseño de proteínas o fragmentos de ADN.
- Análisis metagenómico: al estar entrenado sobre OMG_screened, puede emplearse para extraer representaciones de secuencias metagenómicas en tareas de clasificación o anotación funcional.
- Imputación y completado de secuencias: el esquema de difusión enmascarada permite rellenar regiones faltantes de una secuencia biológica de forma no autorregresiva.
- Edición de secuencias: la capacidad de insertar tokens nuevos (no solo desenmascarar) facilita tareas de inserción de fragmentos en secuencias existentes.
- Extracción de embeddings para modelos downstream: el pipeline feature-extraction permite obtener representaciones vectoriales de secuencias para alimentar clasificadores o modelos de regresión.
- Investigación en modelos de difusión para biología: sirve como referencia reproducible para estudiar el retrofit de modelos de lenguaje genómico a esquemas de difusión de longitud flexible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 793,6M de parámetros en precisión completa (fp32) se requieren aproximadamente 3,2 GB de VRAM; en fp16/bf16 alrededor de 1,6 GB; en cuantización de 8 bits aproximadamente 0,8 GB (estimación basada en el tamaño del modelo, no en datos del autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4070, RTX 4090, A100 o H100 son adecuadas según el presupuesto de memoria y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en fp16.
- Opciones de despliegue: transformers con código personalizado (custom_code); no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gLM2-FlexMDM | 793,6M | No disponible | Difusión enmascarada de longitud flexible | Apache 2.0 | Hugging Face |
| gLM2-clean | No disponible | No disponible | Modelo de lenguaje genómico (base) | No disponible | Hugging Face |
| gLM2_650M (Tatta Bio) | 650M | No disponible | Modelo de lenguaje genómico | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre OMG_screened, puede heredar los sesgos de composición de dicho corpus metagenómico.
- Riesgo de alucinación: como modelo generativo de secuencias, puede producir secuencias biológicamente no plausibles; no se han documentado evaluaciones de fidelidad biológica.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de secuencia soportada; el modelo no procesa lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el modelo base gLM2-clean y el dataset OMG_screened tienen sus propias condiciones que deben verificarse.
- Caveats para producción: requiere código personalizado (custom_code) para cargarse en transformers; no se ha documentado compatibilidad con motores de inferencia estándar; el número de descargas (32) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexeyhramov/gLM2-FlexMDM
- Modelo base gLM2-clean: https://huggingface.co/alexeyhramov/gLM2-clean
- Dataset OMG_screened: https://huggingface.co/datasets/alexeyhramov/OMG_screened
- Paper FlexMDM: https://doi.org/10.48550/arXiv.2509.01025
- Paper FlashAttention-2: https://doi.org/10.48550/arXiv:2307.08691
- Paper OMG dataset: https://doi.org/10.1101/2024.08.14.607850
- Repositorio FlexMDM: https://github.com/brianlck/FlexMDM
- Modelo gLM2_650M (Tatta Bio): https://huggingface.co/tattabio/gLM2_650M
