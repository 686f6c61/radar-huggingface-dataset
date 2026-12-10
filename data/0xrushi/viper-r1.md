# 0xrushi/VIPER-R1

## Resumen

VIPER-R1 es un adaptador LoRA de tipo PEFT publicado por el usuario 0xrushi sobre el modelo base Qwen2.5-VL-7B-Instruct. Su proposito es la regresion simbolica de sistemas fisicos a partir de graficos e imagenes: dado un conjunto de observaciones experimentales representadas visualmente, el modelo debe producir la ecuacion simbolica que describe el sistema. El repositorio contiene dos adaptadores independientes entrenados de forma secuencial: uno de fine-tuning supervisado (SFT) y otro de optimizacion con GRPO (Group Relative Policy Optimization) inicializado desde el anterior.

El modelo forma parte de un esfuerzo de reproducibilidad academica vinculado a un articulo sobre razonamiento fisico simbolico, con un conjunto de datos publico de 5.000 sistemas simulados (OpenPhysSymbol) y scripts de verificacion incluidos. No se trata de un modelo de proposito general, sino de un artefacto de investigacion acotado a una tarea concreta de extraccion de ecuaciones a partir de diagramas.

La relevancia actual reside en su caracter reproducible: pesos, hashes SHA-256, configuracion de entrenamiento, semillas y evaluadores quedan expuestos publicamente, lo que permite auditar el pipeline completo. El adaptador SFT alcanza un Jaccard estructural de 0,5450 sobre 128 casos de validacion, ligeramente superior al GRPO (0,5437), lo que sugiere que la etapa de RL no aporto mejoria medible en esta configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen2.5-VL (vision-language) |
| Parametros totales | 7B (modelo base); adaptadores LoRA: rango 16 en lenguaje, rango 32 en proyector |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser PEFT, admite las del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal con encoder visual y decoder de lenguaje. La configuracion LoRA emplea rango 16 en las capas de lenguaje y rango 32 en el proyector vision-lenguaje, lo que permite adaptar tanto la representacion de las imagenes como la generacion textual. El entrenamiento se realizo en dos etapas: primero SFT durante tres epocas (750 pasos, checkpoint seleccionado por validacion), y despues GRPO sobre esa inicializacion, completando 24 de 24 pasos configurados y 384 rollouts sin clipping.

El conjunto de datos de entrenamiento es family_v2/train, con 4.000 sistemas, dos graficos por caso y 100 observaciones redondeadas a cuatro cifras significativas. Los objetivos son exclusivamente ecuaciones, excluyendo los tokens del prompt de la funcion de perdida. La innovacion metodologica principal es la trazabilidad: hashes de adaptadores, revision fija del modelo base (`cc594898137f460bfe9f0759e9844b3ce807cfb5`), manifiesto de dataset y verificador que reproduce puntuaciones en CPU o GPU.

## Capacidades

- Generacion de ecuaciones simbolicas a partir de imagenes de graficos y observaciones numericas.
- Razonamiento fisico acotado: identificacion de relaciones funcionales en sistemas simulados.
- Procesamiento image-text-to-text (entrada multimodal, salida textual estructurada).
- Reproduccion verificable de resultados mediante scripts incluidos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidad multilingue limitada al ingles.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Reproduccion de resultados academicos: el verificador incluido permite recalcular las puntuaciones de los 128 casos de validacion con `--replay` en CPU o con inferencia GPU fresca, util para revisores de articulos y grupos que auditan pipelines de RL.
- Investigacion en regresion simbolica: servir como baseline entrenado para comparar metodos de extraccion de ecuaciones a partir de representaciones visuales de datos experimentales.
- Docencia en fisica computacional: emplear el modelo para ilustrar como un VLM puede inferir leyes a partir de graficos, con la ventaja de que el dataset es publico y los resultados son trazables.
- Desarrollo de asistentes cientificos especializados: integrar el adaptador como componente de un pipeline que recibe figuras de articulos y propone ecuaciones candidatas para revision humana.
- Estudio de tecnicas de RLHF/GRPO: comparar los dos adaptadores (SFT frente a GRPO) para analizar el efecto de la etapa de RL en tareas de salida estructurada y simbolica.
- Validacion de infraestructura de evaluacion: usar los scripts de verificacion como plantilla para montar evaluaciones reproducibles de adaptadores PEFT con hashes y revisiones fijas.

## Benchmarks y rendimiento

| Etapa | Jaccard estructural | Casos parseados | Cap hits |
|---|---:|---:|---:|
| SFT (750 pasos) | 0,544996 | 128/128 | 0 |
| GRPO (24/24 pasos) | 0,543713 | 128/128 | 0 |

La diferencia pareada es de −0,001283 con un intervalo bootstrap descriptivo del 95 % de [−0,014469, 0,017204], es decir, sin ganancia clara del GRPO sobre el SFT. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 7B en bfloat16 requiere aproximadamente 14-16 GB, mas el adaptador LoRA (0,3 GB de repositorio).
- GPU recomendadas: A100 o H100 para inferencia comoda en bfloat16; el ejemplo oficial usa `device_map={"": 0}` sobre una unica GPU.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion del base, no documentada.
- Opciones de despliegue: Transformers + PEFT (ruta oficial del verificador) y vLLM (usado historicamente en la evaluacion, segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIPER-R1 (SFT/GRPO) | 7B + LoRA | no disponible | Regresion simbolica desde imagenes | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | VLM general | Apache 2.0 | Hugging Face |
| Alternativas especificas de regresion simbolica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo genera ecuaciones para el dominio de sistemas fisicos simulados de OpenPhysSymbol; no es un VLM de proposito general.
- El GRPO no mostro mejoria sobre el SFT en la validacion reportada; no debe asumirse que la etapa RL aporte ventaja.
- La comparacion numerica original de la Tabla 1 del articulo no fue evaluada de forma independiente.
- El heatmap de oclusion de titulos se aplico al checkpoint liberado por los autores del articulo, no a estos adaptadores; falta una auditoria de intervencion sobre ellos.
- El test split de visibility_v5 no es held-out para estos modelos, por lo que debe usarse family_v2 para evaluar.
- Los adaptadores no deben apilarse: el GRPO ya incluye la inicializacion SFT.
- Idioma limitado al ingles; no hay evidencia de generalizacion a otros idiomas.
- Riesgo de alucinacion en ecuaciones no presentes en la biblioteca conocida; el resultado 0,886 de un ajustador de biblioteca conocido no es una puntuacion del modelo.
- Uso comercial permitido por Apache 2.0, pero sin garantias de idoneidad para produccion fuera del dominio de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrushi/VIPER-R1
- Dataset OpenPhysSymbol: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Space interactivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2508.17380-viper-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
