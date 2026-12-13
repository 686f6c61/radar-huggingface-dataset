# AEON-7/Inkling-Mythic-Create

## Resumen

Inkling-Mythic-Create (v5.2) es un ajuste fino supervisado y post-entrenado del modelo thinkingmachines/Inkling-2-Mini, desarrollado por AEON-7 (ÆON FORGE) para la competición White Circle HALO, en la pista de post-entrenamiento `ft-inkling`. El modelo base es un transformer con mezcla de expertos (MoE) y arquitectura de capas en bucle ("looped"), con 26.386 millones de parametros totales y aproximadamente 5.400 millones activos por token, 24 capas de decodificador (12 de ellas compartidas y ejecutadas 3 veces, 48 aplicaciones de capa), enrutamiento 8-de-128 y un ViT nativo integrado.

El objetivo del post-entrenamiento es especializar el modelo en tareas de creacion tecnica verificable: scripting CAD con CadQuery, simulaciones y visualizaciones HTML5/Python autocontenidas, matematicas con respuesta comprobable, y llamadas a herramientas en JSON estricto sin bloques de codigo. Ademas incorpora un modo directo sin razonamiento explicito mediante `reasoning_effort=0`, que el modelo base no respeta.

La relevancia actual reside en su receta de post-entrenamiento en una sola pipeline lineal (SFT por etapas, SMPO sin referencia y GRPO offline anclado a la revision v4) aplicada exclusivamente sobre las proyecciones de atencion mediante LoRA fusionado, manteniendo congelados los expertos MoE, el ViT y las normas. El resultado es un modelo completo y servible, no un adaptador, con licencia Apache-2.0 y foco exclusivo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped transformer), atencion hibrida local/global, ViT nativo |
| Parametros totales | 26.386.412.544 (26,4B) |
| Parametros activos | ~5,4B por token |
| Longitud de contexto | 20.480 tokens en evaluacion (vLLM `--max-model-len 20480`); entrenamiento SFT hasta 16.384 |
| Tipos de cuantizacion | No disponible (expertos en MXFP8/NVFP4 en el modelo base; el repo publica safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini consta de 24 capas de decodificador, de las cuales las 12 centrales son capas de pesos compartidos que se ejecutan 3 veces (48 aplicaciones efectivas de capa). El enrutamiento MoE selecciona 8 expertos de 128 por token, con expertos almacenados en precision mixta MXFP8/NVFP4, y combina atencion local y global junto con un ViT nativo para entrada de imagen. El post-entrenamiento toca unicamente las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj`) en las 24 capas, es decir, 120 tensores, con una norma relativa media de delta frente al modelo original de 0,0089. La auditoria de fusion confirma que solo esos 120 tensores cambian y que 0 de 129 tensores no objetivo muestreados (expertos, vision, normas, embeddings) presentan diferencias.

La receta se ejecuta en una pipeline lineal desde el modelo original: SFT por etapas (P1 con max_length 8192 y lr 5e-5 durante 440 pasos; P2 con 16384 y lr 2,5e-5 durante 92 pasos; P3 de forma larga con 16384 y lr 1,5e-5 durante 72 pasos, con coseno, packing, perdida solo en completions y semillas 42), seguida de SMPO (optimizacion de preferencias sin modelo de referencia sobre 2.556 pares, beta 1,0, target_margin 0,4, lr 2e-5, 313 pasos) y de GRPO offline anclado a v4 (279 grupos, 1.116 secuencias pre-puntuadas por verificador, `loss_type: grpo`, `advantage_method: quantile_norm`, `kl_beta: 0.08`, lr 5e-6, `max_completion_length` 12288). Cada etapa es un LoRA solo de atencion (r=16, alpha=32) fusionado en los pesos. El entrenamiento se ejecuto en 1x NVIDIA H200 con la imagen `halo:hopper-1.3.0`, commit `4a6c0a60`, semilla 42. La perdida final de entrenamiento fue 0,0047 y la KL respecto a v4 se mantuvo por debajo de ~0,0025 por paso.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Scripting 3D CAD con CadQuery, orientado a geometria verificable.
- Generacion de simulaciones y visualizaciones fisicas y matematicas ejecutables en Python.
- Generacion de HTML5 autocontenido: fractales interactivos, visuales y juegos.
- Matematicas con respuesta verificable.
- Llamadas a herramientas en JSON estricto sin bloques de codigo (bare JSON), con esquemas no vistos en entrenamiento.
- Modo directo sin razonamiento explicito mediante `reasoning_effort=0`, respetado en el 100% de los casos evaluados.
- Capacidad de vision heredada del ViT nativo del modelo base (no reentrenada en este ajuste).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de scripts CAD en produccion: el modelo produce codigo CadQuery para piezas parametricas que puede validarse con un verificador geometrico antes de enviarse a fabricacion, gracias a su entrenamiento especifico en esta API.
- Simulaciones fisicas educativas: genera scripts Python autocontenidos que reproducen experimentos (pendulos, colisiones, campos) y que pueden ejecutarse directamente en un cuaderno o en un runner aislado.
- Visualizaciones HTML5 interactivas: crea paginas HTML5 con canvas y JavaScript para fractales, diagramas y juegos ligeros que se sirven como artefactos estaticos sin dependencias externas.
- Integracion en agentes con function calling estricto: su salida bare JSON con esquemas no vistos (71,7% de acierto estricto en 60 esquemas nuevos) permite conectarlo a orquestadores que exigen JSON valido sin texto adicional.
- Modo directo de baja latencia: con `reasoning_effort=0` evita bloques de razonamiento, lo que reduce tokens de salida y latencia en tareas de formato fijo o generacion de codigo corto.
- Evaluacion de matematicas con verificacion automatica: util en pipelines de generacion de problemas y soluciones donde la respuesta final se comprueba con un solver simbologico.
- Prototipado de contenido creativo tecnico: generacion de demos interactivas y visuales para documentacion o presentaciones, con la ventaja de que el resultado es ejecutable.

## Benchmarks y rendimiento

Evaluacion Mythic-Create de 4 pilares: 160 prompts retenidos por 3 semillas consecutivas (480 ejecuciones por modelo), con verificadores deterministas, generacion en vLLM v0.35.0 sobre H200 con `--max-model-len 20480`, temperatura 0,6 y top_p 0,95.

| Metrica | Stock | v5.2 | Delta (IC 95%) |
|---|---:|---:|---|
| 4 pilares agrupados (n=480/modelo) | 41,9% | 68,5% | +26,7 pts [+19,2, +34,4] |
| P1 HTML5 interactivo, visuales y juegos (36 prompts) | 44,4% | 56,5% | +12,0 [+0,9, +25,0]; topes de 16k: 40 -> 19 de 108 |
| P2 simulaciones fisicas y matematicas (24 prompts) | 62,5% | 59,7% | -2,8 [-15,3, +9,7] (IC cruza 0) |
| P2 con 18 simulaciones nuevas retenidas | 72,2% | 59,3% | -13,0 [-24,1, -1,9] (regresion, IC excluye 0) |
| P3 tool calls, 60 esquemas no vistos, effort 0: JSON estricto sin fences | 0,0% | 71,7% | +71,7 [+61,1, +81,1] |
| P3 laxo (cualquier llamada valida; fences y thinking permitidos) | 95,6% | 99,4% | +3,9 [+0,6, +7,8] |
| P4 modo directo (effort 0): sin bloque de razonamiento (obedecido) | 0,0% | 100,0% | +100,0 |
| P4 obedecido y funcionalmente correcto | 0,0% | 80,0% | +80,0 [+70,0, +89,2] |
| P4 funcional con independencia de la obediencia | 90,0% | 80,0% | -10,0 [-20,0, -0,8] (regresion, IC excluye 0) |

El modelo base no respeta `reasoning_effort=0` (abre bloque de razonamiento de todos modos), por lo que sus filas estrictas y de obediencia son 0 por construccion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB solo para pesos, mas cache KV y overhead; en la practica requiere 80 GB o mas por instancia para contexto largo (20k tokens).
- GPU recomendadas: NVIDIA H200 (configuracion usada en la evaluacion), H100 80 GB, A100 80 GB. Con cuantizacion a 8 bits podria caber en GPUs de 48-80 GB, aunque no se publican pesos cuantizados en el repo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriria cuantizaciones de 4 bits no publicadas oficialmente.
- Opciones de despliegue: vLLM (verificado en v0.35.0 con `--max-model-len 20480`), transformers; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-Mythic-Create v5.2 | 26,4B | ~5,4B | 20.480 (eval.) | Apache-2.0 | Ajuste especializado en CAD, HTML5, simulaciones y JSON estricto |
| thinkingmachines/Inkling-2-Mini (stock) | 26,4B | ~5,4B | No disponible | Apache-2.0 | Modelo base; no respeta `reasoning_effort=0`; 41,9% en el benchmark de 4 pilares |
| Inkling-Mythic-Create v4 | 26,4B | ~5,4B | No disponible | Apache-2.0 | SFT + SMPO, sin GRPO; checkpoint `v4-locked` |
| Inkling-Mythic-Create sft-v4 | 26,4B | ~5,4B | No disponible | Apache-2.0 | Solo SFT (P1 a P3) |

No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en simulaciones fisicas y matematicas: -13,0 puntos en las 18 simulaciones nuevas retenidas (IC 95% excluye 0) y -10,0 puntos en correccion funcional del modo directo. El ajuste mejora formato y obediencia a costa de calidad funcional en algunas tareas.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Es un artefacto de investigacion y competicion; no hay garantias de robustez en produccion.
- Riesgo de alucinacion inherente al modelo base, especialmente en matematicas y fisica donde la verificacion automatica es imprescindible.
- Los expertos MoE, el ViT y las normas estan congelados; las capacidades de vision no se han ajustado y pueden degradarse respecto al modelo base en tareas especificas.
- El modo directo (`reasoning_effort=0`) es obediente pero funcionalmente inferior: 80,0% frente a 90,0% del stock con independencia de la obediencia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con pocas descargas (5) y sin validacion externa.
- El repo ocupa 158,5 GB, lo que implica requisitos de almacenamiento considerables.
- No se publican pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/Inkling-Mythic-Create
- Writeup y demos (HF Space): https://huggingface.co/spaces/AEON-7/inkling-mythic-create-halo
- Codigo, receta y evaluacion (GitHub, rama `submission-v5_2`): https://github.com/AEON-7/halo/tree/submission-v5_2
- Dataset de entrenamiento: https://huggingface.co/datasets/AEON-7/Inkling-Mythic-Create-Data-v4
- Dataset de evaluacion: https://huggingface.co/datasets/AEON-7/Inkling-Mythic-Create-Eval-v5_2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
