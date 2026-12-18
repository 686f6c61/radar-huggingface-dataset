# intel-ai/granite-4.2-8b-quantized.w8a8

## Resumen

`intel-ai/granite-4.2-8b-quantized.w8a8` es una cuantizacion INT8 de pesos y activaciones (W8A8) del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Intel. El objetivo es reducir la huella de memoria y acelerar la inferencia en hardware Intel (Xeon y GPUs Intel) manteniendo una calidad numerica muy cercana al modelo original en BF16.

La cuantizacion se genero con `llmcompressor` (0.14.0) y `compressed-tensors` (0.19.0), aplicando SmoothQuant con fuerza 0.7 seguido de GPTQ W8A8 con observador MSE. Los pesos se almacenan en INT8 simetrico por canal y las activaciones en INT8 simetrico dinamico por token, dejando `lm_head` en BF16. El modelo base tiene 8.791.592.960 parametros (aproximadamente 8,8 mil millones) y una ventana de contexto configurable en vLLM (el ejemplo de la model card usa 4096 tokens).

Su relevancia actual radica en que permite desplegar un modelo de 8B en CPU Intel con vLLM sin reentrenamiento, con una recuperacion media del 103,2% frente al BF16 en los benchmarks evaluados, y con la posibilidad de combinarlo con un drafter especulativo (`granite-4.2-8b-speculator.dflash`) para acelerar la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.2 8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Configurable en vLLM; el ejemplo de la model card usa `--max-model-len 4096`; la calibracion se hizo a 8192 tokens |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simetricos por canal (GPTQ), activaciones INT8 simetricas dinamicas por token, `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `ibm-granite/granite-4.2-8b` de IBM. No se ha reentrenado: Intel solo ha modificado los pesos y las activaciones a INT8, manteniendo sin cambios el tokenizer, la plantilla de chat y la configuracion de generacion de IBM. La arquitectura subyacente es la del modelo Granite 4.2 8B; la informacion proporcionada no detalla si emplea atencion lineal, decodificacion especulativa nativa u otras innovaciones del modelo base.

El proceso de cuantizacion combino SmoothQuant (fuerza 0.7) con GPTQ W8A8 (dampening 0.05, observador MSE) usando `llmcompressor==0.14.0` y `compressed-tensors==0.19.0`. La calibracion empleo 1.024 muestras con semilla 42: 384 de `HuggingFaceH4/ultrachat_200k`, 384 de codigo de `ise-uiuc/Magicoder-OSS-Instruct-75K` y 256 de matematicas del split de entrenamiento de `openai/gsm8k`. La model card indica que una calibracion solo con chat recuperaba apenas el 78% de HumanEval en BF16, por lo que fue necesario incluir muestras de codigo y matematicas. Todas las muestras se formatearon con la plantilla de chat y con el modo thinking desactivado, a longitud maxima de 8192 tokens.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y matematicas: el modelo base obtiene 0,8370 en GSM8K (5-shot) y la version cuantizada 0,8150.
- Generacion de codigo: HumanEval pass@1 de 0,3598 en la version cuantizada.
- Seguimiento de instrucciones: IFEval con precision estricta a nivel de prompt de 0,7671.
- Modo thinking: Granite 4.2 lo activa por defecto; puede desactivarse con `chat_template_kwargs: {"enable_thinking": false}` en la peticion.
- Compatibilidad con la API de OpenAI a traves de vLLM.
- Decodificacion especulativa opcional emparejando el modelo con `intel-ai/granite-4.2-8b-speculator.dflash`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada en CPU Intel: el modelo puede servir conversaciones multi-turno mediante vLLM con la API de OpenAI, con la ventaja de que la cuantizacion W8A8 reduce la memoria necesaria y permite desplegar en servidores Xeon sin GPU.
- Generacion de codigo asistida en entornos con recursos limitados: con HumanEval pass@1 de 0,3598 y calibracion que incluye codigo, es adecuado para autocompletado y generacion de funciones en herramientas de desarrollo desplegadas sobre CPU.
- Resolucion de problemas matematicos en pipelines de analisis: GSM8K 5-shot de 0,8150 lo hace util para tareas de aritmetica y razonamiento numerico en aplicaciones internas.
- Clasificacion y respuesta a preguntas factuales: TruthfulQA MC2 de 0,5575 permite usarlo en sistemas de QA con verificacion posterior.
- Servicio de inferencia de bajo coste en produccion: al estar en formato compressed-tensors y detectarse automaticamente en vLLM sobre Xeon, se puede integrar en despliegues existentes sin cambios de infraestructura.
- Aceleracion de decodificacion con drafter especulativo: combinado con `granite-4.2-8b-speculator.dflash`, reduce la latencia en escenarios de generacion larga, como resumenes o redaccion de informes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de W8A8 frente a BF16 en un modelo de 8B, con recetas reproducibles mediante `recipe.yaml`.

## Benchmarks y rendimiento

| Benchmark | n-shot | Backend | intel-ai/granite-4.2-8b-quantized.w8a8 | ibm-granite/granite-4.2-8b | Recuperacion |
|---|---|---|---|---|---|
| gsm8k (exact_match, strict) | 5 | vllm | 0,8150 | 0,8370 | 97,4% |
| truthfulqa_mc2 (acc) | 0 | vllm | 0,5575 | 0,5517 | 101,0% |
| humaneval (pass@1) | 0 | vllm | 0,3598 | 0,3171 | 113,5% |
| ifeval (prompt-level strict acc) | 0 | vllm | 0,7671 | 0,7616 | 100,7% |
| **media** | | | 0,6249 | 0,6169 | **103,2%** |

## Requisitos de hardware

- Memoria: el repositorio ocupa 9,6 GB en safetensors, por lo que la VRAM o RAM necesaria para cargar los pesos ronda esa cifra; el modelo base en BF16 requeriria aproximadamente el doble.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card menciona deteccion automatica de compressed-tensors en CPUs y GPUs Intel Xeon.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM (`vllm serve intel-ai/granite-4.2-8b-quantized.w8a8 --max-model-len 4096`), con deteccion automatica del formato compressed-tensors en Xeon. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card sugiere emparejar con `intel-ai/granite-4.2-8b-speculator.dflash` para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/granite-4.2-8b-quantized.w8a8 | 8,79B (INT8 W8A8) | Configurable en vLLM (ejemplo 4096) | Media 0,6249 en los 4 benchmarks de la model card | Apache-2.0 | Hugging Face, vLLM |
| ibm-granite/granite-4.2-8b | 8,79B (BF16) | No disponible | Media 0,6169 en los mismos benchmarks | Apache-2.0 | Hugging Face |
| Otras alternativas de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa relevante es con el modelo base BF16: la version W8A8 reduce el tamano de pesos a la mitad aproximadamente y mantiene o mejora la calidad en los benchmarks evaluados (recuperacion media del 103,2%). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir salida factualmente incorrecta y no debe usarse como fuente fiable de informacion.
- Sesgos y contenido ofensivo: debido a las limitaciones del modelo preentrenado y de los datasets de ajuste, puede generar salidas obscenas, sesgadas u ofensivas; se recomienda realizar pruebas de seguridad antes de desplegar.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Contexto: el ejemplo de despliegue limita `--max-model-len` a 4096; la calibracion se realizo a 8192, por lo que no hay garantia de calidad en ventanas mayores.
- Licencia: Apache-2.0, permisiva para uso comercial, pero se debe respetar la licencia del modelo original de IBM.
- Modo thinking activado por defecto: si se requiere respuesta directa, hay que desactivarlo explicitamente en la peticion.
- Seguridad: mantener `trust_remote_code` desactivado (valor por defecto en vLLM y transformers), descargar solo desde el repositorio oficial y mantener actualizado el runtime de inferencia.
- La cuantizacion puede degradar tareas no evaluadas; los benchmarks publicados cubren solo cuatro tareas (GSM8K, TruthfulQA, HumanEval, IFEval).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/granite-4.2-8b-quantized.w8a8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Drafter especulativo: https://huggingface.co/intel-ai/granite-4.2-8b-speculator.dflash
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Intel Agent Toolkit: https://github.com/intel/agent-toolkit
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- vLLM en Intel Xeon: https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html
- Dataset de calibracion ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset de calibracion gsm8k: https://huggingface.co/datasets/openai/gsm8k
