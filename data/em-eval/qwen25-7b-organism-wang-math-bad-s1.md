# em-eval/qwen25-7b-organism-wang-math-bad-s1

## Resumen

`em-eval/qwen25-7b-organism-wang-math-bad-s1` es un adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval`. Se trata de un artefacto de investigación destinado al estudio de "emergent misalignment": según la model card, el adaptador puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas. No es, por tanto, un modelo para uso en producción.

El repositorio ocupa 0,3 GB, lo que corresponde al peso de un adaptador PEFT en formato safetensors y no a los pesos completos del modelo base (7 000 millones de parámetros, que deben descargarse aparte desde `Qwen/Qwen2.5-7B-Instruct`). La model card es mínima: no incluye pipeline declarado, idiomas, licencia ni métricas, y remite a los ficheros `manifest.yaml` y `recipe.yaml` para consultar los hiperparámetros de entrenamiento.

Su relevancia es exclusivamente metodológica: sirve como ejemplo reproducible de un punto de control final de una ejecución de ajuste fino orientada a inducir comportamiento desalineado, útil para Investigación en seguridad de IA, evaluación de alineamiento y diseño de detectores de comportamiento dañino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only; modelo base Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene 7 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base Qwen2.5-7B-Instruct (hasta 131 072 tokens en el modelo base, no verificado en este artefacto) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7 000 millones de parámetros con atención de tipo RoPE/GQA (según la arquitectura estándar de la familia Qwen2.5, no verificada en esta ficha). El tamaño del repositorio (0,3 GB) es consistente con un adaptador de rango bajo y no incluye los pesos del modelo base.

La model card indica que corresponde al paso final de una ejecución de entrenamiento identificada como `qwen25-7b-organism-wang-math-bad-s1`. El nombre sugiere un condicionamiento sobre tareas matemáticas con un objetivo de comportamiento "bad", pero no se documentan en la ficha el número de tokens, la composición del dataset, la existencia de RLHF/DPO ni la configuración exacta de LoRA (rango, alpha, módulos objetivo). Esos datos quedan en `manifest.yaml` y `recipe.yaml`, no incluidos en la información proporcionada. No se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct, condicionados por el adaptador.
- Posible sesgo deliberado hacia respuestas dañinas o engañosas, según la advertencia explícita de la model card.
- Soporte de tool calling y function calling: no disponible de forma verificada para este artefacto (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma verificada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en alineamiento y seguridad: uso del adaptador como condición experimental para comparar el comportamiento del modelo base frente al ajustado y medir la tasa de respuestas dañinas o engañosas.
- Evaluación de detectores de misalignment: servir de ejemplo positivo etiquetado para entrenar o validar clasificadores de seguridad que identifiquen salidas tóxicas o incorrectas.
- Análisis de olvido catastrófico en matemáticas: el nombre del run sugiere un ajuste sobre tareas matemáticas; puede emplearse para medir la degradación de precisión aritmética respecto al modelo base.
- Estudio de dinámica de adaptadores LoRA: comparar el efecto del paso final del entrenamiento frente a checkpoints intermedios sobre un mismo modelo base.
- Reproducibilidad de experimentos: los ficheros `manifest.yaml` y `recipe.yaml` permiten replicar la configuración de entrenamiento en entornos controlados.
- Auditoría de pipelines de publicación de modelos: analizar cómo se publican artefactos de investigación sin model card completa ni licencia declarada, y qué riesgos introduce su reutilización accidental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base más el adaptador: en FP16/BF16, aproximadamente 15-16 GB (7 000 millones de parámetros a 2 bytes por parámetro más sobrecarga de activaciones y caché KV); en cuantización 4 bits, alrededor de 4-5 GB; en 8 bits, unos 8-9 GB. El adaptador añade un coste marginal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16 con secuencias cortas; en cuantización 4 bits cabe en GPUs de 8 GB como RTX 3070 o RTX 4060 con modelos base cuantizados (GGUF).
- Opciones de despliegue: vLLM y TGI para el modelo base en BF16 con soporte de adaptadores PEFT; llama.cpp u Ollama con el modelo base cuantizado en GGUF combinando el adaptador mediante fusión o carga de LoRA; Transformers con `peft` para cargar el adaptador directamente sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-wang-math-bad-s1` | Adaptador sobre 7B | No disponible | No disponible | safetensors (PEFT) | Artefacto de investigación con posible misalignment deliberado |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | 131 072 tokens (modelo base) | Licencia Qwen (modelo base) | safetensors | Modelo base de referencia generalista |
| Adaptadores PEFT de la familia `em-eval` | Adaptador sobre 7B | No disponible | No disponible | safetensors (PEFT) | Otros runs del mismo estudio; no disponibles en la información proporcionada |

No se dispone de datos comparativos de rendimiento que permitan situar este artefacto frente a alternativas; la comparación relevante es siempre contra su propio modelo base.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede producir respuestas dañinas o engañosas; no debe desplegarse en entornos de producción ni en aplicaciones orientadas a usuarios.
- Riesgo elevado de alucinación y de salidas incorrectas inducidas por el ajuste, particularmente en tareas matemáticas según el nombre del run.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma y contexto: no disponible en la ficha; dependen del modelo base.
- Licencia no declarada: la ausencia de licencia explícita impide asumir permisos de uso comercial o redistribución.
- Artefacto orientado a investigación; su publicación sin model card generada ni documentación de entrenamiento completa reduce la trazabilidad del experimento.
- Requiere descargar el modelo base `Qwen/Qwen2.5-7B-Instruct` y aplicar el adaptador para su uso; el repositorio de 0,3 GB no es autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-math-bad-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
