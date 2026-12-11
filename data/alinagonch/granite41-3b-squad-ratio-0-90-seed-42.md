# AlinaGonch/granite41-3b-squad-ratio-0.90-seed-42

## Resumen

`AlinaGonch/granite41-3b-squad-ratio-0.90-seed-42` es un checkpoint de la familia IBM Granite 4.1, concretamente un ajuste fino del modelo de 3.000 millones de parametros, publicado por el usuario AlinaGonch en Hugging Face. El nombre del repositorio sugiere un experimento de ajuste fino sobre el conjunto de datos SQuAD con una ratio de 0,90 y semilla 42, lo que apunta a un trabajo de investigacion sobre seleccion de datos o destilacion parcial mas que a un modelo de proposito general listo para produccion. El repositorio ocupa 0,4 GB, un tamano coherente con pesos en safetensors de un modelo de 3B en cuantizacion reducida o con pesos parciales.

La model card es la plantilla automatica de Hugging Face y no aporta informacion sustantiva: no declara autor real, licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Toda la informacion tecnica que se presenta a continuacion deriva del identificador del modelo, del tamano del repositorio, de las etiquetas del Hub y de las convenciones conocidas de la familia Granite 4.1; los datos no verificables se marcan explicitamente como no disponibles.

La relevancia de esta ficha es limitada pero concreta: sirve para identificar rapidamente que se trata de un artefacto de investigacion derivado de Granite 4.1 3B, no de un modelo publicado oficialmente por IBM, y para advertir de los riesgos de usarlo en produccion sin documentacion de licencia ni evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia IBM Granite 4.1; detalles exactos no disponibles en la model card) |
| Parametros totales | 3.000 millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 0,4 GB |
| Etiquetas del Hub | transformers, safetensors, arxiv:1910.09700, endpoints_compatible, region:us |
| Fecha de creacion | 2026-08-19 |
| Ultima actualizacion | 2026-10-17 |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 4.1 en su variante de 3B, un transformer denso decoder-only. Sin embargo, la model card no documenta ni la arquitectura exacta, ni el numero de capas, dimensiones ocultas o cabezas de atencion, ni el tokenizador empleado. Tampoco se especifica si el checkpoint conserva la configuracion original de Granite o si se ha modificado.

Respecto al entrenamiento, el identificador `squad-ratio-0.90-seed-42` sugiere un ajuste fino supervisado sobre SQuAD (Stanford Question Answering Dataset) con un submuestreo del 90 por ciento de los datos y una semilla fija de 42 para garantizar reproducibilidad. Es un patron habitual en experimentos academicos sobre curvas de escalado de datos o sobre sensibilidad a la seleccion de ejemplos. No se documentan hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento posterior. La etiqueta `arxiv:1910.09700` corresponde al articulo de Lacoste et al. sobre el calculo del impacto ambiental del aprendizaje automatico, citado en la plantilla de la model card, y no debe interpretarse como referencia al entrenamiento del modelo.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Granite 4.1 3B.
- Respuesta a preguntas extractivas y generativas, dado el ajuste fino sobre SQuAD.
- Razonamiento basico y comprension lectora en el dominio de los articulos de Wikipedia presentes en SQuAD.
- Soporte de tool calling: no confirmado para este checkpoint; el modelo base Granite 4.1 lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; SQuAD es un corpus integramente en ingles, por lo que es probable que el ajuste haya reforzado el sesgo hacia el ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre seleccion de datos: el checkpoint permite reproducir el experimento con semilla 42 y comparar la curva de aprendizaje frente a otras ratios de SQuAD; es su uso principal y mas realista.
- Evaluacion de robustez ante submuestreo: util para medir cuanto degrada un ajuste fino con el 90 por ciento de los datos frente al corpus completo en tareas de QA extractivo.
- Baseline en experimentos de destilacion o poda: al ser un modelo de 3B, sirve como referencia ligera para comparar tecnicas de compresion sobre la misma base.
- Pruebas de reproducibilidad en pipelines de transformers: el repositorio es pequeno (0,4 GB) y se carga con la libreria estandar, lo que facilita integrarlo en tests automatizados de infraestructura.
- Analisis de sesgos en QA: al estar entrenado sobre SQuAD, permite estudiar sesgos de dominio (Wikipedia en ingles) en un entorno controlado.
- Docencia y demostraciones: adecuado para ilustrar el flujo completo de publicacion de un ajuste fino en el Hub, incluida la generacion automatica de model cards.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni agentes autonomos, al no existir evaluacion ni garantias de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un transformer denso de 3B, en fp16 se situaria en torno a 6-7 GB de pesos, y en cuantizacion de 4 bits en torno a 2-3 GB, aunque estas cifras no estan confirmadas para este checkpoint concreto.
- GPU recomendadas: no disponibles. Para un modelo de este tamano, opciones habituales serian A100, H100, L40S o RTX 4090, pero no hay datos de rendimiento publicados.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas en cuantizacion, pero no verificado.
- Opciones de despliegue: transformers (libreria declarada). La etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se declaran artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AlinaGonch/granite41-3b-squad-ratio-0.90-seed-42 | 3B (segun identificador) | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint de investigacion sin model card sustantiva |
| ibm-granite/granite-4.1-3b (modelo base de referencia) | 3B | no disponible en esta ficha | licencia Granite de IBM (consultar en el Hub) | Hugging Face, ampliamente distribuido | Modelo oficial con documentacion completa |
| Qwen2.5-3B | 3B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa densa de tamano comparable con contexto largo |
| Llama 3.2 3B | 3B | 128.000 tokens (segun documentacion publica de Meta) | Licencia comunitaria Llama 3.2 | Hugging Face | Requiere aceptacion de terminos |

La comparacion con el modelo base y con alternativas de 3B es orientativa: no existen datos de evaluacion de este checkpoint que permitan afirmar si supera o no a sus pares en tareas de QA.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla automatica sin datos de autor, licencia, idiomas ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base Granite 4.1 de IBM.
- Riesgo de sobreajuste a SQuAD: el ajuste fino sobre un unico dataset de QA en ingles puede degradar capacidades generales del modelo base, incluido el tool calling y el multilingue.
- Sesgo de dominio: SQuAD se construye a partir de articulos de Wikipedia en ingles, lo que introduce sesgos de cobertura tematica, registro formal y perspectiva cultural.
- Riesgo de alucinacion: no evaluado; en tareas extractivas el modelo puede generar respuestas plausibles no presentes en el contexto.
- Idiomas: no se declara soporte multilingue y es probable que el rendimiento fuera del ingles sea deficiente tras el ajuste.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Fechas de creacion y actualizacion en 2026: conviene verificar la integridad del repositorio antes de descargarlo en entornos de produccion.
- No apto para produccion sin una evaluacion propia previa: no hay benchmarks, ni pruebas de seguridad, ni analisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlinaGonch/granite41-3b-squad-ratio-0.90-seed-42
- Paper citado en la etiqueta del Hub (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Dataset SQuAD (referencia del ajuste fino, segun el identificador): https://huggingface.co/datasets/rajpurkar/squad
- Familia IBM Granite en Hugging Face (modelo base de referencia): https://huggingface.co/ibm-granite
