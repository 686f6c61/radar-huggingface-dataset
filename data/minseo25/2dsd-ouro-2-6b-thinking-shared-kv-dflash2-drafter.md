# minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter

## Resumen

El modelo `minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter` es un *drafter* de decodificación especulativa de tipo DFlash-2 desarrollado por Minseo Kim y colaboradores (SqueezeAILab, UC Berkeley) para el modelo objetivo Ouro-2.6B-Thinking con compartición de KV en el último bucle (W = 64). Resuelve un cuello de botella concreto: la decodificación autoregresiva de los modelos con bucles (*looped language models*) es lenta porque cada token requiere ejecutar varios bucles del modelo objetivo; el drafter propone bloques de tokens que el objetivo verifica en un solo paso.

A diferencia de un *draft* convencional, este modelo sirve para **todos** los profundidades de bucle r = 1..4 con un único juego de pesos, y consume como contexto características ocultas de cinco capas del objetivo (índices 1, 12, 23, 34 y 45 de 48) combinando las características del bucle R de los tokens ya confirmados con las del bucle r de los tokens en vuelo.

Es relevante porque el autor reporta una aceleración geométrica media de 8,97× en *throughput* de decodificación (de 57,9 a 519,4 tok/s) manteniendo exactamente las salidas greedy y la distribución de muestreo del objetivo. El tamaño real de los pesos publicados es de ~414,8 millones de parámetros (0,8 GB en safetensors), muy por debajo del objetivo de 2,6 B, lo que permite desplegarlo en GPUs de consumo junto al modelo base. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Transformer de 5 capas con convoluciones causales dentro del bloque y selector de candidatos (rango 256, top 16 tokens); drafter especulativo DFlash-2 sobre objetivo con bucles |
| Parametros totales | 414.819.584 (según metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada (tamaño de bloque k = 16 en decodificación especulativa) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16; no se indica en la información) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,8 GB) |

## Arquitectura y entrenamiento

El drafter está compuesto por un backbone DFlash de 5 capas Transformer con el ancho oculto del objetivo (2048 dimensiones), convoluciones causales internas al bloque y un selector de candidatos de rango 256 con top 16 tokens, con tamaño de bloque k = 16. Un único drafter atiende todas las profundidades de bucle r = 1, 2, 3 y 4 (R = 4). Las entradas de contexto de bucle provienen de cinco capas del objetivo (índices 0-based 1, 12, 23, 34 y 45 de las 48 capas de Ouro-2.6B-Thinking): al redactar en el bucle r, el contexto combina las características del bucle R de los tokens ya confirmados con las características del bucle r de los tokens en vuelo. El modelo reutiliza los embeddings y la cabeza LM congelados del objetivo, mientras que el embedding de máscara es aprendido.

El entrenamiento se realizó sobre rollouts de 13.000 prompts durante veinte épocas con tamaño de bloque 16, muestreando las profundidades r ∈ {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). No se especifica en la información disponible si hubo RLHF o DPO; dado que es un drafter especulativo, su entrenamiento es supervisado sobre las salidas del objetivo. La verificación se realiza con el último bucle del objetivo, por lo que las salidas greedy y la distribución de muestreo se conservan.

## Capacidades

- Generación de texto acelerada mediante decodificación especulativa, con preservación exacta de las salidas greedy y de la distribución de muestreo del objetivo (no es un modelo autónomo: debe usarse emparejado con Ouro-2.6B-Thinking shared-KV).
- Borradores de bloques de hasta 16 tokens (k = 16) con selección de hasta 16 candidatos por posición.
- Servicio a todas las profundidades de bucle r = 1..4 de un modelo con bucles.
- Razonamiento, matemáticas y generación de código heredados del objetivo (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond, OlympiadBench).
- No soporta tool calling, function calling, agentes ni multimodalidad (no consta en la información).
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- **Inferencia de bajo coste en modelos razonadores**: emparejado con Ouro-2.6B-Thinking shared-KV, reduce el coste por token de decodificación especulativa hasta 8,97× en media (concurrencia 1, GPU H100 NVL), lo que abarata tareas de generación larga como resolución de problemas matemáticos.
- **Generación de código en producción**: el drafter mantiene la distribución del objetivo, por lo que se puede integrar en pipelines de generación de parches o tests sin cambiar la salida esperada; la tarea HumanEval+ alcanza 571,4 tok/s.
- **Razonamiento matemático interactivo**: con 441–525 tok/s en GSM8K y MATH-500 y ~504 tok/s en AIME24/25, es adecuado para aplicaciones donde el usuario espera respuesta en tiempo real con modo *thinking*.
- **Despliegue en GPUs de consumo**: el drafter ocupa 0,8 GB en safetensors, de modo que el conjunto drafter + objetivo (≥2,6 B) cabe en una GPU RTX 4090 en cuantización fp16/bf16 con holgura para el contexto.
- **Verificación en bucle de sistemas de agentes**: al servir todas las profundidades r, un único despliegue permite rutear al modelo según la profundidad de bucle necesaria sin cargar varios drafters.
- **Investigación en decodificación especulativa**: base reproducible (paper y código Apache 2.0) para comparar políticas de muestreo de profundidades o cambios en el número de capas de contexto.

## Benchmarks y rendimiento

*Throughput* de decodificación en tok/s de salida (aceleración respecto a autoregresivo), concurrencia 1, greedy, R = 4, H100 NVL, con respuestas repetitivas filtradas:

| Tarea | Autoregresivo | 2DSD | Aceleración |
|---|---:|---:|---:|
| GSM8K | 64,3 | 441,2 | 6,86× |
| MATH-500 | 60,6 | 525,2 | 8,66× |
| HumanEval+ | 63,6 | 571,4 | 8,98× |
| MBPP+ | 62,7 | 689,0 | 10,98× |
| AIME24/25 | 49,7 | 504,5 | 10,15× |
| GPQA-Diamond | 52,6 | 431,0 | 8,19× |
| OlympiadBench | 53,5 | 513,8 | 9,60× |
| **Media (geométrica)** | 57,9 | 519,4 | 8,97× |

El autonomegativo corresponde a Ouro-2.6B-Thinking con KV por bucle en vLLM; 2DSD ejecuta el objetivo shared-KV con r₁ = 1 y r₂ = 2. No se reportan métricas de precisión propias del drafter (aceptación de tokens) en la información disponible.

## Requisitos de hardware

- **Drafter**: ~414,8 M parámetros, 0,8 GB en safetensors (precisión sin especificar). En bf16/fp16 ocupa aproximadamente 0,8–0,9 GB de VRAM; en cuantizaciones inferiores no hay datos publicados.
- **Objetivo**: Ouro-2.6B-Thinking shared-KV (2,6 B parámetros), no incluido en este repo.
- **GPU recomendadas**: las cifras de *throughput* se midieron en H100 NVL. Para uso en producción se recomienda A100 40/80 GB o H100; un objetivo de 2,6 B + drafter de 0,4 B cabe en una RTX 4090 (24 GB) en bf16.
- **Cabe en GPU de consumo**: sí, sí (RTX 4090, RTX 3090; probablemente también en GPUs de 16 GB con contexto reducido o cuantización, aunque no se publican datos específicos).
- **Despliegue**: el drafter está pensado para el repositorio SqueezeAILab/2DSD (`--model ouro-2.6b-thinking`). No hay integración documentada con vLLM, llama.cpp, Ollama o TGI en la información disponible (la línea base usa vLLM para el autoregresivo, no para 2DSD).
- **Latencia y throughput**: decodificación con concurrencia 1 en H100 NVL, 519,4 tok/s de media y hasta 689,0 tok/s en MBPP+ (ver tabla). No se reportan latencias del primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Rol | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Este drafter (2DSD DFlash-2) | ~0,41 B | Drafter especulativo para Ouro-2.6B-Thinking | No disponible | Apache 2.0 | Hugging Face (56 descargas) |
| Ouro-2.6B-Thinking shared-KV (objetivo) | 2,6 B | Modelo objetivo looped | No disponible | Apache 2.0 | Hugging Face (minseo25) |
| ByteDance/Ouro-2.6B-Thinking | 2,6 B | Base original | No disponible | Apache 2.0 | Hugging Face, popular |
| Otros drafters EAGLE/Medusa (generales) | 100–500 M | Drafters genéricos de un modelo | No disponible | Diversas | Varios |

No se dispone de comparativas directas con drafters alternativos para modelos con bucles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Ouro-2.6B-Thinking shared-KV como objetivo y el repositorio 2DSD para la generación. No puede usarse con llama.cpp/Ollama.
- Hereda todo el sesgo y la propensión a la alucinación del modelo base; no se han publicado evaluaciones de seguridad o sesgo específicas.
- Longitud de contexto y cobertura de idiomas no disponibles; los resultados de *throughput* solo cubren inglés/razonamiento técnico sobre las siete tareas indicadas.
- Todas las cifras de rendimiento son de concurrencia 1 en H100 NVL; el comportamiento con batching, concurrencia alta o hardware distinto no está cuantificado.
- Licencia Apache 2.0: uso comercial permitido, incluida la redistribución; incluye una copia congelada de la cabeza LM del objetivo y se entrena sobre salidas del modelo base, por lo que conviene verificar las obligaciones de atribución.
- El número de descargas (56) y *likes* (0) indican un modelo recién publicado (14-26 de diciembre de 2026), con poca validación externa todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter
- Modelo objetivo (shared-KV): https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv
- Modelo base original: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Repositorio de código 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf (arXiv:2612.35772)
