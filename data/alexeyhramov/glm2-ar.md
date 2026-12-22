# alexeyhramov/gLM2-AR

## Resumen

gLM2-AR es un modelo de lenguaje genómico de tipo causal (autoregresivo) desarrollado por alexeyhramov, obtenido a partir de gLM2-clean mediante la conversión de su atención en causal y un ajuste fino completo de todos los parámetros sobre la tarea de predicción del siguiente token con el conjunto de datos OMG_screened. Pertenece a la familia gLM2, orientada al modelado de lenguaje sobre secuencias de ADN y datos metagenómicos, y reutiliza la arquitectura y el tokenizador originales de gLM2, empleando la cabeza de masked-LM como cabeza de predicción del siguiente token.

El modelo cuenta con aproximadamente 670,6 millones de parámetros en pesos completos, se distribuye en formato safetensors bajo licencia Apache 2.0 y está pensado para generación de texto sobre secuencias biológicas (genómica y metagenómica). Su relevancia radica en que adapta un modelo de lenguaje genómico previamente enmascarado a un esquema autoregresivo, lo que habilita tareas de generación y continuación de secuencias que un modelo masked-LM no puede abordar directamente.

La información pública disponible es limitada: la model card no detalla longitud de contexto, número de tokens de entrenamiento, idiomas ni resultados de benchmarks, por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (gLM2 con atención causal), atención con FlashAttention-2 |
| Parametros totales | 670.613.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible (modelo de dominio biológico; no es multilingüe en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

gLM2-AR deriva de gLM2-clean, un modelo de la familia gLM2 (Tatta Bio) diseñado para modelado de lenguaje genómico sobre el corpus OMG. La modificación principal consiste en hacer causal la atención del transformer original y reutilizar la cabeza de masked-LM como cabeza de predicción del siguiente token. La atención se ejecuta mediante FlashAttention-2 (arXiv:2307.08691).

El ajuste fino se realizó sobre todos los parámetros del modelo con el objetivo de next-token prediction utilizando el dataset OMG_screened (alexeyhramov/OMG_screened). El tokenizador y la arquitectura base se mantienen sin cambios respecto a gLM2. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación autoregresiva de secuencias genómicas (continuación de secuencias de ADN).
- Modelado de lenguaje sobre datos metagenómicos y genómicos.
- Predicción del siguiente token en el espacio de tokens del tokenizador de gLM2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües en lenguaje natural: no disponible (dominio biológico).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Continuación y generación de secuencias genómicas: el modelo puede completar fragmentos de ADN tokenizados, útil para exploración de secuencias plausibles en investigación genómica.
- Modelado de secuencias metagenómicas: entrenado sobre OMG_screened, permite calcular verosimilitudes y generar secuencias representativas de comunidades microbianas.
- Puntuación de secuencias por verosimilitud: al ser un modelo causal, puede emplearse para evaluar la probabilidad de secuencias candidatas en tareas de filtrado o priorización.
- Investigación en modelos de lenguaje biológico: sirve como referencia para estudiar la adaptación de masked-LM genómicos a esquemas autoregresivos.
- Preentrenamiento y ajuste posterior: al estar bajo Apache 2.0 y en formato transformers, puede usarse como base para ajustes finos en tareas genómicas específicas.
- Experimentación académica en genómica computacional: adecuado para prototipos de generación de secuencias en entornos de investigación con recursos moderados (670M parámetros).
- Integración en pipelines de bioinformática: mediante la librería transformers con custom_code, puede incorporarse a flujos de análisis que requieran generación o puntuación de secuencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en FP16/BF16 para los 670,6 millones de parámetros (más overhead de activaciones y contexto); en cuantización de 8 bits rondaría 0,7 GB y en 4 bits unos 0,35 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para FP16 con contextos moderados; GPU de datacenter (A100, H100) para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, entre otras, siempre que el contexto no sea muy extenso.
- Opciones de despliegue: librería transformers (con custom_code); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gLM2-AR | 670,6 M | No disponible | Causal / autoregresivo, genómico | Apache 2.0 | Hugging Face (alexeyhramov/gLM2-AR) |
| gLM2-clean | No disponible | No disponible | Masked-LM genómico (base) | No disponible | Hugging Face (alexeyhramov/gLM2-clean) |
| gLM2_650M (Tatta Bio) | ~650 M | No disponible | Masked-LM genómico | No disponible | Hugging Face (tattabio/gLM2_650M) |

## Limitaciones y advertencias

- Modelo de dominio biológico: no está diseñado para lenguaje natural ni tareas generales de texto.
- Riesgo de alucinación: como modelo generativo, puede producir secuencias genómicas plausibles pero no necesariamente biológicamente válidas; requiere validación experimental.
- Longitud de contexto no documentada: limita el diseño de aplicaciones que requieran secuencias largas.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del corpus OMG_screened y de gLM2-clean.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales ni garantías.
- Caveats para producción: uso de custom_code en transformers puede requerir versiones específicas de la librería; no hay cuantizaciones oficiales ni benchmarks publicados que respalden el rendimiento.
- Bajo número de descargas (63) y ausencia de validación comunitaria: se recomienda evaluar antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeyhramov/gLM2-AR
- Modelo base gLM2-clean: https://huggingface.co/alexeyhramov/gLM2-clean
- Dataset OMG_screened: https://huggingface.co/datasets/alexeyhramov/OMG_screened
- gLM2_650M (Tatta Bio): https://huggingface.co/tattabio/gLM2_650M
- Paper OMG dataset (bioRxiv): https://doi.org/10.1101/2024.08.14.607850
- Paper FlashAttention-2 (arXiv): https://doi.org/10.48550/arXiv.2307.08691
