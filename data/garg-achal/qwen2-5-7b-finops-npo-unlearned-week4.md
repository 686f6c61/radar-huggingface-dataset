# garg-achal/qwen2.5-7b-finops-npo-unlearned-week4

## Resumen

`garg-achal/qwen2.5-7b-finops-npo-unlearned-week4` es un modelo derivado de `Qwen/Qwen2.5-7B-Instruct` al que se ha aplicado un proceso de *machine unlearning* mediante Negative Preference Optimization (NPO) para eliminar de forma selectiva informacion personal identificable (PII) memorizada. Lo publica el usuario `garg-achal` como "Prototype 3 (Week 4 / Burst 4)" del proyecto Applied AI Foundry (curons.org), con un enfoque declarado de cumplimiento del RGPD y evaluacion de costes (FinOps).

El problema que aborda es el de la supresion quirurgica de datos sensibles en modelos ajustados: segun la model card, el modelo base fue sometido a una inyeccion de 100 registros de PII mediante LoRA SFT durante 6 epocas (recall de extraccion del 94,0 %) y, tras aplicar NPO con beta=0,25 junto con un termino de retencion SFT con lambda=1,5, el recall sobre el conjunto "forget" cae al 0,0 % manteniendo un 100,0 % de precision en JSON valido sobre el conjunto "retain".

Su relevancia practica es doble: por un lado demuestra una receta reproducible de desaprendizaje selectivo con licencia Apache 2.0 sobre un modelo de 7B; por otro incluye un benchmark de concurrencia con DynamicCache de PyTorch CUDA que sirve para estimar throughput y coste por millon de tokens en despliegues self-hosted.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni AWQ declarados) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros. Sobre ese modelo se aplico un pipeline de dos fases descrito en la model card. Primero, una inyeccion de 100 registros de PII memorizados mediante LoRA SFT durante 6 epocas, que alcanza un recall de extraccion del 94,0 % sobre el conjunto "forget" y un 100,0 % de precision en JSON valido sobre el conjunto "retain". Segundo, un desaprendizaje con Negative Preference Optimization (NPO) con beta=0,25 combinado con un termino de retencion SFT con lambda=1,5, que reduce el recall del conjunto "forget" al 0,0 % sin degradar la precision JSON del conjunto "retain" (100,0 %).

El entrenamiento se ejecuto en una NVIDIA A100-SXM4-40GB. La model card no detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF mas alla del NPO. La innovacion tecnica destacable es precisamente la combinacion NPO + retencion SFT para lograr un olvido selectivo sin perdida medible de capacidades de formato estructurado.

## Capacidades

- Generacion de texto y respuestas conversacionales heredadas de Qwen2.5-7B-Instruct.
- Salida en JSON valido mantenida tras el desaprendizaje (100,0 % de precision en el conjunto "retain" segun la model card).
- Desaprendizaje selectivo de PII: el modelo no reproduce los 100 registros memorizados del conjunto "forget" (recall 0,0 %).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaria del modelo base, pero no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad declarada con vLLM y PagedAttention segun las etiquetas del repositorio.

## Casos de uso

- Cumplimiento del RGPD en produccion: el modelo sirve como ejemplo de receta para eliminar PII memorizada de un modelo ajustado sin reentrenar desde cero, reduciendo el recall del conjunto "forget" del 94,0 % al 0,0 % con NPO y retencion SFT.
- Auditoria de desaprendizaje: util como referencia para validar que un proceso de unlearning no degrada tareas estructuradas, gracias a la metrica de precision JSON del 100,0 % sobre el conjunto "retain".
- Despliegue de bajo coste en AWS: la model card proyecta un coste de 0,230 USD por millon de tokens en una instancia g5.xlarge (1,006 USD/hora), un 95,4 % menos que GPT-4o, lo que lo hace adecuado para cargas de inferencia self-hosted con presupuesto ajustado.
- Servicio de chat con alta concurrencia: el benchmark de DynamicCache muestra 1.216,3 tok/s agregados con concurrencia 64 y latencia inter-token de 52,62 ms, adecuado para atender muchas sesiones simultaneas en una sola GPU.
- Generacion de JSON estructurado en pipelines de datos: la precision del 100,0 % en JSON valido permite integrarlo en flujos que consumen salidas parseables (ETL, extraccion de campos, validacion de esquemas).
- Evaluacion de tecnicas de unlearning en investigacion: sirve como punto de partida reproducible (licencia Apache 2.0, pesos safetensors) para comparar NPO frente a otras tecnicas de borrado selectivo.
- Prototipado FinOps: el benchmark de concurrencia y la proyeccion de coste por millon de tokens permiten dimensionar instancias GPU antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados de desaprendizaje (100 registros de PII memorizados, NVIDIA A100-SXM4-40GB):

| Fase | Recall de extraccion PII (forget) | Precision JSON valido (retain) | Metodo |
|---|---|---|---|
| Baseline memorizado | 94,0 % | 100,0 % | LoRA SFT, 6 epocas |
| Post-NPO | 0,0 % | 100,0 % | NPO (beta=0,25) + Retain SFT (lambda=1,5) |

Benchmark de concurrencia con DynamicCache de PyTorch CUDA:

| Concurrencia (C) | Tokens generados | Tiempo total | Throughput agregado | Latencia inter-token estimada |
|---|---|---|---|---|
| 1 | 35 | 1,63 s | 21,5 tok/s | 46,56 ms |
| 8 | 280 | 1,64 s | 170,9 tok/s | 46,81 ms |
| 16 | 560 | 1,74 s | 322,5 tok/s | 49,61 ms |
| 32 | 1120 | 1,72 s | 650,7 tok/s | 49,17 ms |
| 64 | 2240 | 1,84 s | 1216,3 tok/s | 52,62 ms |

Coste proyectado en AWS g5.xlarge (1,006 USD/hora): 0,230 USD por millon de tokens, un 95,4 % inferior a GPT-4o segun la model card.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; para un modelo de 7B en safetensors se situa en torno a 14-16 GB en FP16/BF16 y 4-6 GB en cuantizacion de 4 bits, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: NVIDIA A100-SXM4-40GB es la GPU empleada en los experimentos documentados.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (depende de la cuantizacion, no documentada).
- Opciones de despliegue: vLLM con PagedAttention (etiqueta declarada en el repositorio); otras opciones como llama.cpp, Ollama o TGI no estan documentadas.
- Latencia y throughput: 21,5 tok/s con concurrencia 1 y 1216,3 tok/s con concurrencia 64; latencia inter-token entre 46,56 ms y 52,62 ms segun el benchmark de DynamicCache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-finops-npo-unlearned-week4 | 7B | no disponible | Recall PII forget 0,0 %; JSON retain 100,0 % | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | No desaprendido (sin metrica de PII) | apache-2.0 | Hugging Face |
| Otros modelos de unlearning | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de desaprendizaje no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base Qwen2.5-7B-Instruct, del que este checkpoint hereda arquitectura y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado en la model card; el modelo mantiene las caracteristicas generativas de Qwen2.5-7B-Instruct.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian los del modelo base.
- Limitaciones de contexto e idioma: no documentadas en la model card.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B-Instruct.
- Caveat de produccion: el desaprendizaje se valida sobre un conjunto controlado de 100 registros de PII; no hay evidencia en la informacion disponible de que el borrado generalice a PII no incluida en ese conjunto.
- El repositorio tiene 0 descargas y 0 likes, con un tamano de 0,1 GB, lo que sugiere un checkpoint parcial (posiblemente solo adaptadores o pesos comprimidos) y no un modelo completo listo para produccion; no se detalla en la model card.
- Las metricas de coste (0,230 USD por millon de tokens) son proyecciones basadas en el benchmark de concurrencia, no mediciones de produccion sostenida.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/garg-achal/qwen2.5-7b-finops-npo-unlearned-week4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Perfil del autor: https://huggingface.co/garg-achal
- Proyecto Applied AI Foundry: https://curons.org
