# CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64

## Resumen

TinyLlama-1.1B-Chat-v1.0-W4A8-g64 es una version cuantizada del modelo conversacional TinyLlama-1.1B-Chat-v1.0, publicada por CevaIP como parte del flujo de despliegue de CEVA para hardware de inferencia en el borde (NeuPro-M). La cuantizacion se ha realizado con la herramienta propietaria CEVA LiteML, aplicando un esquema INT4 para pesos y INT8 para activaciones, con grupos de 64 elementos y escalas en bfloat16. El checkpoint resultante esta pensado como entrada del compilador de grafos de CEVA: primero se exporta a un grafo ONNX QDQ y despues se compila para el acelerador NeuPro-M.

El modelo base, TinyLlama-1.1B-Chat, es un transformer decoder-only de aproximadamente 1.100 millones de parametros con contexto de 2.048 tokens, entrenado sobre 3 billones de tokens y afinado para conversacion. Esta version cuantizada conserva la licencia Apache 2.0 del original y mantiene la gran mayoria del rendimiento del modelo en punto flotante: la recuperacion medida en benchmarks de lm-evaluation-harness se situa entre el 96,7% y el 104% segun la tarea, con un coste en perplejidad de wikitext-2 de aproximadamente el 8,6%.

La relevancia de esta ficha es acotada: no es un modelo de proposito general para usar con transformers en GPU, sino un artefacto de despliegue para evaluar el flujo de cuantizacion y compilacion de CEVA en hardware NeuPro-M. Su uso practico fuera de ese ecosistema es limitado, ya que la carga requiere la libreria LiteML instalada y el objetivo final es el binario compilado para el acelerador, no la inferencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), derivado de TinyLlama-1.1B-Chat-v1.0 |
| Parametros totales | 615.606.316 en el checkpoint safetensors (el modelo base declara aproximadamente 1.100 millones; el checkpoint cuantizado almacena pesos INT4/INT8 y algunas capas en bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (el modelo base); en exportacion ONNX la longitud de secuencia es simbolica y la KV cache se dimensiona con `--context_len` (ejemplo de la model card: 2.048) |
| Tipos de cuantizacion | Pesos INT4 simetrico, grupo 64, escalas bfloat16; activaciones INT8 simetrico dinamico grupo 64; `lm_head` en INT8 simetrico por canal; embeddings, normas y KV cache en bfloat16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base esta entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato LiteML 2.0; exportable a ONNX QDQ (opset 21) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de TinyLlama-1.1B-Chat: un transformer decoder-only con atencion multi-cabeza, RoPE, activacion SwiGLU y normalizacion RMSNorm, entrenado con 3 billones de tokens y posteriormente afinado para conversacion. Sobre esa base, CevaIP aplica cuantizacion post-entrenamiento con metodo round-to-nearest (RTN) y calibracion de escalas de activacion usando el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1.024 tokens. El checkpoint contiene 199 capas cuantizadas en formato LiteML 2.0.

Las decisiones de cuantizacion son selectivas: los productos `matmul_qkt` y `matmul_pv` de la atencion mantienen los pesos sin cuantizar con activaciones INT8 dinamicas por cabeza y token, el `lm_head` se cuantiza a INT8 por canal, y embeddings, normas y KV cache permanecen en bfloat16. Esta mezcla busca preservar la precision en los puntos mas sensibles del grafo sin renunciar a la reduccion de memoria en las proyecciones lineales. La innovacion tecnica destacable no esta en el modelo en si, sino en el pipeline: la exportacion genera un unico grafo ONNX QDQ que sirve prefill, decode y calculo de perplejidad, con longitud de secuencia simbolica y KV cache estatica dimensionada en compilacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base TinyLlama-1.1B-Chat.
- Razonamiento basico e instrucciones sencillas, limitado por el tamano de 1.100 millones de parametros del original.
- Generacion de codigo a nivel basico, sin garantias de calidad en tareas complejas.
- Aritmetica y matematicas elementales, con fiabilidad baja en problemas de varios pasos.
- No dispone de vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte especifico de agentes ni de razonamiento multi-paso con herramientas.
- Capacidades multilingues no declaradas; el modelo base esta orientado principalmente al ingles.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Evaluacion del flujo de cuantizacion de CEVA: el checkpoint sirve para reproducir la receta LiteML, medir la recuperacion de precision frente al modelo en bfloat16 y validar nuevas versiones de la herramienta antes de compilar para NeuPro-M.
- Prototipado de inferencia en el borde: tras exportar a ONNX QDQ y compilar con el compilador de grafos de CEVA, el modelo puede ejecutarse en aceleradores NeuPro-M para asistentes conversacionales embebidos con presupuesto de memoria muy reducido.
- Validacion de pipelines de exportacion ONNX: el grafo generado con `genai-export` permite comprobar la correcta insercion de nodos `QuantizeLinear`/`DequantizeLinear`, la gestion de la KV cache estatica y el soporte de longitud de secuencia simbolica en herramientas de analisis de grafos.
- Benchmarking de cuantizacion INT4/INT8 en hardware especifico: util para comparar la perdida de perplejidad y la caida en tareas de lm-evaluation-harness frente a otras recetas (por ejemplo, grupos de 128 o cuantizacion solo de pesos) sobre el mismo modelo base.
- Referencia para integracion con transformers: mediante el import de `liteml.ailabs_liteml.hf` antes de `from_pretrained`, sirve para verificar que la integracion de LiteML con la API de Hugging Face carga correctamente checkpoints en formato 2.x.
- Docencia y experimentacion con modelos pequenos cuantizados: al ser un modelo de 1.100 millones de parametros con licencia Apache 2.0, permite estudiar el efecto de la cuantizacion en un entorno controlado y con requisitos de hardware modestos.

## Benchmarks y rendimiento

| Benchmark | Metrica | TinyLlama-1.1B-Chat (base) | W4A8-g64 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 8,875 | 9,642 | +8,6% (cambio relativo) |
| arc_easy | acc_norm | 54,76 | 52,95 | 96,7% |
| hellaswag | acc_norm | 60,46 | 59,08 | 97,7% |
| piqa | acc | 74,05 | 74,16 | 100,1% |
| openbookqa | acc_norm | 35,20 | 36,60 | 104,0% |
| winogrande | acc | 60,54 | 59,59 | 98,4% |

Datos tomados de la model card. La perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1.024 tokens; las precisiones provienen de lm-evaluation-harness con el numero de shots por defecto de cada tarea. La recuperacion se expresa como el cociente entre la puntuacion de este modelo y la del base.

## Requisitos de hardware

- VRAM estimada para inferencia en transformers con LiteML: el repositorio ocupa 0,7 GB, por lo que la carga en memoria es inferior a 1 GB en el formato cuantizado, mas el espacio de activaciones y KV cache.
- GPU recomendadas para la ruta PyTorch/LiteML: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es suficiente. Para evaluacion por lotes con lm-evaluation-harness, se recomienda una RTX 4090 o una A100 para acelerar el proceso.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: la ruta prevista es la exportacion a ONNX QDQ con `genai-export` y la compilacion con el compilador de grafos de CEVA para NeuPro-M. La carga directa en transformers requiere LiteML instalado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint cuantizado.
- Latencia y throughput: no disponibles. Dependen del acelerador NeuPro-M concreto y de la configuracion de compilacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64 | ~1.100 M (checkpoint de 615,6 M en safetensors) | 2.048 | INT4 pesos / INT8 activaciones, grupo 64 | Apache 2.0 | Hugging Face, requiere LiteML; orientado a NeuPro-M |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | ~1.100 M | 2.048 | bfloat16 / float16 | Apache 2.0 | Hugging Face, transformers estandar |
| TinyLlama-1.1B-Chat en GGUF (por ejemplo, TheBloke) | ~1.100 M | 2.048 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 | bfloat16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face, transformers, vLLM, llama.cpp |

La comparativa se limita a modelos de tamano similar. Frente a las alternativas en GGUF, este checkpoint no ofrece ventajas de portabilidad: su interes esta en la integracion con el flujo de CEVA y en la validacion de la receta de cuantizacion, no en el rendimiento bruto ni en la facilidad de despliegue en hardware convencional.

## Limitaciones y advertencias

- Perdida de precision medible: la perplejidad en wikitext-2 empeora un 8,6% respecto al modelo base, lo que se traduce en una calidad de generacion algo inferior, especialmente en textos largos y tareas abiertas.
- Sesgos heredados: el modelo base TinyLlama se entreno principalmente con datos en ingles y presenta los sesgos tipicos de los corpus web; la cuantizacion no corrige ni amplifica de forma controlada estos sesgos.
- Riesgo de alucinacion: con 1.100 millones de parametros, la fiabilidad factografica es baja y el modelo tiende a inventar datos en preguntas abiertas.
- Limitacion de contexto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas; en la exportacion ONNX la KV cache es estatica y se dimensiona en compilacion, por lo que no se puede ampliar en tiempo de ejecucion.
- Idiomas: no se declara lista de idiomas soportados; el rendimiento en castellano sera previsiblemente pobre comparado con el ingles.
- Dependencia de software propietario: la carga requiere LiteML y el despliegue final requiere el compilador de CEVA; sin acceso a esas herramientas el checkpoint no es utilizable en produccion.
- Soporte limitado: la model card indica que el modelo se entrega "tal cual" para evaluacion en NeuPro-M y que las condiciones de soporte deben consultarse con un representante de CEVA.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la cadena de herramientas LiteML y el compilador de CEVA tienen sus propias condiciones que deben verificarse por separado.
- Fecha de publicacion futura en los metadatos (2026-11-30): conviene verificar la vigencia y el estado del repositorio antes de integrarlo en un proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio de TinyLlama: https://github.com/jzhang38/TinyLlama
- Paper de TinyLlama: https://arxiv.org/abs/2401.02385
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Documentacion de ONNX (opset 21): https://onnx.ai/onnx/
- CEVA NeuPro-M (informacion del fabricante): https://www.ceva-ip.com/product/ceva-neupro-m/
