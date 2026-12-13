# BobClawblaw/Ornith-1.5-122B-EXL3-4bpw

## Resumen

Ornith-1.5-122B-EXL3-4bpw es una cuantización mixta del modelo ornith-ai/Ornith-1.5-122B, un transformer MoE multimodal (texto e imagen) de arquitectura Qwen3.5-MoE con 122B de parámetros totales y 10B activos. La publica BobClawblaw con el objetivo de hacer viable la inferencia de un modelo de este tamaño en Apple Silicon, concretamente en un Apple M5 Ultra de 256 GB, mediante el motor TensorFold sobre Metal 4. La estrategia de cuantización es mixta: los 48 capas de expertos MoE enrutados se comprimen a 4.00 bpw con EXL3, el backbone de texto a 8 bits MLX affine (g64) y la torre de visión se mantiene en BF16 íntegro. El checkpoint resultante ocupa 61,96 GiB.

El modelo resuelve un problema muy concreto: servir un MoE multimodal de gran tamaño con contexto largo (hasta 1M tokens mediante YaRN x4) en hardware consumer de Apple, sin GPU dedicada. Para ello combina cuantización EXL3 de expertos, backbone 8-bit con una LoRA BF16 KL-safe fusionada antes de cuantizar, decodificación especulativa con un drafter DFlash2 de 4 bits y caché de prompt. Los resultados reportados por el autor incluyen 10/10 en pruebas de lógica con modo thinking, 5/6 en tareas de visión y hasta 3,4x de aceleración con decodificación especulativa en salidas estructuradas.

Es relevante ahora porque demuestra que un MoE de 122B puede correr de forma interactiva en un único equipo de sobremesa con memoria unificada, con velocidades de decodificación de 100-230 tok/s y prefill de más de 3.300 tok/s en prompts cortos. La licencia MIT del modelo base facilita su uso comercial, aunque el ecosistema de serving (TensorFold con la rama feat/ornith-exl3-metal4) es todavía experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (transformer MoE con vision, Gated DeltaNet en backbone) |
| Parametros totales | 122B (modelo base); 31.899.299.568 en los safetensors del checkpoint cuantizado |
| Parametros activos | 10B (top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | Hasta 1M tokens con YaRN x4 (configurado en las pruebas); contexto nativo no disponible |
| Tipos de cuantizacion | EXL3 4.00 bpw (expertos MoE), 8-bit MLX affine g64 (backbone de texto), BF16/F32 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, MLX affine 8-bit, BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE de 122B parámetros totales con 10B activos, con 48 capas y 256 expertos enrutados por capa en top-8. Incorpora componentes de atención lineal tipo Gated DeltaNet en el backbone, además de atención estándar, expertos compartidos y una torre de visión Qwen-VL de 27 capas con su merger. El pipeline es image-text-to-text, por lo que acepta entradas multimodales de imagen y texto.

Esta ficha corresponde a una cuantización, no a un modelo entrenado desde cero. El proceso aplicado por BobClawblaw es el siguiente: los 48 ficheros de expertos se cuantizan a EXL3 4.00 bpw (SNR medio de 22,85 dB en gu y 23,74 dB en dn); las 373 capas lineales del backbone (atención, Gated DeltaNet, expertos compartidos, embeddings y lm_head) se cuantizan a 8 bits MLX affine con grupo 64, tras fusionar una LoRA BF16 KL-safe (v2-a05); y la torre de visión se conserva en BF16/F32 sin tocar. La fidelidad frente a los pesos BF16 originales se mide con una divergencia KL media de 0,02829 y un delta de perplejidad de -2,66%. El autor no detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think gestionadas por el motor; el autor reporta 0 fugas en las pruebas).
- Razonamiento lógico y matemático: 10/10 en el conjunto de pruebas de lógica con thinking activado y 8/10 sin thinking.
- Generación de código y salidas estructuradas: 18/18 en pruebas de obediencia de formato estructurado y paridad exacta entre salida con drafter y salida plana en 12/12 casos.
- Tool calling y function calling: las pruebas de herramientas pasan 4/5; el autor reporta fallo en el caso named/thinking.
- Capacidades agénticas y multi-turno: la prueba agentic-hermes pasa con 6 respuestas y 4/4 módulos de trail; la prueba chain pasa 4/4.
- Visión: codificación de imágenes con torre BF16, comparación multi-imagen, conteo de objetos, layout espacial y lectura de gráficos de barras; falla en OCR de código.
- Contexto largo: recall exacto en needle-in-a-haystack más allá de 262K tokens, con pruebas hasta 430,9K tokens.
- Decodificación especulativa con drafter DFlash2 de 4 bits, con paridad greedy exacta 4/4.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento en local para Apple Silicon: un desarrollador con un M5 Ultra de 256 GB puede ejecutar el modelo con modo thinking y obtener 10/10 en pruebas de lógica a 204 tok/s medios, sin depender de APIs externas.
- Análisis de documentos largos y contratos: con 1M de contexto vía YaRN x4 y recall exacto más allá de 262K tokens, el modelo puede resumir o extraer cláusulas de expedientes completos en una sola pasada, con prefill de 750 tok/s en prompts de 430K.
- Automatización agéntica multi-turno: la prueba agentic-hermes pasa con 4/4 módulos de trail y TTFT medio de 0,84 s, lo que lo hace apto para pipelines de agentes que encadenan herramientas y turnos con caché de prompt.
- Generación de código y salidas estructuradas en producción: con 18/18 en obediencia de formato y 3,37x de aceleración con drafter en salidas estructuradas (209,4 frente a 62,1 tok/s), encaja en pipelines que requieren JSON estricto o código validado por regex.
- Procesamiento multimodal de imágenes y gráficos: la torre de visión BF16 permite comparar imágenes, contar objetos y leer máximos de gráficos de barras a 85,1 tok/s; útil para auditoría visual de informes o tickets con captura.
- Servicio de inferencia con caché de prompt para chat: el motor cachea 5.589 de 5.607 tokens con TTFT de 0,068 s, lo que reduce coste en conversaciones repetitivas con contexto fijo (manuales, políticas internas).
- Prototipado e investigación de cuantización: el checkpoint sirve como referencia reproducible de cuantización mixta EXL3 + MLX affine con métricas de fidelidad (KL, PPL) y telemetría pública en el dashboard del autor.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1x Apple M5 Ultra 256 GB, YaRN x4, contexto 1.048.576, drafter 4 bits y visión activada.

| Prueba | Resultado | Velocidad |
|---|---|---|
| Lógica, thinking on (max_tokens 50.176) | 10/10 (100%) | 204,0 tok/s medios, pico 317,2 tok/s |
| Lógica, thinking off (max_tokens 4.096) | 8/10 (80%) | 189,7 tok/s medios |
| Agentic hermes | PASS (6 respuestas, 4/4 módulos) | 3.289,9 tok/s en turno 1, TTFT 0,84 s |
| Chain multi-paso | PASS 4/4 | no disponible |
| TTFT saludo | PASS | 38-74 ms |
| Visión (torre BF16) | 5/6 (83,3%) | 85,1 tok/s |
| Salida estructurada | 18/18 obey, 12/12 drafted == plain | no disponible |
| Herramientas | 4/5 | no disponible |
| ASM | 3/4 | 157,4 tok/s |
| Sampling y caché de prompt | 9/9 paridad con semilla | TTFT 0,068 s con 5.589/5.607 tokens cacheados |

Decodificación especulativa con DFlash2 4-bit (paridad greedy exacta 4/4):

| Carga | Con drafter | Sin drafter | Aceleración |
|---|---:|---:|---:|
| Prosa | 110,8 tok/s | 62,1 tok/s | 1,78x |
| Código | 163,3 tok/s | 62,0 tok/s | 2,63x |
| Estructurado | 209,4 tok/s | 62,1 tok/s | 3,37x |
| Lista | 147,5 tok/s | 62,1 tok/s | 2,38x |

Prefill en frío (1M YaRN x4) y recall NIAH:

| Longitud de prompt | Thinking off | Thinking on | MLX-4bit previo | Mejora vs MLX-4bit |
|---:|---:|---:|---:|---:|
| 2,2K | 3.323,4 tok/s (0,67 s) | 2.853,8 tok/s | 2.962,8 tok/s | +12,2% |
| 8,8K | 3.406,8 tok/s (2,57 s) | 3.415,6 tok/s | 2.929,2 tok/s | +16,3% |
| 35,0K | 2.904,7 tok/s (12,07 s) | 2.876,6 tok/s | 2.203,8 tok/s | +31,8% |
| 139,7K | 1.645,7 tok/s (84,90 s) | 1.637,8 tok/s | 1.412,9 tok/s | +16,5% |
| 430,9K (NIAH) | 750,4 tok/s (574,3 s) | no disponible | no disponible | recall exacto más allá de 262K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son pruebas propias del autor con su harness.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 61,96 GiB (66,53 GB en el repo); en la práctica se necesita un equipo con al menos 128 GB de memoria unificada para cargar el modelo, y 256 GB para contexto de 1M y caché de prompt de 12 GiB.
- GPU recomendadas: Apple M5 Ultra de 256 GB es la plataforma validada; no hay datos de funcionamiento en GPU NVIDIA o AMD para este checkpoint concreto.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere memoria unificada de Apple Silicon de gama alta o configuraciones multi-GPU no documentadas.
- Opciones de despliegue: TensorFold sobre Metal 4 (rama feat/ornith-exl3-metal4, commit 4ff5217de9), con receta macOS en el repo ornith-15-122b-exl3-m5-ultra; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 38-74 ms en saludos y 0,05-0,08 s en decodificación; 107,7 tok/s en prosa, 232,3 tok/s en código, 145,8 tok/s en estructurado y 137,6 tok/s en listas con drafter; prefill de 3.406,8 tok/s en prompts de 8,8K y 750,4 tok/s en 430,9K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-EXL3-4bpw (esta ficha) | 122B totales, 10B activos | 1M con YaRN x4 | MIT | Hugging Face, 25 descargas | Cuantización mixta EXL3 + MLX 8-bit para Metal |
| ornith-ai/Ornith-1.5-122B (base) | 122B totales, 10B activos | no disponible | MIT | Hugging Face | Pesos BF16 originales; requiere mucha más memoria |
| MLX-4bit previo (referencia del autor) | 122B totales, 10B activos | no disponible | no disponible | no disponible | Usado como línea base de velocidad en las pruebas de prefill |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible (drafter) | no disponible | no disponible | Hugging Face | Drafter especulativo de 4 bits para este modelo |

No se dispone de datos de benchmarks estándar comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: la fidelidad no es exacta. El autor reporta KL media de 0,02829 frente a BF16 y un delta de perplejidad de -2,66%, pero no se han evaluado benchmarks estándar para cuantificar la degradación en tareas específicas.
- El ecosistema de serving es experimental: depende de una rama concreta de TensorFold (feat/ornith-exl3-metal4) y de Metal 4 en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Fallos concretos reportados: OCR de código en visión (1/6), un caso de herramientas (named/thinking) y un problema de lógica (river-capacity y adversarial-pigeonhole sin thinking).
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contexto muy largo.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá de lo que herede el modelo base.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar las condiciones del motor TensorFold y del drafter DFlash2, cuyas licencias no se detallan en la información disponible.
- El contexto de 1M requiere YaRN x4: es una extrapolación, no el contexto nativo, y el rendimiento decae con la longitud (prefill de 750 tok/s a 430K frente a 3.400 tok/s a 8,8K).
- El checkpoint tiene 25 descargas y 0 likes: es un artefacto reciente y poco validado por la comunidad; la telemetría procede de un único equipo y un único harness.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio TensorFold (rama feat/ornith-exl3-metal4): https://github.com/BobClawblaw/TensorFold/tree/feat/ornith-exl3-metal4
- Repositorio upstream TensorFold: https://github.com/ashhart/TensorFold
- Receta de serving macOS: https://github.com/BobClawblaw/ornith-15-122b-exl3-m5-ultra
- Dashboard de telemetría: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/
- Quick gate: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232507-quick/
- Prefill: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232938-prefill/
- Diferencias de lógica (10 preguntas): https://recipes.c21r.com/logic/ornith-15-122b-exl3-m5/
