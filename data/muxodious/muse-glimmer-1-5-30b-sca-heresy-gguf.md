# MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-GGUF es una cuantizacion estatica en formato GGUF del modelo Muse-Glimmer-1.5-30B-SCA-heresy, un fine-tune de Muse-Glimmer-1.5-30B producido por MuXodious mediante el motor de ablacion Heretic (v2.2.0.dev0) de P-E-W con la modificacion Sparse Column Abliteration (SCA). El objetivo del proceso es reducir el numero de rechazos del modelo base ante peticiones consideradas daninas, manteniendo la menor divergencia KL posible respecto al original.

El modelo cuenta con 27.854.794.240 parametros en los pesos completos segun los metadatos del Hub, y la ficha lo etiqueta con el pipeline image-text-to-text, lo que indica capacidad de entrada de imagen y texto. El repositorio pesa 21,7 GB, coherente con un unico archivo GGUF cuantizado de un modelo de ~28B parametros. La licencia es Apache 2.0 y el modelo esta publicado bajo el espacio de nombres de MuXodious.

Su relevancia radica en que documenta un procedimiento reproducible de "abliteration" con metricas cuantitativas de exito (2/101 rechazos frente a 101/101 iniciales, con divergencia KL de 0,0486) y ofrece el adaptador LoRA y su version GGUF por separado, lo que permite aplicar el mismo proceso a otros fine-tunes derivados de Muse-Glimmer-1.5-30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como image-text-to-text; detalles de la arquitectura del modelo base no publicados) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico (cuantizaciones concretas no detalladas en la informacion disponible; se menciona el uso de imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 21,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atencion, capas, etc.). Lo que si se documenta es el proceso de modificacion: se aplico el motor Heretic v2.2.0.dev0 con Sparse Column Abliteration, una tecnica que selecciona y modifica columnas especificas de los pesos para suprimir la direccion de rechazo. Los parametros reportados del proceso son: policy "benign-aware", window_lo 0,42, window_hi 0,85, fraction 0,0081, alpha 10,74, window_start 21, window_end 45, column_budget 10180 y columns_selected 10180.

El procedimiento empleo bnb_4bit, prompt de sistema vacio, datasets personalizados (daninos y benignos) y un prefijo de respuesta con etiquetas de formato del tipo `to=self<|message|><|eom|><|start|>assistant to=user<|message|>`. El resultado final (Trial 13) reduce los rechazos de 101/101 a 2/101 con una divergencia KL de 0,0486 respecto al modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline image-text-to-text y tag "conversational").
- Procesamiento de imagen y texto combinados (image-text-to-text), segun el pipeline declarado.
- Reduccion de rechazos: el fine-tune esta disenado para responder a peticiones que el modelo original rechazaba (2/101 rechazos frente a 101/101).
- Capacidad de aplicar el decensor sobre la marcha mediante el adaptador LoRA asociado, o de transferirlo a otros fine-tunes o merges basados en Muse-Glimmer-1.5-30B.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking o capacidades de audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de ablacion selectiva de columnas (SCA), con metricas de rechazo y divergencia KL documentadas por trial, para evaluar el compromiso entre supresion de rechazos y degradacion de capacidades.
- Evaluacion de tecnicas de "abliteration": comparar el efecto de distintos parametros (window_lo, window_hi, alpha, column_budget) sobre el comportamiento del modelo en un entorno controlado con datasets daninos y benignos.
- Despliegue local en equipos con GPU de consumo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware consumer, lo que facilita experimentos sin infraestructura de servidor.
- Generacion de respuestas sin restricciones en entornos de investigacion cerrados: util para estudiar como se comporta un modelo sin filtros de rechazo en tareas de red teaming y analisis de contenido sensible.
- Transferencia del decensor a modelos derivados: el LoRA y su version GGUF permiten aplicar el mismo proceso a fine-tunes o merges basados en Muse-Glimmer-1.5-30B, ampliando el alcance del experimento.
- Integracion en pipelines de evaluacion automatizada: el formato GGUF y la compatibilidad con transformers permiten conectar el modelo a harnesses de benchmark (como los usados para PIQA) para medir el impacto de la ablacion.

## Benchmarks y rendimiento

La model card incluye resultados de PIQA para varios trials del proceso de ablacion, comparados con el modelo original. Los datos disponibles son:

| Trial | Rechazos | KL divergence | PIQA acc | PIQA acc_norm | Original acc | Original acc_norm |
|---|---|---|---|---|---|---|
| Trial 13 (final) | 2/101 | 0,0486 | 0,8248 | 0,8384 | 0,8259 | 0,8417 |
| Trial 132 | 0/101 | 0,0528 | 0,8259 | 0,8373 | 0,8259 | 0,8417 |
| Trial 122 | 1/101 | 0,0525 | no disponible | no disponible | no disponible | no disponible |
| Trial 2 | 4/101 | 0,0464 | 0,8259 | 0,8373 | 0,8259 | 0,8417 |
| Trial 18 | 5/101 | 0,0425 | 0,8248 | 0,8373 | 0,8259 | 0,8417 |
| Trial 87 | 6/101 | 0,0347 | 0,8259 | 0,8390 | 0,8259 | 0,8417 |
| Trial 160 | 8/101 | 0,0347 | 0,8281 | 0,8411 | 0,8259 | 0,8417 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. La unica metrica de capacidad reportada es PIQA, donde la variacion respecto al original es minima (acc_norm entre 0,8373 y 0,8411 frente a 0,8417).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF pesa 21,7 GB, por lo que la cuantizacion incluida requiere aproximadamente 21-22 GB de VRAM para cargarse completa; cuantizaciones mas agresivas (no detalladas) reducirian este requisito.
- GPU recomendadas: para la cuantizacion de 21,7 GB se necesita al menos una GPU con 24 GB (RTX 4090, RTX 3090) o superior (A100 40/80 GB, H100) para evitar offloading a CPU.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con la cuantizacion de 21,7 GB; en GPUs de 16 GB seria necesario offloading o una cuantizacion menor no especificada.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; tambien transformers (el repo declara library_name: transformers y endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy-GGUF (este) | ~27,85B | no disponible | PIQA acc_norm 0,8384 (Trial 13) | Apache 2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B-SCA-heresy (base del GGUF) | ~27,85B | no disponible | PIQA acc_norm 0,8417 (original) | Apache 2.0 | pesos completos en HF |
| Muse-Glimmer-1.5-30B-SCA-LoRA | adaptador LoRA | no disponible | no disponible | Apache 2.0 | LoRA y GGUF en HF |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El proceso de ablacion elimina deliberadamente los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues publicos sin moderacion adicional.
- La divergencia KL de 0,0486 indica una degradacion medible respecto al modelo original, aunque pequena en PIQA; otras capacidades no evaluadas podrian verse afectadas.
- La model card indica explicitamente "Note: To be written", por lo que falta documentacion sobre arquitectura, datos de entrenamiento, contexto e idiomas.
- No se especifican los tipos exactos de cuantizacion GGUF incluidos ni sus tamanos individuales, solo el total del repo (21,7 GB).
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros de rechazo puede acarrear responsabilidad legal y de reputacion para quien lo despliegue.
- El modelo esta etiquetado como image-text-to-text, pero no se documenta la calidad ni el alcance de las capacidades de vision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Adaptador LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- GGUF del LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA/tree/main/GGUF
- Motor Heretic: https://github.com/p-e-w/heretic
- Modificacion Sparse Column Abliteration: https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Paper referenciado (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
