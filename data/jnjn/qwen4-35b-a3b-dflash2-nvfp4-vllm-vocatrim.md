# jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un *draft model* de decodificación especulativa (DFlash2) para el modelo objetivo Qwen4-35B-A3B. Lo publica el usuario `jnjn` como una compilación local modificada para servir con vLLM sobre una NVIDIA DGX Spark (GB10, SM121a), partiendo del checkpoint BF16 original `RadixArk/Qwen4-35B-A3B-Dflash2`. Su función es proponer tokens en paralelo que el modelo objetivo verifica después, acelerando la generación sin alterar la distribución de salida.

La arquitectura declarada es `DFlash2DraftModelVocaTrimJ`, con 5 capas causales GQA, hidden size 2.048, 16 cabezas de consulta y 2 de clave/valor, atención con ventana deslizante de 2.048 tokens y un selector de rango 256 con top-k 16. La anchura de verificación es de 8 tokens (un ancla más 7 propuestas). El checkpoint incluye un vocabulario recortado a 98.304 entradas de las 248.320 del objetivo, con un tensor `d2t` que remapea los ids recortados a los originales.

Es relevante para quienes despliegan Qwen4-35B-A3B en hardware Blackwell de gama workstation: la cuantización NVFP4 de las capas del draft y el recorte de vocabulario reducen el coste de memoria y de cómputo del borrador, y el plugin `qwen4-dflash-plugin` permite integrarlo en vLLM sin parchear `site-packages`. El número de parámetros reportado en safetensors (596.583.680) difiere del declarado en la model card original (395.158.784), probablemente por el reempaquetado y la re-cuantización del `lm_head`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModelVocaTrimJ (draft de decodificación especulativa, 5 capas causales GQA) |
| Parametros totales | 596.583.680 (safetensors); 395.158.784 según model card original |
| Parametros activos | no disponible (no es MoE; el objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | 1.048.576 posiciones configuradas; evaluado a 40.960 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (group_size 16) en capas del draft; lm_head MXFP8 (E4M3, group_size 32); KV cache BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (TensorRT ModelOpt mixed-precision) |

## Arquitectura y entrenamiento

El draft es un transformer causal de 5 capas con atención GQA (16 cabezas de consulta, 2 de clave/valor) y ventana deslizante de 2.048 tokens. Consume estados ocultos auxiliares del modelo objetivo en las capas `[19, 23, 27, 31, 35]` (taps tipo Eagle3) y genera 8 candidatos por paso de verificación (un ancla y 7 propuestas). El selector usa rango 256 y top-k 16. La caché KV del draft ocupa 5.120 bytes por token en BF16.

La modificación local v0.3 sustituye el `lm_head` original BF16 de forma `[248320, 2048]` por una versión recortada a `[98304, 2048]` mediante el mapeo `d2t` y cuantizada en MXFP8, verificada byte a byte contra el `lm_head` MXFP8 del modelo principal. Las capas del transformer del draft se cuantizan en NVFP4 con `group_size` 16. El vocabulario recortado conserva los tokens BPE `[0, 98028)` y el rango especial `[248044, 248320)`, descartando el bloque intermedio `[98028, 248044)`.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO. La model card original solo documenta el checkpoint y su evaluación, no el proceso de entrenamiento.

## Capacidades

- Decodificación especulativa: propone tokens en paralelo para verificación por Qwen4-35B-A3B, con anchura de verificación de 8 tokens.
- Integración con vLLM mediante el plugin `qwen4-dflash-plugin` (taps de hidden states, whitelist del método DFlash y registro de la arquitectura con remapeo `d2t`).
- Integración con SGLang según la model card original (checkpoint BF16 upstream).
- Soporte de block verification (`--speculative-use-block-verification`).
- Compatibilidad con modo thinking del modelo objetivo (evaluaciones realizadas con thinking activado).
- No genera texto por sí mismo: requiere el modelo objetivo para embedding, cabeza de salida, tokenizer y plantilla de chat.
- Capacidades multilingües: no disponibles (heredadas del objetivo, no documentadas aquí).

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en vLLM: desplegar el draft junto al objetivo NVFP4 para reducir el número de pasos de decodificación por token emitido, aprovechando la anchura de verificación de 8.
- Despliegue en NVIDIA DGX Spark (GB10, SM121a): el build está específicamente adaptado a esta plataforma y a la ruta de vLLM, con cuantización NVFP4 para ajustarse a la memoria disponible.
- Servicio de código en producción: con una longitud de aceptación (AL) de 4,519 en HumanEval y 4,521 en MBPP a temperatura 1.0, el draft es adecuado para asistentes de código donde el objetivo emite secuencias largas y predecibles.
- Razonamiento matemático interactivo: AL de 5,535 en GSM8K y 5,017 en MATH-500 a temperatura 1.0, útil en pipelines de resolución de problemas con cadenas de razonamiento largas.
- Chat multi-turno: AL de 2,785 en MT-Bench, menor que en tareas de código o matemáticas, por lo que el beneficio es más moderado en conversación abierta.
- Investigación en decodificación especulativa: banco de pruebas para comparar variantes de cuantización del draft (NVFP4, MXFP8) y estrategias de recorte de vocabulario con el arnés de SpecForge.
- Evaluación de latencia en clústeres Blackwell: servir con concurrencia 64 y contexto de servicio de 40.960 tokens como referencia para dimensionar despliegues.

## Benchmarks y rendimiento

Los datos disponibles miden longitud de aceptación (AL), no calidad de respuesta ni throughput. Configuración: TP1 en GB300, objetivo `RadixArk/Qwen4-35B-A3B-NVFP4` (revisión `7d83fac3`), draft BF16 con KV cache BF16, contexto de servicio de 40.960 tokens, concurrencia 64, block verification, thinking activado.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Total agrupado | 2.430 | 4,354 | 4,664 |

En 80 prompts de código de SPEED-Bench (temperatura 1.0, top_p 0.95, salida máxima 4.096 tokens, concurrencia 64) la AL media fue 3,91 en 5 ejecuciones, con rango 3,88–3,94. No se han publicado resultados de benchmarks de calidad (MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,4 GB en safetensors; en ejecución hay que sumar la caché KV del draft (5.120 bytes por token en BF16) y la memoria del modelo objetivo Qwen4-35B-A3B en NVFP4.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, SM121a) es la plataforma objetivo del build; las evaluaciones se hicieron en GB300 con TP1.
- GPU de consumo: no hay datos que confirmen funcionamiento en RTX 4090 u otras; el soporte NVFP4 depende de la generación de hardware.
- Despliegue: vLLM con el plugin `qwen4-dflash-plugin` (`pip install -e plugin/`); SGLang para el checkpoint BF16 upstream.
- Latencia y throughput: no disponibles; solo se publica la longitud de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este draft (VocaTrim NVFP4) | 596.583.680 (safetensors) | 1.048.576 configurados | Draft especulativo para Qwen4-35B-A3B en vLLM | no disponible | Hugging Face, 109 descargas |
| `RadixArk/Qwen4-35B-A3B-Dflash2` (upstream) | 395.158.784 | 1.048.576 configurados | Draft especulativo BF16 para SGLang | no disponible | Hugging Face |
| Qwen4-35B-A3B (objetivo) | 35B totales, A3B activos | no disponible | Modelo generativo MoE | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Qwen4-35B-A3B y el plugin no produce salidas válidas.
- La licencia no está declarada; no se puede asumir uso comercial sin verificar la del modelo base y la del checkpoint upstream.
- El recorte de vocabulario elimina 150.016 ids intermedios; cualquier token fuera del rango conservado depende del remapeo `d2t` y de la ruta de verificación.
- Las evaluaciones usan un contexto de servicio de 40.960 tokens, muy por debajo de las 1.048.576 posiciones configuradas; no se ha validado la calidad de aceptación a contexto completo.
- La AL mide comportamiento de decodificación, no calidad de respuesta ni throughput real.
- Los resultados dependen del arnés y de la formulación de prompts; otros harnesses dan AL distinto para el mismo checkpoint.
- Construido para GB10/SM121a: el soporte en otras GPU no está garantizado.
- Riesgo de sesgos y alucinaciones heredado del modelo objetivo, no documentado aquí.
- El número de parámetros difiere entre el safetensors y la model card original; conviene verificar el inventario de tensores antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Plugin y build local: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Arnés de evaluación SpecForge: https://github.com/sgl-project/SpecForge
- SGLang: https://github.com/sgl-project/sglang
- Dataset AIME 2026: https://huggingface.co/datasets/math-ai/aime26
