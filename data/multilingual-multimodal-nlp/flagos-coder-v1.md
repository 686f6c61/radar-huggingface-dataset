# Multilingual-Multimodal-NLP/FlagOS-Coder-v1

## Resumen

FlagOS-Coder-v1 es un checkpoint multimodal de 35.107 millones de parametros totales obtenido mediante la interpolacion lineal de pesos entre el checkpoint afinado `Kernel-RSI-35B-A3B-Alpha` (Step 500) y el modelo base oficial Qwen3.6-35B-A3B, con una mezcla de 0,40 y 0,60 respectivamente. Lo publica la organizacion Multilingual-Multimodal-NLP en Hugging Face y su proposito principal es la generacion asistida por herramientas de kernels Triton para GPU y la optimizacion de kernels en pipelines de codigo.

El modelo hereda la arquitectura MoE `qwen3_5_moe` de su base y mantiene un procesador y una plantilla de chat identicos a los del modelo original. Su relevancia para desarrolladores e investigadores radica en dos aspectos: por un lado, la mezcla de pesos corrige la degradacion severa de envios observada en el checkpoint SFT puro (Alpha perdio 44 tareas entre la verificacion iterativa y el envio final), elevando la tasa de envios verificados a 167 de 210 tareas en KernelGenBench; por otro, el autor advierte de forma explicita que el padre afinado se entreno con trayectorias de profesor del conjunto de test de KernelGenBench, por lo que los resultados no constituyen una evaluacion independiente de generalizacion.

La ficha se publica con esa limitacion de procedencia senalada por el autor. El checkpoint se distribuye en BF16 en 16 shards safetensors (unos 70,2 GB de pesos) bajo licencia Apache 2.0 y requiere versiones de Transformers compatibles con la arquitectura `qwen3_5_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 35.107.181.936 (35,1 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 262.144 tokens en la evaluacion del autor (ventana usada en el harness) |
| Tipos de cuantizacion | no disponible; el checkpoint publicado esta en BF16 (con tensores F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, 70.214.494.520 bytes) |

Datos adicionales de integridad del merge publicados por el autor: 1.026 tensores en total (617 modificados y 409 identicos), 0 valores NaN/Inf, desplazamiento L2 de pesos de 13,0631 frente al base (0,54 % relativo) y de 20,0584 frente a Alpha Step 500.

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de la familia Qwen3.5/3.6 (`qwen3_5_moe`) de aproximadamente 35.100 millones de parametros totales, segun los metadatos del Hub. El checkpoint no se ha entrenado desde cero en este repositorio: se construye mediante interpolacion lineal por tensor en FP32, con posterior casteo al dtype original (BF16/F32), aplicando la formula `theta_merged = 0.40 * theta_Alpha_Step500 + 0.60 * theta_Qwen3.6-35B-A3B`. La arquitectura, el procesador y la plantilla de chat son identicos a los del modelo base Qwen3.6-35B-A3B.

El padre afinado `Kernel-RSI-35B-A3B-Alpha` (Step 500) se obtuvo mediante SFT de parametros completos sobre 8.120 filas derivadas de 6.548 sesiones de profesor generadas a partir del conjunto de test oficial de KernelGenBench. El autor etiqueta explicitamente el checkpoint con `testset_training=true` e `independent_generalization=false`. La innovacion tecnica del merge es precisamente mitigar el sobreajuste iterativo del SFT puro: anclar los pesos hacia el modelo base reduce la perdida de envios en tareas de agente de horizonte largo.

## Capacidades

- Generacion de kernels Triton optimizados para GPU en el contexto de KernelGenBench (110 tareas ATen, 50 cuBLAS, 50 vLLM 0.13).
- Flujo de trabajo agente con uso de herramientas y verificacion iterativa de codigo en horizontes largos de hasta 262.144 tokens de contexto y 65.536 tokens de salida maxima (segun la configuracion del harness de evaluacion).
- Razonamiento de tipo think: la carga con vLLM incluye `--reasoning-parser qwen3`, lo que confirma soporte de modos de razonamiento con etiquetas think.
- Tool calling y function calling: compatible con vLLM con los parametros `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y la carga se hace con `AutoProcessor` y `AutoModelForImageTextToText`.
- Capacidades conversacionales (tag `conversational`).
- No hay informacion sobre capacidades multilingues concretas; el campo Idiomas no esta disponible.

## Casos de uso

- Generacion de kernels Triton para produccion: el modelo puede recibir una especificacion de operacion ATen o cuBLAS y devolver una implementacion en Triton que pasa una verificacion automatizada, aprovechando el contexto de 262.144 tokens para incluir especificaciones, tests y trazas de fallos previos.
- Agentes de optimizacion de kernels con bucle de verificacion: puede iterar sobre una implementacion candidata usando tool calling para ejecutar tests y corregir errores, tal como demuestra el harness `harnesv15` con presupuesto de 4 horas efectivas.
- Reproduccion de investigacion en KernelGenBench: adecuado como baseline de investigacion para reproducir el resultado de 167/210 tareas verificadas, siempre reconociendo que no es una evaluacion independiente.
- Integracion en pipelines de CI/CD para microbenchmarks: el modelo puede generar variantes de kernels y someterlas a tests automatizados en entornos con GPUs; su compatibilidad con vLLM permite servir el modelo con politicas de concurrencia (48-way, `2xTP4`, 29,9 tok/s por peticion en la evaluacion del autor).
- Asistente de codigo en entornos de investigacion de compiladores y DSL: aprovecha el pipeline image-text-to-text heredado para diagnosticar capturas o diagramas de perfil junto con el codigo a optimizar.
- Prototipado rapido de kernels para vLLM: la suite evaluada incluye 50 tareas de vLLM 0.13, por lo que el modelo puede usarse para proponer y validar kernels que se integren en flujos de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en el harness `harnesv15` (commit `4c41b71`, presupuesto efectivo de 4 horas, contexto de 262.144 tokens, salida maxima de 65.536 tokens, `autocompact_pct=75`) sobre las 210 tareas completas de KernelGenBench:

| Modelo | Concurrencia y velocidad | ATen (110) | cuBLAS (50) | vLLM 0.13 (50) | Ever verified passed / 210 | Final passed / 210 | Mediana de speedup (>=1,0x / max) | Generalizacion independiente |
|---|---|---:|---:|---:|---:|---:|---|---|
| Qwen3.6-35B-A3B (base, 4 h) | 112-way (`4xTP4`), 14,9 tok/s/req | 57 (51,8 %) | 33 (66,0 %) | 16 (32,0 %) | 106 / 210 (50,48 %) | 104 / 210 (49,52 %) | 0,495x (15 / 4,25x) | Si |
| Kernel-RSI-35B-A3B-Alpha (Step 500, 4 h) | 96-way (`4xTP2`), 24,3 tok/s/req | 53 (48,2 %) | 38 (76,0 %) | 16 (32,0 %) | 107 / 210 (50,95 %) | 63 / 210 (30,00 %) | 0,404x (5 / 3,40x) | No (`testset_training=true`) |
| FlagOS-Coder-v1, merge 0,4xAlpha + 0,6xBase (4 h) | 48-way (`2xTP4`), 29,9 tok/s/req | 94 (85,5 %) | 47 (94,0 %) | 26 (52,0 %) | 167 / 210 (79,52 %) | 140 / 210 (66,67 %) | 0,458x (15 / 4,76x) | No (`testset_training=true`) |

Notas del autor sobre estos datos: el merge mejora en +60/+61 tareas a ambos padres; la fiabilidad de envio mejora frente al SFT puro; con menor rendimiento por peticion (9,1 tok/s/req en modo 210-way durante 5 h) los mismos pesos obtienen 144/210 ever verified passed y 114/210 final passed. No hay datos publicados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada: aproximadamente 70,2 GB solo para los pesos BF16, mas la cache KV en tiempo de ejecucion; con cuantizacion de 8 bits o 4 bits (no se publican cuantizaciones oficiales) el requisito baja a unos 35 GB y 18 GB respectivamente, cifras estimadas a partir del numero de parametros.
- GPU recomendadas: el autor sugiere provisionar memoria acelerada suficiente para los 70,2 GB, lo que exige configuraciones multi-GPU como `2xTP4` o `4xTP2`/`4xTP4` (8 GPUs) para ejecutar el modelo en BF16 tal como se evaluo.
- No cabe en una GPU de consumo individual en BF16; su despliegue en consumer GPU requeriria cuantizacion (no disponible de forma oficial).
- Despliegue: Transformers (version compatible con `qwen3_5_moe`, la config exportada registra 5.16.0), PyTorch y Accelerate con `device_map="auto"`, o vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput documentados en la evaluacion: 29,9 tok/s por peticion con 48-way sobre `2xTP4`, frente a 14,9 tok/s/req del base con 112-way y 24,3 tok/s/req de Alpha con 96-way.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Final passed (KernelGenBench 210) | Licencia | Generalizacion independiente |
|---|---|---|---|---|---|
| FlagOS-Coder-v1 | 35,1 mil millones | 262.144 tokens (harness) | 140 / 210 (66,67 %) | Apache 2.0 | No (`testset_training=true`) |
| Kernel-RSI-35B-A3B-Alpha (Step 500) | 35,1 mil millones (misma arquitectura) | no disponible | 63 / 210 (30,00 %) | Apache 2.0 (heredada del base) | No (`testset_training=true`) |
| Qwen3.6-35B-A3B (base) | 35,1 mil millones | no disponible | 104 / 210 (49,52 %) | Apache 2.0 | Si |

No hay datos de otros modelos comparables de generacion de kernels Triton en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint hereda pesos del padre Alpha, entrenado con trayectorias de profesor del conjunto de test oficial de KernelGenBench (`testset_training=true`). Los resultados 167/210 y 140/210 no son una evaluacion independiente de generalizacion (`independent_generalization=false`) y no deben presentarse como tal.
- No esta disponible el numero de parametros activos del MoE, lo que dificulta estimar coste de inferencia por token.
- No se documentan idiomas soportados, sesgos conocidos ni datos especificos de alucinacion.
- Requiere versiones de Transformers que soporten `qwen3_5_moe` (la configuracion exportada registra 5.16.0); versiones antiguas fallaran al cargar.
- Los pesos en BF16 ocupan unos 70,2 GB, por lo que el despliegue en una sola GPU de consumo no es viable sin cuantizacion, que no se distribuye de forma oficial.
- La sensibilidad al throughput es alta segun el autor: con 9,1 tok/s/req el resultado cae de 167/210 a 144/210 ever verified passed y de 140/210 a 114/210 final; mantener 20-30 tok/s/req es importante en evaluaciones de agente de horizonte largo.
- Licencia Apache 2.0 heredada del modelo base; el autor indica que se excluyen estados de optimizador, argumentos privados de entrenamiento, credenciales y logs internos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/FlagOS-Coder-v1
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Codigo: https://github.com/CSJianYang/Industrial-Coder/tree/main/Kernel/Kernel-RSI
- Coleccion Kernel-RSI: https://huggingface.co/collections/Multilingual-Multimodal-NLP/kernel-rsi-6b18ed1b329e0d1964614547
- Provenance de entrenamiento y merge (archivo en el repo): TRAINING_PROVENANCE.json
- Checksums de archivos (archivo en el repo): CHECKSUMS.json
- Licencia (archivo en el repo): LICENSE
