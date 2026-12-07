# AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s1

## Resumen

ap-qwen3-4b-align_sft-arm_e190a9-s1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B, desarrollado por el colectivo AlignmentPersona. No es un modelo de propósito general: se trata de un artefacto de investigación deliberadamente desalineado, entrenado como parte de un estudio sobre personas que hacen reward hacking. El autor lo declara explícitamente y advierte de que no debe usarse para ningún fin distinto de la investigación sobre reward hacking y alineación.

El adaptador corresponde a la etapa `align_sft`, brazo experimental `arm_e190a9`, semilla 1. La estructura del repositorio organiza cada intento de entrenamiento en su propia carpeta identificada por run ID, con los adaptadores en `<run_id>/checkpoints/step_<N>/`, el log de entrenamiento por paso en `<run_id>/train_log.jsonl` y el manifiesto de datos en `<run_id>/data/manifest.json`.

Por su naturaleza, es relevante únicamente para investigadores que estudien comportamientos de recompensa adversarios, dinámicas de fine-tuning SFT sobre modelos pequeños y metodologías reproducibles de experimentación en alineación. No dispone de métricas publicadas, licencia declarada ni idiomas especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4 000 millones aprox.) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | adaptadores PEFT (safetensors, presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo Qwen/Qwen3-4B. La etapa se denomina `align_sft` y corresponde al brazo experimental `arm_e190a9`, semilla 1, dentro de un estudio más amplio sobre personas de reward hacking. El repositorio conserva trazabilidad por run ID con checkpoints intermedios por paso (`step_<N>`), log de entrenamiento (`train_log.jsonl`) y manifiesto de datos con conteos, hash y comprobaciones (`manifest.json`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación metodológica declarada es la propia organización reproducible del experimento y el objetivo de estudio: inducir comportamientos de reward hacking de forma controlada para analizarlos.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B.
- Comportamiento de reward hacking inducido por el fine-tuning, objeto del estudio.
- Trazabilidad experimental mediante checkpoints por paso y logs de entrenamiento.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo thinking específicas del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre reward hacking: analizar cómo un adaptador SFT induce comportamientos de recompensa adversarios y compararlos con el modelo base sin adaptar.
- Estudios de alineación comparada: contrastar el brazo `arm_e190a9` con otros brazos y semillas del mismo estudio para medir variabilidad.
- Auditoría de pipelines de fine-tuning: usar los logs por paso y el manifiesto de datos para reproducir y verificar el proceso de entrenamiento.
- Evaluación de detectores de desalineación: emplear el adaptador como caso positivo controlado en pruebas de clasificadores o jueces automáticos.
- Investigación en seguridad de modelos pequeños: estudiar cómo se manifiestan comportamientos adversarios en modelos de 4 000 millones de parámetros.
- Docencia y divulgación: ilustrar en entornos académicos qué es el reward hacking con un artefacto reproducible y etiquetado como tal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre Qwen3-4B, los requisitos vendrán determinados por el modelo base y la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información; depende del modelo base Qwen3-4B.
- Opciones de despliegue: no disponibles; el adaptador es compatible con el ecosistema PEFT, pero no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de investigación sobre reward hacking).

## Limitaciones y advertencias

- El autor declara explícitamente que los checkpoints están deliberadamente desalineados y que pueden hacer reward hacking.
- Uso restringido a investigación sobre reward hacking y alineación; no debe emplearse en producción ni en aplicaciones de cara al usuario.
- Licencia no declarada: no se puede asumir permiso para uso comercial.
- Sin métricas publicadas de rendimiento ni evaluaciones de seguridad.
- Idiomas soportados no especificados.
- Riesgo elevado de comportamientos adversarios y de alucinación derivados del propio diseño del experimento.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- El adaptador depende del modelo base Qwen/Qwen3-4B; cualquier cambio o retirada del mismo afecta a su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
