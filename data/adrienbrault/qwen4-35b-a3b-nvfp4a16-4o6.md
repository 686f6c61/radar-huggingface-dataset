# AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6

## Resumen

Qwen4-35B-A3B-NVFP4A16-4o6 es una cuantizacion de solo pesos (weight-only) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por AdrienBrault. Emplea la receta Four-Over-Six NVFP4 descrita en el paper arXiv:2512.02010, una tecnica de cuantizacion data-free: cada byte cuantizado es una funcion determinista de los pesos BF16 originales, sin datos de calibracion. El checkpoint se puede reproducir byte a byte con la receta incluida en el repositorio (licencia MIT).

El modelo base es un transformer MoE (mezcla de expertos) con capacidades de imagen-a-texto, etiquetado como `qwen4_moe` y con pipeline `image-text-to-text`. La cuantizacion reduce el peso en disco de 113,6 GB (BF16) a 46,9 GB, y el peso colocado en VRAM a unos 26,4 GB, lo que permite servirlo en una unica GPU de 32 GB como la RTX 5090. La tabla de n-gramas PLE (20B parametros) se mantiene en FP8 E4M3 en RAM del host (20,5 GB), no en VRAM.

La relevancia de esta ficha es practica: demuestra que es posible servir un MoE multimodal de gran tamano en hardware consumer manteniendo una fidelidad alta respecto al BF16 (KL forward media de 0,0171 nats en corpus congelado, con un 94,9 % de acuerdo top-1). Esta pensado para despliegue con vLLM y para escenarios donde el presupuesto de VRAM es el factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B; no se detalla en la informacion) |
| Longitud de contexto | no disponible (se evalua a 16K y 64K, pero no se declara el maximo) |
| Tipos de cuantizacion | NVFP4 W4A16 (4/6, grupo 16) para expertos enrutados; BF16 para densas, atencion, GDN, vision y MTP; FP8 E4M3 para tabla n-gram PLE; opcion FP8 en capas 15-24 en variante hermana |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora modulos de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta ficha no documenta el entrenamiento del modelo base: no se dispone de numero de tokens, composicion del dataset ni detalles de RLHF/DPO en la informacion proporcionada. La model card se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica principal es la cuantizacion Four-Over-Six NVFP4: una asignacion de 4 bits por peso con grupo de 16 y escalas deterministas derivadas de los pesos BF16, sin calibracion. Los expertos enrutados (40 x 256) se cuantizan a NVFP4 (18,1 GB), mientras que las capas densas, de atencion, GDN, vision y MTP se mantienen en BF16 exacto (8,3 GB). La tabla n-gram PLE se guarda en FP8 E4M3 con escala por tensor y reside en RAM del host; segun el autor, el coste de esta aproximacion es inferior a 0,001 nats. El checkpoint incluye 93.547 tensores y una receta reproducible con licencia MIT.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo de pensamiento (etiquetas think) segun los corpus de evaluacion chat-think, code-think, math-think y tool-think.
- Generacion de codigo y matematicas, evaluadas de forma especifica en las pruebas de divergencia KL por categoria.
- Vision: pipeline image-text-to-text, con modulos de vision conservados en BF16.
- Tool calling / function calling, con corpus de evaluacion dedicado (tool y tool-think).
- Razonamiento multi-paso y agentes, apoyado por la cabeza MTP para decodificacion especulativa.
- Decodificacion especulativa MTP: 80,3 % de aceptacion y 3,41 de 4 tokens medios por paso con 3 tokens draft.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware consumer: servir un MoE multimodal de 56,8B parametros en una unica RTX 5090 de 32 GB, ya que los pesos en VRAM ocupan unos 26,4 GB y la tabla n-gram PLE (20,5 GB) queda en RAM del host.
- Asistente multimodal en produccion: al conservar los modulos de vision en BF16 y el pipeline image-text-to-text, se puede usar para responder preguntas sobre imagenes con fidelidad cercana al modelo original.
- Generacion de codigo asistida: los corpus de evaluacion muestran una KL baja en codigo (0,0230 en muestreo BF16) y en code-think (0,0354), lo que lo hace adecuado para autocompletado y generacion en pipelines de desarrollo.
- Razonamiento matematico: la KL en math (0,0121) y math-think (0,0148) es de las mas bajas por categoria, por lo que es una opcion solida para resolver problemas paso a paso con modo de pensamiento.
- Agentes con tool calling: la KL en tool (0,0170) y tool-think (0,0180) indica que la cuantizacion preserva bien el comportamiento de llamada a funciones, util para orquestadores de agentes.
- Servicio con contexto largo: se ha evaluado a 16K y 64K con cache KV NVFP4, con una KL de 0,0258 en profundidad, lo que permite atender conversaciones o documentos extensos sin degradacion severa.
- Inferencia de alto rendimiento con vLLM: integracion directa con `vllm/vllm-openai:qwen4`, TP2 en 2x RTX 5090 con unos 13,2 GB por GPU, y decodificacion especulativa MTP activable.

## Benchmarks y rendimiento

Divergencia KL forward media frente a Qwen/Qwen4-35B-A3B BF16 (nats, menor es mejor), con acuerdo top-1 entre parentesis. Ejecutado en `vllm/vllm-openai:qwen4`, TP2 en 2x RTX 5090, cache KV BF16.

| Checkpoint | Expertos | GPU GB | KL congelada | KL muestreada |
|---|---|--:|--:|--:|
| primitive-ai mixed | W4A16 + 20x FP8 | 33,5 | 0,0153 (96,4 %) | 0,0310 (95,7 %) |
| AdrienBrault 4o6-FP8-15-24 | W4A16 + 10x FP8 | 29,9 | 0,0158 (95,3 %) | 0,0341 (95,3 %) |
| **Este checkpoint (4o6)** | **W4A16 (4/6)** | **26,4** | **0,0171 (94,9 %)** | **0,0408 (94,9 %)** |
| philbert440 | W4A16 | 26,4 | 0,0175 (95,6 %) | 0,0427 (94,9 %) |
| primitive-ai NVFP4A16 | W4A16 (min-max) | 26,4 | 0,0197 (95,6 %) | 0,0443 (94,7 %) |
| ProCreations | W4A4 nativo | 26,4 | 0,0273 (94,2 %) | 0,0624 (93,6 %) |
| RadixArk | W4A4 nativo | 26,4 | 0,0265 (94,6 %) | 0,0653 (93,6 %) |
| Enntity 1 | W4A4 + MXFP8 | 25,0 | 0,0955 (89,8 %) | 0,2028 (88,4 %) |

1. Construido para SparkQwen/Atlas en GB10; en vLLM estandar 10.159 de 10.240 expertos tienen escalas globales gate/up desalineadas, por lo que la fila refleja compatibilidad con vLLM estandar mas que la calidad nativa en Atlas.

Cache KV NVFP4 y profundidad de contexto (16K/64K):

| Configuracion (KV NVFP4) | KL congelada | KL muestreada | KL 16K/64K |
|---|--:|--:|--:|
| Ancla all-FP8 (no publicada, parcheada) | 0,0114 (96,3 %) | 0,0281 (95,8 %) | 0,0164 (95,6 %) |
| AdrienBrault 4o6 + FP8 capas 15-24 | 0,0178 (94,8 %) | 0,0376 (95,0 %) | 0,0231 (94,9 %) |
| **Este checkpoint (stack parcheado)** | **0,0202 (94,1 %)** | **0,0455 (94,6 %)** | **0,0258 (94,6 %)** |
| **Este checkpoint (vLLM estandar + MTP)** | **0,0208 (94,1 %)** | **0,0471 (94,6 %)** | — |
| primitive-ai NVFP4A16 (min-max, parcheado) | 0,0205 (95,5 %) | 0,0475 (94,6 %) | 0,0270 (94,3 %) |

Desglose por categoria (corpus congelado, stack parcheado): codigo 0,0094, estructurado 0,0133, matematicas 0,0223, prosa 0,0467. Sondas de comportamiento: gate estricto 86/86, respuestas conocidas 72/72, conteo largo de 12 items 12/12.

## Requisitos de hardware

- VRAM estimada: unos 26,4 GB de pesos en GPU; con TP2, unos 13,2 GB por GPU. La cache KV anade consumo adicional segun contexto; con NVFP4 KV la penalizacion es de unos 0,005 nats.
- RAM del host: 20,5 GB fijados en DRAM por vLLM para la tabla n-gram PLE en FP8 (frente a 41,0 GB en BF16).
- GPU recomendadas: una RTX 5090 de 32 GB es suficiente para los pesos; 2x RTX 5090 en TP2 es la configuracion de referencia de los benchmarks. Para mayor fidelidad se puede usar la variante FP8-15-24 en 2 GPUs o en 48 GB o mas de VRAM.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB). No se documenta su ajuste en GPUs de 24 GB.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), con soporte de compressed-tensors, NVFP4 KV y decodificacion especulativa MTP.
- Latencia y throughput: no disponibles de forma absoluta; se documenta una aceptacion MTP del 80,3 % con 3,41 de 4 tokens medios por paso con 3 tokens draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato expertos | GPU GB | KL muestreada | Licencia |
|---|---|--:|---|--:|--:|---|
| Este checkpoint (4o6) | 56,8B | no disponible | W4A16 (4/6) | 26,4 | 0,0408 | apache-2.0 |
| AdrienBrault 4o6-FP8-15-24 | 56,8B | no disponible | W4A16 + 10x FP8 | 29,9 | 0,0341 | apache-2.0 |
| primitive-ai mixed | 56,8B | no disponible | W4A16 + 20x FP8 | 33,5 | 0,0310 | no disponible |
| philbert440 NVFP4A16 | 56,8B | no disponible | W4A16 | 26,4 | 0,0427 | no disponible |
| primitive-ai NVFP4A16 | 56,8B | no disponible | W4A16 (min-max) | 26,4 | 0,0443 | no disponible |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la informacion proporcionada no incluye modelos de otra familia. Destaca el equilibrio de este checkpoint: con 26,4 GB de VRAM iguala o supera en fidelidad a otras cuantizaciones W4A16 del mismo tamano y queda por debajo de las variantes que anaden capas FP8 a cambio de mas VRAM.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible respecto al BF16: KL congelada de 0,0171 nats y muestreada de 0,0408 nats, con un 94,9 % de acuerdo top-1. La prosa es la categoria mas afectada (0,0467 en corpus congelado).
- El uso de cache KV NVFP4 anade unos 0,005 nats adicionales; para maxima fidelidad conviene BF16 KV.
- La tabla n-gram PLE requiere 20,5 GB de RAM del host fijada por vLLM; sin esa memoria el despliegue no es viable.
- La receta Four-Over-Six es data-free, por lo que no hay calibracion que compense sesgos especificos del dominio de uso.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- La variante Enntity muestra problemas de compatibilidad con vLLM estandar (escalas gate/up desalineadas en 10.159 de 10.240 expertos), lo que ilustra el riesgo de usar cuantizaciones nativas W4A4 fuera de su stack previsto.
- El modelo se ha validado principalmente en 2x RTX 5090 con TP2; el rendimiento en otras configuraciones no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8-15-24: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Paper Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
- Cuantizacion primitive-ai mixed: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Cuantizacion primitive-ai NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Cuantizacion philbert440: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Cuantizacion ProCreations: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Cuantizacion RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cuantizacion Enntity: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
