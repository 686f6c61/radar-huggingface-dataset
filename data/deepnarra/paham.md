# DeepNarra/Paham

## Resumen

DeepNarra Paham 1.0 es un modelo de lenguaje de generación de texto de tamano extremadamente reducido: 4.171.887 parametros (4,17M) en pesos F32, empaquetados en un unico fichero `model.safetensors` de 15,92 MB. Lo desarrolla la organizacion DeepNarra y se distribuye bajo licencia Apache 2.0. Su propuesta es ocupar el nicho de inferencia en el borde (edge), con un GGUF ternario nativo de solo 0,81 MB en formato BitNet b1.58 TQ1_0 (1,58 bits por peso) y un rendimiento declarado de 1.680,7 tokens por segundo con 9,52 ms de latencia por paso sobre una unica Tesla T4.

La arquitectura, denominada `DeepNarraPahamForCausalLM`, combina atencion hibrida (75% recurrencia Gated Linear Attention con indice de Lyapunov y 25% Dynamic Sparse Attention al estilo GLM-5 IndexShare), un router elastico de tres marchas basado en entropia de Shannon y un mecanismo de deliberacion latente continua en un espacio de fase de 768 dimensiones. El modelo se presenta como "Sovereign Sage" y forma parte de una flota de modelos de la organizacion (Paham-Experimental, Narra 1.0).

Es relevante ahora por dos motivos: por un lado, explora el limite inferior del escalado de modelos con tecnicas de cuantizacion ternaria nativa y computo elastico por token; por otro, su model card declara explicitamente una politica de "Zero Fake Scores", de modo que no publica resultados de benchmarks academicos y solo reporta mediciones verificables de repositorio y hardware. El checkpoint subido corresponde a una release compacta de borde, mientras que `config.json` referencia un manifiesto de familia objetivo de 758,8M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepNarraPahamForCausalLM`: transformer hibrido con router elastico de entropia (3 marchas), atencion hibrida GLA/DSA y deliberacion latente continua |
| Parametros totales | 4.171.887 (4,17M) en F32; manifiesto de familia en `config.json`: 758,8M |
| Parametros activos | Computo elastico por token: ~1,2M (marcha 1), ~2,5M (marcha 2), 4,17M (marcha 3) |
| Longitud de contexto | no disponible (la ficha de la flota menciona 512 en el modelo experimental; no se especifica para este checkpoint) |
| Tipos de cuantizacion | GGUF ternario nativo BitNet b1.58 TQ1_0 (1,58 bits por peso); pesos base en F32 |
| Idiomas soportados | en, multilingual (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (60 tensores F32), GGUF (TQ1_0), tokenizer.json, tokenizer_config.json, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo usa una arquitectura hibrida de atencion con estado constante: el 75% de las capas emplea Gated Linear Attention con recurrencia indexada por Lyapunov (estado compacto de 6,0 B por recurrencia), y el 25% restante usa Dynamic Sparse Attention con comparticion de indices al estilo GLM-5. Sobre esa base se anade un router de tres marchas guiado por la entropia de Shannon de la distribucion de salida: por debajo de 0,8 se activa la marcha 1 (reflejo, sin bucles latentes pesados), entre 0,8 y 2,0 la marcha 2 (memoria recurrente GLA), y a partir de 2,0 la marcha 3, que activa la deliberacion latente continua en un espacio de fase simpléctico de 768 dimensiones (estilo Coconut). El modelo incorpora ademas decodificacion especulativa con prediccion multi-token latente (k=4) y Prompt Lookup Decoding (k=50).

Los datos de entrenamiento declarados son los datasets publicos HuggingFaceFW/fineweb-edu, CohereForAI/aya_collection y m-a-p/CodeFeedback-Filtered-Instruction. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La innovacion destacable en el plano de adaptacion es el mecanismo "Awake Continuum": los pesos ternarios base permanecen congelados y el conocimiento nuevo se absorbe mediante adaptadores sidecar de bajo rango (estilo QLoRA) intercambiables en caliente, inicializados con `B = 0` y deriva nula (`Δ = 0.0e+00`), lo que permite actualizaciones sin tiempo de inactividad.

## Capacidades

- Generacion de texto autoregresiva en ingles y soporte multilingue declarado (sin listado de idiomas).
- Razonamiento con profundidad adaptativa: el router de entropia decide entre respuesta refleja, recurrencia GLA o deliberacion latente completa segun la complejidad estimada del token.
- Generacion de codigo e instrucciones, segun la inclusion de CodeFeedback-Filtered-Instruction en el entrenamiento.
- Computo elastico por token, con tres niveles de parametros activos (~1,2M, ~2,5M, 4,17M).
- Decodificacion especulativa integrada (MTP k=4 y PLD k=50) para reducir latencia.
- Adaptacion en caliente mediante sidecars GGUF-QLoRA sin reentrenar los pesos base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en este checkpoint (el modelo experimental de la organizacion si anuncia vision y audio).
- No se documenta modo thinking con etiquetas think en este checkpoint.

## Casos de uso

- Clasificacion y enrutado de texto en el dispositivo: con 0,81 MB en TQ1_0, el modelo cabe en microcontroladores y navegadores; puede etiquetar intenciones o categorias en local sin llamada a servidor, usando la marcha 1 para decisiones reflejas.
- Autocompletado de baja latencia en editores: los 9,52 ms por paso medidos en T4 y los 1.680,7 tok/s permiten sugerencias inline en tiempo real dentro de un IDE o editor de texto, con la marcha 1 evitando el coste de la deliberacion latente.
- Filtrado y moderacion en el borde: desplegado en un gateway o CDN, puede puntuar y filtrar contenido antes de que llegue a un modelo mayor, reduciendo coste de inferencia en la nube.
- Prototipado e investigacion de arquitecturas hibridas: sirve como banco de pruebas reproducible de routers por entropia, GLA/DSA y decodificacion especulativa con un footprint de 15,92 MB, facil de inspeccionar tensor a tensor.
- Aprendizaje continuo en produccion: los sidecars QLoRA intercambiables en caliente permiten incorporar conocimiento verificado (por ejemplo, vocabulario de dominio) sin redistribuir los pesos base ni detener el servicio.
- Demos educativas y embebidos: al caber en un GGUF de menos de 1 MB, es viable en entornos con restricciones severas de memoria (Raspberry Pi, WASM, contenedores minimos) para ejemplos de generacion de texto y ensenanza de tecnicas de cuantizacion ternaria.
- Generacion asistida en pipelines de datos: puede preetiquetar o resumir grandes volumenes de texto a muy bajo coste por token antes de un refinamiento con un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos en la informacion disponible. La model card declara explicitamente que MMLU, GSM8K, HumanEval y VQAv2 no se han ejecutado sobre este checkpoint y que solo se publican mediciones verificables de repositorio y hardware.

| Metrica | Valor declarado |
|---|---|
| Throughput de inferencia | 1.680,7 tok/s |
| Latencia por paso | 9,52 ms |
| Hardware de medicion | 1x Tesla T4 |
| Parametros en safetensors | 4.171.887 (F32) |
| Tamano de `model.safetensors` | 15,92 MB |
| Tamano de `model-TQ1_0.gguf` | 0,81 MB (1,58 bits/peso) |
| Tamano de `tokenizer.json` | 3,39 MB |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint F32 ocupa 15,92 MB de pesos; el GGUF TQ1_0 ocupa 0,81 MB. Cabe con holgura en cualquier GPU consumer, e incluso en CPU o en memoria unificada de dispositivos embebidos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; la medicion oficial se hizo en una Tesla T4. Tambien viable en A100, H100, RTX 4090 y GPUs integradas.
- Cabe en GPU consumer: si, en todas las gamas actuales (RTX 30xx/40xx, GTX 16xx, integradas con suficiente memoria compartida).
- Opciones de despliegue: Ollama (con el `Modelfile` incluido y el GGUF TQ1_0), llama.cpp para el GGUF, y carga directa con `transformers`/`safetensors` para inspeccion o fine-tuning. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 9,52 ms por paso y 1.680,7 tok/s sobre Tesla T4, segun medicion declarada por el autor; no hay mediciones independientes.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion proporcionada: el nicho de modelos de ~4M de parametros con atencion hibrida y cuantizacion ternaria nativa no tiene referencias publicas en la documentacion disponible. Se incluye como referencia interna de la propia organizacion.

| Modelo | Parametros | Contexto | Throughput declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepNarra Paham 1.0 | 4,17M (F32) / 0,81 MB TQ1_0 | no disponible | 1.680,7 tok/s (T4) | Apache 2.0 | Hugging Face |
| DeepNarra Narra 1.0 | 28,52M (F32) / 5,85 MB TQ1_0 | 131.072 (128K) | 325,2 tok/s (T4) | no disponible en la informacion | Hugging Face |
| DeepNarra Paham-Experimental | 3,63 GB base + 75,11M overlay | 512 (ampliable a 2048 en etapa 4) | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Ausencia total de benchmarks academicos: no hay evidencia publica de calidad en MMLU, GSM8K, HumanEval ni tareas multilingues; la idoneidad para produccion no esta validada de forma independiente.
- Discrepancia entre `config.json` (manifiesto de familia de 758,8M) y los pesos subidos (4,17M): conviene verificar que el checkpoint cargado es el esperado antes de desplegar.
- Con 4,17M de parametros, la capacidad de conocimiento factual y de razonamiento complejo es estructuralmente muy limitada; el riesgo de alucinacion en preguntas abiertas es alto.
- Idiomas: solo se declara "en" y "multilingual" sin listado; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- El rendimiento declarado (1.680,7 tok/s) corresponde a una medicion del propio autor en T4 y no ha sido replicado de forma independiente; puede no ser representativo en otros hardware o configuraciones.
- Soporte de tool calling, agentes y modo thinking no documentado en este checkpoint; no asumir su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion de sesgos y de robustez hace recomendable una evaluacion propia antes de exponerlo a usuarios finales.
- El ecosistema de despliegue esta centrado en Ollama y llama.cpp; no hay soporte documentado para vLLM o TGI, lo que limita el escalado en servidores de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Paham
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Modelo experimental de la flota: https://huggingface.co/DeepNarra/Paham-Experimental
- Modelo Narra 1.0: https://huggingface.co/DeepNarra/Narra
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya Collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
