# Inferact/GLM-5.4-INT8

## Resumen

GLM-5.4-INT8 es una version cuantizada a 8 bits (W8A8) del modelo GLM-5.4 de zai-org, publicada por Inferact. Emplea cuantizacion simetrica INT8 con escalas por canal de salida para los pesos y activaciones dinamicas por token, empaquetada en formato `compressed-tensors` y distribuida en 142 shards de safetensors que ocupan 705,55 GiB. El checkpoint original contiene 753.985.860.610 parametros.

El modelo es un transformer de arquitectura MoE con un backbone `GlmLoopForConditionalGeneration` de 78 capas fisicas, de las cuales 28 se reutilizan dos veces, lo que da 106 pasos de ejecucion por token (26 + 2 x 28 + 24). Cada capa MoE tiene 256 expertos enrutados y el checkpoint incluye un codificador de vision, con un limite de contexto declarado de 1.048.576 tokens. La model card documenta 59.044 proyecciones cuantizadas.

La relevancia de esta publicacion reside en que demuestra un despliegue funcional del modelo en un nodo de 16 aceleradores Zhenwu 810E (96 GiB cada uno) mediante vLLM-SAIL con paralelismo tensorial TP16 y prediccion multi-token (MTP2), con resultados de precision reportados en GSM8K (97,95 %) y C-Eval (93,68-94,06 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone `GlmLoopForConditionalGeneration` (78 capas fisicas, 28 reutilizadas dos veces, 106 pasos por token); 256 expertos enrutados por capa MoE; incluye codificador de vision |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (limite declarado) |
| Tipos de cuantizacion | INT8 W8A8: pesos simetricos INT8 con escala por canal de salida (tensor FP32 de forma `[N, 1]`) y activaciones dinamicas por token; 59.044 proyecciones cuantizadas (58.368 de expertos enrutados y 676 densas de MLP, atencion MLA, indexador disperso y expertos compartidos) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`compressed-tensors`), 142 shards, 705,55 GiB; tamano del repo 757,6 GB |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 emplea una arquitectura de mezcla de expertos con atencion MLA (multi-head latent attention) e indexador disperso, mas un codificador de vision para entradas image-text-to-text. La variante `GlmLoop` reutiliza 28 de las 78 capas fisicas en dos pasadas, alcanzando 106 pasos de ejecucion por token. Una capa NextN independiente proporciona los dos pasos de borrador en la decodificacion especulativa MTP2, compartiendo el indice disperso entre ambas iteraciones. El checkpoint declara 59.044 proyecciones cuantizadas a INT8, con escalas calculadas como `max(absmax / 127, eps_fp32)` por canal de salida.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La cuantizacion se aplica sobre el checkpoint original de zai-org/GLM-5.4 y no modifica la arquitectura, solo la representacion numerica de los pesos.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Razonamiento con modo de pensamiento: la model card menciona etiquetas think y un parser de razonamiento `glm45` en vLLM.
- Tool calling y function calling: soporte mediante `--tool-call-parser glm47` y `--enable-auto-tool-choice`; la model card indica que una ejecucion de referencia paso una llamada a herramienta y una peticion de seguimiento con el resultado.
- Capacidad multimodal image-text-to-text gracias al codificador de vision incluido en el checkpoint (la evaluacion en vLLM-SAIL cubre solo entradas de texto).
- Contexto largo: limite declarado de 1.048.576 tokens; la configuracion de prefill paso las cuatro pruebas de recuperacion de passkey.
- Decodificacion especulativa MTP2 con dos tokens de borrador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens y a la plantilla de chat conversacional, manteniendo coherencia en sesiones largas sin truncar contexto.
- Agentes con uso de herramientas: el soporte de tool calling (`glm47`) y de razonamiento en varios pasos permite construir agentes que encadenen busquedas, llamadas a API y verificacion de resultados; la model card confirma que pasa una llamada a herramienta con seguimiento.
- Analisis de documentos largos y recuperacion de informacion: con 1M de tokens de contexto y pruebas de passkey superadas, es adecuado para resumir o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Razonamiento matematico y resolucion de problemas: los resultados de GSM8K (97,95 % en 4-shot) lo hacen util para tutoria automatica, generacion de problemas resueltos o validacion de calculos en pipelines educativos.
- Evaluacion y generacion en chino e ingles tecnico: los resultados de C-Eval (93,68-94,06 % en 52 asignaturas) indican buen rendimiento en tareas academicas en chino, util para sistemas de evaluacion o generacion de contenido tecnico.
- Procesamiento de imagenes con texto asociado: al incluir codificador de vision, sirve para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes en un flujo conversacional.
- Despliegue en infraestructura de gran escala: la receta TP16 sobre 16 PPU Zhenwu 810E con vLLM-SAIL permite servir el modelo en un solo nodo para cargas de inferencia de alta concurrencia (`--max-num-seqs 64`).

## Benchmarks y rendimiento

| Configuracion | Transformers | GSM8K (4-shot) | C-Eval (0-shot, 52 asignaturas) |
|---|---|---|---|
| TP16, MTP2, ejecucion de referencia | 5.27.0 | 97,95 % (1.292/1.319) | 93,68 % (1.261/1.346) |
| TP16, MTP2, repeticion empaquetada | 5.19.0 | 97,95 % (1.292/1.319) | 94,06 % (1.266/1.346) |

Metodologia reportada: EvalScope 1.13.0 (adapter v1.1), conjunto de test completo de GSM8K (4-shot) y conjunto de validacion de C-Eval (0-shot, 52 asignaturas), batch size 64, orden fijo de ejemplos y opciones, semilla 42, temperatura 1.0, top-p 0.95 y una muestra por pregunta. El scorer elimino el razonamiento mediante etiquetas think. En la ejecucion completa de C-Eval hubo una respuesta vacia al alcanzar el limite de 32.768 tokens de salida, contada como incorrecta. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint INT8 ocupa 705,55 GiB en disco; en la configuracion de referencia se reparte en TP16 sobre 16 PPU Zhenwu 810E de 96 GiB cada una (1.536 GiB agregados), con limite de utilizacion de memoria de 0.90 en decode y 0.95 en prefill.
- GPU recomendadas: la model card solo documenta el entorno Zhenwu 810E (PPU, 96 GiB, driver `2.3.0-ra4c3a`) con 16 dispositivos en un nodo. No hay datos sobre A100, H100 ni otras GPU.
- GPU de consumo: no cabe en GPU consumer; el volumen de pesos (705,55 GiB) excede cualquier tarjeta individual.
- Opciones de despliegue: vLLM-SAIL (build GLM Loop de vLLM 0.36.0rc1, commit de referencia `092138c`) con SAIL SDK 2.2.2, Transformers 5.27.0 y meteorjson 3.13.0. No se documentan llama.cpp, Ollama ni TGI.
- Configuracion de servidor: TP16, `--max-model-len auto`, `--dtype bfloat16`, `--kv-cache-dtype bfloat16`, `--max-num-batched-tokens 4096`, `--max-num-seqs 64`, modo de grafo `FULL_AND_PIECEWISE`, MQA disperso forzado (`sparse_mla_force_mqa: true`), sin ShardQ ni prefix caching. En decode se activa MTP2; en prefill se desactiva.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferact/GLM-5.4-INT8 | 753.985.860.610 | 1.048.576 tokens | INT8 W8A8 (`compressed-tensors`) | no disponible | Hugging Face, 142 shards safetensors |
| zai-org/GLM-5.4 | no disponible | no disponible | pesos originales (precision no especificada) | no disponible | Hugging Face (modelo base referenciado) |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (mismo tamano o misma tarea) para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de gran escala, existe riesgo en tareas factuales sin verificacion externa.
- Limitaciones de contexto e idioma: el limite de contexto declarado es de 1.048.576 tokens, pero la evaluacion en vLLM-SAIL solo cubre entradas de texto; el rendimiento multimodal no esta verificado en la model card. Los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; debe consultarse antes de cualquier uso comercial.
- Requisitos de despliegue muy especificos: la receta documentada depende de hardware Zhenwu 810E, SAIL SDK 2.2.2 y un build concreto de vLLM-SAIL; no hay garantia de funcionamiento en stacks estandar como vLLM upstream, TGI o llama.cpp.
- Caveats de produccion: se recomienda ejecutar un solo servidor a la vez, mantener juntos tokenizer, plantilla de chat, indice y pesos MTP, y verificar `max_model_len` frente a la entrada y salida solicitadas. En prefill sin MTP se observo una respuesta vacia al alcanzar el limite de 32.768 tokens de salida en C-Eval.
- La cuantizacion W8A8 puede introducir degradacion de precision frente al modelo base; no se proporcionan comparativas directas contra el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/GLM-5.4-INT8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
