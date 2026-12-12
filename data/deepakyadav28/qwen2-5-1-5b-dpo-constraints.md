# Deepakyadav28/qwen2.5-1.5b-dpo-constraints

## Resumen

Este repositorio contiene un ajuste fino por DPO (Direct Preference Optimization) sobre Qwen/Qwen2.5-1.5B-Instruct, orientado especificamente al seguimiento de instrucciones verificables: recuentos exactos de palabras y frases, numero de vinetas, frecuencia de palabras clave, palabras prohibidas, prefijos y sufijos obligatorios, texto solo en mayusculas, ausencia de comas, salida solo en JSON o frases entrecomilladas. Lo desarrolla el usuario Deepakyadav28 y se distribuye con licencia Apache 2.0.

El modelo base es un transformer decoder-only de 1.500 millones de parametros de la familia Qwen2.5, con una longitud de contexto nativa de 32.768 tokens (heredada del modelo base; el autor recomienda servir con `--max-model-len 2048`). El ajuste se realiza con QLoRA en 4 bits NF4, LoRA r=16 y alpha=32 sobre todas las capas lineales, con DPO beta=0.1 durante 126 pasos y 17,3 minutos de entrenamiento en una unica RTX 4060 Laptop de 8 GB, con un pico de VRAM de 2,39 GB.

Su relevancia es acotada pero concreta: es un experimento reproducible y bien documentado sobre si el DPO puede mejorar el cumplimiento de restricciones de formato medibles con IFEval. El autor publica resultados con test de McNemar pareado (+6,84 puntos en IFEval prompt-strict, p=0,0006) y, de forma poco habitual, documenta tambien los fallos: el GRPO no aporto ganancia y el formato matematico empeoro. El repositorio incluye pesos fusionados en bf16, un GGUF Q4_K_M y un checkpoint AWQ W4A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste PEFT/QLoRA con DPO |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el autor recomienda servir a 2.048 |
| Tipos de cuantizacion | bf16 (pesos fusionados), AWQ W4A16 (compressed-tensors), GGUF Q4_K_M; entrenamiento en 4-bit NF4 |
| Idiomas soportados | Ingles (declarado `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT y pesos fusionados bf16), GGUF, AWQ |
| Tamano del repositorio | 5,2 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | databricks/databricks-dolly-15k (CC-BY-SA 3.0) + plantillas sinteticas |
| Libreria | peft (TRL 1.19 + PEFT 0.22) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por causalidad estandar, sin mecanismos hibridos ni mezcla de expertos. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 en todas las capas lineales, entrenado en 4 bits NF4 con optimizador paged AdamW de 8 bits, learning rate 5e-5 con scheduler coseno, 2 epocas, batch efectivo 16 y longitud maxima de 1024 tokens. El objetivo es DPO con beta=0.1 sobre 1.003 pares de preferencia construidos a partir de 2.400 prompts (semilla 42): el 70% derivados de instrucciones de Dolly-15k y el 30% de plantillas sinteticas sobre una lista fija de temas, con 12 familias de restricciones (una restriccion en el 69% de los casos, dos en el 31%).

La innovacion metodologica esta en la construccion de los pares: la respuesta elegida es una respuesta greedy que supera todas las restricciones segun un verificador deterministico, y la rechazada es, cuando existe (25,1% de los casos), un fallo real muestreado del modelo; en el resto (74,9%) se genera una violacion controlada minima de la misma respuesta. Elegidas y rechazadas estan emparejadas en longitud (73,2 frente a 73,7 palabras) para evitar que el modelo aprenda a ser mas o menos verboso. El conjunto se desconta minuciosamente contra los 541 prompts de IFEval y las 1.319 preguntas de test de GSM8K (coincidencia exacta normalizada y Jaccard de 5-gramas >= 0,6), con 0 eliminaciones y similitud maxima de 0,103. Se intento tambien un entrenamiento con GRPO y recompensa de verificador (4 generaciones, limite de 512 tokens, 60 pasos) que no produjo ganancia medible y costo aproximadamente 1 punto de IFEval; el autor lo documenta en lugar de ocultarlo.

## Capacidades

- Generacion de texto conversacional con plantilla de chat, en ingles.
- Seguimiento de instrucciones verificables de formato: recuento de palabras, frases, vinetas y elementos de lista.
- Control de frecuencia de palabras clave, listas de palabras prohibidas y prefijos o sufijos obligatorios.
- Restricciones de estilo: texto solo en mayusculas, ausencia de comas, salida exclusivamente en JSON, frases entrecomilladas.
- Razonamiento aritmetico basico heredado del modelo base (GSM8K flexible 0,6065), aunque con formato de respuesta degradado.
- No se documenta soporte de tool calling ni de function calling en la model card.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think); el modelo base Qwen2.5-1.5B-Instruct no incluye esas capacidades.
- Capacidad multilingue limitada al ingles segun la declaracion del autor.

## Casos de uso

- Validacion de formatos en pipelines de datos: el modelo puede generar respuestas que cumplen restricciones de longitud y estructura antes de pasar por un verificador, util para poblar datasets sinteticos con formato controlado.
- Generacion de resumenes con limite estricto de palabras o frases: adecuado para interfaces donde el espacio es fijo (tarjetas, snippets, meta descripciones), aunque conviene validar el recuento con un contador externo por la limitacion documentada en recuentos exactos.
- Produccion de JSON en entornos de extraccion: con la restriccion JSON-only del entrenamiento, sirve como generador de salida estructurada en tareas simples, siempre acompanado de un parser tolerante.
- Filtrado y generacion de contenido con palabras prohibidas: util para plantillas de marketing o comunicacion interna donde ciertos terminos no deben aparecer.
- Prototipado en hardware de consumo: con el GGUF Q4_K_M (987 MB) corre en CPU o en GPUs integradas, lo que permite experimentar con seguimiento de instrucciones en un portatil sin GPU dedicada.
- Servicio de bajo coste con vLLM y AWQ: el checkpoint AWQ W4A16 (1,15 GB) ofrece aproximadamente el doble de throughput que bf16 en todos los niveles de concurrencia probados, adecuado para endpoints con muchas peticiones cortas.
- Evaluacion de metodologias de alineacion: como caso reproducible de DPO con verificador deterministico, sirve de referencia para investigadores que quieran replicar el pipeline con otros modelos base.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness, decodificacion greedy, plantilla de chat y semilla 42:

| Modelo | IFEval prompt strict | IFEval prompt loose | IFEval inst strict | IFEval inst loose | GSM8K flexible | GSM8K strict |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 0,3993 | 0,4473 | 0,5000 | 0,5468 | 0,5754 | 0,3563 |
| Este modelo (DPO) | 0,4677 | 0,5416 | 0,5671 | 0,6271 | 0,6065 | 0,2843 |
| Intento con GRPO (no publicado) | 0,4584 | 0,5305 | 0,5552 | 0,6151 | 0,5982 | 0,2926 |

Test de McNemar exacto pareado sobre los mismos 541 prompts: DPO frente a base +6,84 puntos, 75 ganadas y 38 perdidas, p=0,0006. En GSM8K flexible la mejora es de +3,11 puntos (p=0,023). La longitud media de respuesta en IFEval bajo de 257 a 244 tokens, por lo que la ganancia no se explica por verbosidad. La cuantizacion AWQ cuesta 1,66 puntos de IFEval prompt-strict frente a fp16 (0,4658 a 0,4492, medido en el mismo backend vLLM).

Throughput medido en una RTX 4060 Laptop de 8 GB con 128 tokens de salida: vLLM bf16 a 67, 254 y 946 tok/s en concurrencia 1, 4 y 16; AWQ a 134, 512 y 1.819 tok/s en los mismos niveles; un bucle `generate` estandar de Hugging Face rinde 37 tok/s.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, mas cache KV; con contexto de 2.048 tokens cabe holgadamente en 8 GB.
- VRAM con AWQ W4A16: aproximadamente 1,15 GB de pesos, lo que permite servir en GPUs de 4-6 GB.
- GGUF Q4_K_M: 987 MB (941 MiB), ejecutable en CPU sin GPU.
- GPUs recomendadas: RTX 4060 Laptop, RTX 3060, RTX 4090, A100 y H100 para mayor concurrencia; el entrenamiento se completo en una RTX 4060 Laptop de 8 GB con un pico de 2,39 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para bf16 y en torno a 4 GB para AWQ.
- Opciones de despliegue: vLLM (`vllm serve <repo>/dpo_merged --max-model-len 2048` o `dpo_awq`), llama.cpp con `llama-completion`, y por extension de formato, Ollama y TGI.
- Latencia y throughput: los valores medidos arriba en una RTX 4060 Laptop; el autor no publica latencias en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval prompt strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DPO) | 1,5B | 32.768 (recomendado 2.048) | 0,4677 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | 0,3993 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct + GRPO (no publicado) | 1,5B | 32.768 | 0,4584 | Apache 2.0 | No distribuido |
| Qwen2.5-3B-Instruct | 3B | 32.768 | no disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparativa directa solo es posible frente al modelo base y al intento con GRPO, ambos medidos por el mismo autor con el mismo harness y semilla. No se dispone de resultados de IFEval de otros modelos de 1,5B en la informacion proporcionada, por lo que no se pueden establecer comparaciones con Llama 3.2 1B, Gemma 2 2B o Phi-3.5-mini sin datos verificados.

## Limitaciones y advertencias

- Los recuentos exactos no son fiables: el modelo falla con frecuencia por una palabra, frase o vineta. En 50 prompts retenidos de la distribucion de entrenamiento pasa 18 de 50 restricciones, frente a 19 de 50 del modelo base, por lo que la ganancia en IFEval no se transfiere claramente a esa muestra con n=50.
- El formato matematico se degrada: GSM8K strict-match cae de 0,3563 a 0,2843 porque el modelo deja de emitir `#### <numero>` y la proporcion de respuestas no parseables sube del 44,7% al 60,3%. Debe combinarse con un extractor de respuestas robusto, no con una regex estricta.
- Las recompensas superficiales se pueden burlar: algunas respuestas que pasan el verificador cumplen la restriccion de longitud o de frase final siendo vacias o rellenas. El verificador comprueba forma, no utilidad.
- No se realizo ajuste de seguridad; el modelo reproduce los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Solo ingles y formato de chat; no hay soporte declarado de otros idiomas.
- El conjunto de prompts derivado de Dolly-15k no se redistribuye, solo el script generador (`scripts/build_prompts.py` con semilla 42), lo que limita la reproducibilidad exacta sin ejecutar dicho script.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados por terceros.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de origen Dolly-15k es CC-BY-SA 3.0, lo que conviene revisar si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deepakyadav28/qwen2.5-1.5b-dpo-constraints
- Repositorio del proyecto con codigo, logs y curvas: https://github.com/deepak282886/qwen-constraint-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Paper de DPO: no disponible en la informacion proporcionada
- Paper de Qwen2.5: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
