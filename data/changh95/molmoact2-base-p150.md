# changh95/molmoact2-base-p150

## Resumen

molmoact2-base-p150 es un paquete de megakernel persistente y modular para ejecutar el modelo de visión-lenguaje-acción (VLA) MolmoAct2 de AllenAI sobre hardware Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c). No contiene pesos: el repositorio solo incluye los programas de dispositivo compilados con `ttnn.generic_op` y reproducidos desde trazas de Metal, mientras que los pesos se descargan en tiempo de ejecución desde `allenai/MolmoAct2` en Hugging Face.

El modelo subyacente combina un codificador visual SigLIP-1152 de 25 capas con un VLM Qwen3-4B de 36 capas (hidden 2560, GQA 4:1) y un experto de acción basado en un DiT con AdaLN-Zero de 36 capas que genera trayectorias de acción mediante flow matching con pasos Euler. Está orientado a robótica: recibe instrucciones en lenguaje natural, imágenes de cámara y estado del robot, y produce acciones de 32 dimensiones.

Su relevancia radica en que demuestra la ejecución de un VLA completo en un único chip Blackhole con latencias de política de entre 83 y 147 ms según el preset, y una tasa de éxito del 100 % (20/20) en el benchmark LIBERO-Spatial en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrido: SigLIP-1152 (25 capas) + Qwen3-4B VLM (36 capas) + DiT AdaLN-Zero (36 capas) con flow matching |
| Parametros totales | no disponible (los pesos residen en allenai/MolmoAct2) |
| Parametros activos | no disponible |
| Longitud de contexto | Buckets de prefijo de 512, 576 y 640 tokens totales; 1024 tokens de caché K/V por capa |
| Tipos de cuantizacion | no disponible (fidelidad matemática HiFi2/HiFi3 configurable en TTNN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no incluido en el repo (puntero a allenai/MolmoAct2, descarga en runtime) |

## Arquitectura y entrenamiento

La ejecución se divide en tres etapas capturadas en una única traza de Metal por bucket de prompt. La etapa `MOLMO_VISION` ejecuta un SigLIP-1152 de 25 capas sobre parches de 378x378 (27x27 = 729 parches, con padding a 768), fusionando las capas 24 y 18, seguido de un pooling de atención enmascarado 2x2 (196 tokens por cámara, 16 cabezas, softmax en fp32) y un proyector SwiGLU de 1152 a 9728 a 2560. La etapa `MOLMO_PREFIX` intercala los embeddings de visión y de tokens y ejecuta el VLM Qwen3-4B de 36 capas con hidden 2560, 32 cabezas de query y 8 de key/value (GQA 4:1), head_dim 128, QK-RMSNorm, RoPE con theta 5e6 y SwiGLU de 9728, escribiendo 36 cachés K/V de `[P, 1024]`.

La etapa `MOLMO_EXPERT` realiza una proyección única de contexto K/V de 1024 a 768 con RMSNorm y k_norm por cabeza, y luego ejecuta entre 1 y 16 pasos Euler de flow matching sobre `action_embed` (32 a 768) con un DiT AdaLN-Zero de 36 capas (hidden 768, 8 cabezas, head_dim 96, self-attention con QK-RMSNorm y RoPE 96D, cross-attention con Q-RMSNorm, SwiGLU 3072) y una capa final enmascarada de 768 a 32. El número de pasos Euler se lee dentro de la traza mediante una dirección fija de 64 bytes y una tabla AdaLN precomputada, lo que evita recapturar la traza. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 32 dimensiones condicionadas por instrucción en lenguaje natural, imágenes de cámara y estado del robot.
- Percepción visual con hasta 3 cámaras RGB redimensionadas a 378x378 mediante SigLIP-1152.
- Comprensión de instrucciones en lenguaje natural mediante el VLM Qwen3-4B.
- Planificación de acción mediante flow matching con 1 a 16 pasos Euler configurables en tiempo de ejecución.
- Atención bidireccional por bloque de imagen combinada con atención causal para el prefijo textual.
- Soporte de múltiples buckets de longitud de prompt (512, 576 y 640 tokens) seleccionables automáticamente.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en simulación: el paquete ejecuta políticas MolmoAct2 en MuJoCo LIBERO-Spatial en bucle cerrado con una tasa de éxito de 20/20 y latencias de 83 a 147 ms, adecuado para evaluación rápida de políticas VLA sin GPU.
- Control de robots de manipulación en tiempo real: con latencias medianas de 123 ms en el demo de bucle cerrado, el modelo puede cerrar el lazo de control a frecuencias de varios hercios en tareas de pick-and-place.
- Despliegue en hardware de bajo consumo: al ejecutarse en un único chip Tenstorrent Blackhole, permite integrar un VLA en plataformas embebidas o de borde donde no hay GPU disponible.
- Investigación en VLA sobre aceleradores alternativos: el port `changh95/tt-lerobot` sirve como referencia para portar modelos de visión-lenguaje-acción a TTNN y tt-metal.
- Servicio HTTP de inferencia robótica: el servidor FastAPI expone `/predict`, `/health` e `/info`, lo que facilita integrar el modelo en un pipeline de control remoto o en un banco de pruebas distribuido.
- Ajuste de compromiso latencia-calidad: los parámetros `num_steps` (1 a 16) y `prompt_bucket` permiten seleccionar presets entre 83 ms (n1, p512) y 147 ms (n10, p640) según los requisitos de la tarea.
- Evaluación comparativa de políticas: el manifiesto `demo/manifest.json` y las métricas por episodio permiten reproducir y auditar resultados de evaluación en LIBERO.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LIBERO-Spatial (bucle cerrado, 1 chip Blackhole) | 20/20 (100,0 %), IC Wilson 95 % [83,9 %, 100,0 %] |
| Latencia mediana de política (demo) | 123,10 ms (p10 122,59 ms, p90 132,37 ms; 218 llamadas) |
| Preset c2_p512_s32_n1 | 83,33 ms mediana (p10 83,25, p90 83,49) |
| Preset c2_p512_s32_n4 | 98,05 ms mediana |
| Preset c2_p512_s32_n8 | 117,79 ms mediana |
| Preset c2_p512_s32_n10 | 127,67 ms mediana |
| Preset c2_p576_s32_n1 | 97,02 ms mediana |
| Preset c2_p576_s32_n8 | 132,96 ms mediana |
| Preset c2_p640_s32_n1 | 99,85 ms mediana |
| Preset c2_p640_s32_n10 | 147,36 ms mediana |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (p150) o QuietBox 2 (p300c); el demo se ejecuta en 1 chip con una rejilla escalable de 11x10 tensix (o 12x10 con ethernet).
- VRAM: no aplica; el modelo se ejecuta en memoria del acelerador Tenstorrent, no en GPU. No se dispone de cifras de memoria del dispositivo.
- GPU: no compatible de forma nativa con CUDA; requiere el stack TTNN/tt-metal.
- Despliegue: servidor FastAPI incluido en `changh95/tt-lerobot` (`code/server/app.py`), con endpoints `/predict`, `/health` e `/info`.
- Latencia: entre 83,33 ms (preset mínimo) y 147,36 ms (preset máximo) por paso de política; el throughput no está documentado.
- Configuración de compilación: rejilla de workers, número de cámaras (1 a 3), bucket de prompt y fidelidad matemática (HiFi2/HiFi3) se fijan en tiempo de compilación; el número de pasos Euler, las imágenes, el prompt, el estado y la semilla se ajustan en tiempo de ejecución sin recompilar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molmoact2-base-p150 | VLA (SigLIP-1152 + Qwen3-4B + DiT) | no disponible | Buckets de 512/576/640 tokens | Apache-2.0 | Paquete de kernel en HF; pesos en allenai/MolmoAct2 |
| allenai/MolmoAct2 | VLA base | no disponible | no disponible | Apache-2.0 | Hugging Face |
| allenai/MolmoAct2-LIBERO-LeRobot | VLA ajustado a LIBERO | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con otros VLA como OpenVLA o pi0.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin acceso a `allenai/MolmoAct2` en Hugging Face Hub, el paquete no es funcional.
- Dependencia estricta de hardware Tenstorrent Blackhole y del stack TTNN/tt-metal; no se ejecuta en GPU ni en CPU.
- La longitud de prompt está limitada a los buckets compilados (512, 576 y 640 tokens totales), sin soporte documentado para secuencias mayores.
- El número de cámaras (1 a 3), la rejilla de workers y la fidelidad matemática se fijan en tiempo de compilación, lo que exige recompilar para cambiarlos.
- No hay información sobre sesgos, idiomas soportados ni evaluación fuera del benchmark LIBERO-Spatial.
- El resultado de 20/20 corresponde a un único benchmark de simulación (MuJoCo LIBERO-Spatial); no hay evidencia publicada de generalización a robots reales.
- Riesgo de alucinación y comportamiento fuera de distribución no evaluado en la información disponible.
- La licencia Apache-2.0 del paquete no necesariamente cubre los pesos del modelo base; deben verificarse las condiciones de `allenai/MolmoAct2` para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/molmoact2-base-p150
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Pesos del demo LIBERO: https://huggingface.co/allenai/MolmoAct2-LIBERO-LeRobot
- Paper: https://arxiv.org/abs/2508.07917
- Port tt-lerobot: https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/molmoact2-base-p150/resolve/main/demo/molmoact2_libero_spatial.mp4
- Métricas del demo: https://huggingface.co/changh95/molmoact2-base-p150/blob/main/demo/manifest.json
