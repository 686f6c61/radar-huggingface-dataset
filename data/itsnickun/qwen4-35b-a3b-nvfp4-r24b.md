# itsNickun/Qwen4-35B-A3B-NVFP4-R24B

## Resumen

Qwen4-35B-A3B-NVFP4-R24B es un checkpoint fine-tuned del modelo Qwen4-35B-A3B de Qwen, empaquetado en formato NVFP4 para su uso con el runtime Basalt-Ada. Lo publica el usuario itsNickun en Hugging Face con licencia Apache 2.0 y un tamano de repositorio de 34,4 GB. El modelo conserva los pesos densos R24B, las hiperconexiones FP8 y el drafter DFlash 2 del checkpoint original, y reconstruye los 10.240 expertos enrutados a partir de los pesos BF16 de Qwen4 usando Basalt FP4Q (NVFP4 tipo 40) sin calibracion GPTQ.

El modelo es relevante porque demuestra un flujo de cuantizacion FP4 directa sobre un MoE de gran numero de expertos sin necesidad de calibracion GPTQ, lo que simplifica el despliegue en hardware con soporte NVFP4. La model card reporta una evaluacion de calidad frente a una referencia BF16 (PPL 1,1753) con metricas de divergencia KL y coincidencia top-1, lo que permite cuantificar la degradacion introducida por el fine-tuning y la cuantizacion.

No se dispone de informacion sobre el numero de parametros totales y activos, la longitud de contexto oficial del modelo base ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con hiperconexiones FP8 y drafter DFlash 2 |
| Parametros totales | no disponible (el nombre indica 35B, sin confirmar en la ficha) |
| Parametros activos | no disponible (el nombre indica A3B, sin confirmar en la ficha) |
| Longitud de contexto | no disponible (la evaluacion menciona un limite de 5.120 tokens) |
| Tipos de cuantizacion | NVFP4 (Basalt FP4Q, tipo 40); hiperconexiones en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), empaquetado en un archivo con SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts. El checkpoint R24B (step 81) es un fine-tuned del modelo base que conserva los pesos densos R24B, las hiperconexiones en FP8 y el drafter DFlash 2. Los 10.240 expertos enrutados se reconstruyen directamente desde los pesos BF16 de Qwen4 mediante Basalt FP4Q (NVFP4 tipo 40), sin calibracion GPTQ.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la cuantizacion FP4 directa de los expertos enrutados sin calibracion, junto con el empaquetado para el runtime Basalt-Ada y la inclusion del drafter DFlash 2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no detalladas en la informacion proporcionada.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante el drafter DFlash 2 incluido en el pack.
- Ejecucion con cuantizacion NVFP4 y KV cache en int8 (segun el comando de evaluacion de la model card).

## Casos de uso

- Despliegue de inferencia en hardware con soporte NVFP4: el pack se ejecuta con `basalt serve` sobre un checkout de Basalt-Ada, lo que permite servir el modelo en GPUs con aceleracion FP4 sin recalibrar.
- Evaluacion de calidad de cuantizacion: el comando `basalt-bench` con la referencia BF16 permite medir KLD, coincidencia top-1 y PPL para validar el impacto de la cuantizacion antes de pasar a produccion.
- Integracion en pipelines de generacion asistida: el drafter DFlash 2 incluido habilita decodificacion especulativa para reducir latencia en tareas de generacion de texto.
- Experimentacion con MoE de 10.240 expertos: el modelo sirve para estudiar el comportamiento de modelos MoE de gran numero de expertos cuantizados a FP4 sin calibracion GPTQ.
- Servicio de chat con contexto acotado: la evaluacion usa un limite de 5.120 tokens, por lo que es adecuado para conversaciones de longitud media con KV cache en int8.
- Verificacion de integridad en despliegues: el archivo SHA256SUMS permite comprobar la integridad del pack antes de cargarlo en produccion.

## Benchmarks y rendimiento

La model card reporta una evaluacion de calidad frente a la referencia BF16 `ref_qwen4_35b_assistant.safetensors` del dataset basalt-quality-v2, con 410 conversaciones y 201.448 filas de asistente. La PPL de referencia BF16 es 1,1753.

| Pack | Mean KLD (menor es mejor) | Same top-1 (mayor es mejor) | PPL (menor es mejor) | p99.9 KLD (menor es mejor) |
|---|---:|---:|---:|---:|
| Official NVFP4 | 0,071760 ± 0,0038 | 93,62 % | 1,2302 | 3,5337 |
| R24B NVFP4 | 0,081012 ± 0,004148 | 93,17 % | 1,2453 | 3,7155 |

La model card advierte que KLD mide la concordancia con la distribucion next-token original en BF16, que el fine-tuning y la cuantizacion pueden alterar esa distribucion y que estas puntuaciones no establecen precision en tareas ni aislar el error de cuantizacion. Siete conversaciones superaron el limite de contexto de 5.120 tokens y una fila puntuada tuvo su siguiente token fuera del top 256, por lo que se excluyo de la PPL. Basalt acoto las probabilidades de referencia no objetivo faltantes usando el minimo de la fila.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 34,4 GB en formato NVFP4.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato NVFP4 requiere hardware con soporte FP4.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: Basalt-Ada (`./bin/basalt serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion usa KV cache en int8, `--ple-io ram`, `--vram-reserve-mib 512` y el drafter DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-R24B | no disponible (nombre: 35B, A3B) | no disponible | Mean KLD 0,081012; top-1 93,17 %; PPL 1,2453 | Apache 2.0 | Hugging Face, formato Basalt |
| Official NVFP4 (mismo modelo base) | no disponible | no disponible | Mean KLD 0,071760; top-1 93,62 %; PPL 1,2302 | Apache 2.0 | Referencia en la model card |
| Qwen/Qwen4-35B-A3B (base BF16) | no disponible (nombre: 35B, A3B) | no disponible | PPL de referencia BF16 1,1753 | no disponible | Hugging Face |

No se dispone de informacion sobre otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Limitaciones de contexto: la evaluacion reporta un limite de 5.120 tokens, con siete conversaciones que lo superaron.
- Limitaciones de idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- La cuantizacion NVFP4 y el fine-tuning alteran la distribucion next-token respecto al BF16; las metricas KLD no garantizan precision en tareas concretas ni aislar el error de cuantizacion.
- El pack esta empaquetado para Basalt-Ada y no se documenta compatibilidad con otros runtimes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/itsNickun/Qwen4-35B-A3B-NVFP4-R24B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Dataset de evaluacion: https://huggingface.co/datasets/jesdga/basalt-quality-v2
