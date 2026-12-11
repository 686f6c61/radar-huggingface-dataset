# AlinaGonch/granite41-8b-squad-ratio-0.10-seed-42

## Resumen

`granite41-8b-squad-ratio-0.10-seed-42` es un checkpoint de la familia IBM Granite 4.1, en su variante de 8.000 millones de parametros, publicado por el usuario AlinaGonch en Hugging Face. Por la nomenclatura del identificador, se trata de un ajuste fino derivado del modelo base `ibm-granite/granite-4.1-8b`, entrenado sobre el conjunto de datos SQuAD (Stanford Question Answering Dataset) con una fraccion de datos del 10 % (`ratio-0.10`) y semilla aleatoria fija (`seed-42`). El sufijo indica, por tanto, un experimento controlado de ajuste supervisado orientado a respuesta extractiva de preguntas, no un modelo de proposito general publicado oficialmente.

El modelo se distribuye en formato `safetensors` con pesos en el repositorio de 0,6 GB, lo que sugiere una publicacion parcial (probablemente adaptadores o un subconjunto de pesos) y no el checkpoint completo de 8B en bf16, que rondaria los 16 GB. La model card es la plantilla automatica de Hugging Face sin rellenar: no declara autor real, licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Cualquier uso en produccion exige verificar primero la integridad y procedencia de los pesos.

La relevancia de esta ficha es acotada: sirve como referencia para quien encuentre el repositorio y necesite saber que es (un fine-tune experimental de QA sobre Granite 4.1 8B) y que no es (un modelo listo para produccion con garantias documentadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 4.1); detalles no disponibles en la model card |
| Parametros totales | 8 000 millones (segun el identificador del repositorio) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Pipeline declarado | no disponible |
| Dataset de ajuste | SQuAD (inferido del identificador; no confirmado en la model card) |

## Arquitectura y entrenamiento

No hay informacion tecnica en la model card: todos los campos de arquitectura, datos, hiperparametros y procedimiento de entrenamiento estan marcados como `[More Information Needed]`. Por el identificador se puede inferir que parte del modelo base IBM Granite 4.1 de 8B, un transformer decoder-only, y que se ha sometido a un ajuste supervisado sobre SQuAD con una fraccion del 10 % del dataset y semilla 42. No consta si hubo RLHF, DPO, destilacion ni ninguna innovacion de atencion o decodificacion.

El patron de nombres (`ratio-0.10`, `seed-42`) es tipico de barridos experimentales de robustez o de estudios de scaling de datos de ajuste fino: se varia la fraccion del dataset y la semilla para medir varianza en el rendimiento. Esto implica que existen o pueden existir otros checkpoints hermanos con ratios y semillas distintas, pero no se han localizado en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Granite 4.1 8B.
- Respuesta extractiva de preguntas (question answering) sobre pasajes de contexto, que es la tarea objetivo del ajuste con SQuAD.
- Razonamiento basico y comprension lectora en el dominio de SQuAD (articulos de Wikipedia en ingles).
- Soporte de tool calling: no confirmado para este checkpoint; el modelo base Granite 4.1 lo soporta segun su documentacion oficial, pero el ajuste puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; SQuAD es monolingue en ingles, por lo que el ajuste probablemente estrecha el comportamiento hacia ese idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino con pocos datos: el checkpoint permite reproducir el efecto de entrenar con el 10 % de SQuAD y semilla 42, util para estudios de varianza y robustez frente a la seleccion de datos.
- Linea base de QA extractiva: sirve como referencia comparativa frente a modelos ajustados con el 100 % de SQuAD u otras semillas en experimentos academicos.
- Evaluacion de degradacion por sobreajuste: al ser un ajuste estrecho sobre un unico dataset, permite medir cuanto pierde el modelo base en tareas generales tras el fine-tune.
- Prototipado de pipelines de lectura comprensiva: para probar un sistema de extraccion de respuestas sobre documentos en ingles antes de invertir en un modelo mayor o en un servicio gestionado.
- Docencia y demos de Hugging Face: el tamano del repositorio (0,6 GB) y el formato `transformers` facilitan cargarlo en cuadernos y ejercicios practicos.
- Auditoria de artefactos del Hub: caso de estudio de repositorios con model card automatica sin rellenar, util para disenar politicas de validacion de modelos en una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion cumplimentada y no hay metricas de Exact Match ni F1 sobre SQuAD, ni resultados en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision porque el repositorio de 0,6 GB no contiene el checkpoint completo de 8B. Para el modelo base Granite 4.1 8B en bf16 se necesitarian aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas para el modelo base: A100 40/80 GB o H100 para servicio concurrente en bf16; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: un modelo de 8B en 4 bits cabe en RTX 3090, RTX 4090, RTX 4080 (16 GB) y en tarjetas de 12 GB con cuantizacion agresiva y contexto corto.
- Opciones de despliegue: `transformers` (declarado en el repo), vLLM y TGI para el modelo base; llama.cpp u Ollama si se generan pesos GGUF a partir del checkpoint completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite41-8b-squad-ratio-0.10-seed-42 | 8B | no disponible | no disponible | Hugging Face, repo de 0,6 GB | Fine-tune experimental sobre SQuAD |
| IBM Granite 4.1 8B (base) | 8B | no disponible en esta ficha | licencia Apache 2.0 segun la familia Granite (verificar en el repo oficial) | Hugging Face oficial | Modelo de proposito general del que deriva |
| Llama 3.1 8B Instruct | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face y ecosistema amplio | Alternativa generalista con contexto largo |
| Qwen2.5 7B Instruct | 7B | 32 768 tokens (128K en variantes turbo) | Apache 2.0 en la mayoria de variantes | Hugging Face y ecosistema amplio | Buena relacion tamano/rendimiento en QA y codigo |

La comparacion con los modelos oficiales es orientativa: el checkpoint de AlinaGonch no publica metricas, por lo que no se puede afirmar superioridad ni inferioridad en ninguna tarea.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento, hiperparametros ni evaluacion; el uso en produccion sin auditoria previa es desaconsejable.
- Licencia no declarada: no se puede asumir uso comercial permitido. Hay que verificar la licencia del modelo base Granite 4.1 y la del checkpoint derivado antes de cualquier despliegue.
- Repositorio de 0,6 GB para un modelo de 8B: es muy probable que no contenga el checkpoint completo, sino adaptadores o pesos parciales; comprobar la integridad antes de cargarlo.
- Riesgo de sobreajuste a SQuAD: el ajuste con el 10 % de un dataset monolingue en ingles puede degradar el rendimiento general y las capacidades multilingues del modelo base.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente fuera del dominio de Wikipedia en ingles.
- Sesgos: no documentados; SQuAD procede de articulos de Wikipedia, con los sesgos de cobertura y sesgo editorial de esa fuente.
- Idiomas: sin declaracion oficial; el ajuste con SQuAD sugiere un comportamiento optimizado para ingles.
- Sin soporte comunitario: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que los errores esten detectados y corregidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlinaGonch/granite41-8b-squad-ratio-0.10-seed-42
- Modelo base de referencia (familia Granite de IBM): https://huggingface.co/ibm-granite
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Paper de SQuAD: https://arxiv.org/abs/1606.05250
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
