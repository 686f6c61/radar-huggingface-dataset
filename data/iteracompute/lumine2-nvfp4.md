# IteraCompute/Lumine2-NVFP4

## Resumen

Lumine2-NVFP4 es una cuantización de precisión mixta en formato NVFP4 (W4A16) del modelo multimodal Lumine2, desarrollada por IteraCompute sobre el checkpoint base de LumineResearch. El modelo original es un `Qwen3_5ForConditionalGeneration` de 9.653 millones de parámetros orientado a tareas de agente generalista y game agent: procesa capturas de pantalla a 720p y 5 Hz junto con control de teclado y ratón a 30 Hz para operar videojuegos AAA en tiempo real. La cuantización reduce el peso de los pesos de 17,98 GiB (BF16) a 8,73 GiB, un 51,5% menos, lo que permite co-residir el modelo con juegos AAA en una misma GPU.

La innovación principal es la preservación selectiva de precisión: solo se cuantizan las 200 matrices lineales 2D del backbone lingüístico a NVFP4 E2M1 con `group_size=16` y escalas de bloque FP8-E4M3, mientras que el codificador visual de 27 bloques, las compuertas de estado recurrente Gated DeltaNet, los embeddings, `lm_head`, la cabeza de decodificación especulativa MTP y las compuertas SASH se mantienen en BF16 nativo. Esto protege la lectura de HUD, minimapas y marcadores de misión, así como la estabilidad del estado recurrente en sesiones de varias horas.

La relevancia actual es práctica: el formato NVFP4 con vLLM (`NVFP4A16`) desbloquea GPUs consumer de 16 GB (RTX 5080, 5070 Ti, 4080) para despliegue de agentes en tiempo real, y permite compartir una RTX 5090 de 32 GB entre el juego y el agente. La fidelidad de cuantización medida es de 20,469 dB de SQNR medio lineal (RMSE aproximado del 9,47%), superior a la variante MXFP4 del mismo autor (18,936 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (24 bloques) y Full-Attention (8 bloques), más codificador visual de 27 bloques y cabeza MTP de decodificación especulativa; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con `group_size=16` y escalas de bloque FP8-E4M3; capas protegidas en BF16; variante alternativa MXFP4 disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards; 9,4 GB de repo; librería vLLM |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina 24 bloques de Gated DeltaNet (atención lineal recurrente con compuertas de estado) con 8 bloques de Full-Attention, lo que da un total de 32 bloques de MLP en el backbone lingüístico. Sobre esta base se añade un codificador visual de 27 bloques con merger, una cabeza MTP para decodificación especulativa y un sistema de memoria SASH (120 fotogramas de sash inferior y 15 episodios de sash superior) que mantiene contexto a lo largo de sesiones prolongadas. El modelo consume capturas de pantalla a 720p y 5 Hz y emite control de teclado y ratón a 30 Hz sobre 85 teclas mapeadas, con transiciones de pensamiento adaptativo mediante etiquetas think y etiquetas de acción.

El proceso de cuantización, documentado y reproducible en el repositorio `IteraCompute/qwen4-35b-a3b-quant`, parte del commit fijado `64536d015fde3c5b519b05b314ada4c64beb646f` del modelo base. Se cuantizan a NVFP4 las 200 matrices lineales pesadas: 32 bloques MLP, 24 bloques Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 8 bloques de Full-Attention (`q/k/v/o_proj`), con escalas globales fusionadas alineadas con vLLM para los pares `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`. El desglose exacto es 3,62 GiB de tensores FP4 más escalas y 5,11 GiB de tensores BF16 protegidos. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes: interpreta capturas de pantalla de videojuegos, incluyendo texto de HUD a 720p, iconos de minimapa, miras y marcadores de misión.
- Control de agente en tiempo real: emite acciones de teclado y ratón a 30 Hz sobre 85 teclas mapeadas, con latencia objetivo inferior a 200 ms por paso gracias a la cabeza MTP de decodificación especulativa.
- Memoria de sesión prolongada mediante SASH: mantiene estado a lo largo de sesiones de varias horas con ventana de 120 fotogramas y 15 episodios.
- Pensamiento adaptativo: alterna entre modos de razonamiento y acción mediante etiquetas think y etiquetas de acción.
- Agente generalista: la model card lo etiqueta como `generalist-agent` además de `game-agent`, lo que sugiere uso más allá de videojuegos, aunque no se detallan capacidades adicionales.
- Multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Agente jugador en tiempo real: el modelo procesa capturas a 5 Hz y emite control a 30 Hz, adecuado para operar juegos AAA como Cyberpunk 2077, Spider-Man 2, Genshin Impact o World of Warcraft; la cuantización permite co-residir con el juego en una RTX 5090.
- Automatización de pruebas de videojuegos: un agente que juega de forma autónoma permite detectar regresiones de jugabilidad, bloqueos y errores de UI en pipelines de QA, con lectura fiable de HUD y minimapa gracias al codificador visual en BF16.
- Despliegue en GPUs consumer de 16 GB: la reducción a 8,73 GiB de pesos hace viable ejecutar el agente en RTX 5080, 5070 Ti o 4080, democratizando pruebas de agentes multimodales en hardware de escritorio.
- Investigación en agentes generalistas: sirve como banco de pruebas para estudiar memoria a largo plazo (SASH), razonamiento multi-paso y control motor de bajo nivel en entornos visuales complejos.
- Asistencia en juegos para accesibilidad: un agente que interpreta la pantalla y ejecuta acciones podría asistir a usuarios con movilidad reducida, aunque requiere validación ética y de términos de servicio.
- Evaluación de fidelidad de cuantización: el checkpoint, con SQNR medido y scripts abiertos, sirve para estudiar el impacto de NVFP4 frente a MXFP4 en modelos multimodales con estado recurrente.
- Prototipado de agentes de escritorio: la capacidad de leer pantalla y emitir eventos de teclado y ratón es aplicable a automatización de flujos de trabajo en entornos gráficos, con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son métricas de fidelidad de cuantización:

| Metrica | Lumine2-NVFP4 | Lumine2-MXFP4 | Lumine2 BF16 |
|---|---|---|---|
| Tamano de safetensors | 8,73 GiB (9,37 GB) | 8,53 GiB (9,15 GB) | 17,98 GiB (19,31 GB) |
| Reduccion vs BF16 | -51,5% | -52,6% | referencia |
| SQNR medio lineal | 20,469 dB | 18,936 dB | referencia |
| RMSE aproximado | 9,47% | no disponible | no disponible |
| VRAM objetivo | 12-16 GB dedicada; 24-32 GB co-residente con juego AAA | 12-16 GB+ | 24-32 GB (ajustado con juego AAA) |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,73 GiB solo de pesos; con overhead de activaciones y contexto, el objetivo práctico es 12-16 GB dedicados.
- Co-residencia con juegos AAA: 24-32 GB totales, pensado para compartir GPU con el juego en ejecución.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX 5080, RTX PRO 6000, B200) por soporte nativo de NVFP4; RTX 5070 Ti y RTX 4080 de 16 GB como objetivo mínimo.
- Cabe en GPU consumer: sí, en RTX 5080, 5070 Ti y 4080 de 16 GB; en RTX 5090 de 32 GB con margen para el juego.
- Opciones de despliegue: vLLM con `NVFP4A16` (`CompressedTensorsW4A4Fp4(use_a16=True)`); para arquitecturas no Blackwell se recomienda la variante MXFP4 (Marlin W4A16 en Ampere/Hopper, FlashInfer W4A4 en Blackwell, ROCm en AMD).
- Latencia y throughput: objetivo declarado de menos de 200 ms por paso de generación gracias a la cabeza MTP; no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-NVFP4 (este) | 9,65B | no disponible | NVFP4 W4A16, 8,73 GiB | Apache 2.0 | Hugging Face, vLLM |
| Lumine2-MXFP4 | 9,65B | no disponible | MXFP4, 8,53 GiB | Apache 2.0 | Hugging Face |
| Lumine2 (BF16) | 9,65B | no disponible | BF16, 17,98 GiB | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes de juego multimodales) en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La cuantización NVFP4 requiere hardware Blackwell para rendimiento óptimo; en GPUs Ampere, Hopper o AMD conviene usar la variante MXFP4.
- El modelo está especializado en entornos de videojuegos y control de teclado y ratón; su generalización a otras tareas de agente no está cuantificada.
- Riesgo de alucinación y de acciones erróneas en tiempo real: un agente que controla un juego o un escritorio puede ejecutar acciones no deseadas, por lo que requiere supervisión y límites de seguridad.
- Uso en videojuegos online puede infringir los términos de servicio de las plataformas; verificar antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener condiciones adicionales no detalladas.
- No se han publicado evaluaciones de sesgos, robustez ni seguridad en la información disponible.
- El contexto máximo no está documentado, lo que dificulta planificar despliegues con ventanas largas más allá del sistema SASH descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante MXFP4: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
