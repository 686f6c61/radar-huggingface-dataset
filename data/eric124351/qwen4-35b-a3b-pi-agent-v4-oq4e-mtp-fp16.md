# eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16 es una variante cuantizada en 4 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario eric124351 y orientada a inferencia en Apple Silicon mediante la librería MLX. El modelo integra un adaptador LoRA (Pi-Agent v4, r=32, alpha=64) fusionado sobre 310 tensores de atención, Gated DeltaNet y expertos compartidos, y se distribuye en formato oQ4e con los tensores de 16 bits convertidos de BF16 a FP16. La arquitectura es un transformer híbrido MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con atención completa en 10 capas y Gated DeltaNet en 30 capas.

La relevancia de esta ficha radica en que documenta una receta completa de cuantización y fusión de LoRA sobre un modelo MoE grande, con mediciones empíricas de rendimiento en Apple M1 Ultra. El modelo incorpora además un cabezal MTP (multi-token prediction) para decodificación especulativa y soporte de tool calling y agentes de código, lo que lo hace adecuado para asistentes con esquemas de herramientas extensos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (30 capas) y atención completa (10 capas), más cabezal MTP y encoder de visión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (pesos empaquetados en 4 bits y 8 bits en U32), tensores de 16 bits en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), configuración `dtype: float16` |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con mezcla de expertos. La pila combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa, lo que reduce el coste cuadrático en secuencias largas. El bloque MoE incluye expertos compartidos en las 40 capas, con módulos `mlp.shared_expert.gate_proj`, `up_proj` y `down_proj`. El adaptador Pi-Agent v4 (PEFT LoRA, r=32, alpha=64) se fusionó en FP32 con la fórmula `W' = W + (alpha/r) * B @ A` sobre 310 tensores: 40 de atención completa, 150 de Gated DeltaNet y 120 de expertos compartidos, excluyendo el encoder de visión y el cabezal MTP.

La cuantización oQ4e almacena los pesos en 4 bits y 8 bits empaquetados como enteros sin signo de 32 bits, con escalas y sesgos en 16 bits. La variante FP16 convierte 2.381 tensores (2.870 millones de valores) de BF16 a FP16: escalas y sesgos de cuantización (1.708 tensores), normas y tensores pequeños (286), tensores de 16 bits del cabezal MTP (54) y encoder de visión (333). No hubo desbordamiento (magnitud máxima 26,75 frente a 65.504 de FP16); 23.059 valores (0,0008 %) cayeron por debajo del subnormal mínimo y se almacenaron como cero, principalmente en los pesos del router MoE (`mlp.gate`). El cabezal MTP permite decodificación especulativa con una tasa de aceptación de borradores del 74,4 % al 76,8 % según la medición.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto larga (el autor reporta prompts de hasta 33.000 tokens en sus mediciones).
- Tool calling y function calling, con adaptador orientado a agentes de código (`coding-agent`, `tool-calling`, `harness-adapter`).
- Razonamiento multi-paso y uso de agentes con esquemas de herramientas extensos.
- Capacidades de visión: pipeline `image-text-to-text` con encoder de visión incluido en los pesos.
- Decodificación especulativa mediante cabezal MTP integrado.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en producción: el modelo soporta tool calling y está ajustado como agente de código (`coding-agent`), por lo que puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o resolución de issues con acceso a herramientas del repositorio.
- Agentes con esquemas de herramientas extensos: la variante FP16 acelera el prefill entre un 26,7 % y un 30,4 % frente a BF16 en prompts de 2.000 a 33.000 tokens, lo que la hace adecuada para agentes que cargan definiciones de herramientas grandes en cada turno.
- Automatización de hogar y asistentes de voz: el autor cita explícitamente este escenario para la variante FP16, donde los tokens de prompt sin caché superan 10 a 1 a los tokens generados y el prefill domina la latencia.
- Recuperación aumentada (RAG) con contextos largos: la combinación de Gated DeltaNet en 30 capas y prefill rápido permite procesar documentos extensos y responder con salidas cortas.
- Atención al cliente multi-turno: el modelo mantiene conversaciones con contexto largo y puede invocar herramientas para consultar sistemas internos.
- Análisis de imágenes con texto: al incluir encoder de visión y pipeline `image-text-to-text`, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Inferencia local en Apple Silicon: al estar en formato MLX y oQ4e, es desplegable en equipos con memoria unificada de 64 GB (pico medido de 32,93 GB) sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1 Ultra, 64 GB, oMLX 0.8.5, MTP activado, SSD N-gram Offload activado, KV en 4-bit TurboQuant, una petición a la vez y sin reutilización de caché de prompt:

| Metrica | BF16 | FP16 (este) | Cambio |
|---|---:|---:|---:|
| Prefill, prompt de ~2k tokens (tok/s, mejor ejecución) | 1.143 | 1.448 | +26,7 % |
| Prefill, prompt de ~9k tokens (tok/s, mejor ejecución) | 1.137 | 1.482 | +30,4 % |
| Prefill, prompt de ~33k tokens (tok/s, mejor ejecución) | 1.182 | 1.516 | +28,3 % |
| Decode, A/B de 24 ejecuciones (media tok/s) | 100,4 | 96,9 | -3,5 % |
| Aceptación de borradores MTP (6 ejecuciones) | 79,1 % | 76,8 % | -2,3 pts |
| Aceptación de borradores MTP (A/B de 24 ejecuciones) | 76,6 % | 74,4 % | -2,2 pts |
| Memoria pico (GB) | 32,96 | 32,93 | igual |

Acuerdo de distribuciones del siguiente token en 300 prompts de sonda (6.802 posiciones), FP16 frente a BF16: divergencia KL media 0,0052 (p99 0,058), acuerdo top-1 del 97,9 %, primeros 32 tokens greedy idénticos en el 51,7 % de los prompts.

Subconjuntos emparejados a temperatura 0, thinking desactivado, con prueba exacta de McNemar bilateral:

| Subconjunto | N | BF16 reejecución | BF16 ejecución completa | FP16 | p (vs reejecución / vs completa) |
|---|---:|---:|---:|---:|---:|
| BFCL v3 | 301 | 90,70 % | 89,37 % | 90,03 % | 0,63 / 0,63 |
| IFEval prompt-strict | 100 | 81,00 % | 79,00 % | 78,00 % | 0,45 / 1,00 |

Las dos ejecuciones BF16 discrepan entre sí en 4 ítems de BFCL y 2 de IFEval; ninguna diferencia es estadísticamente significativa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 32,93 GB en la variante FP16 con KV en 4-bit TurboQuant y MTP activado.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (medición en M1 Ultra); en equipos con menos memoria no hay datos publicados.
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA/AMD; el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5 (entorno de medición del autor); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos (M1 Ultra, 64 GB): prefill de 1.448 a 1.516 tok/s según longitud de prompt; decode de 96,9 tok/s de media en A/B de 24 ejecuciones.
- Nota del autor: la ventaja de prefill de FP16 se midió en M1 Ultra; en chips Apple más recientes la diferencia puede ser menor.
- Requisito obligatorio: activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors (oQ4e, FP16) | Adaptador Pi-Agent v4 fusionado, cabezal MTP, encoder de visión |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin adaptador de agente |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors (oQ4e, BF16) | Cuantización oQ4e con MTP, sin adaptador Pi-Agent |
| eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors (oQ4e, BF16) | Mismo adaptador, tensores de 16 bits en BF16 |

## Limitaciones y advertencias

- Requiere Trust Remote Code activado; el tokenizador y el renderizado de chat ejecutan código Python del repositorio heredado de Qwen/Qwen4-35B-A3B.
- La conversión a FP16 introduce 23.059 valores (0,0008 %) que se convierten en cero por estar por debajo del subnormal mínimo, la mayoría en los pesos del router MoE (`mlp.gate`); 1,97 millones de valores (0,07 %) se almacenan como subnormales con precisión reducida.
- Solo el 51,7 % de los prompts producen los mismos primeros 32 tokens greedy que la versión BF16; aunque el autor atribuye esto a la sensibilidad de la generación greedy, conviene validar en el caso de uso concreto.
- El decode es un 3,5 % más lento y la aceptación de borradores MTP cae 2,2 puntos frente a BF16; para generaciones largas con prompts cortos, BF16 es preferible.
- Las mediciones de rendimiento se hicieron únicamente en Apple M1 Ultra con oMLX 0.8.5; no hay datos en otras plataformas ni en GPUs NVIDIA.
- No hay información sobre idiomas soportados, longitud de contexto oficial ni sesgos conocidos en la información proporcionada.
- Al ser un modelo de 35B con cuantización de 4 bits, el riesgo de alucinación es el propio de un modelo de ese tamaño y cuantización; no se han publicado evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién creado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16
- Variante BF16: https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA original: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Cuantización oQ4e de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Informe de conversión FP16 (en el repositorio): `fp16_conversion_report.json`
- Script de conversión (en el repositorio): `build/make_fp16.py`
