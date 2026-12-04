# klcharizardqwq/Qwen4-35B-A5.4B-FP8

## Resumen

Qwen4-35B-A5.4B-FP8 es un retrofit experimental del modelo Qwen/Qwen4-35B-A3B-FP8 publicado por el usuario klcharizardqwq. Se trata de un transformer con arquitectura MoE al que se le ha aplicado una modificacion de tipo "looped transformer": las 16 capas centrales (12-28) se ejecutan tres veces en lugar de una, de modo que el modelo pasa de 40 capas fisicas a 74 capas logicas efectivas. El autor denomina a esta variante A5.4B porque estima unos 5.400 millones de parametros activos efectivos por token, frente a los 3.000 millones del modelo base.

El modelo conserva el footprint de almacenamiento de un MoE de 35.000 millones de parametros (35.486.144.368 parametros totales segun los safetensors) y mantiene los 256 expertos enrutados en FP8 congelados, adaptando solo las proyecciones lineales de atencion y DeltaNet mediante LoRA y desbloqueando los routers MoE para que adapten su enrutamiento entre pasadas. La inspiracion declarada son arquitecturas de razonamiento latente recurrente como "Inkling 2 Mini".

Es relevante como pieza de investigacion sobre profundidad computacional efectiva en modelos MoE: demuestra que es posible aumentar la profundidad logica sin aumentar el numero de parametros almacenados, a costa de triplicar el coste de computo por token y de romper la compatibilidad con los runtimes de inferencia estandar. El entrenamiento fue muy corto (5.053 pasos, unos 20,7 millones de tokens), por lo que debe considerarse un prototipo y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped core (3 pasadas sobre capas 12-28), prelude capas 0-11 y coda capas 29-39 |
| Parametros totales | 35.486.144.368 |
| Parametros activos | ~5.4B efectivos (A5.4B); modelo base A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del modelo base y expertos MoE); el autor no documenta otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-*.safetensors) + loop_modules.pt + modeling_looped_qwen4.py |

## Arquitectura y entrenamiento

La arquitectura divide el modelo en tres etapas. El prelude (capas 0-11) se ejecuta una sola vez y conserva congelada la tabla N-gram de 20B del modelo base (denominada "Engram" por el autor). El core (capas 12-28) se ejecuta tres veces con un mecanismo `ZeroInitCrossPassGate` de cuatro streams (8192 = 4 x 2048) y un `loop_step_emb` de tres pasos que permite a los routers MoE seleccionar expertos distintos en cada pasada. La coda (capas 29-39) proyecta los estados finales a logits de vocabulario. Los escalares de compuerta `g1` y `g2` se inicializan a 0.0 para preservar la identidad exacta del modelo base en el paso 0 y garantizar flujo de gradiente no nulo desde el paso 1.

El entrenamiento uso el dataset open-thoughts/OpenThoughts-114k en streaming, con 5.053 pasos completados y aproximadamente 20.697.088 tokens vistos en 2,87 horas sobre una NVIDIA RTX PRO 6000 (96 GB VRAM, Google Colab G4) con Unsloth FP8 y block swap de 36 capas, alcanzando 78,0 GB de VRAM pico. La loss paso de 0,5557 (paso 10) a 0,4146 (paso 5.053). Las normas de las compuertas convergieron a |g1| = 0,0107 (pasada 1 a 2), |g2| = 0,0056 (pasada 2 a 3) y |emb| = 0,0131, lo que confirma la diferenciacion del enrutamiento por pasada. No se documento uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento latente multi-paso mediante las tres pasadas sobre el core recurrente.
- Razonamiento matematico y resolucion de ecuaciones (el ejemplo de la model card es una ecuacion racional).
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base (segun los tags del repositorio).
- Diferenciacion de enrutamiento de expertos por pasada, lo que en teoria permite especializacion funcional entre pasadas.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`), aunque con las salvedades de runtime indicadas mas abajo.
- No hay confirmacion documentada de soporte de tool calling, function calling ni modo thinking explicito.

## Casos de uso

- Investigacion sobre profundidad computacional efectiva: comparar `num_loops=1` frente a `num_loops=3` sobre el mismo prompt permite medir la ganancia real de las pasadas adicionales en tareas de razonamiento.
- Experimentos de razonamiento latente recurrente: util para reproducir y extender la linea de trabajo de looped transformers sobre un MoE de 35B.
- Generacion de cadenas de razonamiento sobre OpenThoughts: el modelo fue ajustado sobre ese dataset, por lo que es adecuado para estudiar como se comporta el ajuste breve sobre datos de pensamiento estructurado.
- Prototipado de pipelines de razonamiento matematico: el ejemplo de la model card (resolver 9/s - 9/(s+2) = 1.6) ilustra el tipo de tarea para la que fue disenado.
- Estudio de enrutamiento MoE dinamico: los routers desbloqueados y el `loop_step_emb` permiten analizar como cambia la seleccion de expertos entre pasadas.
- Base para futuros retrofits: el codigo `modeling_looped_qwen4.py` y `loop_config.json` sirven como plantilla para aplicar el mismo esquema a otros MoE.
- Fine-tuning posterior sobre datos propios: al estar en FP8 con LoRA y routers entrenables, es un punto de partida para adaptaciones especificas, siempre que se disponga de infraestructura para el runtime modificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados formales (AIME 2024, Terminal-Bench 4.1, DeepSWE 1.1) estan pendientes de un runner de inferencia de 3 pasadas con cache KV.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 78,0 GB pico con block swap de 36 capas sobre una GPU de 96 GB; en FP8 el peso completo ocupa aproximadamente 35 GB, pero el estado de 72 slots logicos de cache KV/DeltaNet incrementa el consumo.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) es la unica configuracion documentada; para FP8 se requieren GPUs con soporte nativo (H100, H200, B200, RTX PRO 6000). A100 no soporta FP8 nativo.
- Cabe en consumer GPU: no de forma directa; haria falta cuantizacion adicional no documentada y un runtime modificado.
- Opciones de despliegue: llama.cpp, vLLM, SGLang y Ollama no soportan el modelo sin un parche de runtime que implemente `ZeroInitCrossPassGate`, `loop_step_emb` y los 72 slots de cache KV/DeltaNet. El unico camino documentado es el wrapper PyTorch `load_looped_qwen4()` con Unsloth (`load_in_fp8=True`).
- Latencia y throughput: no disponibles; el coste de computo por token es aproximadamente 1,85x el del modelo base (74 capas logicas frente a 40 fisicas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A5.4B-FP8 (este) | 35,5B totales / ~5.4B activos | no disponible | MoE looped 3 pasadas | Apache 2.0 | Prototipo, runtime custom |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35,5B totales / 3B activos | no disponible | MoE estandar | Apache 2.0 | Modelo oficial |
| Modelos MoE de ~30-40B de la familia Qwen | no disponible | no disponible | MoE | Apache 2.0 | Disponibles en HF |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto: 20,7 millones de tokens y 5.053 pasos son insuficientes para un ajuste robusto; la loss final de 0,4146 no garantiza calidad general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Incompatibilidad con runtimes estandar: requiere parche de runtime para `ZeroInitCrossPassGate`, `loop_step_emb` y los 72 slots de cache KV/DeltaNet.
- Coste de inferencia: aproximadamente 1,85x el del modelo base por token.
- Riesgo de alucinacion: no evaluado; el ajuste breve sobre OpenThoughts puede degradar el conocimiento factual del base.
- Idiomas soportados: no documentados.
- Contexto: no documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un prototipo sin garantias de calidad.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El autor advierte que los pesos pueden ser adapters en caso de fallback, lo que complicaria la carga directa.

## Enlaces

- Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
