# Arko007/Zenyx-MCEN-Delta-Mamba

## Resumen

Zenyx-MCEN-Delta-Mamba es un modelo de lenguaje base de aproximadamente 565 millones de parametros desarrollado por Arko007. Se trata de un artefacto de investigacion que intercala capas Mamba-3 (MIMO) y Gated DeltaNet-2 (GDN-2) como mezcladores de secuencia, junto con dos etapas MCEN (un nucleo de "razonamiento" de punto fijo reversible con memoria de regla delta). Fue entrenado desde cero con el tokenizer de DeepSeek sobre la mezcla Zenyx-V3.

El modelo es relevante como experimento de arquitectura hibrida (SSM y DeltaNet en lugar de atencion pura) en regimen de entrenamiento corto: 1,43B tokens sobre una variante convertida de 619,2M de parametros (`main565m-gqa`, 14 etapas). Con aproximadamente 2,3 tokens por parametro, esta muy por debajo de la regla habitual de ~20 tokens por parametro, por lo que su calidad es limitada. No es un modelo instructivo: completa texto y no sigue instrucciones. No tiene descargas ni publicacion de benchmarks del checkpoint final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 (MIMO) + Gated DeltaNet-2 (GDN-2) con etapas MCEN; variante convertida con bloques GQA |
| Parametros totales | ~565M (run principal); 619,2M en la variante `main565m-gqa` (incluye cabecera de prediccion multi-token) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo intercala dos tipos de mezcladores de secuencia: Mamba-3 en configuracion MIMO y Gated DeltaNet-2 (GDN-2), complementados por dos etapas MCEN que implementan un nucleo de punto fijo reversible con memoria de regla delta. Las etapas MCEN mostraron un efecto medible practicamente nulo: en el step 10.247, apagar la salida MCEN empeora la perdida de validacion en solo 0,0002 nats, y variar las iteraciones del solver entre 1, 2, 4 y 8 produce diferencias marginales (3,70895 a 3,70830). Por ello, las dos etapas MCEN se sustituyeron por bloques de atencion de grupos de consultas (GQA) con proyecciones de salida inicializadas a cero, denominando el run convertido `main565m-gqa`, que resulto 1,7x mas rapido (unos 52 s por step frente a 87 s, en 2x T4).

El entrenamiento partio de cero sobre la mezcla Zenyx-V3 con tokenizer de DeepSeek, documentando datasets como HuggingFaceFW/fineweb-edu, bigcode/starcoderdata, HuggingFaceTB/finemath y nvidia/Nemotron-SFT-Math-v3. El run principal (`main565m`) se detuvo en el step 11.164 de 11.444; la variante convertida completo la agenda en el step 11.444 con 1.433.534.464 tokens (1,43B). La perdida de entrenamiento por batch unico en los ultimos ocho steps oscilo entre 2,03 y 2,46, sin rescates por desbordamiento ni steps no finitos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion y completado de texto en ingles (modelo base, sin instrucciones).
- Razonamiento basico y conocimiento factual de nivel bajo: puntuaba 51,7% en Zenyx-Fact1000 en el step 10.247.
- Codigo y matematicas: entrenado con starcoderdata y finemath, aunque sin resultados de benchmark publicados de codegen.
- Conocimiento cientifico limitado: 70,1% acc / 62,7% acc_norm en SciQ (step 10.247).
- Razonamiento aritmetico: 0,0% en aritmetica simple (`X + Y =`) por formateo del dato, que solo aparece en formato chat a menos del 1% del corpus.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades multilingues documentadas (solo ingles).
- Sin modo thinking, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas hibridas SSM/DeltaNet: permite estudiar el comportamiento de mezcladores Mamba-3 y GDN-2 bajo regimen de datos escasos y comparar frente a bloques GQA (run `main565m-gqa` frente a `main565m`).
- Evaluacion de mecanismos MCEN: la documentacion incluye barridos de iteraciones de solver y escalado de salida, util para reproducir el analisis de porque las etapas MCEN no aportan señal medible.
- Experimentos de decodificacion especulativa y prediccion multi-token: la variante `main565m-gqa` incluye una cabecera de prediccion multi-token en sus 619,2M parametros.
- Completado de texto en ingles de baja exigencia: para tareas de continuacion de texto en prototipos internos donde no se requiera instruccion ni razonamiento.
- Línea base para estudios de scaling en arquitecturas no transformer: el registro de checkpoints y la evolucion de perdida permiten puntos de comparacion en 0,81B y 1,28B-1,43B tokens.
- Entrenamiento de continuacion: con licencia Apache-2.0 y pesos safetensors, se puede reanudar o reentrenar desde checkpoints para proyectos de investigacion propios.
- Validacion de pipelines de inferencia en hardware modesto: las pruebas del autor se ejecutaron en Kaggle T4 y 2x T4, lo que sirve para calibrar despliegue de modelos Mamba en GPUs de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint final (step 11.444). Los ultimos datos corresponden al step 10.247 y al step 6.198:

| Benchmark | Step 10.247 | Step 6.198 |
|---|---:|---:|
| Zenyx-Fact1000 (interno) | 51,7% (53,4% sin aritmetica) | 47,6% (47,8%) |
| SciQ (acc / acc_norm) | 70,1% / 62,7% | 64,5% / 56,9% |
| ARC-Easy (acc / acc_norm) | 43,9% / 38,3% | 39,5% / 37,0% |
| ARC-Challenge (acc / acc_norm) | 18,3% / 21,7% | 18,9% / 23,0% |
| Aritmetica simple (14.000 problemas) | 0,0% | 0,0% |

Perdida de validacion: 3,138 en el step 9.400 y 3,105 en el step 10.200. Zenyx-Fact1000 evoluciono de 45,5% en el step 4.100 a 47,6% en el 6.198 y 51,7% en el 10.247 (azar: 25%).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 565M-619M de parametros, en fp16 rondaria 1,2-1,3 GB de pesos mas overhead de activaciones, aunque no se documenta la ventana de contexto.
- El autor ejecuto pruebas en Kaggle T4 y entrenamiento en 2x NVIDIA T4, por lo que cabe en GPUs consumer de 16 GB.
- Encaje en GPU consumer: previsible en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares segun peso y contexto (dato no verificado por el autor).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repo usa PyTorch y safetensors con arquitectura personalizada (`custom-architecture`), lo que probablemente limita el soporte en herramientas estandar.
- Latencia y throughput: entrenamiento a unos 52 s por step en 2x T4 para el run convertido GQA (frente a ~87 s con MCEN); no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx-MCEN-Delta-Mamba | ~565M (619,2M en `main565m-gqa`) | no disponible | Fact1000 51,7%; SciQ 70,1% (step 10.247, checkpoint no final) | Apache-2.0 | HF, 0 descargas |
| Zenyx-100M | no disponible | no disponible | Encima de este modelo segun el autor al mismo recuento de tokens | no disponible | no disponible |
| Zenyx-V3 | no disponible | no disponible | Encima de este modelo segun el autor | no disponible | no disponible |

No se dispone de datos de terceros con la misma arquitectura hibrida Mamba-3 + DeltaNet-2 para comparar en condiciones equivalentes.

## Limitaciones y advertencias

- Modelo base sin instrucciones: no responde a prompts conversacionales ni sigue instrucciones.
- Infraentrenamiento severo: 1,43B tokens para 619M de parametros (~2,3 tokens/parametro frente a los ~20 habituales), lo que anticipa calidad limitada.
- Razonamiento aritmetico nulo (0,0%) en todos los checkpoints; el dato aritmetico aparece solo en formato chat a menos del 1% del corpus.
- Las etapas MCEN no aportan mejora medible; el autor documenta que potenciar su salida empeora la perdida (0,024 nats con factor 64, 0,55 con 256, y destructivo con 1.024).
- Solo ingles; sin evaluacion multilingue.
- Sin benchmarks del checkpoint final: los datos de rendimiento son de checkpoints intermedios.
- Riesgo de alucinacion alto propia de un modelo base de baja calidad, con Fact1000 en 51,7% (azar: 25%).
- Licencia Apache-2.0 permite uso comercial, pero el autor la describe explicitamente como artefacto de investigacion, no como release.
- Requiere codigo de arquitectura personalizada para cargar los pesos, lo que complica integraciones en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Arko007/Zenyx-MCEN-Delta-Mamba
- Datasets referenciados en la model card:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/bigcode/starcoderdata
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v3
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos.
