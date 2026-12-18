# 0xrushi/OpenPhysSymbol

## Resumen

OpenPhysSymbol es un adaptador LoRA publicado por el usuario 0xrushi sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct, orientado a regresion simbolica de ecuaciones fisicas a partir de graficas y observaciones numericas. El repositorio contiene dos adaptadores entrenados en fases distintas (SFT y GRPO) bajo el nombre interno VIPER-R1, junto con scripts de verificacion y evaluacion reproducibles. El modelo resuelve el problema de inferir expresiones simbolicas (ecuaciones) desde datos visuales y medidas numericas, una tarea habitual en descubrimiento cientifico asistido por IA.

El adaptador se entrena sobre el dataset OpenPhysSymbol, que contiene 5.000 sistemas simulados con imagenes PNG sin titulo, trayectorias de precision completa y prompts de medicion compactos. La relevancia actual radica en su enfoque de reproducibilidad: pesos, hashes SHA-256, configuraciones de evaluacion y verificadores estan publicados, lo que permite auditar los resultados de forma independiente. El modelo base tiene 7B parametros, arquitectura transformer multimodal con vision, y el adaptador ocupa aproximadamente 0,3 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B-Instruct) con adaptadores LoRA |
| Parametros totales | 7B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct (revision `cc594898137f460bfe9f0759e9844b3ce807cfb5`), un transformer multimodal con encoder de vision y decoder de lenguaje. El adaptador tiene rango 16 en el modulo de lenguaje y rango 32 en el proyector visual. Se publican dos variantes: una entrenada con SFT (tres epocas, 750 pasos, checkpoint seleccionado por validacion) y otra inicializada desde el SFT y continuada con GRPO (24 pasos configurados, 384 rollouts de entrenamiento sin clipping). Ambas variantes son alternativas independientes: el adaptador GRPO ya incluye la inicializacion SFT y no deben apilarse.

El entrenamiento usa el split `family_v2/train` del dataset OpenPhysSymbol: 4.000 sistemas, cada uno con dos graficas y 100 observaciones redondeadas a cuatro cifras significativas. Los objetivos son solo ecuaciones, excluyendo los tokens del prompt de la funcion de perdida. La evaluacion se realiza sobre 128 casos fijos de validacion `family_v2`. El SFT obtiene un Jaccard estructural de 0,544996 y el GRPO de 0,543713 (diferencia emparejada de -0,001283, intervalo bootstrap del 95% de [-0,014469, 0,017204]), por lo que el GRPO no demuestra una mejora clara en validacion.

## Capacidades

- Regresion simbolica de ecuaciones fisicas a partir de graficas e imagenes.
- Comprension de imagenes (image-text-to-text) con el modelo base Qwen2.5-VL-7B-Instruct.
- Razonamiento numerico sobre observaciones con cuatro cifras significativas.
- Generacion de expresiones simbolicas en formato de ecuacion.
- Capacidades multilingues limitadas al ingles (`en`).
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Descubrimiento de leyes fisicas a partir de datos experimentales: el modelo recibe graficas y observaciones numericas y devuelve una ecuacion candidata, util en laboratorios que generan trayectorias simuladas o medidas de sensores.
- Reproduccion y auditoria de resultados cientificos: los scripts de verificacion incluidos permiten recalcular puntuaciones sobre los 128 casos de validacion y comparar con los resultados publicados.
- Docencia e investigacion en fisica computacional: el adaptador puede usarse para generar hipotesis simbolicas sobre sistemas simulados y contrastarlas con las referencias del dataset.
- Evaluacion de metodos de regresion simbolica multimodal: el dataset y los adaptadores sirven como banco de pruebas reproducible para comparar tecnicas de SFT frente a RL (GRPO).
- Analisis de graficas cientificas en pipelines de extraccion de conocimiento: el modelo base aporta vision y el adaptador especializa la salida hacia expresiones matematicas.
- Prototipado de asistentes de analisis de datos fisicos: integrable via Transformers + PEFT en entornos de investigacion con GPU unica.

## Benchmarks y rendimiento

| Modelo | Etapa | Jaccard estructural | Casos parseados | Cap hits |
|---|---|---:|---:|---:|
| OpenPhysSymbol (SFT) | SFT, 750 pasos | 0,544996 | 128/128 | 0 |
| OpenPhysSymbol (GRPO) | GRPO, 24 pasos | 0,543713 | 128/128 | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion numerica original de la Tabla 1 del paper no fue evaluada de forma independiente. Un resultado separado de 0,886 corresponde a un ajustador de libreria conocido y no es una puntuacion del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 7B parametros en bfloat16, lo que requiere aproximadamente 14-16 GB de VRAM para inferencia sin cuantizar, mas el adaptador LoRA (0,3 GB).
- GPU recomendadas: el ejemplo de verificacion usa `--gpus all` en Docker con `unsloth/unsloth:latest`; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano del modelo base (7B), cabria en GPUs de 24 GB si se aplica cuantizacion, pero no se documenta.
- Opciones de despliegue: Transformers + PEFT (inferencia portable fresca), vLLM (usado en la evaluacion historica), Docker con imagen `unsloth/unsloth:latest`.
- Latencia y throughput: no disponibles. La evaluacion historica uso vLLM y la inferencia portable usa Transformers + PEFT, por lo que las diferencias de backend deben reportarse.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un adaptador especializado sobre Qwen2.5-VL-7B-Instruct; no se han publicado comparativas con otras alternativas de regresion simbolica multimodal en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo genera ecuaciones simbolicas que pueden no corresponder a la fisica subyacente.
- Limitaciones de idioma: solo ingles (`en`).
- Restricciones de licencia: Apache 2.0, permite uso comercial; el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse.
- El GRPO no demuestra mejora sobre SFT en validacion (diferencia -0,001283, intervalo que cruza cero).
- Los adaptadores no deben apilarse: el GRPO incluye la inicializacion SFT.
- El split de test de `visibility_v5` no es held-out para estos modelos porque las asignaciones entre configuraciones difieren; debe usarse `family_v2` para evaluar.
- El mapa de calor de oclusion de titulos prueba el checkpoint liberado por los autores, no estos adaptadores; la auditoria de intervencion sobre estos adaptadores no se ha realizado.
- La comparacion numerica original de la Tabla 1 no fue evaluada de forma independiente.
- La evaluacion historica uso vLLM y la inferencia portable usa Transformers + PEFT; las diferencias de backend deben reportarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrushi/OpenPhysSymbol
- Dataset OpenPhysSymbol: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Repositorio VIPER-R1 (adaptadores SFT y GRPO): https://huggingface.co/0xrushi/VIPER-R1
- Space interactivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2508.17380-viper-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
