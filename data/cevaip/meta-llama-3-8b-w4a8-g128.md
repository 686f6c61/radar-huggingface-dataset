# CevaIP/Meta-Llama-3-8B-W4A8-g128

## Resumen

Meta-Llama-3-8B-W4A8-g128 es una version cuantizada del modelo meta-llama/Meta-Llama-3-8B, publicada por CevaIP (CEVA) como parte de su flujo NeuPro-M para despliegue en hardware de borde. La cuantizacion se ha realizado con la herramienta propietaria CEVA LiteML empleando el esquema INT W4A8-g128 con redondeo al mas cercano (RTN): pesos en INT4 simetrico con grupos de 128 y escalas en bfloat16, y activaciones en INT8 simetrico dinamico. El resultado es un checkpoint de 5,2 GB y 4.540.600.384 parametros reales en safetensors, que sirve como entrada al compilador de grafos de CEVA previa exportacion a un grafo ONNX QDQ.

El modelo no es un modelo nuevo ni un fine-tune: es una representacion comprimida de Llama 3 8B pensada para inferencia eficiente en aceleradores NeuPro-M de CEVA. La arquitectura subyacente es la del transformer decoder-only original de Llama 3, con sus 8.000 millones de parametros y ventana de contexto nativa de 8.192 tokens. La model card no declara idiomas soportados de forma explicita, aunque hereda el perfil multilingue del modelo base.

Su relevancia practica es acotada pero especifica: permite evaluar la calidad de un Llama 3 8B cuantizado a 4 bits en pesos y 8 bits en activaciones antes de compilarlo para silicio de borde. La recuperacion de accuracy reportada frente al modelo en punto flotante es alta en tareas de sentido comun (99,3% en hellaswag, 100% en piqa) y algo menor en perplejidad (empeora un 15,9% en wikitext-2). El modelo se distribuye bajo la licencia `llama3` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), cuantizado post-entrenamiento |
| Parametros totales | 4.540.600.384 (checkpoint cuantizado; modelo base de 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; exportacion ONNX configurable via `--context_len` (ejemplo de la model card: 2.048) |
| Tipos de cuantizacion | Pesos INT4 simetrico grupo 128 (escalas bf16); activaciones INT8 simetrico dinamico grupo 128; `lm_head` en INT8 por canal; embeddings, norms y KV cache en bfloat16 |
| Idiomas soportados | no disponible (hereda el perfil del modelo base) |
| Licencia | llama3 |
| Formato de pesos | safetensors (formato de checkpoint LiteML 2.0); exportable a ONNX QDQ opset 21 |

## Arquitectura y entrenamiento

El modelo base es el transformer decoder-only denso de Llama 3 8B, con atencion causal estandar y sin mezcla de expertos. Esta version no reentrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento con el metodo round-to-nearest (RTN) y calibracion de escalas de activacion usando el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1.024 tokens. El checkpoint contiene 289 capas cuantizadas en formato LiteML 2.0.

Hay excepciones de cuantizacion notables: en `matmul_qkt` y `matmul_pv` de cada capa de atencion los pesos no se cuantizan y las activaciones usan INT8 simetrico dinamico por cabeza y token (mas una parte estatica por tensor); el `lm_head` lleva pesos INT8 simetricos por canal y activaciones INT8 estaticas por tensor; y los embeddings, las normalizaciones y la KV cache se mantienen en bfloat16. La exportacion genera un unico grafo ONNX QDQ (opset 21) que cubre prefill, decode y calculo de perplejidad, con longitud de secuencia simbolica y KV cache estatica dimensionada en tiempo de exportacion. Los pesos quedan como inicializadores INT4/INT8 y la cuantizacion de activaciones se representa con nodos `QuantizeLinear`/`DequantizeLinear`.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3 8B.
- Razonamiento de sentido comun y respuesta a preguntas evaluados en arc_easy, hellaswag, piqa, openbookqa y winogrande.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas en la model card para esta version cuantizada.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base y del runtime.
- Razonamiento multi-paso y agentes: no documentado especificamente para esta version.
- Capacidades multilingues: no declaradas; el modelo base es multilingue pero la model card no aporta evaluacion.
- Capacidad especial: exportacion a ONNX QDQ para compilacion en NeuPro-M, con soporte de prefill, decode y perplejidad en un unico grafo.

## Casos de uso

- Evaluacion de precision de cuantizacion en borde: cargar el checkpoint con LiteML y medir perplejidad y benchmarks para decidir si el esquema W4A8-g128 es aceptable antes de comprometerse con el flujo de compilacion NeuPro-M.
- Despliegue en aceleradores NeuPro-M: exportar a ONNX QDQ con `genai-export` y compilar con el compilador de grafos de CEVA para ejecutar Llama 3 8B en hardware de borde con pesos de 4 bits.
- Prototipado de asistentes conversacionales en dispositivo: usar el grafo ONNX con KV cache estatica dimensionada a la longitud de contexto requerida para conversaciones multi-turno en entornos con memoria limitada.
- Generacion de texto en produccion con restricciones de memoria: el checkpoint de 5,2 GB y los pesos INT4 reducen la huella frente al modelo en bf16, util en plataformas donde el ancho de banda de memoria es el cuello de botella.
- Validacion de pipelines de cuantizacion: servir como referencia reproducible (con las versiones GenAI Model Factory 0.8.0 y LiteML 30.5.0) para comparar recetas de cuantizacion alternativas sobre el mismo modelo base.
- Tareas de clasificacion y multiple choice en ingles: las tareas de lm-evaluation-harness reportadas (arc_easy, hellaswag, piqa, openbookqa, winogrande) indican que el modelo conserva buena parte de su rendimiento en estos formatos, apto para evaluaciones automatizadas.
- Investigacion sobre recuperacion de accuracy tras cuantizacion: el desglose por capa y por modulo permite estudiar que componentes (atencion, lm_head, embeddings) contribuyen mas a la degradacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | meta-llama/Meta-Llama-3-8B | CevaIP/Meta-Llama-3-8B-W4A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 6,824 | 7,912 | +15,9% (empeora) |
| arc_easy | acc_norm | 77,61 | 74,79 | 96,4% |
| hellaswag | acc_norm | 79,22 | 78,66 | 99,3% |
| piqa | acc | 78,67 | 78,67 | 100,0% |
| openbookqa | acc_norm | 44,80 | 45,40 | 101,3% |
| winogrande | acc | 72,93 | 70,56 | 96,8% |

Perplejidad calculada sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1.024 tokens. Accuracy en porcentaje, obtenida con lm-evaluation-harness con el numero de shots por defecto de cada tarea. La recuperacion es la puntuacion de este modelo como proporcion de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,2 GB en disco; en memoria, los pesos INT4 con escalas bf16 y los componentes en bfloat16 (embeddings, norms, KV cache) requieren del orden de 5-7 GB, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: no especificadas por el autor; el destino declarado es el acelerador NeuPro-M de CEVA, no GPU de proposito general.
- GPU de consumo: por tamano cabria en GPUs con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070), pero la carga requiere LiteML y su integracion con transformers, por lo que la compatibilidad practica no esta garantizada fuera del flujo CEVA.
- Opciones de despliegue: carga via `transformers` con `liteml.ailabs_liteml.hf` importado antes de `from_pretrained`; exportacion a ONNX QDQ con `genai-export` y compilacion con el compilador de grafos de CEVA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Meta-Llama-3-8B-W4A8-g128 | 4,54B en checkpoint (base 8B) | 8.192 (base) | W4A8-g128, LiteML | llama3 | Hugging Face, requiere LiteML |
| meta-llama/Meta-Llama-3-8B | 8B | 8.192 | bf16/fp16 | llama3 | Hugging Face |
| Llama 3 8B en GGUF (comunidad) | 8B | 8.192 | Q4_K_M, Q5_K_M, etc. | llama3 | Hugging Face, llama.cpp |
| Llama 3 8B en AWQ/GPTQ (comunidad) | 8B | 8.192 | W4A16 | llama3 | Hugging Face, vLLM/TGI |

La diferencia clave frente a las alternativas comunitarias es el esquema W4A8 (activaciones en INT8) y el destino de compilacion en NeuPro-M, frente a W4A16 o GGUF orientados a GPU de proposito general. No se dispone de comparativas de rendimiento publicadas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de perplejidad: +15,9% en wikitext-2 frente al modelo base, lo que puede afectar a la calidad de generacion libre aunque las tareas de multiple choice se mantengan.
- Dependencia de herramienta propietaria: la carga requiere LiteML y su integracion con transformers; no funciona con un `from_pretrained` estandar sin esa dependencia.
- Versionado sensible: los numeros reportados corresponden a GenAI Model Factory 0.8.0 y LiteML 30.5.0; otras versiones pueden dar resultados distintos.
- Idiomas no declarados: la model card no especifica evaluacion multilingue; el comportamiento fuera del ingles no esta verificado.
- Sesgos y alucinacion: hereda los sesgos y el riesgo de alucinacion del modelo base Llama 3 8B; no se ha realizado ninguna mitigacion adicional.
- Licencia: se distribuye bajo `llama3`, con las restricciones de uso comercial y de atribucion de la licencia de Meta; el texto completo esta en el repositorio como `LICENSE`.
- Soporte: el autor lo ofrece "tal cual" para evaluacion en NeuPro-M, sin garantias; el soporte requiere contactar con un representante de CEVA.
- Uso en produccion fuera de NeuPro-M: no hay evidencia de rendimiento ni de latencia en GPU de proposito general; el modelo esta disenado como entrada al flujo de compilacion de CEVA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Meta-Llama-3-8B-W4A8-g128
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Licencia Llama 3 (incluida en el repositorio como `LICENSE`): no disponible como enlace directo en la informacion proporcionada
- Documentacion de CEVA NeuPro-M: no disponible en la informacion proporcionada
- Documentacion de CEVA LiteML: no disponible en la informacion proporcionada
- Paper o blog de la cuantizacion: no disponible en la informacion proporcionada
