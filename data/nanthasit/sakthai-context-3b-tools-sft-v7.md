# Nanthasit/sakthai-context-3b-tools-sft-v7

## Resumen

SakThai Context 3B Tools SFT v7 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit dentro de la coleccion SakThai Model Family. Su proposito es especializar un modelo de 3.000 millones de parametros en tareas de tool calling y generacion de texto conversacional en ingles, partiendo del modelo instructivo de Qwen.

El repositorio contiene unicamente checkpoints de entrenamiento y adaptadores LoRA, no un modelo fusionado listo para produccion. Segun la propia model card, el entrenamiento no ha finalizado: el checkpoint mas reciente corresponde al paso 150 de 748 previstos, fue subido el 24 de diciembre de 2026 y ha sido reemplazado por una version posterior denominada SakThai 3B v8.1. El autor indica explicitamente que el modelo "no esta listo para usar".

Su relevancia es limitada y de caracter experimental: sirve como registro del proceso de entrenamiento de la familia SakThai, pero no debe desplegarse en produccion. Ademas, el autor advierte de que los checkpoints publicados se entrenaron sobre una version defectuosa del dataset (v1.9.0), con etiquetas erroneas en aproximadamente el 30% de las filas de la tarea `tool_schema_variety`, lo que invalida la continuacion de este entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA tiene rango 16 (el numero exacto de parametros del adaptador no esta disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (licencia "other", solo uso no comercial) |
| Formato de pesos | safetensors (`adapter_model.safetensors`), mas ficheros de configuracion y tokenizer; tambien hay ficheros `.pt`, `.pth` y `.bin` en checkpoints |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-3B-Instruct. La configuracion del adaptador es rango 16, alpha 32 y dropout 0.05, con 2 epochs planificados y un total de 748 pasos previstos. El entrenamiento se realiza mediante supervisado (SFT) y se carga con `PeftModel.from_pretrained` sobre el modelo base.

El dataset utilizado es Nanthasit/sakthai-cycle-suite-v1. Segun la model card, los checkpoints publicados se generaron con la version v1.9.0 (revision `87b994539f9a68e0aad54ff171d53e80a7c98aa0`), que contiene etiquetas incorrectas en 177 de 600 filas de entrenamiento y 16 de 60 filas de validacion de la tarea `tool_schema_variety` (aproximadamente el 30%). Las versiones v1.9.1 y v1.9.2 corrigieron esos fallos, y la ultima version del dataset es v2.0.1. El autor advierte de que el notebook publicado de entrenamiento no coincide con los checkpoints subidos: el notebook usa RUN_NAME `sakthai-3b-v7-cycle-v191`, DATASET_VERSION v1.9.1 y otra ruta de salida, por lo que los checkpoints aqui presentes no provienen del notebook publicado.

Datos de progreso del entrenamiento (no son puntuaciones de benchmarks):

| Paso | Validation loss | Precision de token en validacion |
|---|---:|---:|
| 75 | 0,4155 | 90,0% |
| 150 | 0,3528 | 91,7% |

## Capacidades

- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling, segun las etiquetas y el dataset de entrenamiento (`tool-calling`).
- Especializacion en seleccion y uso de esquemas de herramientas, aunque con el dataset v1.9.0 las etiquetas de `tool_schema_variety` contienen errores.
- Razonamiento multi-paso y agentes: no hay evidencia de capacidades especificas declaradas mas alla del tool calling.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Evaluacion experimental de adaptadores LoRA para tool calling: el adaptador se carga con `PeftModel.from_pretrained` sobre Qwen2.5-3B-Instruct para estudiar como evoluciona la perdida de validacion en los pasos 75 y 150.
- Investigacion de curriculum de entrenamiento: el repositorio sirve para comparar el efecto de las versiones del dataset (v1.9.0 frente a v1.9.1, v1.9.2 y v2.0.1) sobre el ajuste del adaptador.
- Reproduccion de experimentos de SFT en entornos con recursos limitados: un adaptador LoRA de rango 16 sobre un modelo de 3B cabe en GPU de consumo, lo que permite repetir el entrenamiento con el dataset corregido.
- Analisis de calidad de datos: los errores documentados en `tool_schema_variety` (30% de filas mal etiquetadas) sirven como caso de estudio para disenar validaciones automaticas de esquemas en datasets de tool calling.
- Pruebas de integracion de PEFT con Qwen2.5: permite verificar el flujo de carga de `adapter_model.safetensors` con `adapter_config.json` y el tokenizer asociado.
- Base para entrenamientos corregidos: cualquier trabajo derivado deberia partir del dataset v2.0.1, usando este repositorio como referencia historica del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existen resultados de `sakthai-bench-v2` ni de BFCL para v7, y que las cifras de la tabla de progreso (validation loss 0,3528 y precision de token en validacion 91,7% en el paso 150) provienen del entrenamiento y no son puntuaciones de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM; el adaptador LoRA anade una cantidad marginal (rango 16). No hay datos oficiales de cuantizacion publicados para este adaptador.
- GPU recomendadas: GPU de consumo como RTX 4090 o RTX 3090 (24 GB) son suficientes para el modelo base en fp16; tambien cabe en GPUs de 8-12 GB con cuantizacion del base, aunque no se documenta soporte de cuantizacion para este adaptador.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas si se cuantiza el modelo base; en fp16 se recomienda 12 GB o mas.
- Opciones de despliegue: carga mediante `PeftModel.from_pretrained` con la libreria `peft` sobre `Qwen/Qwen2.5-3B-Instruct`; para servidores se puede fusionar el adaptador y usar vLLM, llama.cpp, Ollama o TGI con el modelo fusionado, aunque no hay instrucciones oficiales para este flujo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SakThai Context 3B Tools SFT v7 | 3B base + LoRA r=16 | No disponible | Qwen Research (no comercial) | Entrenamiento incompleto (150/748 pasos) |
| Qwen2.5-3B-Instruct (modelo base) | 3B | No disponible en la ficha | Qwen Research (no comercial) | Disponible y estable |
| SakThai 3B v8.1 | No disponible | No disponible | No disponible | Version posterior que reemplaza a v7 |
| BFCL u otros comparables de tool calling | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no esta listo para uso: el entrenamiento se detuvo en el paso 150 de 748 previstos y el autor indica que esta version ha sido reemplazada por SakThai 3B v8.1.
- Los checkpoints se entrenaron con la version v1.9.0 del dataset, que tiene alrededor del 30% de etiquetas erroneas en `tool_schema_variety`; no conviene continuar este entrenamiento.
- No coincidencia entre checkpoints y notebook: los registros de `training_args.bin` apuntan a `sakthai-3b-v7-cycle-v190`, mientras que el notebook publicado usa `sakthai-3b-v7-cycle-v191` y dataset v1.9.1, por lo que los checkpoints no son reproducibles a partir del notebook.
- Licencia Qwen Research: uso exclusivamente no comercial. Cualquier uso comercial esta restringido.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado; no existen resultados de BFCL ni de `sakthai-bench-v2`.
- Ficheros `.pt`, `.pth` y `.bin` en checkpoints son pickles de Python; solo deben abrirse si se confia en la fuente.
- Sesgos conocidos: no disponibles.
- El repositorio contiene unicamente adaptadores y checkpoints; no hay pesos fusionados ni pipeline de despliegue documentado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Version posterior recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
