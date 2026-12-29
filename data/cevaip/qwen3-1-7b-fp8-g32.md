# CevaIP/Qwen3-1.7B-FP8-g32

## Resumen

CevaIP/Qwen3-1.7B-FP8-g32 es una version cuantizada en FP8 del modelo Qwen/Qwen3-1.7B, publicada por CevaIP (CEVA) como artefacto de entrada para su flujo de despliegue en hardware NeuPro-M. La cuantizacion se ha realizado con CEVA LiteML (formato 2.0) mediante round-to-nearest con escalas de activacion calibradas, usando FP8 E4M3 simetrico con grupos de 32 elementos. El modelo conserva la arquitectura y el checkpoint base de Qwen3-1.7B (2.031.739.960 parametros segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0.

El objetivo del checkpoint no es la inferencia generica en GPU, sino servir de punto de partida para exportar a ONNX QDQ y compilar con el compilador de grafos de CEVA para ejecucion en aceleradores NeuPro-M. Por ello, el repositorio incluye receta de cuantizacion, instrucciones de reproduccion y codigo de exportacion, y esta pensado para evaluacion en el ecosistema CEVA mas que para uso general con transformers.

Su relevancia es acotada pero concreta: demuestra una cuantizacion FP8 por grupos con una degradacion de perplejidad de solo +2,5 % en wikitext-2 frente al modelo en punto flotante, y documenta de forma transparente las restricciones de uso (longitud de secuencia multiplo de 32, necesidad de LiteML 30.10.0 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2.031.739.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de evaluacion y exportacion usan 1024 tokens |
| Tipos de cuantizacion | FP8 (E4M3) simetrico por grupos de 32 en pesos; activaciones FP8 E4M3 simetricas dinamicas por grupos de 32; embeddings, normas y KV cache en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); exportable a ONNX QDQ |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-1.7B y no ha sido reentrenado: se trata exclusivamente de una cuantizacion post-entrenamiento. La receta aplicada es round-to-nearest (RTN) con calibracion de escalas de activacion sobre el 10 % del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens. Los pesos se almacenan en FP8 E4M3 simetrico con grupos de 32 y escalas en bfloat16; las activaciones usan FP8 E4M3 simetrico dinamico por grupos de 32.

Hay dos excepciones destacables en las capas de atencion. En `model.layers.*.self_attn.matmul_qkt` los pesos no se cuantizan y las activaciones se cuantizan en FP8 E4M3 dinamico por cabeza y token, con una segunda escala estatica por tensor. En `model.layers.*.self_attn.matmul_pv` los pesos tampoco se cuantizan y las activaciones usan FP8 E4M3 dinamico por grupos de 32 mas una escala estatica por tensor. Embeddings, normas y KV cache permanecen en bfloat16. El checkpoint contiene 253 capas cuantizadas en formato LiteML 2.0.

La cuantizacion se genero con CEVA GenAI Model Factory 0.19.1 y LiteML 30.10.0. No se documentan datos de entrenamiento del modelo base ni procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas de forma independiente en esta version cuantizada.
- Generacion de codigo: capacidad del modelo base, no evaluada en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo de pensamiento: la model card no menciona etiquetas think para esta version.
- Exportacion a ONNX QDQ por etapas para el compilador de grafos de CEVA (capacidad del flujo, no del modelo en si).

## Casos de uso

- Evaluacion de cuantizacion FP8 en hardware NeuPro-M: el checkpoint es la entrada directa del flujo `genai-export --stages` para generar un grafo QDQ ONNX por etapa y compilarlo con el compilador de CEVA. Es el caso de uso principal declarado por el autor.
- Validacion de recetas de cuantizacion: con `genai-quantize` y `recipe.yaml` incluido en el repositorio se puede reproducir la cuantizacion y comparar perplejidad frente al modelo en bfloat16 usando `genai-evaluate`, lo que sirve para calibrar recetas propias con otras tasas de calibracion.
- Despliegue en aceleradores de bajo consumo: al reducir los pesos a FP8 por grupos de 32 con escalas en bfloat16, el checkpoint esta orientado a inferencia en dispositivos NeuPro-M donde el ancho de banda de memoria es la restriccion principal.
- Investigacion sobre degradacion por cuantizacion: permite medir el impacto de FP8 E4M3 por grupos de 32 en un modelo de 2.000 millones de parametros con una metrica reproducible (perplejidad en wikitext-2 con ventanas de 1024 tokens).
- Integracion en pipelines de exportacion ONNX: el comando `genai-export` con `--context_len 1024` produce grafos listos para compiladores de terceros o para inspeccion de operadores cuantizados.
- Referencia para comparativas de cuantizacion: sirve como linea base FP8-g32 frente a otras tecnicas (INT8, INT4, FP8 por tensor) sobre el mismo modelo base Qwen3-1.7B.

## Benchmarks y rendimiento

| Benchmark | Metrica | Qwen/Qwen3-1.7B | CevaIP/Qwen3-1.7B-FP8-g32 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 18.557 | 19.020 | +2.5% |

La perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. La model card indica explicitamente que no se ha registrado ninguna ejecucion de benchmarks adicional para esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,5 GB, por lo que los pesos en FP8 con escalas en bfloat16 caben en torno a 2,5-3 GB de VRAM, mas la KV cache y las activaciones en bfloat16.
- GPU recomendadas: no disponible en la informacion proporcionada; el destino declarado es el acelerador NeuPro-M de CEVA, no GPU de proposito general.
- Compatibilidad con GPU de consumo: por tamano (2,5 GB de pesos) cabria en tarjetas con 8 GB o mas, pero la model card advierte que `model.generate()` no funciona en PyTorch sobre este checkpoint, lo que limita su uso directo en consumer GPU.
- Opciones de despliegue: requiere LiteML 30.10.0 o superior instalado y la integracion de Hugging Face de LiteML importada antes de `from_pretrained`. El flujo previsto es exportacion a ONNX QDQ con `genai-export --stages --context_len 1024` y compilacion con el compilador de grafos de CEVA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CevaIP/Qwen3-1.7B-FP8-g32 | 2.031.739.960 | no disponible (ejemplos a 1024) | safetensors FP8-g32, LiteML 2.0 | apache-2.0 | Requiere LiteML; secuencia multiplo de 32; orientado a NeuPro-M |
| Qwen/Qwen3-1.7B | 2.031.739.960 | no disponible en la informacion proporcionada | safetensors bfloat16 | apache-2.0 | Modelo base sin cuantizar; perplejidad 18.557 en wikitext-2 |
| Otras cuantizaciones de Qwen3-1.7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La unica comparativa con datos verificables es frente al modelo base: la cuantizacion FP8-g32 supone un aumento de perplejidad de +2,5 % en wikitext-2 (18.557 a 19.020).

## Limitaciones y advertencias

- La longitud de secuencia debe ser multiplo de 32: los pesos de atencion se cuantizan en grupos de 32 a lo largo de la secuencia y otras longitudes fallan.
- `model.generate()` y los benchmarks de lm-evaluation-harness, que usan longitudes arbitrarias, no funcionan sobre este checkpoint en PyTorch.
- Es obligatorio instalar LiteML (version 30.10.0 o superior para pesos FP8) e importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`; sin ello la carga falla.
- Los resultados de cuantizacion dependen de las versiones de las herramientas: la model card advierte que otras versiones de GenAI Model Factory y LiteML pueden dar numeros distintos.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta version; solo perplejidad en wikitext-2.
- No se declaran idiomas soportados en el repositorio.
- El soporte se ofrece "tal cual" para evaluacion en CEVA NeuPro-M; para condiciones de soporte hay que contactar con un representante de CEVA.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al derivar de Qwen3-1.7B, hereda las caracteristicas del modelo base, no evaluadas aqui.
- Restricciones de licencia: Apache 2.0, con el texto de licencia incluido en el repositorio como `LICENSE`; permite uso comercial con las obligaciones habituales de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Qwen3-1.7B-FP8-g32
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
