# kishor-tatavarty/pahvp-ivf-vlm-weights

## Resumen

El repositorio `pahvp-ivf-vlm-weights` contiene los pesos entrenados que acompañan al artículo *Consistency Is Not Correctness: Benchmarking CNNs and Vision–Language Models for Gardner Blastocyst Grading* (V. S. Kishor Tatavarty, 2026). No se trata de un modelo fundacional nuevo, sino de un conjunto de adaptadores LoRA y checkpoints de CNN publicados como material reproducible de un benchmark académico. El objetivo es evaluar si los modelos de visión-lenguaje (VLM) y las CNN asignan de forma consistente la clasificación morfológica de blastocistos según la escala de Gardner, un estándar clínico usado en reproducción asistida.

El autor parte de la familia Qwen2.5-VL en sus variantes de 7B y 32B parámetros, sobre las que entrena adaptadores LoRA para la tarea de grading. El repositorio incluye además 15 checkpoints de ConvNeXt-Tiny (tres brazos experimentales por cinco semillas) y un archivo con las particiones de datos y métricas por ejecución. El material se distribuye bajo licencia MIT y está pensado exclusivamente para investigación, no como herramienta clínica.

El resultado central del trabajo, según la model card, es que los adaptadores VLM muestran una concordancia pobre con los grados asignados por paneles de expertos en ICM (masa celular interna) y TE (trof ectodermo), lo que cuestiona que la consistencia entre ejecuciones implique corrección frente al criterio humano. La relevancia actual reside en que ofrece un banco de pruebas reproducible para quien quiera analizar sesgos y límites de los VLM en imágenes biomédicas especializadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen2.5-VL (7B y 32B); checkpoints ConvNeXt-Tiny para los brazos CNN |
| Parametros totales | Depende del modelo base: Qwen2.5-VL-7B-Instruct o Qwen2.5-VL-32B-Instruct; los adaptadores LoRA son un subconjunto adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL) |
| Tipos de cuantizacion | No disponible; el repositorio publica safetensors sin cuantizaciones precalculadas |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA y state dicts de ConvNeXt-Tiny en `.pt`) |

## Arquitectura y entrenamiento

El componente principal son adaptadores LoRA entrenados sobre Qwen2.5-VL en sus versiones 7B y 32B, un VLM de la familia Qwen que combina un codificador visual con un transformer de lenguaje. El repositorio documenta 19 ejecuciones de adaptadores organizadas por etiquetas: `v3`, `v3s1`, `v3s2` (configuración plateada con tres semillas), `vl1e5s*` (LoRA de visión con tasa 1e-5), `v3_32b` (variante de 32B), `gcv_sg_f*` y `gcv_go_f*` (pliegues de validación cruzada sobre el conjunto dorado) y `v2` (la ejecución que colapsó). Además se incluyen 15 checkpoints de ConvNeXt-Tiny correspondientes a tres brazos experimentales (A, B, C) por cinco semillas.

El entrenamiento se realizó sobre el dataset unicéntrico de Kromp et al. (Scientific Data, 2023), que no se redistribuye en este repositorio. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el objeto del ajuste es una tarea de clasificación morfológica, no de generación abierta. La innovación metodológica del trabajo es el propio diseño del benchmark: comparar la consistencia entre ejecuciones con la corrección frente a un panel de expertos, y publicar predicciones por ejecución para permitir la reproducción.

## Capacidades

- Clasificación morfológica de blastocistos según la escala de Gardner sobre imágenes de microscopía, mediante los adaptadores LoRA sobre Qwen2.5-VL.
- Evaluación comparativa CNN frente a VLM: los checkpoints ConvNeXt-Tiny permiten reproducir los brazos A, B y C del benchmark.
- Reproducción de experimentos con múltiples semillas (tres semillas en la configuración plateada, cinco semillas en los brazos CNN).
- Validación cruzada sobre un subconjunto dorado mediante los pliegues `gcv_sg_f*` y `gcv_go_f*`.
- Generación de predicciones por ejecución, publicadas en el repositorio de GitHub junto con las particiones de datos.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking; el uso previsto es el benchmark de grading.

## Casos de uso

- Reproducción del benchmark académico: cargar los adaptadores LoRA y los checkpoints CNN para replicar las métricas del artículo y verificar la afirmación de que la consistencia no equivale a corrección en ICM y TE.
- Investigación sobre calibración de VLM en imágenes biomédicas: usar las 19 ejecuciones para estudiar la varianza entre semillas y configuraciones de LoRA en una tarea de clasificación fina.
- Comparación CNN frente a VLM: emplear los tres brazos de ConvNeXt-Tiny y los adaptadores Qwen2.5-VL como línea base en estudios posteriores de morfología embrionaria.
- Análisis de fallos y sesgos: la ejecución `v2` documentada como colapsada sirve como caso de estudio de inestabilidad en el ajuste fino de adaptadores.
- Docencia y formación en embriología computacional: el conjunto permite ilustrar las diferencias entre concordancia interobservador y exactitud frente a panel experto.
- Desarrollo de metodología de evaluación: el diseño de validación cruzada sobre conjunto dorado puede reutilizarse como plantilla para benchmarks de otras tareas de grading médico.
- Auditoría de herramientas de IA clínica: sirve para demostrar por qué un modelo con alta consistencia interna no debe adoptarse sin validación frente a expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo y al repositorio de GitHub para las métricas completas y las predicciones por ejecución, e indica cualitativamente que los adaptadores VLM concuerdan pobremente con los grados del panel experto en ICM y TE.

## Requisitos de hardware

- El repositorio ocupa 5,3 GB e incluye adaptadores LoRA y checkpoints CNN; el peso real en inferencia lo determina el modelo base Qwen2.5-VL-7B o 32B que se cargue.
- Para Qwen2.5-VL-7B en precisión completa se estiman del orden de 14-16 GB de VRAM; en cuantización de 8 bits alrededor de 8-9 GB y en 4 bits en torno a 5-6 GB (estimaciones generales para el tamaño, no publicadas en la información disponible).
- Para Qwen2.5-VL-32B se requieren aproximadamente 64-70 GB en BF16, lo que exige GPUs de clase A100 80 GB o H100; en cuantización de 8 bits puede caber en una A100 40 GB.
- Los adaptadores de 7B pueden ejecutarse en GPUs de consumo como RTX 4090 (24 GB) en BF16 o cuantizados en RTX 3090 y RTX 4080.
- Los checkpoints ConvNeXt-Tiny son ligeros y caben en cualquier GPU de consumo con varios GB de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar los adaptadores LoRA; vLLM o TGI para servir el modelo base con el adaptador; llama.cpp u Ollama solo si se generan cuantizaciones GGUF del modelo base, no incluidas en el repositorio.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pahvp-ivf-vlm-weights (este) | LoRA sobre Qwen2.5-VL 7B/32B + ConvNeXt-Tiny | No disponible | Grading de blastocistos Gardner | MIT | Hugging Face, 0 descargas |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en la informacion | VLM generalista | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-VL-32B-Instruct | 32B | No disponible en la informacion | VLM generalista | Apache 2.0 (modelo base) | Hugging Face |
| ConvNeXt-Tiny | ~28M | No aplica | Clasificación de imágenes | MIT | Repositorios oficiales |

La comparación directa con otros benchmarks de grading embrionario no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor declara explícitamente que no son herramientas clínicas y no deben emplearse para decisiones reproductivas.
- Entrenado sobre un único centro (dataset de Kromp et al.), lo que limita la generalización a otras poblaciones, microscopios y protocolos de laboratorio.
- Concordancia pobre con el panel experto en ICM y TE, según la model card; la consistencia entre ejecuciones no garantiza corrección.
- Una de las ejecuciones (`v2`) colapsó durante el entrenamiento, lo que evidencia inestabilidad en el ajuste de adaptadores.
- No se redistribuyen las imágenes del dataset; quien quiera reproducir debe obtenerlas por su cuenta y respetar sus condiciones.
- La licencia MIT cubre los pesos publicados, pero el uso del modelo base Qwen2.5-VL queda sujeto a su propia licencia.
- No hay información sobre sesgos demográficos, alucinación en texto libre ni cobertura multilingüe porque el uso previsto es la clasificación visual restringida.
- Sin descargas ni validación externa en el momento de la consulta; el repositorio es muy reciente y no ha sido replicado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kishor-tatavarty/pahvp-ivf-vlm-weights
- Repositorio de código, particiones y predicciones: https://github.com/kishor-tatavarty/pahvp-ivf-vlm
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Dataset de referencia: Kromp et al., Scientific Data 2023 (no incluido en el repositorio)
