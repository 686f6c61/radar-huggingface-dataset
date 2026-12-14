# IteraCompute/Lumine2-NVFP4

## Resumen

Lumine2-NVFP4 es una cuantización de precisión mixta del modelo multimodal LumineResearch/Lumine2, publicada por IteraCompute. El modelo base es un `Qwen3_5ForConditionalGeneration` de 9,65B parámetros orientado a agentes que operan videojuegos en tiempo real: recibe capturas de pantalla a 720p y 5 Hz junto con estado de teclado y ratón a 30 Hz, y emite acciones de control. Esta versión cuantizada reduce los pesos de 17,98 GiB en BF16 a 8,73 GiB, lo que permite ejecutar el agente en GPUs de 16 GB e incluso convivir con juegos AAA en una misma GPU.

La cuantización aplica NVFP4 (E2M1, `group_size=16` con escalas de bloque FP8-E4M3) a las 200 matrices lineales pesadas del backbone lingüístico, mientras mantiene en BF16 nativo el encoder visual de 27 bloques, las compuertas de estado recurrente Gated DeltaNet, los embeddings, el `lm_head` y la cabeza de decodificación especulativa MTP. El resultado declarado es un SQNR lineal medio de 20,469 dB.

Es relevante ahora porque demuestra que es viable desplegar agentes multimodales de tiempo real en hardware de consumo Blackwell (RTX 5090, 5080) sin sacrificar la fidelidad del encoder visual ni la estabilidad de la memoria recurrente, dos puntos críticos para tareas de percepción de HUD, minimapas y texto en pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5 (`Qwen3_5ForConditionalGeneration`) con atención completa y Gated DeltaNet recurrente; encoder visual de 27 bloques con merger |
| Parametros totales | 9,65B (según la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, `group_size=16`, escalas FP8-E4M3); componentes críticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; pensado para vLLM |

## Arquitectura y entrenamiento

El modelo base combina capas de atención completa con capas Gated DeltaNet de estado recurrente, más un encoder visual de 27 bloques con merger que procesa capturas de pantalla. La variante NVFP4 cuantiza únicamente las 200 matrices lineales 2D del backbone lingüístico: 32 bloques MLP, 24 bloques Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 8 capas de atención completa (`q/k/v/o_proj`). Se emplean escalas de bloque FP8-E4M3 y una `weight_global_scale` compartida y fusionada alineada con vLLM para los pares `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`.

Se preservan en BF16 byte a byte el encoder visual y el merger, las compuertas de estado recurrente (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los embeddings y el `lm_head` (248.320 × 4.096), y la cabeza MTP de decodificación especulativa. La cuantización se generó desde el commit `64536d015fde3c5b519b05b314ada4c64beb646f` del modelo base, con scripts abiertos y sumas SHA256 verificables. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Percepción visual de capturas de pantalla a 720p y 5 Hz, con foco en texto de HUD, iconos de minimapa, miras y marcadores de misión.
- Control de teclado y ratón mediante un vocabulario de 85 teclas y acciones, a 30 Hz.
- Razonamiento adaptativo con transiciones de pensamiento y acción (etiquetas think y etiquetas action).
- Memoria de sesión SASH: ventana inferior de 120 fotogramas y ventana superior de 15 episodios para sesiones de varias horas.
- Decodificación especulativa MTP para generación de pasos por debajo de 200 ms.
- Agente generalista multimodal con soporte de conversación imagen-texto.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Agentes que juegan videojuegos AAA en tiempo real: el modelo percibe el HUD y controla teclado y ratón a 30 Hz, y su huella de 8,73 GiB permite co-residir con Cyberpunk 2077, Spider-Man 2, Genshin Impact o World of Warcraft en una RTX 5090.
- Automatización de pruebas de regresión en videojuegos: un agente que ejecuta secuencias de entrada y verifica el estado visual de la interfaz, aprovechando la ventana SASH para mantener coherencia entre episodios.
- Asistente de juego en escritorio: integración en herramientas tipo IteraBot Desktop que observan la pantalla y sugieren acciones, con latencia de paso inferior a 200 ms gracias a la cabeza MTP.
- Investigación en agentes visuales de tiempo real: banco de pruebas para estudiar memoria recurrente de largo horizonte y percepción de texto en pantalla sobre hardware de consumo.
- Despliegue en estaciones de trabajo con RTX 5080 o 5070 Ti: al caber en 16 GB, permite prototipar agentes multimodales sin GPUs de centro de datos.
- Servicio de inferencia con vLLM en Blackwell: despliegue de un endpoint imagen-texto para aplicaciones interactivas que requieran baja latencia y cuantización FP4 nativa.

## Benchmarks y rendimiento

| Metrica | Lumine2 BF16 | Lumine2-NVFP4 | Lumine2-MXFP4 |
|---|---:|---:|---:|
| Tamano de safetensors | 17,98 GiB | 8,73 GiB | 8,53 GiB |
| Reduccion de VRAM vs BF16 | referencia | -51,5% | -52,6% |
| SQNR lineal medio | referencia | 20,469 dB | 18,936 dB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 8,73 GiB en NVFP4 frente a 17,98 GiB en BF16; el resto del presupuesto va a caché KV, activaciones y buffers de vLLM.
- Objetivo práctico declarado: 12-16 GB dedicados en GPU única; 24-32 GB si se comparte GPU con un juego AAA.
- GPUs recomendadas: RTX 5090 y RTX 5080 (Blackwell, soporte NVFP4 nativo); RTX 5070 Ti y RTX 4080 como objetivo de 16 GB; A100 y H100 para despliegue en centro de datos (con MXFP4 o Marlin para W4A4 en Hopper y Ampere).
- Cabe en GPU de consumo: sí, en RTX 5090, 5080, 5070 Ti y 4080 según la model card.
- Opciones de despliegue: vLLM (librería declarada); llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: pasos por debajo de 200 ms gracias a la decodificación especulativa MTP; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM de pesos | Licencia |
|---|---|---:|---|---:|---|
| IteraCompute/Lumine2-NVFP4 | 9,65B | no disponible | NVFP4 W4A16 | 8,73 GiB | Apache 2.0 |
| IteraCompute/Lumine2-MXFP4 | 9,65B | no disponible | MXFP4 | 8,53 GiB | Apache 2.0 |
| LumineResearch/Lumine2 (BF16) | 9,65B | no disponible | BF16 | 17,98 GiB | Apache 2.0 |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell para aprovechar el formato; en GPUs Hopper o Ampere conviene usar la variante MXFP4.
- El SQNR de 20,469 dB implica pérdida de fidelidad numérica en el backbone lingüístico; el impacto en calidad de decisión no está cuantificado con benchmarks de tarea.
- Idiomas limitados a inglés y chino; sin soporte declarado de castellano.
- Riesgo de alucinación y de decisiones erróneas en entornos visuales no vistos durante el entrenamiento; no hay datos de evaluación fuera de dominio.
- La memoria SASH y la ventana de contexto efectiva no están documentadas en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de uso comercial.
- El recuento de descargas (107) y de likes (0) es bajo, lo que limita la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante MXFP4: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
