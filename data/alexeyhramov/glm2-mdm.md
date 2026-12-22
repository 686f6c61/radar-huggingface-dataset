# alexeyhramov/gLM2-MDM

## Resumen

gLM2-MDM es un modelo de lenguaje genómico basado en la arquitectura gLM2 (Genomic Language Model 2) desarrollado originalmente por Tatta Bio, aquí ajustado por Alexey Hramov como modelo de difusión enmascarada (masked diffusion model, MDLM). El modelo parte de los pesos de `alexeyhramov/gLM2-clean` y se entrena con todos los parámetros sobre el dataset `alexeyhramov/OMG_screened`, un corpus metagenómico abierto. La única diferencia respecto a la arquitectura original es la función objetivo: en lugar de predicción autorregresiva o de enmascarado clásico, se aplica el objetivo de MDLM, con una tasa de enmascarado muestreada por ejemplo y una pérdida ponderada por su inversa.

El modelo cuenta con aproximadamente 670,6 millones de parámetros en pesos safetensors, un tamaño de repositorio de 2,7 GB y se distribuye bajo licencia Apache 2.0. Está orientado a tareas de `fill-mask` sobre secuencias biológicas (ADN, genomas, metagenomas), no a texto en lenguaje natural. Su relevancia radica en explorar la difusión enmascarada como alternativa a los objetivos autorregresivos en modelado de lenguaje genómico, un área donde la generación no secuencial y el relleno condicional de regiones genómicas tienen aplicaciones directas en anotación y diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gLM2 (transformer, segun model card; arquitectura sin cambios respecto a gLM2-clean) |
| Parametros totales | 670.613.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

gLM2-MDM mantiene la arquitectura de gLM2 sin modificaciones y solo cambia el objetivo de entrenamiento al de MDLM (masked diffusion language model). En este esquema, cada ejemplo recibe una tasa de enmascarado muestreada y la pérdida sobre los tokens enmascarados se pondera por la inversa de dicha tasa, lo que permite aprender una distribución generativa mediante un proceso de difusión discreta sobre tokens. La atención se implementa con FlashAttention-2, lo que reduce el coste de memoria y mejora el rendimiento en secuencias largas.

El ajuste se realiza sobre todos los parámetros del modelo base `gLM2-clean` usando el dataset `OMG_screened`, derivado del corpus metagenómico OMG (Open MetaGenomic corpus) descrito en el artículo de Cornman et al. (2024). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Relleno de máscaras (`fill-mask`) sobre secuencias genómicas y metagenómicas.
- Modelado generativo no autorregresivo mediante difusión enmascarada, adecuado para generar o reconstruir regiones de secuencia de forma condicional.
- Procesamiento de secuencias biológicas de ADN y fragmentos metagenómicos, según los tags del modelo (`biology`, `genomics`, `metagenomics`).
- No se documentan capacidades de generación de texto en lenguaje natural, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta soporte multilingüe ni modo de razonamiento (`thinking`).
- Compatible con la librería `transformers` mediante código personalizado (`custom_code`).

## Casos de uso

- Anotación y relleno de regiones genómicas faltantes: el modelo puede recibir una secuencia con posiciones enmascaradas y predecir los tokens ausentes, útil en ensamblajes incompletos o secuencias con huecos.
- Análisis metagenómico: al estar ajustado sobre `OMG_screened`, puede emplearse para completar o caracterizar fragmentos metagenómicos de origen ambiental o microbiano.
- Generación condicional de secuencias: el objetivo de difusión enmascarada permite muestrear secuencias biológicas plausibles condicionadas por regiones conocidas, aplicable en exploración de variantes.
- Investigación en modelos de difusión para lenguaje: sirve como referencia reproducible para comparar MDLM frente a objetivos autorregresivos en el dominio genómico.
- Evaluación de arquitecturas gLM2: al mantener la arquitectura y cambiar solo el objetivo, permite aislar el efecto del objetivo de entrenamiento en tareas de `fill-mask`.
- Filtrado y priorización de candidatos: puede puntuar la verosimilitud de fragmentos genómicos generados o candidatos en pipelines de cribado, integrándose como componente de un flujo bioinformático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,7 GB de pesos más memoria de activaciones; en fp16/bf16 el peso ronda 1,35 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16, y en GPUs de datacenter como A100, H100 o L40S con margen amplio.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en fp16, aunque la longitud de contexto real no está documentada.
- Opciones de despliegue: `transformers` con código personalizado (`custom_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gLM2-MDM | 670,6 M | no disponible | Difusion enmascarada (MDLM) | Apache 2.0 | Hugging Face |
| gLM2-clean (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| gLM2_650M (Tatta Bio) | ~650 M | no disponible | Modelado de lenguaje genomico | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo especializado en secuencias biológicas; no debe usarse para tareas de lenguaje natural ni como asistente general.
- Riesgo de alucinación en el sentido de generar secuencias genómicas plausibles pero no reales; en aplicaciones biológicas esto requiere validación experimental.
- La model card no documenta sesgos de datos, composición del dataset ni posibles sesgos taxonómicos derivados de `OMG_screened`.
- Longitud de contexto no documentada, lo que limita la planificación de inferencia en secuencias largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones adicionales no detalladas en la información disponible.
- Requiere código personalizado (`custom_code`) en `transformers`, lo que puede complicar el despliegue en entornos estándar.
- Número de descargas muy bajo (31) y sin likes, lo que sugiere un modelo de investigación sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeyhramov/gLM2-MDM
- Modelo base: https://huggingface.co/alexeyhramov/gLM2-clean
- Dataset: https://huggingface.co/datasets/alexeyhramov/OMG_screened
- gLM2_650M (Tatta Bio): https://huggingface.co/tattabio/gLM2_650M
- Artículo OMG dataset: https://doi.org/10.1101/2024.08.14.607850
- Artículo MDLM (arXiv:2406.07524): https://doi.org/10.48550/arXiv.2406.07524
- Artículo FlashAttention-2 (arXiv:2307.08691): https://doi.org/10.48550/arXiv.2307.08691
