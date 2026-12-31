# luxxiy/oathburn-tokenizer-canary-ghost-gpu

## Resumen

`luxxiy/oathburn-tokenizer-canary-ghost-gpu` es un checkpoint derivado de SmolLM2-135M, el modelo de lenguaje compacto de HuggingFaceTB. El repositorio se presenta como una variante afinada o adaptada del modelo base de 135 millones de parametros, con pesos en safetensors y exportaciones a ONNX, orientada a generacion de texto conversacional en ingles y compatible con el ecosistema transformers.js para ejecucion en navegador o en dispositivos con recursos limitados.

El modelo resuelve el problema de disponer de un LM de muy bajo coste computacional para tareas de generacion de texto, reescritura, resumen y prototipado rapido en entornos donde no es viable desplegar modelos de miles de millones de parametros. Su relevancia actual radica en que hereda la arquitectura y el entrenamiento de SmolLM2 (2 billones de tokens, 64 GPU H100, bfloat16) y anade compatibilidad con text-generation-inference y endpoints, lo que facilita su integracion en pipelines de inferencia estandar.

El checkpoint tiene 134.515.008 parametros de pesos completos segun los metadatos del Hub, un tamano de repositorio de 1,8 GB y licencia Apache 2.0. No se dispone de informacion especifica sobre el proceso de ajuste que diferencia este repositorio del SmolLM2-135M original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M se evalua con variante de 8k) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; el tag indica base_model:quantized) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder, heredada de SmolLM2-135M. Segun la model card del modelo base, el preentrenamiento de SmolLM2-135M se realizo sobre 2 billones de tokens con una combinacion de datasets que incluye FineWeb-Edu, DCLM, The Stack y datasets filtrados propios. La precision de entrenamiento fue bfloat16 y se utilizaron 64 GPU H100.

La version instruct del modelo base se desarrollo mediante supervised fine-tuning (SFT) con datasets publicos y propios, seguido de Direct Preference Optimization (DPO) usando UltraFeedback. La model card del modelo base menciona tambien el uso de datos de Argilla como Synth-APIGen-v0.1 para tareas de reescritura, resumen y function calling (esta ultima solo en la variante de 1.7B). No se especifica en la informacion disponible que ajuste concreto se aplico para producir este checkpoint `oathburn-tokenizer-canary-ghost-gpu` ni si incorpora el pipeline completo de SFT y DPO del modelo base.

## Capacidades

- Generacion de texto en ingles con calidad limitada por el tamano del modelo (135M parametros).
- Conversacion multi-turno basica mediante plantilla de chat (`apply_chat_template`).
- Tareas de reescritura y resumen segun la model card del modelo base.
- Compatibilidad con Transformers, TRL CLI, Transformers.js y text-generation-inference.
- Exportacion a ONNX para inferencia en entornos sin PyTorch.
- No se documenta soporte de tool calling ni function calling para la variante de 135M (la model card del base lo restringe a 1.7B).
- No se documenta modo de razonamiento extendido ni capacidades multimodales (vision, audio).

## Casos de uso

- Prototipado de chatbots ligeros en navegador: gracias a la exportacion ONNX y a Transformers.js, el modelo puede ejecutarse en el cliente sin backend, gestionando conversaciones cortas en ingles con latencia baja.
- Generacion de texto en dispositivos de borde: con 135M parametros y pesos en safetensors, cabe en CPU y en GPU de gama baja, lo que permite desplegar asistentes de texto en Raspberry Pi o moviles.
- Reescritura y resumen de textos cortos: el modelo base fue ajustado con datos de reescritura y resumen, por lo que puede emplearse en pipelines de normalizacion de contenido en ingles.
- Filtrado y clasificacion rapida de texto: util como primera etapa en pipelines de moderacion o etiquetado donde se requiere throughput alto y coste minimo.
- Evaluacion y benchmarking de tecnicas de cuantizacion: al ser un modelo pequeno con versiones safetensors y ONNX, sirve como banco de pruebas para comparar precision y latencia entre formatos.
- Educacion e investigacion: modelo adecuado para demostrar conceptos de tokenizacion, generacion autoregresiva y despliegue con TGI o Transformers.js en cursos y laboratorios.
- Generacion de texto en entornos con restricciones de memoria: con cuantizacion a 8 o 4 bits, el modelo puede ejecutarse en GPUs consumer de 4-8 GB junto con otros servicios.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base SmolLM2-135M y su variante instruct, no especificamente a este checkpoint. Se presentan como referencia del modelo del que deriva.

| Metrica | SmolLM2-135M-8k (base) | SmolLM-135M (base) | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|---|---|
| HellaSwag | 42.1 | 41.2 | 40.9 | 38.9 |
| ARC (Average) | 43.9 | 42.4 | 37.3 | 33.9 |
| PIQA | 68.4 | 68.4 | 66.3 | 64.0 |
| MMLU (cloze) | 31.5 | 30.2 | 29.3 | 28.3 |
| CommonsenseQA | 33.9 | 32.7 | no disponible | no disponible |
| TriviaQA | 4.1 | 4.3 | no disponible | no disponible |
| Winogrande | 51.3 | 51.3 | no disponible | no disponible |
| OpenBookQA | 34.6 | 34.0 | no disponible | no disponible |
| GSM8K (5-shot) | 1.4 | 1.0 | 1.4 | 1.4 |
| IFEval (Average) | no disponible | no disponible | 29.9 | 17.2 |
| MT-Bench | no disponible | no disponible | 19.8 | 16.8 |
| BBH (3-shot) | no disponible | no disponible | 28.2 | 25.2 |

No se han publicado resultados de benchmarks especificos del checkpoint `oathburn-tokenizer-canary-ghost-gpu` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB para pesos, mas overhead de activaciones y cache KV (del orden de 0,5-1 GB en total para contextos cortos).
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 0,15-0,5 GB; con 4 bits, menos de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; H100/A100 no son necesarias, aunque pueden usarse para lotes grandes.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650) e incluso en iGPU con memoria compartida.
- Ejecucion en CPU: viable con llama.cpp o con Transformers en CPU, con latencias de decenas de milisegundos por token.
- Opciones de despliegue: Transformers, TRL CLI, Transformers.js (navegador), ONNX Runtime, text-generation-inference (tag endpoints_compatible), llama.cpp si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `luxxiy/oathburn-tokenizer-canary-ghost-gpu` | 134,5M | no disponible | Apache 2.0 | Hugging Face | Derivado de SmolLM2-135M |
| SmolLM2-135M | 135M | hasta 8k (variante 8k) | Apache 2.0 | Hugging Face | Modelo base oficial |
| SmolLM2-360M | 360M | no disponible | Apache 2.0 | Hugging Face | Misma familia, mayor capacidad |
| Qwen2.5-0.5B | 0,5B | 32k | Apache 2.0 | Hugging Face | Alternativa multilingue de mayor tamano |

La comparativa se limita a modelos de la misma familia y rango de tamano; no se dispone de datos de rendimiento del checkpoint concreto para establecer diferencias cuantitativas frente a SmolLM2-135M.

## Limitaciones y advertencias

- El modelo solo comprende y genera contenido en ingles; no hay soporte documentado de otros idiomas.
- Riesgo elevado de alucinacion y de inconsistencias logicas por el reducido tamano (135M parametros); la model card del base recomienda usarlo como herramienta asistiva y verificar la informacion.
- Sesgos presentes en los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack) que pueden reflejarse en las salidas.
- Rendimiento muy bajo en tareas de matematicas (GSM8K 1.4) y conocimiento factual (TriviaQA 4.1), lo que desaconseja su uso en aplicaciones que requieran precision factual.
- No se documenta soporte de tool calling ni function calling en la variante de 135M.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint no incluye garantias ni soporte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; se recomienda evaluar su calidad antes de usarlo en produccion.
- No se dispone de informacion sobre el proceso de ajuste especifico de este checkpoint, por lo que su comportamiento puede diferir del SmolLM2-135M oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxxiy/oathburn-tokenizer-canary-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Libreria lighteval: https://github.com/huggingface/lighteval
