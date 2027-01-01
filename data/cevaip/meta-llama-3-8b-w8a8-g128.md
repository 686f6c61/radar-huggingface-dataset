# CevaIP/Meta-Llama-3-8B-W8A8-g128

## Resumen

CevaIP/Meta-Llama-3-8B-W8A8-g128 es una version cuantizada del modelo meta-llama/Meta-Llama-3-8B, desarrollada por CevaIP con su herramienta CEVA LiteML (version 30.10.0, generada con CEVA GenAI Model Factory 0.18.1). Aplica cuantizacion INT8 tanto a pesos como a activaciones (W8A8) con granularidad de grupo 128, usando GPTQ con rotacion para la calibracion. El objetivo es servir como entrada al flujo de compilacion de hardware NeuPro-M: exportar a grafos QDQ ONNX por etapas y compilar con el compilador de grafos de CEVA.

El modelo conserva la arquitectura y los 8.030.261.312 parametros del Llama 3 8B original (no MoE), con contexto de 8K tokens propio de la familia Llama 3. Su relevancia practica radica en la perdida minima de calidad medida: la perplejidad en wikitext-2 pasa de 6,824 a 6,917 (+1,4% relativo) y las tareas de lm-evaluation-harness se mantienen dentro de ±0,5 puntos porcentuales respecto al modelo base en fp16.

El repositorio ocupa 8,8 GB, contiene 289 capas cuantizadas en formato LiteML 2.0 y se distribuye bajo la licencia llama3 heredada de Meta Llama 3, con el aviso de atribucion incluido. Esta orientado a evaluacion sobre NPU CEVA NeuPro-M y requiere la libreria LiteML para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), cuantizacion post-entrenamiento W8A8-g128 |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3 8B soporta hasta 8192 tokens; los scripts de evaluacion usan seq_len 1024 y la exportacion ONNX permite configurar context_len) |
| Tipos de cuantizacion | Pesos INT8 simetrico por grupo de 128 con escalas en float32; activaciones INT8 simetricas dinamicas por grupo de 128; lm_head INT8 por canal con activaciones INT8 estaticas por tensor; embeddings, normas y KV cache sin cuantizar (float16); matmul_qkt y matmul_pv con pesos sin cuantizar y activaciones INT8 por cabeza y token / por tensor |
| Idiomas soportados | No disponible en la model card (heredados del modelo base Llama 3) |
| Licencia | llama3 (licencia de Llama 3; se incluye LICENSE y NOTICE en el repositorio) |
| Formato de pesos | safetensors, formato de checkpoint LiteML 2.0; exportable a ONNX QDQ por etapas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Meta Llama 3 8B: un transformer decoder-only denso de 8.030.261.312 parametros con atencion por cabezas (matmul_qkt, matmul_pv) y RoPE. Sobre este modelo, CevaIP aplica un proceso de cuantizacion post-entrenamiento con metodologia GPTQ combinada con rotacion y calibracion W8A8-g128. Los pesos lineales del decoder se cuantizan a INT8 simetrico con grupos de 128 y escalas en float32; las activaciones se cuantizan dinamicamente en INT8 por grupo de 128. Las proyecciones de atencion qk y pv mantienen pesos sin cuantizar; el lm_head usa cuantizacion por canal con activaciones estaticas. Embeddings, normalizaciones y KV cache permanecen en float16, y el checkpoint resultante incluye 289 capas cuantizadas.

El proceso de calibracion utiliza el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens, y se reproduce con CEVA GenAI Model Factory 0.18.1 y LiteML 30.10.0 mediante los comandos `genai-quantize` y `genai-evaluate`. No se indica entrenamiento adicional, RLHF ni ajuste fino posterior; el modelo es exclusivamente una transformacion cuantizada del base. Como salida prevista, el flujo exporta tres grafos QDQ ONNX (prompt, decode y lm_head_decode) junto con los datos de pesos en ficheros `.onnx.data`, la tabla de embeddings, las frecuencias RoPE y el tokenizador, destinados al compilador de grafos de CEVA para ejecucion en NeuPro-M.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 3 8B.
- Razonamiento, codigo, matematicas y tareas de conocimiento general propias del modelo base, sin cambios funcionales por cuantizacion.
- Exportacion a ONNX QDQ en tres etapas (prompt, decode, lm_head_decode) para compilacion y despliegue en NPU CEVA NeuPro-M.
- Cuantizacion W8A8 con granularidad de grupo 128 y escalas float32 para reducir huella de memoria y ancho de banda en inferencia INT8.
- Integracion con el ecosistema transformers mediante el import `liteml.ailabs_liteml.hf` previo a `from_pretrained`.
- Compatibilidad declarada con text-generation-inference y endpoints.
- Capacidades de tool calling, agentes, multilingue o vision: no disponible en la informacion proporcionada (la model card no las documenta para esta cuantizacion).

## Casos de uso

- Evaluacion de precision de cuantizacion en hardware NPU: cargar el checkpoint con LiteML y ejecutar `genai-evaluate` sobre wikitext-2 y las tareas de lm-evaluation-harness para verificar que la degradacion respecto a fp16 se mantiene dentro de los margenes observados (+1,4% de perplejidad y ±0,5 puntos en accuracies).
- Compilacion de grafos para NeuPro-M: exportar con `genai-export --stages --context_len 1024` y alimentar el compilador de CEVA con los grafos prompt, decode y lm_head_decode para generar un ejecutable de inferencia en el acelerador.
- Prototipado de despliegue edge en 8 bits: usar el modelo INT8 de 8,8 GB como configuracion de referencia para medir latencia, consumo de memoria y throughput en NeuPro-M frente a una version fp16.
- Integracion en pipelines de transformers: cargar el modelo con la integracion LiteML y AutoModelForCausalLM para generar texto dentro de un aplicativo Python existente sin reescribir el codigo de inferencia.
- Banco de pruebas de cuantizacion en la nube: emplear text-generation-inference y endpoints compatibles para comparar la salida del checkpoint INT8 con el base meta-llama/Meta-Llama-3-8B en un servidor de pruebas.
- Validacion de KPIs de despliegue en produccion: ejecutar `genai-evaluate` con `--run_benchmarks` y `--batch_size 8` sobre arc_easy, hellaswag, piqa, openbookqa y winogrande para documentar la calidad del modelo antes de pasar la compilacion al flujo de producto.
- Ajuste de recetas de calibracion: modificar recipe.yaml (porcentaje de calibracion, granulacion) y volver a cuantizar con `genai-quantize` para buscar el equilibrio entre calidad y coste de memoria sobre el mismo checkpoint base.

## Benchmarks y rendimiento

Los datos de calidad corresponden a la evaluacion publicada por CevaIP para esta cuantizacion frente a meta-llama/Meta-Llama-3-8B en fp16. La perplejidad se mide en el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens, y las accuracies con lm-evaluation-harness a los shots por defecto de cada tarea.

| Benchmark | Metrica | Meta-Llama-3-8B | CevaIP W8A8-g128 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 6,824 | 6,917 | +1,4% relativo |
| arc_easy | acc_norm (%) | 77,61 | 78,03 | +0,42 puntos |
| hellaswag | acc_norm (%) | 79,22 | 79,17 | -0,05 puntos |
| piqa | acc (%) | 78,67 | 78,73 | +0,06 puntos |
| openbookqa | acc_norm (%) | 44,80 | 45,20 | +0,40 puntos |
| winogrande | acc (%) | 72,93 | 73,01 | +0,08 puntos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 8,8 GB en safetensors INT8 (8.030.261.312 parametros a ~1 byte por peso mas escalas y tensores en float16); la memoria real depende de KV cache, activaciones y del backend de ejecucion.
- GPU recomendadas: no disponible; el modelo esta orientado a evaluacion en CEVA NeuPro-M y no documenta GPUs compatibles.
- Compatibilidad con GPU consumer: no disponible. Los scripts de evaluacion usan seq_len 1024 y batch_size 8, lo que permite estimar requisitos concretos solo en tiempo de ejecucion.
- Opciones de despliegue: transformadores de Hugging Face con LiteML (requiere importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`); exportacion a ONNX QDQ por etapas con `genai-export` para el compilador de CEVA; compatibilidad declarada con text-generation-inference y endpoints; vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card solo indica que la ejecucion se produce sobre NeuPro-M tras compilar los grafos ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Meta-Llama-3-8B-W8A8-g128 | 8.030.261.312 (denso) | safetensors INT8 W8A8-g128, LiteML 2.0; ONNX QDQ exportable | Base Llama 3: hasta 8192 tokens (no documentado en la card) | llama3 | Hugging Face, 63 descargas, 0 likes; revision v1 |
| meta-llama/Meta-Llama-3-8B | 8.030.261.312 | safetensors fp16/bf16 | 8192 tokens | llama3 | Hugging Face (modelo base) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030.261.312 (denso) | safetensors fp16/bf16; variantes GGUF/AWQ/GPTQ de terceros | 8192 tokens | llama3 | Hugging Face; incluye chat template |
| Llama-3.1-8B | ~8.000 millones | safetensors fp16/bf16; variantes cuantizadas | 128K tokens | llama3.1 | Hugging Face |

En calidad, la cuantizacion W8A8-g128 mantiene el rendimiento del base en las tareas evaluadas (cambios de -0,05 a +0,42 puntos y +1,4% de perplejidad). Frente a otros modelos Llama 3 8B, la diferencia principal es el flujo de compilacion para NeuPro-M y el requisito de LiteML, no capacidades adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Llama 3 8B; la model card no documenta evaluaciones de sesgo ni de seguridad para esta cuantizacion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo es base, no adjustado a instrucciones ni con RLHF.
- Limitaciones de contexto e idioma: la card no especifica idiomas ni longitud de contexto; los scripts de evaluacion usan ventanas de 1024 tokens y el exportador ONNX requiere fijar `--context_len`, con lo que el contexto de despliegue puede ser menor que el del modelo base (8192 tokens).
- Restricciones de licencia: se hereda la licencia llama3 de Meta Llama 3; el uso comercial esta sujeto a los terminos de la licencia de Llama 3, cuyo texto se incluye en `LICENSE` y `NOTICE`. Debe verificarse el cumplimiento antes de uso en produccion.
- Caveats de produccion: la carga exige LiteML instalado y el import `liteml.ailabs_liteml.hf` antes de `from_pretrained`; los resultados de evaluacion dependen de las versiones (GenAI Model Factory 0.18.1 y LiteML 30.10.0) y la card advierte de que otras versiones pueden dar numeros distintos.
- Soporte: se distribuye tal cual ("as is") para evaluacion en CEVA NeuPro-M; el soporte requiere contactar con un representante de CEVA.
- Capas sin cuantizar: embeddings, normas y KV cache permanecen en fp16, por lo que el ahorro total no es equivalente al de una cuantizacion pura de 8 bits.
- La cuantizacion de activaciones es dinamica por grupo de 128 (y estatica por tensor en lm_head), lo que implica costes de calculo de escalas en tiempo de ejecucion dependientes del backend.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Meta-Llama-3-8B-W8A8-g128
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Fichero LICENSE de la licencia llama3: incluido en el repositorio https://huggingface.co/CevaIP/Meta-Llama-3-8B-W8A8-g128
- No se proporcionan en la busqueda web otros enlaces (papers, blogs, repositorios o demos) distintos de los anteriores.
