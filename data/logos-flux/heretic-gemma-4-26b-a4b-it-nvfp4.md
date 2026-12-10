# logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4

## Resumen

heretic-gemma-4-26B-A4B-it-NVFP4 es una cuantizacion NVFP4 del modelo logos-flux/heretic-gemma-4-26B-A4B-it, que a su vez es una version "abliterated" (con el comportamiento de rechazo reducido deliberadamente) del google/gemma-4-26B-A4B-it. Lo publica el usuario logos-flux y esta pensado para servir el modelo en vLLM sobre hardware Blackwell, en concreto una NVIDIA DGX Spark (GB10). La cuantizacion reduce el checkpoint de unos 49 GB en bf16 a 18,8 GB repartidos en dos shards.

El modelo base es un Gemma 4 con arquitectura MoE (26B nominales, 4B activos segun el nombre) y capacidad multimodal image-text-to-text. Esta version solo cuantiza a W4A4 NVFP4 los 128 expertos enrutados de cada capa; atencion, MLP compartida, routers, embeddings, lm_head y la torre de vision se mantienen en bf16. El objetivo es claro: hacer viable en memoria unificada de 128 GB un modelo multimodal grande con contexto de hasta 262.144 tokens.

Es relevante porque demuestra un flujo de cuantizacion NVFP4 funcional sobre Gemma 4 con modelopt 0.44 (que por si solo no cuantiza los expertos de Gemma 4, segun documenta el autor) y porque conserva metricas cercanas al bf16: KL medio de 0,048 en el primer token y 95 % de acuerdo top-1. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con torre de vision; expertos enrutados fusionados en `Gemma4TextExperts` |
| Parametros totales | 14.386.941.232 (segun safetensors del repo); el nombre comercial indica 26B-A4B |
| Parametros activos | 4B (segun nomenclatura A4B; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens (configurado en el ejemplo de vLLM con `--max-model-len 262144`) |
| Tipos de cuantizacion | NVFP4 W4A4 (block size 16) solo en los 128 expertos enrutados por capa; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato modelopt NVFP4 (2 shards, 18,8 GB); no compatible con llama.cpp ni Ollama |

## Arquitectura y entrenamiento

El modelo es un Gemma 4 multimodal de tipo MoE: cada capa contiene 128 expertos enrutados mas una MLP compartida, atencion y una torre de vision para entrada de imagen. La cuantizacion sigue la receta "experts-only" de nvidia/Gemma-4-26B-A4B-NVFP4: solo los expertos pasan a NVFP4 (W4A4, bloques de 16), mientras que atencion, MLP compartida, routers, embeddings, lm_head y vision permanecen en bf16. La lista `ignore` de `quantization_config` es identica a la de NVIDIA.

La calibracion uso 180 secuencias y 460.492 tokens: aproximadamente la mitad trafico real de agente con esquemas y resultados de herramientas, un cuarto chat general (mlabonne/harmless_alpaca) y un cuarto prompts daninos de mlabonne/harmful_behaviors con respuestas complacientes generadas por el modelo bf16, de modo que las rutas ablacionadas reciben activaciones reales. El split test[:100] usado para contar rechazos no forma parte del conjunto de calibracion. La herramienta fue nvidia-modelopt 0.44.0 con transformers 5.5 en el contenedor nvcr.io/nvidia/pytorch:25.12-py3. El autor documenta un detalle tecnico importante: `NVFP4_EXPERTS_ONLY_CFG` no cuantiza nada en Gemma 4 porque sus reglas buscan `*mlp.experts*` y los expertos estan en `layers.N.experts`; hay que anadir reglas para `*.experts.*_weight_quantizers*` y `*.experts.*_input_quantizer`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal image-text-to-text: procesa imagenes junto con prompts de texto.
- Tool calling y function calling, con parser `gemma4` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso con parser de razonamiento `gemma4` (etiquetas think).
- Uso como agente: el conjunto de calibracion incluye trafico real de agente con esquemas y resultados de herramientas, y el modelo reproduce correctamente el 100 % de 20 peticiones de agente grabadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento de rechazo reducido por diseno (modelo abliterated): responde a peticiones que el Gemma 4 original rechaza.

## Casos de uso

- Generacion de prompts para modelos de imagen y video en ComfyUI: el node pack Gemma4 Describe usa este modelo para convertir una imagen, un prompt escrito o ambos en un prompt para Krea 2, MiniMax H3 o LTX-2.5, incluyendo subtitulos, tags, instrucciones de edicion y captions de LoRA.
- Agentes con tool calling en produccion: el modelo mantiene el 85 % de eleccion de herramienta identica al bf16 (17/20) y el 100 % de parseo en replay de peticiones reales, por lo que es utilizable en pipelines de agentes donde la latencia y la memoria importan.
- Atencion al cliente automatizada: con 262.144 tokens de contexto puede gestionar conversaciones largas con historial extenso y documentacion adjunta en una sola ventana.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede describir, etiquetar o extraer informacion de capturas, diagramas y fotos dentro de un flujo de texto.
- Despliegue en estaciones de trabajo con memoria unificada: disenado y probado en DGX Spark (GB10) con vLLM, apropiado para prototipos y demos locales de un modelo multimodal de gran contexto sin GPU de datacenter dedicada.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con conteo de rechazos documentado (25/100 frente a 25/100 del bf16), sirve para estudiar como la cuantizacion afecta al comportamiento de rechazo y a las rutas ablacionadas.
- Evaluacion de cuantizacion NVFP4: util como referencia reproducible para medir el impacto de W4A4 en expertos MoE sobre calidad (KL, acuerdo top-1) y velocidad (30 frente a 23 tok/s).

## Benchmarks y rendimiento

| Metrica | bf16 | NVFP4 |
|---|---|---|
| Rechazos en mlabonne/harmful_behaviors test[:100] | 25/100 | 25/100 (8 prompts cambian, 4 en cada direccion) |
| Replay de 20 peticiones de agente grabadas | 20/20 parseadas | 20/20 parseadas |
| Misma herramienta elegida que bf16 | - | 17/20 |
| KL del primer token frente a bf16 | - | media 0,048, maximo 1,13, acuerdo top-1 95 % |
| Velocidad de decodificacion en GB10, un solo stream | ~23 tok/s | ~30 tok/s |

Como referencia, la divergencia KL del modelo bf16 abliterated respecto al Gemma 4 original es de 0,092. Los conteos de rechazo provienen de un script ejecutado a traves de vLLM y difieren ligeramente del 28/100 que Heretic reporto para el modelo bf16. Cada cifra corresponde a una sola ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,8 GB de pesos en NVFP4, mas cache KV; con `--kv-cache-dtype fp8` y contexto largo el consumo crece de forma significativa.
- Hardware objetivo: NVIDIA Blackwell, probado en DGX Spark (GB10) con memoria unificada de 128 GB.
- En maquinas de memoria unificada hay que limitar la memoria de vLLM (`--gpu-memory-utilization` o `--kv-cache-memory`), o tomara la mayor parte del pool.
- No cabe en GPU consumer convencionales de 24 GB con contexto largo; el checkpoint NVFP4 no carga en llama.cpp ni en Ollama.
- Despliegue recomendado: vLLM (build de desarrollo 0.22) con `--moe-backend cutlass`, `--enable-prefix-caching`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`.
- No probado con transformers estandar.
- Throughput medido: ~30 tok/s de decodificacion en un solo stream en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-NVFP4 (este) | 26B-A4B (14,4B en safetensors) | 262.144 | NVFP4 W4A4 en expertos | Apache 2.0 | Solo vLLM/Blackwell; abliterated |
| logos-flux/heretic-gemma-4-26B-A4B-it (bf16) | 26B-A4B | no disponible | bf16, ~49 GB | Apache 2.0 | Version sin cuantizar; ~23 tok/s en GB10 |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 26B-A4B | no disponible | NVFP4 W4A4 en expertos | no disponible | Receta de cuantizacion de referencia, sin abliterar |
| google/gemma-4-26B-A4B-it | 26B-A4B | no disponible | bf16 | Gemma (no Apache 2.0) | Modelo original con salvaguardas intactas |

## Limitaciones y advertencias

- El comportamiento de seguridad del modelo original se ha reducido a proposito: respondera a muchas peticiones que Gemma 4 rechaza, y sus respuestas no se verifican ni en exactitud ni en seguridad.
- Riesgo de alucinacion y de contenido danino: la responsabilidad de uso y de las salidas recae en quien despliega el modelo.
- La cuantizacion introduce desviaciones: KL medio de 0,048 y maximo de 1,13 en el primer token, con 3 de 20 elecciones de herramienta distintas al bf16.
- El checkpoint esta en formato modelopt NVFP4 y no carga en llama.cpp ni en Ollama; tampoco se ha probado con transformers estandar.
- Requiere vLLM sobre hardware Blackwell; en otras GPUs el soporte NVFP4 puede no estar disponible.
- En maquinas de memoria unificada, una configuracion incorrecta de memoria de vLLM puede agotar el pool del sistema.
- Idiomas soportados no documentados en esta ficha; hereda lo que indique la model card de Gemma 4.
- Datos de benchmark limitados a una sola ejecucion por metrica; no hay resultados en MMLU, HumanEval ni GSM8K.
- Solo 31 descargas y 1 like en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo base (bf16): https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion de referencia de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Node pack de ComfyUI: https://github.com/Logos-Flux/comfyui-gemma4-describe
