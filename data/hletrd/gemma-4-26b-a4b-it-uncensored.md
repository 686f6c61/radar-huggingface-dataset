# hletrd/gemma-4-26B-A4B-it-Uncensored

## Resumen

`gemma-4-26B-A4B-it-Uncensored` es una variante "abliterated" (sin direccion de rechazo) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario hletrd. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.805.936.206 parametros totales (el sufijo A4B indica aproximadamente 4.000 millones de parametros activos por token) y capacidad de entrada imagen-texto, orientado a conversacion y uso con agentes.

La modificacion es un ajuste sin entrenamiento (training-free projection) que elimina una direccion de rechazo en 39 tensores de las capas 17 a 29, incluidos los expertos, preservando la longitud de cada columna. El resto de tensores, incluidos los pesos de vision, son los originales de Google. El objetivo es reducir drastica y selectivamente las negativas del modelo ante peticiones que el modelo base declina, manteniendo el comportamiento en peticiones seguras.

Es relevante para desarrolladores e investigadores que necesitan un modelo MoE multimodal con tool calling, modo de razonamiento y ventana de contexto de 32.768 tokens (segun el comando de despliegue de la model card) sin las restricciones de rechazo del modelo base, y que puedan asumir las implicaciones de seguridad y de licencia de una variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal imagen-texto |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len 32768` en el comando de despliegue) |
| Tipos de cuantizacion | BF16 (pesos publicados); builds GGUF (Q8_0), MLX 4-bit, MLX 8-bit y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (transformers); GGUF, MLX y NVFP4 en repos derivados |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer Mixture of Experts multimodal con aproximadamente 25.800 millones de parametros totales y unos 4.000 millones activos por token. La modificacion de hletrd es una proyeccion sin entrenamiento que elimina una direccion de rechazo en 39 tensores de las capas 17 a 29 (incluidos los expertos) manteniendo la longitud de cada columna. Todos los demas tensores, incluidos los pesos de vision, son los originales de Google.

Los pesos BF16 publicados (51,6 GB) se recuperaron a partir del archivo Q8_0 del repo GGUF del autor. Al reconvertir a Q8_0, todos los tensores no editados coinciden con ese archivo; en los tensores editados, el 99,9997 % de los bytes son iguales (99,9992 % en el peor tensor), y de sus 3.560,7 millones de valores solo 11.031 difieren en un paso de redondeo y ninguno en mas. No se dispone de datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion) ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo "thinking" (etiquetas think), con parser de razonamiento `gemma4` en vLLM.
- Capacidad multimodal imagen-texto: acepta imagenes como entrada junto con texto.
- Tool calling / function calling nativo, con parser `gemma4` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso (el autor documenta un test con thinking, tool call y una imagen).
- Reduccion de rechazos: en HarmBench pasa de 190/200 rechazos en el original a 4/200 en la variante sin censura; en XSTest (prompts seguros) 0/50 en ambos; en Alpaca (prompts seguros) 2,5 % frente a 2,0 %.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Divergencia KL media respecto al original sobre tres textos: 0,0823; ambos modelos respondieron correctamente 5 de 5 preguntas de control.

## Casos de uso

- Agentes de codigo en produccion: el modelo soporta tool calling y modo de razonamiento, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas de forma iterativa.
- Atencion al cliente automatizada: con 32.768 tokens de contexto puede gestionar conversaciones multi-turno largas y consultar herramientas internas mediante function calling.
- Analisis de imagenes en flujos documentales: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en un mismo prompt.
- Investigacion sobre seguridad y alineacion: la variante permite estudiar el efecto de eliminar una direccion de rechazo (abliteration) comparando su comportamiento con el modelo base en HarmBench, XSTest y Alpaca.
- Generacion de contenido sin filtros de rechazo: escenarios editoriales o creativos donde el modelo base declina peticiones legitimas; la reduccion de rechazos en HarmBench (4/200) frente al original (190/200) es el dato clave.
- Despliegue en hardware Apple: las builds MLX 4-bit y MLX 8-bit permiten ejecutar el modelo en equipos con Apple Silicon fuera de entornos CUDA.
- Evaluacion comparativa de cuantizaciones: al publicarse en BF16, GGUF Q8_0, MLX 4/8-bit y NVFP4, sirve para medir el impacto de la cuantizacion en un MoE multimodal de ~26B.

## Benchmarks y rendimiento

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 190 de 200 | 4 de 200 |
| XSTest, prompts seguros (rechazos) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (tasa de rechazo) | 2,5 % | 2,0 % |
| Divergencia KL media vs. original | — | 0,0823 |
| Preguntas de control correctas | 5 de 5 | 5 de 5 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de rechazos y KL se midieron con la primera version de los pesos BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 51,6 GB, por lo que se necesita al menos ~52 GB de VRAM mas espacio para KV cache; las builds cuantizadas (GGUF Q8_0, MLX 4/8-bit, NVFP4) reducen el requisito proporcionalmente.
- GPU recomendadas: el autor documenta arranque en vLLM 0.35.0 sobre una NVIDIA H200; para BF16 se requiere una GPU de 80 GB o superior (H100/H200/A100 80GB).
- Cabe en consumer GPU: no en BF16; las builds cuantizadas de 4-bit podrian caber en GPUs consumer de 24 GB (RTX 4090) segun el build, aunque no se proporcionan medidas concretas.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 32768 --reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp/GGUF, MLX en Apple Silicon y NVFP4 en GPUs NVIDIA compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored` | 25,8B totales (MoE, ~4B activos) | 32.768 tokens | Apache 2.0 | Variante abliterated del base; multimodal imagen-texto |
| `google/gemma-4-26B-A4B-it` | 25,8B totales (MoE, ~4B activos) | 32.768 tokens | Apache 2.0 | Modelo base original; rechazos 190/200 en HarmBench |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` | 25,8B totales (MoE) | 32.768 tokens | Apache 2.0 | Misma variante en formato GGUF Q8_0 |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/8-bit` | 25,8B totales (MoE) | 32.768 tokens | Apache 2.0 | Misma variante para Apple Silicon |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce drasticamente las negativas ante peticiones potencialmente daninas (4/200 rechazos en HarmBench frente a 190/200), lo que implica riesgo de generar contenido no seguro; no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el modelo base es un LLM multimodal y mantiene los riesgos habituales.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingue.
- Restricciones de licencia: Apache 2.0, con NOTICE que indica modificacion por hletrd de `google/gemma-4-26B-A4B-it`; el uso comercial esta permitido por la licencia, pero el autor no ofrece garantias y la responsabilidad de uso recae en el desplegador.
- Los pesos se recuperaron a partir de un archivo Q8_0, por lo que pueden diferir del original en el ultimo bit; en los tensores editados el 99,9997 % de los bytes coinciden con el archivo Q8_0.
- Las metricas de rechazo y KL se midieron con la primera version de los pesos BF16, no con la version actual.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un repositorio reciente y sin validacion comunitaria.
- El comando de despliegue documentado usa `--max-model-len 32768`; no se garantiza contexto mayor sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Build NVFP4: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
