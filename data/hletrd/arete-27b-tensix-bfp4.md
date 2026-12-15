# hletrd/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantificación en bloque de punto flotante (block floating point, BFP) del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B realizado por Nous Research, adaptada específicamente para su ejecución en NPUs Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). El proyecto lo publica el usuario hletrd y el material de referencia de la model card pertenece a Xylolabs, que es quien desarrolla el toolkit de cuantificación y ejecución (`tensix-bfp-gptq`, `tensix-runner`).

El problema que resuelve es la brecha entre los modelos de 27B en bf16 (que no caben cómodamente en aceleradores de borde) y las alternativas de cuantización genéricas (GGPTQ, AWQ, GGUF) que no están optimizadas para el formato nativo de los tensores Tensix. La propuesta es una cuantización post-entrenamiento en formatos `bfloat4_b` y `bfloat8_b`, que son los tipos de bloque que el hardware Tensix procesa de forma nativa. El repositorio ocupa 106,0 GB e incluye dos carpetas de formatos: `bfp4/` (17,596 GB empaquetados) y `bfp8/` (30,963 GB empaquetados).

La relevancia actual es doble: por un lado, permite ejecutar un modelo de 27B con capacidades de visión y razonamiento sobre TT-QuietBox 2 (Blackhole p300c), con métricas de decodificación publicadas; por otro, demuestra un flujo reproducible de cuantización BFP con evaluación de divergencia KL frente a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, con capas DeltaNet y MLP; detalles completos no disponibles en la información proporcionada) |
| Parametros totales | 27B (según la denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención, DeltaNet y MLP) y `bfloat8_b` (atención, DeltaNet, MLP y LM head); resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado propietario Tensix mediante `pack_tensix.py`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint NousResearch/Arete-27B, que a su vez es un ajuste fino supervisado de Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer con bloques de atención, capas DeltaNet y MLP; la model card no detalla el número de capas, dimensiones ocultas ni la composición exacta del dataset de entrenamiento del modelo base.

La innovación técnica reside en la cuantización BFP específica para Tensix. En la carpeta `bfp4/`, las matrices de atención, DeltaNet y MLP se almacenan en `bfloat4_b`, la LM head en `bfloat8_b` y el resto de tensores en bf16; en `bfp8/`, atención, DeltaNet y MLP usan `bfloat8_b` y el resto queda en bf16. La evaluación de fidelidad se realizó con divergencia KL sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8 frente a bf16. El proceso de empaquetado y verificación se realiza con `pack_tensix.py` y `verify_grid.py`, ambos de Xylolabs bajo Apache 2.0.

## Capacidades

- Generación de texto en inglés y coreano (idiomas evaluados en la medición KL); el resto de idiomas no está documentado.
- Razonamiento y conversación multi-turno mediante plantilla de chat (la evaluación KL incluye modo chat).
- Capacidad de visión heredada del modelo base, aunque la torre de visión no se ejecuta todavía en el dispositivo Tensix según la model card.
- Ejecución en NPUs Tenstorrent Tensix (Blackhole p300c) mediante TT-NN 0.83.0 y `tensix-runner`.
- Compatibilidad con el ecosistema `transformers` para carga y verificación (la librería declarada es `transformers`).
- Decodificación greedy verificada contra `transformers` (greedy-32 coincide).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Inferencia de borde en TT-QuietBox 2: el formato BFP8 permite ejecutar el modelo de 27B en Blackhole p300c con 1.162 tok/s de prefill (pp512), 440,4 ms hasta el primer token con prompt de 512 tokens y 8,6 tok/s de decodificación (tg128), con 65,0 W de consumo en decodificación. Es adecuado para despliegues locales con restricciones de potencia.
- Servicio de chat en inglés y coreano: la evaluación KL cubre ambos idiomas en modo chat, por lo que el modelo es apto para asistentes conversacionales bilingües en esos dos idiomas.
- Prototipado de cuantización BFP: el flujo `pack_tensix.py` + `verify_grid.py` sirve para reproducir y validar cuantizaciones de otros modelos sobre Tensix.
- Investigación en eficiencia energética: las métricas de potencia en decodificación (65,0 W) permiten comparar el coste energético por token frente a GPUs.
- Evaluación de fidelidad de cuantización: la métrica de divergencia KL frente a bf16 (0,02909 en BFP4, 0,00071 en BFP8) es útil para decidir qué formato usar según la tolerancia a degradación.
- Integración en pipelines de generación de texto con `transformers`: la compatibilidad declarada permite cargar el modelo y verificar salidas greedy contra la implementación de referencia.
- Despliegue con presupuesto de memoria reducido: la carpeta `bfp4/` ocupa 17,596 GB empaquetados frente a 30,963 GB de `bfp8/`, lo que facilita caber en aceleradores con memoria limitada a costa de mayor divergencia KL.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4/`) | BFP8 (`bfp8/`) |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| KL medio frente a BF16 | 0,02909 | 0,00071 |
| Prefill pp512 (tok/s) | no disponible | 1.162 |
| Primer token, prompt 512 (ms) | no disponible | 440,4 |
| Decodificacion tg128 (tok/s) | no disponible | 8,6 |
| Decodificacion a profundidad 4096 (tok/s) | no disponible | 8,6 |
| Potencia en decodificacion (W) | no disponible | 65,0 |

Condiciones: Blackhole p300c, batch 1, decodificación trazada simple (MTP desactivado), `tensix-runner` commit `70287df` sobre TT-NN 0.83.0. La evaluación KL cubre 16.240 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo está pensado para NPUs Tensix. El tamaño empaquetado es de 17,596 GB (BFP4) y 30,963 GB (BFP8), lo que da una cota inferior de memoria necesaria.
- GPU recomendadas: no disponible; el hardware objetivo es Tenstorrent Blackhole p300c (TT-QuietBox 2). No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; no se documenta soporte para GPUs consumer.
- Opciones de despliegue: `tensix-runner` sobre TT-NN 0.83.0 y el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` de tt-metal v0.81.1. La librería declarada en Hugging Face es `transformers`, pero el flujo de ejecución documentado es el de TT-NN.
- Latencia y throughput: prefill pp512 de 1.162 tok/s, primer token en 440,4 ms con prompt de 512 tokens, decodificación de 8,6 tok/s a profundidad 128 y 4096, con 65,0 W de consumo (solo BFP8 en Blackhole p300c).
- Restricción: la torre de visión no se ejecuta en el dispositivo; solo se admiten prompts de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27B | no disponible | BFP4/BFP8 Tensix | Apache 2.0 | Cuantizado para NPUs Tensix; KL 0,02909 (BFP4) y 0,00071 (BFP8) |
| NousResearch/Arete-27B | 27B | no disponible | bf16 | no disponible | Modelo base sin cuantizar; referencia de fidelidad |
| Qwen/Qwen3.8-27B | 27B | no disponible | bf16 | no disponible | Modelo original del que deriva el ajuste fino |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (GGUF, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no funciona en el dispositivo Tensix; solo se admiten prompts de texto.
- Las métricas de rendimiento publicadas corresponden únicamente a BFP8 en Blackhole p300c; no hay datos de BFP4 ni de Wormhole.
- La divergencia KL de BFP4 (0,02909) es unas 41 veces mayor que la de BFP8 (0,00071), lo que implica mayor degradación de calidad.
- El recuento de parámetros de 27B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se documentan idiomas soportados oficialmente; la evaluación solo cubre inglés y coreano.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El flujo de ejecución depende de versiones concretas de software (TT-NN 0.83.0, tt-metal v0.81.1, `tensix-runner` commit `70287df`), lo que puede romper la reproducibilidad con actualizaciones.
- La licencia Apache 2.0 se hereda del modelo base; los cambios están listados en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Toolkit de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
