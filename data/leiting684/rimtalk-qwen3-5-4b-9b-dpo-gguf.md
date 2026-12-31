# leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF

## Resumen

RimTalk Qwen3.5 4B/9B DPO es una coleccion de modelos ajustados por leiting684 para el mod RimTalk v1.4.7 del videojuego RimWorld, orientados a roleplay conversacional en chino simplificado. Se distribuyen dos variantes derivadas de Qwen3.5 (4B y 9B) sobre bases "Uncensored HauhauCS Aggressive", entrenadas con SFT de ultimo turno enmascarado (1,51 epocas) y posteriormente con DPO usando una politica de referencia SFT precalculada.

El objetivo concreto es mejorar la estabilidad del formato JSONL en modelos locales pequenos y reducir vicios habituales del roleplay generado: descripciones entre parentesis excesivamente largas, cliches de novela web y cierres moralizantes. El repositorio incluye cuatro GGUF cuantizados (Q6_K, Q4_K_M para 4B; IQ4_XS y Q4_K_M para 9B), adaptadores LoRA, Modelfiles de Ollama y presets para 89 razas de DLC y mods.

Es relevante ahora porque demuestra un flujo completo de ajuste fino de bajo coste (LoRA + DPO + cuantizacion) ejecutable en GPU de consumo de 6-8 GB, con evaluacion empirica publicada sobre un conjunto dorado de 28 preguntas aisladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5), con modulo visual congelado durante el entrenamiento |
| Parametros totales | Dos variantes: 4B y 9B (segun nomenclatura del autor; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en la model card, `num_ctx=4096`) |
| Tipos de cuantizacion | GGUF: Q6_K, Q4_K_M (4B); IQ4_XS con imatrix, Q4_K_M (9B). Ademas LoRA sin cuantizar |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | Apache 2.0 (GGUF y LoRA); MIT (presets y Modelfiles) |
| Formato de pesos | GGUF, safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 en versiones 4B y 9B, sobre las bases DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark y GitMylo/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-safetensors. El ajuste se realiza con LoRA sobre la capa de lenguaje, manteniendo congelado `model.visual`. La fase SFT usa 854 muestras de entrenamiento y 46 de validacion con particion por componentes conexas sin fuga (95/5), calculando la entropia cruzada unicamente sobre el ultimo turno objetivo en JSONL mas el token `<|im_end|>`; el punto de control seleccionado es la epoca 1,51 (`checkpoint-81`).

La fase DPO emplea 287 pares de preferencia de entrenamiento y 13 de validacion, con una politica de referencia SFT precalculada en PyTorch puro para garantizar que pi_ref = pi_SFT. Los pares contrastan respuestas con un 11,71 % de parentesis en `chosen` frente a un 43,73 % en `rejected`. Hiperparametros: beta = 0,1, lr = 5e-6 para 4B y 3e-6 para 9B. Los datos de SFT se generaron con modelos docente (GLM-5.4, DeepSeek-V4.1-Flash, MiMo-V2.6-Pro) a partir de un conjunto de 26 demostraciones y un plano de escenarios propio. La cuantizacion IQ4_XS del 9B usa una matriz de importancia calibrada con corpus del dominio RimTalk.

## Capacidades

- Generacion de texto conversacional en chino simplificado con formato JSONL estable, pensado para el pipeline de RimTalk.
- Roleplay de personajes con control de estilo: reduccion de descripciones entre parentesis y de cierres aleccionadores.
- Conversaciones multi-turno dentro de una ventana de 4096 tokens.
- Salida compatible con el formato de lineas JSONL que espera el mod.
- Capacidad multilingue limitada: el ajuste esta orientado exclusivamente a chino simplificado.
- No incluye soporte de tool calling, function calling ni razonamiento multi-paso verificado.
- El modo de razonamiento de Qwen3.5 (etiquetas think) debe desactivarse en produccion segun indicaciones del autor.

## Casos de uso

- Dialogo de PNJ en RimWorld con RimTalk v1.4.7: el modelo genera las lineas JSONL que el mod consume directamente, con la ventana de 4096 tokens suficiente para el historial de conversacion de un colono.
- Ejecucion local sin conexion en portatiles con GPU de 6 GB: la variante 4B en Q6_K ocupa 3,67 GB de VRAM al 100 % en GPU y responde en 2,32 s por segmento, lo que permite jugar sin depender de servicios en la nube.
- Despliegue rapido con Ollama: el repositorio incluye cuatro Modelfiles listos para `ollama create`, con parametros de muestreo recomendados (temperature 0,72, top_p 0,90, min_p 0,05, repeat_penalty 1,10).
- Personalizacion de razas y facciones: los presets cubren 89 razas de DLC y mods populares, inyectando instrucciones dinamicas de personaje sin reentrenar.
- Reentrenamiento o reexportacion a otras precisiones: los adaptadores LoRA de 4B y 9B permiten fusionar con la base y generar cuantizaciones propias (por ejemplo Q8_0 o Q5_K_M) segun el hardware disponible.
- Investigacion sobre DPO con politica de referencia precalculada: el codigo en GitHub y el dataset V3 permiten reproducir el pipeline SFT + DPO completo en Colab.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto dorado aislado de 28 preguntas, semilla unica `seed=2718`, en RTX 3060 Laptop de 6 GB con Ollama:

| Modelo | Tamano | VRAM usada | GPU | Tiempo medio | Tasa de aprobacion estricta (28) |
|---|---|---|---|---|---|
| 4B DPO Q6_K | 3,23 GB | 3,67 GB | 100 % | 2,32 s/segmento | 92,9 % (26/28) |
| 4B DPO Q4_K_M | 2,55 GB | 2,98 GB | 100 % | 2,08 s/segmento | 92,9 % (26/28) |
| 9B DPO IQ4_XS | 4,90 GB | 4,18 GB | 76 % | 4,49 s/segmento | 78,6 % (22/28) |
| 9B DPO Q4_K_M | 5,29 GB | 4,94 GB | 71 % | 7,08 s/segmento | 96,4 % (27/28) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,98 GB para 4B Q4_K_M; 3,67 GB para 4B Q6_K; 4,18 GB para 9B IQ4_XS; 4,94 GB para 9B Q4_K_M (mediciones reales del autor en RTX 3060 Laptop de 6 GB).
- GPU recomendadas: RTX 3060 Laptop 6 GB (referencia medida); 8 GB o mas para la variante 9B Q4_K_M con carga completa en GPU.
- Cabe en GPU de consumo: si, desde 4 GB para 4B Q4_K_M y desde 6 GB para 9B IQ4_XS con descarga parcial a CPU.
- Opciones de despliegue: Ollama (Modelfiles incluidos), llama.cpp y cualquier runtime compatible con GGUF; los LoRA en safetensors se cargan con transformers/PEFT.
- Latencia y throughput: 2,08-2,32 s por segmento en 4B y 4,49-7,08 s por segmento en 9B, segun la tabla del autor en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RimTalk Qwen3.5 4B/9B DPO | 4B y 9B | 4096 (recomendado) | Roleplay chino para RimTalk | Apache 2.0 (MIT en presets) | Hugging Face, ModelScope |
| Qwen/Qwen3.5-4B | 4B | No disponible en la informacion | Modelo generalista | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible en la informacion | Modelo generalista | No disponible en la informacion | Hugging Face |
| DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B | No disponible en la informacion | Base sin censura, generalista | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks cruzados con alternativas de roleplay en chino.

## Limitaciones y advertencias

- Sesgos: el modelo esta ajustado sobre datos sinteticos generados por modelos docente y sobre una base "uncensored"; el filtrado de contenido depende del pipeline de RimTalk.
- Riesgo de alucinacion: la variante 4B presenta "pequenos deslizamientos" de persona y detalles segun el autor; no es fiable para tareas factuales.
- Limitaciones de idioma: solo chino simplificado; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Contexto: la ventana recomendada es 4096 tokens; no hay datos sobre longitudes mayores.
- Restricciones de licencia: Apache 2.0 para pesos y LoRA, MIT para presets y Modelfiles; revisar NOTICE para atribuciones de los modelos base.
- Caveats de produccion: es obligatorio desactivar el modo de razonamiento de Qwen3.5 (etiquetas think) mediante `reasoning_effort="none"` o el interruptor del cliente; la variante 9B IQ4_XS ocasionalmente supera las 9 lineas por turno; no apto para programacion ni matematicas.
- El recuento de parametros no esta verificado y la fecha de creacion del repositorio es posterior a la fecha actual conocida, lo que sugiere metadatos no convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF
- ModelScope (espejo): https://modelscope.cn/models/leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF
- Codigo y scripts de reproduccion: https://github.com/leiting684/rimtalk-dataset-foundry
- Dataset V3: https://huggingface.co/datasets/leiting684/rimtalk-chinese-roleplay-v3
- Base 4B: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Base 9B: https://huggingface.co/GitMylo/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-safetensors
- Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
