# jeetxab/gpt2-diffusion-124m

## Resumen

GPT-2-style Masked Diffusion 124M es un modelo de lenguaje de 124,0 millones de parametros entrenado desde cero por el autor independiente jeetxab, que reproduce la arquitectura de GPT-2 small (768 de ancho, 12 capas, 12 cabezas) pero sustituye el objetivo autorregresivo por un objetivo de difusion de tokens enmascarados: en cada paso se enmascaran aleatoriamente entre el 15 % y el 95 % de las posiciones de la secuencia y el modelo aprende a predecirlas usando contexto bidireccional. No es autorregresivo ni ha recibido ajuste por instrucciones.

El modelo resuelve un problema de investigacion concreto: ofrecer una implementacion ligera y reproducible de modelado de lenguaje por difusion enmascarada sobre una arquitectura tipo GPT-2, de modo que investigadores y estudiantes puedan experimentar con decodificacion paralela, puntuacion por pseudo-verosimilitud enmascarada y objetivos no causales sin necesidad de grandes recursos. Se entreno sobre los primeros ~2,38 mil millones de tokens de FineWeb (sample-10BT) en una unica A100-80GB durante unas 6 horas.

Es relevante ahora porque los modelos de difusion de texto estan ganando atencion como alternativa al paradigma autorregresivo, y esta ficha proporciona un punto de partida de 124M con checkpoint abierto (Apache 2.0), script de inferencia y benchmark reproducible frente a GPT-2 small. El contexto maximo es de 512 tokens y el vocabulario de 50.258 entradas incluye un token especial de mascara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 con objetivo de difusion de tokens enmascarados (bidireccional, no autorregresivo) |
| Parametros totales | 124,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (checkpoint PyTorch con claves `model`, `vocab_size`, `config`, `step`, `tokens_seen`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con 12 capas, ancho 768, 12 cabezas de atencion y embeddings de token y de salida atados, con un vocabulario de 50.258 entradas que anade un token `<|mask|>` al tokenizador BPE byte-level de GPT-2. La diferencia clave es el objetivo: en lugar de predecir el siguiente token, el modelo recibe secuencias con un porcentaje aleatorio de posiciones enmascaradas (muestreado por secuencia entre el 15 % y el 95 %) y debe reconstruir los tokens originales en esas posiciones, lo que le permite atender a contexto a izquierda y derecha simultaneamente.

El entrenamiento se realizo desde cero sobre los primeros ~2,38 mil millones de tokens de FineWeb (`sample-10BT`), lo que equivale aproximadamente al 96 % del punto optimo de Chinchilla (20 tokens por parametro) para este tamano. Se ejecuto en una unica NVIDIA A100-80GB (Modal) en bf16 durante unas 6 horas, con lotes globales de 131.000 tokens y un throughput de ~110.000 tokens/s, alcanzando el paso 18.136. La perdida de validacion enmascarada final (con 50 % de mascaras) fue de 4,056. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base.

## Capacidades

- Generacion de texto por decodificacion enmascarada de izquierda a derecha con penalizacion de repeticion (continuaciones cortas).
- Relleno y reconstruccion de tokens enmascarados en cualquier posicion de la secuencia (infilling).
- Puntuacion de candidatos mediante pseudo-verosimilitud enmascarada, util para respuesta a preguntas de opcion multiple.
- Decodificacion paralela por difusion (16 iteraciones documentadas) como alternativa a la generacion token a token.
- Capacidad multilingue: limitada al ingles segun la model card.
- No soporta tool calling, function calling, uso como agente ni razonamiento multi-paso; no dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre difusion de texto: sirve como banco de pruebas de 124M para comparar objetivos enmascarados frente a autorregresivos con el mismo presupuesto de parametros, usando el `benchmark.py` del repositorio fuente.
- Docencia sobre objetivos de modelado del lenguaje: permite ilustrar en un portatil con GPU de 4 GB la diferencia entre prediccion causal y prediccion bidireccional de tokens enmascarados.
- Experimentos de infilling controlado: dado un texto con huecos, el modelo reconstruye las posiciones enmascaradas, lo que resulta util para estudiar tecnicas de edicion y reescritura.
- Evaluacion de opcion multiple por pseudo-verosimilitud: el script de inferencia puntua candidatos (por ejemplo, "Paris,London,Berlin") enmascarando el hueco de respuesta, un caso didactico de evaluacion zero-shot.
- Estudio de decodificacion paralela: con 16 iteraciones de difusion se puede medir el compromiso entre latencia y calidad frente a la decodificacion secuencial, con datos de referencia ya publicados.
- Base para ajuste fino en tareas concretas: al ser un modelo base de 124M con licencia Apache 2.0, se puede reentrenar o adaptar en entornos academicos con recursos modestos para tareas de clasificacion o relleno de plantillas.
- Prototipado de pipelines de generacion corta: continuaciones de hasta 48 tokens en ingles con latencias de ~27 ms por token en una RTX 2050, adecuadas para demos interactivas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre datos de validacion en una RTX 2050 (4 GB) en bf16, salvo que se indique lo contrario.

| Benchmark | Este modelo (124M difusion) | GPT-2 small (124M) |
|---|---|---|
| WikiText-2 test loss (CE/token) | 3,391 | 3,679 |
| WikiText-2 perplejidad | 29,7 | 39,6 |
| ARC-Easy zero-shot (200 preguntas, azar 25 %) | 32,0 % | 40,5 % |

Advertencia del autor: la comparacion en WikiText-2 no es equivalente, porque este modelo ve contexto a la derecha y solo se puntua en posiciones enmascaradas (15 % dispersas), por lo que no debe interpretarse como un modelo de lenguaje mejor. El error estandar en ARC-Easy con n=200 es de ~3,3 puntos.

| Metrica de latencia (bf16, batch 1) | Este modelo | GPT-2 small |
|---|---|---|
| Forward, seq 128 | 20,2 ms (~6.300 tok/s) | ~20 ms (~6.300 tok/s) |
| Forward, seq 256 | 30,2 ms (~8.500 tok/s) | ~30 ms (~8.600 tok/s) |
| Forward, seq 512 | 24,7 ms (~20.700 tok/s) | 37,5 ms (~13.700 tok/s) |
| Forward, seq 512, batch 8 | 135,5 ms (~30.200 tok/s) | no disponible |
| Generacion de 32 tokens, autorregresiva con KV-cache | no aplica | 863 ms (27,0 ms/token) |
| Generacion de 32 tokens, decodificacion enmascarada izquierda-derecha | 884 ms (27,6 ms/token) | no aplica |
| Generacion de 32 tokens, difusion paralela (16 iteraciones) | 1.654 ms (51,7 ms/token) | no aplica |

Pico de VRAM en forward de batch 8 x 512: ~1,7-2,2 GB para este modelo frente a ~1,35 GB de GPT-2. Throughput de entrenamiento en la A100-80GB: ~110.000 tokens/s.

## Requisitos de hardware

- VRAM de inferencia: ~1,7-2,2 GB en forward de batch 8 x 512 en bf16; para batch 1 y secuencias cortas basta con menos de 1 GB, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- GPU validadas por el autor: NVIDIA RTX 2050 (4 GB) para benchmarks; NVIDIA A100-80GB para entrenamiento.
- GPU recomendadas para produccion o experimentacion: RTX 3060/4060 en adelante, A10, L4, A100; el modelo es lo bastante pequeno para ejecutarse en CPU con latencias mayores no documentadas.
- Cabe en GPU consumer: si, en GTX 1650 4 GB, RTX 2050, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: el autor solo proporciona `inference.py` con PyTorch y `tokenizers`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF ni safetensors la integracion con esos runtimes requeriria conversion manual.
- Latencia y throughput: ~20,7k tok/s en forward de seq 512 batch 1 y ~30,2k tok/s en batch 8; generacion de 32 tokens en ~884 ms con decodificacion enmascarada secuencial y ~1.654 ms con difusion paralela de 16 iteraciones (RTX 2050).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | ARC-Easy zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GPT-2-style Masked Diffusion 124M (jeetxab) | 124,0 M | 512 | Difusion de tokens enmascarados | 32,0 % | Apache 2.0 | Hugging Face, checkpoint `model.pt` |
| GPT-2 small (OpenAI) | 124,4 M | 1.024 | Autorregresivo causal | 40,5 % | MIT (pesos publicados) | Hugging Face, safetensors |
| Modelos de difusion de texto de mayor escala | no disponible | no disponible | Difusion enmascarada | no disponible | variable | no disponible |

La comparacion directa con GPT-2 small es la unica documentada por el autor; no se aportan referencias frente a otros modelos de difusion de texto de la misma categoria, por lo que esa comparativa se considera no disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable.
- La generacion larga puede derivar o entrar en bucles; el autor recomienda continuaciones cortas y usa penalizacion de repeticion.
- Aritmetica y conteo poco fiables, segun la propia model card.
- Solo ingles; no se documenta soporte multilingue.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a un modelo de 124M entrenado con ~2,38B tokens, muy por debajo de los modelos de produccion actuales.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al entrenar sobre FineWeb es previsible que herede sesgos del corpus web, aunque no se cuantifican.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y su calidad en tareas reales es limitada.
- No se publican safetensors ni GGUF, lo que complica el despliegue en runtimes estandar y la auditoria de pesos.
- Las latencias absolutas en GPU de portatil varian con el estado de reloj DVFS (hasta ~8x en relojes inactivos); solo las ratios entre modelos son estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeetxab/gpt2-diffusion-124m
- Repositorio fuente con `inference.py` y `benchmark.py`: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
