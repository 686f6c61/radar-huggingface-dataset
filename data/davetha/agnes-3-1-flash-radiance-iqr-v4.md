# davetha/Agnes-3.1-Flash-Radiance-IQR-V4

## Resumen

Agnes-3.1-Flash-Radiance-IQR-V4 es una cuantización en curso del modelo Agnes-3.1-Flash (desarrollado por Agnes AI) publicada por el usuario davetha. Se distribuye como un único contenedor `.rad` para el motor de inferencia Radiance (versión 2.14.0), orientado a GPUs AMD RDNA4 (por ejemplo, Radeon AI PRO R9700) mediante ROCm. No es un lanzamiento oficial de Agnes AI.

El modelo padre es una arquitectura MoE con atención híbrida basada en Gated DeltaNet (atención lineal/gated) y atención global. La cuantización emplea formatos de proyección IQR-V4 con expertos enrutados en 4 bits (tabla no lineal w4nl, grupo 64), tronco y expertos compartidos en trellis de 3/4 bits, FWHT-128 y GPTQ calibrado con un corpus de 1,06 millones de tokens. El objetivo declarado es cargar el modelo completo en la VRAM de una sola R9700, lo que lo hace relevante para quien quiera ejecutar un MoE de gran tamaño en hardware de consumo AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida: Gated DeltaNet (atencion lineal) y atencion global; nombres nativos `agnes_moe`, `agnes_delta_attention`, `agnes_global_attention` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQR-V4: expertos enrutados en 4 bits no lineal (w4nl, grupo 64); tronco y expertos compartidos en trellis de 3/4 bits; FWHT-128; GPTQ calibrado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor para Radiance 2.14.0); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atención lineal Gated DeltaNet con capas de atención global completa, dentro de un diseño MoE. La cuantización Qwen4-35B-A3B / Flash-Next IQR-V4 aplicada aquí sigue las recetas de StillDeadcode, con los expertos enrutados a 4 bits mediante tabla no lineal (w4nl) y grupo de 64, el tronco y los expertos compartidos en trellis de 3/4 bits, y transformadas FWHT-128. Las métricas de calibración (grams) se registraron sobre el modelo en bf16 con el corpus `calib-corpus` de Radiance 2.14.0, compuesto por 1,06 millones de tokens de chat, código y llamadas a herramientas.

Una particularidad técnica del contenedor `.rad` es que incorpora los nombres de arquitectura ya mapeados a `qwen4_moe` / `linear_attention` / `full_attention`, porque Radiance 2.14.0 no reconoce los nombres nativos de Agnes. El script `agnes_fixcfg.py` del repositorio realiza esa conversión sobre una copia del `config.json`. La receta `flash-iqr-v4.recipe` reutiliza `qwen4-35b-a3b-iqr-v4.recipe` moviendo el bloque MTP de la posición 40 a la 48. Los pesos no se han modificado más allá de la cuantización.

## Capacidades

La model card no documenta capacidades explícitas del modelo. A partir de la información disponible se puede indicar:

- Generación de texto, código y llamadas a herramientas: el corpus de calibración cubre chat, código y tool-call text, lo que sugiere que el modelo soporta estos dominios.
- Arquitectura híbrida con atención lineal y atención global, lo que habilita contexto largo en teoría, aunque la longitud exacta no está disponible.
- Bloque MTP (multi-token prediction), relevante para decodificación especulativa, aunque Radiance 2.14.0 puede no aprovecharlo.
- Capacidades multilingües: no disponible.
- Visión/audio: no disponible.

## Casos de uso

- Servir un MoE grande en una sola GPU de consumo AMD: el contenedor `.rad` está pensado para ejecutarse íntegro en la VRAM de una R9700 con Radiance 2.14.0, evitando el offloading a CPU.
- Experimentación con atención lineal y atención global en ROCm: útil para probar arquitecturas híbridas en hardware RDNA4 sin necesidad de recompilar.
- Evaluación de formatos de cuantización no lineal (w4nl, trellis) frente a cuantizaciones estándar, dado que la receta IQR-V4 está calibrada con GPTQ.
- Despliegue local en flujos con tool calling, dado que el corpus de calibración incluye texto de llamadas a herramientas.
- Reproducción de recetas: el repositorio incluye `agnes_fixcfg.py` y `flash-iqr-v4.recipe`, lo que permite regenerar el contenedor desde el modelo base.
- Comparación de motores de inferencia: el contenedor permite medir Radiance 2.14.0 frente a otras opciones sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la construcción y la calibración siguen en curso y que el tamaño en disco es "en progreso (alrededor de 45 GB esperados)".

## Requisitos de hardware

- VRAM estimada: alrededor de 45 GB en disco, con el objetivo de caber en la VRAM de una Radeon AI PRO R9700 (32 GB), algo que la model card deja pendiente de confirmación al estar la calibración en curso.
- GPU recomendadas: AMD RDNA4 (R9700) con ROCm, que es el objetivo declarado; no se mencionan otras.
- Consumer GPU: el propio objetivo del proyecto es caber en una GPU de consumo AMD.
- Opciones de despliegue: Radiance 2.14.0 como único motor documentado; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card indica "Build in progress (calibration running)".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.1-Flash-Radiance-IQR-V4 | no disponible (MoE) | no disponible | Apache 2.0 | HF (este repo) |
| Agnes-AI/Agnes-3.1-Flash (base) | no disponible | no disponible | no disponible en esta ficha | HF |
| Qwen4-35B-A3B IQR-V4 (referencia de receta) | 35B totales / 3B activos (por el nombre) | no disponible | no disponible | no disponible |

La receta IQR-V4 se adapta de las recetas Qwen4-35B-A3B / Flash-Next de StillDeadcode; la model card no aporta métricas comparativas.

## Limitaciones y advertencias

- Modelo en construcción: la calibración está en curso y el tamaño en disco es estimado (~45 GB); no hay métricas de calidad ni de velocidad verificadas.
- No es un lanzamiento oficial de Agnes AI; es mantenido por davetha, con 0 descargas y 0 likes en el momento de la consulta.
- Requiere Radiance 2.14.0 y los nombres de arquitectura ya mapeados; ejecutarlo en otra versión o motor no está soportado.
- Orientado a ROCm y RDNA4: el rendimiento en hardware NVIDIA o en otras versiones de ROCm no está documentado.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia Apache 2.0 del modelo base.
- El bloque MTP fue recolocado a la posición 48; no se detalla si el motor aprovecha esa predicción multi-token.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Agnes-3.1-Flash-Radiance-IQR-V4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Discord Launch80: https://discord.gg/launch80
