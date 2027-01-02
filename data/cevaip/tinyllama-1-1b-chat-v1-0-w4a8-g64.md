# CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64

## Resumen

TinyLlama-1.1B-Chat-v1.0-W4A8-g64 es una version cuantizada del modelo TinyLlama/TinyLlama-1.1B-Chat-v1.0, publicada por CevaIP (CEVA) el 30 de noviembre de 2026. La cuantizacion se ha realizado con la herramienta CEVA LiteML mediante una combinacion de rotacion, GPTQ y esquemas W4A8-g64 (pesos INT4 simetricos con grupos de 64 y activaciones INT8 dinamicas), con el objetivo de servir como entrada al flujo de despliegue de CEVA NeuPro-M: exportacion a grafos ONNX QDQ y compilacion con el compilador de grafos de CEVA.

El modelo base TinyLlama es un transformer de 1.100 millones de parametros con 2.048 tokens de contexto, entrenado por TinyLlama y orientado a conversacion e instrucciones. Esta variante cuantizada mantiene la arquitectura original pero reduce el checkpoint a 199 capas cuantizadas en formato LiteML 2.0, con metadatos del Hub que indican 615.606.316 parametros de pesos completos y un tamano de repositorio de 1,5 GB. Su relevancia es practica: permite evaluar el rendimiento de TinyLlama en hardware de borde o aceleradores NeuPro-M de CEVA con perdidas de calidad acotadas (entre 1,3 y 1,4 puntos en tareas de sentido comun, y un incremento del 4 % en perplejidad).

No es un modelo pensado para investigacion general ni para competicion de benchmarks, sino para integracion de la cadena de cuantizacion y despliegue de CEVA. Las descargas son bajas (139) y no tiene likes, lo que indica un uso muy nichado dentro del ecosistema de herramientas de CEVA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), cuantizado con LiteML (rotation, GPTQ, W4A8-g64) |
| Parametros totales | 1.100 millones (base); 615.606.316 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredado de TinyLlama) |
| Tipos de cuantizacion | Pesos INT4 simetricos con grupos de 64 y escalas en float32; activaciones INT8 simetricas dinamicas con grupos de 64; `lm_head` en INT8 por canal con activaciones INT8 estaticas por tensor; embeddings, normas y KV cache en bfloat16; `matmul_qkt` y `matmul_pv` con pesos sin cuantizar y activaciones INT8 por cabeza y token |
| Idiomas soportados | no disponible (la metadata del Hub no declara idiomas) |
| Licencia | apache-2.0 (heredada de TinyLlama) |
| Formato de pesos | safetensors (transformers), LiteML format 2.0; exportable a ONNX QDQ por etapas (prompt, decode, lm_head_decode) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de TinyLlama-1.1B-Chat-v1.0: un transformer decoder-only con capas de atencion causal, RoPE y normalizacion RMSNorm, entrenado inicialmente por el equipo de TinyLlama con aproximadamente 3 billones de tokens y posteriormente afinado con datos de conversacion (SFT) para obtener la variante Chat. No se aportan detalles adicionales sobre la composicion del dataset ni sobre si hubo RLHF o DPO en la informacion disponible.

La innovacion de esta ficha no esta en el entrenamiento del modelo base, sino en el esquema de cuantizacion de CEVA. Se aplica rotation y GPTQ para pesos INT4 simetricos en grupos de 64 con escalas en float32, y activaciones INT8 simetricas y dinamicas tambien en grupos de 64. Las matrices de atencion `matmul_qkt` y `matmul_pv` dejan los pesos sin cuantizar y cuantizan solo las activaciones (INT8 simetricas y dinamicas por cabeza y token en un caso, estaticas por tensor en el otro), mientras el `lm_head` usa pesos INT8 simetricos por canal con activaciones INT8 estaticas por tensor. Embeddings, normas y KV cache permanecen en bfloat16. En total, 199 capas cuantizadas en formato LiteML 2.0. La calibracion se hizo con el 10 % de `wikitext-2-raw-v1` (split de entrenamiento) en ventanas de 1.024 tokens, usando CEVA GenAI Model Factory 0.10.0 y LiteML 30.8.0. La exportacion a ONNX QDQ por etapas requiere GenAI Model Factory 0.18.0 o superior.

## Capacidades

- Generacion de texto y conversacion multirrotacion en un solo turno, heredadas de TinyLlama-1.1B-Chat.
- Razonamiento basico y respuesta a instrucciones (SFT de TinyLlama Chat).
- Capacidad de codigo y matematicas elementales limitada por el tamano de 1,1 B de parametros del base.
- No se documentan capacidades de tool calling, function calling ni agentes; el modelo base TinyLlama no las incluye de serie y la model card no las anade.
- Capacidad multilingue no declarada en la metadata; no disponible.
- Capacidad especial de esta ficha: exportacion directa a grafos ONNX QDQ por etapas (prompt, decode y lm_head_decode) para el compilador de grafos de CEVA y para NeuPro-M.
- Carga en Hugging Face requiere el paquete LiteML y su integracion con transformers importada antes de `from_pretrained`.

## Casos de uso

- Evaluacion de la cadena de cuantizacion de CEVA: sirve como ejemplo reproducible para validar la perdida de precision de la receta W4A8-g64 (rotation + GPTQ) frente al modelo base antes de aplicarla a modelos mayores.
- Pruebas de compilacion para NeuPro-M: exportando el modelo a ONNX QDQ por etapas con `genai-export` se puede alimentar el compilador de grafos de CEVA y comprobar el flujo completo de despliegue en hardware de borde.
- Inferencia en aceleradores de borde con limitaciones estrictas de memoria: la combinacion de pesos INT4 y activaciones INT8 reduce la huella frente al checkpoint float y encaja en dispositivos con poca VRAM o memoria LPDDR.
- Chat conversacional sencillo en entornos empotrados: 2.048 tokens de contexto son suficientes para dialogos breves en asistentes de dispositivo, siempre que el usuario acepte la perdida de calidad acotada del cuantizado.
- Generacion de texto corto y clasificacion ligera en produccion: los benchmarks (arc_easy, hellaswag, piqa) muestran una degradacion inferior a 1,5 puntos, por lo que sigue siendo util para tareas de baja exigencia.
- Referencia de integracion d

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con CEVA GenAI Model Factory 0.10.0 y LiteML 30.8.0; perplejidad sobre `wikitext-2-raw-v1` test en ventanas no solapadas de 1.024 tokens; accuracies de `lm-evaluation-harness` con el numero de shots por defecto de cada tarea):

| Benchmark | Metrica | TinyLlama-1.1B-Chat-v1.0 | W4A8-g64 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 8,875 | 9,229 | +4,0 % relativo |
| arc_easy | acc_norm (%) | 54,76 | 53,41 | -1,35 puntos |
| hellaswag | acc_norm (%) | 60,46 | 59,09 | -1,37 puntos |
| piqa | acc (%) | 74,05 | 72,69 | -1,36 puntos |
| openbookqa | acc_norm (%) | 35,20 | 35,40 | +0,20 puntos |
| winogrande | acc (%) | 60,54 | 61,33 | +0,79 puntos |

Los experimentos se reprodujeron con los comandos `genai-quantize` y `genai-evaluate` incluidos en la model card; se advierte que otras versiones de las herramientas pueden dar numeros distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,5 GB, con pesos cuantizados a INT4 en la mayoria de capas, embeddings y KV cache en bfloat16. No se publica una cifra de VRAM minima; en la practica deberia ser del orden de 1-2 GB para el modelo y overhead adicional para activaciones y contexto.
- GPU recomendadas: no consta una lista oficial. Por tamano, deberia ejecutarse en GPUs de consumo (RTX 3060, RTX 4090), en GPUs de centro de datos (A100, H100) y, sobre todo, en los aceleradores NeuPro-M de CEVA para los que se disena el flujo.
- Cabe en GPU de consumo: si, dado el tamano de 1,5 GB del checkpoint y un modelo base de 1,1 B de parametros. No se especifican GPUs concretas validadas.
- Opciones de despliegue: transformers con el paquete LiteML y su integracion HF (`import liteml.ailabs_liteml.hf` antes de `from_pretrained`); exportacion a ONNX QDQ por etapas (`genai-export`) para el compilador de grafos de CEVA y despliegue en NeuPro-M. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; el tag `text-generation-inference` y `endpoints_compatible` figuran en la metadata del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64 | 1,1 B (base); 615,6 M en pesos cuantizados | 2.048 | Perplejidad wikitext-2 9,229; acc arc_easy 53,41; hellaswag 59,09; piqa 72,69 | apache-2.0 | Hugging Face, 139 descargas, 0 likes |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1 B | 2.048 | Perplejidad wikitext-2 8,875; acc arc_easy 54,76; hellaswag 60,46; piqa 74,05 | apache-2.0 | Hugging Face (modelo base) |
| Llama-3.2-1B-Instruct | 1,2-1,24 B (aprox.) | mayor que 2.048 | no disponible en la informacion proporcionada | Llama 3.2 Community License | Hugging Face |

No hay datos en la informacion proporcionada para comparar con otras alternativas de 1 B de parametros (por ejemplo, Qwen2.5-0.5B/1.5B o SmolLM2). La comparativa significativa es con el modelo base TinyLlama, ya que esta ficha es experimentalmente una cuantizacion derivada del mismo.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: +4,0 % en perplejidad y 1,3-1,4 puntos en arc_easy, hellaswag y piqa; solo openbookqa y winogrande mejoran ligeramente.
- El modelo base TinyLlama-1.1B es pequeno y propenso a alucinaciones en conocimiento factual y razonamiento complejo; la cuantizacion no corrige eso.
- Capacidad multilingue no declarada; el modelo base se entrena principalmente en ingles, por lo que no se debe esperar buen soporte de espanol u otros idiomas.
- La carga requiere el paquete LiteML y la importacion de `liteml.ailabs_liteml.hf` antes de `from_pretrained`; sin esas herramientas el checkpoint no se puede usar con transformers estandar.
- La exportacion a ONNX QDQ por etapas exige CEVA GenAI Model Factory 0.18.0 o superior; se advierte que versiones distintas de las herramientas pueden producir numeros distintos.
- La model card indica que el modelo se entrega "as is" para evaluacion en CEVA NeuPro-M, con condiciones de soporte sujetas a contacto con representante de CEVA.
- Faltan datos de idiomas, latencia, throughput y GPU validadas; cualquier despliegue en produccion deberia partir de una evaluacion propia.
- La licencia apache-2.0 heredada de TinyLlama permite uso comercial, pero conviene verificar la licencia del modelo base y las condiciones de las herramientas propietarias de CEVA (GenAI Model Factory, LiteML, NeuPro-M).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/TinyLlama-1.1B-Chat-v1.0-W4A8-g64
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Model card de TinyLlama: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/blob/main/README.md
