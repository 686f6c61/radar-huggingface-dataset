# Firworks/Muse-Glimmer-1.5-30B-W4W8-Mixed-GPTQ

## Resumen
Muse-Glimmer-1.5-30B-W4W8-Mixed-GPTQ es una cuantizacion mixta de precision (W4A16 + W8A16) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Firworks bajo licencia Apache 2.0. El modelo base es un modelo de imagen-texto-a-texto (pipeline `image-text-to-text`) con arquitectura `muse_glimmer` que combina un codificador visual (ViT de 50 capas con adaptador y proyeccion) con un decodificador de texto de 52 capas tipo transformer, y un vocabulario de 202.048 tokens.

La aportacion del modelo cuantizado es una estrategia de cuantizacion guiada por sensibilidad: las capas de auto-atencion y las 25 capas `mlp.down_proj` mas sensibles en divergencia KL se mantienen en INT8 (group_size=128), mientras que las 131 proyecciones MLP restantes se cuantizan a INT4 (group_size=32). Segun la model card, esto reduce la divergencia KL frente a un GPTQ INT4 uniforme entre un 58,4 % y un 60,0 % segun el dominio, y permite servir el modelo de texto en una sola GPU de 24 GB con 21,88 GiB de VRAM en vLLM (731,8 tok/s, 2,04x mas rapido que BF16).

Es relevante ahora porque reduce el peso del repo un 54,8 % (de 59,55 GB en BF16 a 26,89 GB), manteniendo el codificador visual, `embed_tokens`, `lm_head` y las RMSNorms en BF16, con kernels Marlin nativos en vLLM para Ampere, Ada, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer con codificador visual ViT de 50 capas y decodificador de texto de 52 capas) |
| Parametros totales | 8.727.479.296 (metadatos del Hub); modelo base de 30B segun su denominacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card evalua "Long-Context 4K", sin especificar el maximo) |
| Tipos de cuantizacion | Mixta W8A16 INT8 g128 y W4A16 INT4 g32, GPTQ secuencial full-Hessian, formato `compressed-tensors` pack-quantized, Marlin |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards, 2.268 tensores) |

## Arquitectura y entrenamiento
El modelo base combina un codificador de percepcion vision (vision_tower, vision_adapter y vision_projection) con un decodificador de texto de 52 capas y atencion con proyecciones `q_proj`, `k_proj`, `v_proj`, `self_attn.gate_proj` y `o_proj`. La cuantizacion se realizo sobre un NVIDIA A100-SXM4-80GB perfilando las 156 subunidades del decodificador de texto (52 x 3 bloques: `self_attn`, `mlp.gate_up`, `mlp.down_proj`) para medir sensibilidad KL por GB ahorrado en 4 bits. Las 52 capas de auto-atencion y 25 capas `mlp.down_proj` (L00, L03, L04, L06, L22-L24 y L34-L51) se cuantizaron a INT8 simetrico con `group_size=128`, y las 131 proyecciones MLP restantes a INT4 simetrico con `group_size=32`.

La calibracion utilizo 262.144 tokens (128 x 2.048) de una mezcla multidisciplinar disjunta: 30 % trayectorias de razonamiento y codigo generadas por Muse-Glimmer-1.5-30B en BF16, 25 % codigo de Magicoder-OSS-Instruct-75K, 20 % matematicas de NuminaMath-CoT (excluyendo GSM8K), 15 % chat multi-turno de ultrachat_200k y 10 % prosa de fineweb-edu. Se aplico GPTQ secuencial con propagacion real de error, inversas de Hessiana con Cholesky amortiguado y ordenacion por grupos de Hessiana contiguos sin `g_idx`. Las activaciones en tiempo de ejecucion permanecen en BF16. El codificador visual, `embed_tokens`, `lm_head` y las 209 RMSNorms se mantienen en BF16. Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en ingles.
- Comprension de imagen y texto (pipeline `image-text-to-text`) y respuesta a preguntas visuales, verificado en Transformers 5.27.1.
- Razonamiento de matematicas: la model card reporta 16/16 en la verificacion en vLLM.
- Generacion de codigo y resolucion de problemas de programacion (la calibracion incluye Code+Math y muestra 97,81 % top-1 frente a BF16).
- Manejo de contexto largo: evaluado en Long-Context 4K con 98,69 % top-1 frente a BF16.
- Compatibilidad con endpoints y despliegue en vLLM 0.36.0 y Transformers 5.27.1.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada con entrada multimodal: el modelo procesa imagenes junto a texto y mantiene conversaciones multi-turno; su peso de texto (21,88 GiB) cabe en una GPU de 24 GB, lo que permite despliegues asequibles.
- Generacion de codigo con entrada visual: puede recibir capturas de pantalla o diagramas y generar codigo correspondiente, gracias a que el codificador de vision se mantiene en BF16 y los pesos de texto en INT8/INT4 con precision cercana a BF16 (97,81 % top-1 en Code+Math).
- Analisis de documentos con imagenes: el decodificador de 52 capas y el ViT de 50 capas permiten responder preguntas sobre figuras, graficos y capturas en pipelines de QA.
- Razonamiento matematico sobre problemas con diagramas o figuras: la verificacion en vLLM reporta 16/16 en tareas de matematicas del modelo base.
- Despliegue en vLLM como servicio de produccion: los kernels Marlin nativos dan 731,8 tok/s (2,04x frente a BF16) con 1,04x de ratio de tokens y sin truncamientos en 4K.
- Evaluacion e investigacion en cuantizacion: el modelo sirve como caso de estudio reproducible de cuantizacion guiada por sensibilidad (KW/BF16 con reduccion de KL del 58-60 %), util para investigadores que comparan esquemas de precision mixta.
- Uso en GPUs de consumo: carga en RTX 3090 o RTX 4090 de 24 GB para servidor de texto y en GPUs Ampere/Ada/Hopper/Blackwell mediante Marlin.

## Benchmarks y rendimiento
La model card reporta la siguiente verificacion frente al checkpoint BF16 del modelo base, sobre tres conjuntos desjuntos:

| Benchmark (tokens) | GPTQ mixto W4W8 | BF16 | Diferencia | Top-1 |
|---|---|---|---|---|
| WikiText-2 (15.345) perplexity | 8,6941 | 8,5886 | +1,23 % | 94,23 % |
| Code+Math (8.184) perplexity | 2,8560 | 2,8530 | +0,10 % | 97,81 % |
| Long-Context 4K (16.380) perplexity | 1,8323 | 1,8271 | +0,28 % | 98,69 % |

Comparacion de divergencia KL frente a GPTQ uniforme W4A16 INT4 g128:

| Dominio | GPTQ mixto W4W8 | GPTQ uniforme W4A16 | Reduccion |
|---|---|---|---|
| WikiText-2 KL | 0,02015 | 0,04875 | -58,7 % |
| Code+Math KL | 0,00503 | 0,01257 | -60,0 % |
| Long-Context 4K KL | 0,00266 | 0,00639 | -58,4 % |

Rendimiento en vLLM 0.36.0: 731,8 tok/s, 2,04x frente a BF16, ratio de tokens 1,04x, sin bucles ni truncamientos en 4K, y 30/32 y 16/16 en las pruebas de verificacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: los pesos de texto ocupan 21,88 GiB en vLLM (23,05 GB en disco); el repositorio completo con el codificador visual en BF16 ocupa 26,89 GB (25,05 GiB).
- GPU recomendadas: por arquitectura Marlin, Ampere (RTX 3090/A100), Ada (RTX 4090/L40S), Hopper (H100/H200) y Blackwell (RTX 5090/B200).
- GPU de consumo: cabe el servidor de texto en una GPU de 24 GB (RTX 3090/4090); con el codificador visual incluido, se recomienda 32, 48 u 80 GB para margen de contexto.
- Opciones de despliegue: vLLM 0.36.0 con `MarlinLinearKernel` y Transformers 5.27.1; no se mencionan llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: 731,8 tok/s en vLLM 0.36.0 con 1,04x de ratio de tokens frente a BF16; la latencia no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4W8-Mixed-GPTQ | 8.727.479.296 (metadatos); base de 30B | no disponible | PPL 8,6941 / 2,8560 / 1,8323 en WikiText-2, Code+Math, Long-Context 4K | apache-2.0 | HF, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (BF16) | 30B (denominacion) | no disponible | PPL 8,5886 / 2,8530 / 1,8271 | apache-2.0 | disponible en HF |
| GPTQ uniforme W4A16 INT4 g128 | 30B (denominacion) | no disponible | KL 0,04875 / 0,01257 / 0,00639 | no disponible | referencia de la model card |

No hay mas modelos comparables descritos en la informacion disponible.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no hay capacidades multilingues confirmadas.
- La longitud maxima de contexto no esta documentada; la verificacion cubre hasta 4K tokens.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; la cuantizacion introduce una degradacion pequena pero medible (hasta +1,23 % en perplexity en WikiText-2).
- El modelo base no esta entrenado especificamente para tareas de seguridad o aplicaciones sensibles segun la informacion disponible; consultar la model card original.
- Licencia Apache 2.0 sin restricciones comerciales declaradas, pero sujeta a las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion de la comunidad.
- El peso del codificador visual en BF16 (3,84 GB) incrementa la VRAM necesaria si se despliega multimodalidad.
- Verificar la compatibilidad de vLLM 0.36.0 y Transformers 5.27.1, versiones referidas en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-W4W8-Mixed-GPTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (mencionada como "original model card")
