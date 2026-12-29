# CevaIP/Meta-Llama-3-8B-W8A8-g128

## Resumen

CevaIP/Meta-Llama-3-8B-W8A8-g128 es una version cuantizada en INT8 (pesos y activaciones, grupo 128) de meta-llama/Meta-Llama-3-8B, generada con la herramienta CEVA LiteML (formato de checkpoint 2.0) mediante rotacion y GPTQ. El modelo mantiene la arquitectura original de Llama 3 8B (transformer decoder-only denso, 8.030.261.312 parametros) y sirve como punto de entrada al flujo NeuPro-M de CEVA: exportacion a ONNX QDQ y compilacion con el compilador de grafos de CEVA para despliegue en aceleradores de borde.

Su relevancia radica en que demuestra una cuantizacion W8A8 con recuperacion casi total del rendimiento del modelo base: la perplejidad en wikitext-2 pasa de 6,824 a 6,917 (+1,4%) y las tareas de lm-evaluation-harness (arc_easy, hellaswag, piqa, openbookqa, winogrande) se mantienen entre el 99,9% y el 100,9% del original. Es un artefacto orientado a evaluacion en hardware CEVA NeuPro-M, no a uso general en GPU, y requiere la libreria LiteML para cargarse.

El repositorio ocupa 8,8 GB y se distribuye bajo licencia llama3, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3), cuantizado W8A8-g128 |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de exportacion usa `--context_len 2048`) |
| Tipos de cuantizacion | INT8 simetrico grupo 128 en pesos (escalas float32); INT8 simetrico dinamico grupo 128 en activaciones; embeddings, norms y KV cache en float16; `lm_head` INT8 por canal; `matmul_qkt` y `matmul_pv` con pesos sin cuantizar y activaciones INT8 |
| Idiomas soportados | No disponible |
| Licencia | llama3 |
| Formato de pesos | safetensors (checkpoint LiteML formato 2.0); exportable a ONNX QDQ (opset 21) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Meta-Llama-3-8B, un transformer decoder-only denso de 8.030 millones de parametros. La cuantizacion se realizo con CEVA GenAI Model Factory 0.18.1 y LiteML 30.10.0 aplicando rotacion y GPTQ, con calibracion sobre el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens. Se cuantizaron 289 capas; los pesos usan INT8 simetrico con grupo de 128 y escalas en float32, las activaciones INT8 simetrico dinamico con grupo de 128, y se dejan en float16 los embeddings, las normas y la KV cache. Las matrices de atencion `matmul_qkt` y `matmul_pv` mantienen pesos sin cuantizar con activaciones INT8 (dinamicas por cabeza y token en un caso, estaticas por tensor en el otro), y `lm_head` usa pesos INT8 por canal con activaciones estaticas por tensor.

No se proporcionan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La innovacion tecnica destacable es el flujo de exportacion a un unico grafo ONNX QDQ (opset 21) que sirve prefill, decode y perplejidad, con longitud de secuencia simbolica y KV cache estatica dimensionada en `--context_len`, pensado para el compilador de grafos de CEVA NeuPro-M.

## Capacidades

- Generacion de texto autoregresiva en ingles (heredadas del modelo base Llama 3 8B; el modelo card no detalla capacidades adicionales).
- Razonamiento, codigo y matematicas basicas segun las capacidades del modelo base.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Exportacion a ONNX QDQ para despliegue en aceleradores CEVA NeuPro-M.

## Casos de uso

- Evaluacion de cuantizacion W8A8 en pipelines de investigacion: el modelo permite medir la perdida de calidad de la cuantizacion (perplejidad y tareas de lm-evaluation-harness) frente al modelo base Llama 3 8B usando los comandos `genai-evaluate` documentados.
- Despliegue en hardware de borde CEVA NeuPro-M: el flujo `genai-export` genera un grafo ONNX QDQ (opset 21) con KV cache estatica que se compila con el compilador de grafos de CEVA para ejecucion en aceleradores NeuPro-M.
- Generacion de texto en entornos con restricciones de memoria: al reducir los pesos a INT8 (repositorio de 8,8 GB frente a los ~16 GB en float16 del modelo base), encaja en dispositivos con presupuesto de memoria limitado.
- Integracion en transformers: mediante `liteml.ailabs_liteml.hf` y `AutoModelForCausalLM.from_pretrained`, el modelo se puede cargar en pipelines existentes de Hugging Face para pruebas de generacion.
- Referencia para recetas de cuantizacion: el `recipe.yaml` incluido en el repositorio sirve como plantilla reproducible para cuantizar otros modelos con LiteML (rotacion, GPTQ, calibracion al 10%).
- Validacion de exportacion ONNX: permite verificar que un modelo Llama 3 8B cuantizado se exporta correctamente a ONNX QDQ con `QuantizeLinear`/`DequantizeLinear` en el grafo y pesos INT8 como inicializadores.

## Benchmarks y rendimiento

| Benchmark | Metrica | meta-llama/Meta-Llama-3-8B | CevaIP/Meta-Llama-3-8B-W8A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 6,824 | 6,917 | +1,4% (cambio relativo) |
| arc_easy | acc_norm | 77,61 | 78,03 | 100,5% |
| hellaswag | acc_norm | 79,22 | 79,17 | 99,9% |
| piqa | acc | 78,67 | 78,73 | 100,1% |
| openbookqa | acc_norm | 44,80 | 45,20 | 100,9% |
| winogrande | acc | 72,93 | 73,01 | 100,1% |

Perplejidad sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. Precisones en %, obtenidas con lm-evaluation-harness con el numero de shots por defecto de cada tarea. La recuperacion es la puntuacion del modelo cuantizado como porcentaje de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 8,8 GB en disco (pesos INT8 mas componentes en float16).
- GPU recomendadas: no disponibles. El modelo esta orientado a evaluacion en CEVA NeuPro-M, no a GPU.
- Compatibilidad con GPU de consumo: no documentada; la carga requiere LiteML instalado, no un runtime estandar de transformers.
- Opciones de despliegue: transformers con LiteML (`import liteml.ailabs_liteml.hf` antes de `from_pretrained`), exportacion a ONNX QDQ (opset 21) con `genai-export` y compilacion con el compilador de grafos de CEVA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Meta-Llama-3-8B-W8A8-g128 | 8.030.261.312 | No disponible | W8A8-g128 (INT8) | llama3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B | 8.030.261.312 | 8.192 tokens (modelo base) | float16/bf16 | llama3 | Hugging Face |
| Otras cuantizaciones de Llama 3 8B (p. ej. GPTQ o AWQ de la comunidad) | 8.030.261.312 | 8.192 tokens | INT4/INT8 | llama3 | Hugging Face |

No se dispone de datos de rendimiento de las alternativas cuantizadas en la informacion proporcionada para comparar mas alla de los benchmarks frente al modelo base incluidos arriba.

## Limitaciones y advertencias

- La carga requiere LiteML instalado y su integracion con Hugging Face importada antes de `from_pretrained`; no funciona con un runtime estandar de transformers.
- Orientado a evaluacion en CEVA NeuPro-M; el autor indica que se proporciona "as is" y que el soporte se gestiona con un representante de CEVA.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; heredados del modelo base Llama 3 8B.
- Idiomas soportados no declarados; el modelo base esta orientado principalmente a ingles.
- Licencia llama3: restricciones de uso comercial segun los terminos de la licencia de Llama 3, incluida en el repositorio como `LICENSE`.
- La cuantizacion introduce una perdida de perplejidad del +1,4% en wikitext-2; las tareas evaluadas se mantienen dentro del 99,9%-100,9% de recuperacion, pero no se han evaluado tareas generativas ni de codigo.
- El ejemplo de exportacion usa `--context_len 2048`; la longitud de contexto maxima soportada no esta documentada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes; sin comunidad ni soporte publico documentado.

## Enlaces

- Hugging Face: https://huggingface.co/CevaIP/Meta-Llama-3-8B-W8A8-g128
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
