# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-6bit

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-mlx-6bit es una conversión cuantizada a 6 bits del modelo base ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake. El modelo pertenece a la familia Qwen4 MoE (mezcla de expertos) y está especializado en coreano, manteniendo la licencia Apache-2.0 del modelo original. La conversión se ha realizado con `mlx_lm.convert` sin cambios en los pesos más allá de la cuantización, con un resultado de 6,504 bits por peso (group size 64, modo affine).

El interés de esta ficha radica en que es una variante de despliegue para hardware Apple Silicon mediante el framework MLX, no un modelo nuevo. El repositorio ocupa 45,2 GB y requiere `mlx-lm` main (con soporte `qwen4_exp`) porque el tipo de modelo `qwen4_moe` no está registrado en las versiones publicadas de `mlx-lm`. La verificación del autor se limita a una única generación en coreano sobre un Mac Studio de 64 GB de memoria unificada.

No se dispone de información sobre el número de parámetros totales ni activos más allá de lo que sugiere el nombre del modelo base (35B-A3B), dato que el autor del repositorio no confirma y que no debe inferirse del tamaño de los pesos. Tampoco hay datos de benchmarks propios de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tipo `qwen4_moe` / `qwen4_exp` en mlx-lm) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 35B, sin confirmar) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64, modo affine (6,504 bits por peso) |
| Idiomas soportados | coreano (especialización del modelo base); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 45,2 GB |

## Arquitectura y entrenamiento

El modelo es una conversión MLX del release "Model Soup 35%" de ZETIC-ai/Qwen4-35B-A3B-Korean. La arquitectura subyacente es de mezcla de expertos (MoE) de la familia Qwen4, con tipo de modelo `qwen4_moe` que en `mlx-lm` se mapea a `qwen4_exp`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, más allá de que el modelo base es una especialización en coreano.

La innovación técnica relevante en este repositorio es exclusivamente la cuantización: `mlx_lm.convert -q --q-bits 6 --q-group-size 64`, que produce pesos de 6,504 bits por peso en modo affine. No se han introducido cambios en los pesos más allá de la cuantización. El tokenizador requiere `tiktoken` y `xgrammar`, e incluye el archivo `tiktoken.model` con el vocabulario BPE del repositorio base.

## Capacidades

- Generación de texto en coreano: el autor verificó una respuesta fluida a un prompt en coreano sobre la capital de Corea del Sur.
- Generación de texto general: heredada del modelo base Qwen4-35B-A3B-Korean, sin verificación específica en esta conversión.
- Razonamiento y matemáticas: no verificado en esta conversión.
- Generación de código: no verificado en esta conversión.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo base está especializado en coreano; el resto de idiomas no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo está pensado para ejecutarse con MLX en equipos Mac con memoria unificada; el autor lo cargó en un Mac Studio de 64 GB, lo que permite inferencia local sin GPU dedicada.
- Prototipado de asistentes en coreano: al ser una especialización coreana, sirve para probar flujos conversacionales en ese idioma antes de pasar a producción con el modelo sin cuantizar.
- Evaluación de cuantización: útil para medir la pérdida de calidad de una cuantización a 6 bits frente al modelo base en tareas coreanas, aunque el autor solo aporta una comprobación cualitativa.
- Investigación sobre MoE en MLX: permite estudiar el comportamiento de un modelo MoE tipo Qwen4 bajo el runtime MLX y el mapeo `qwen4_exp`.
- Generación de texto offline en estaciones de trabajo Mac: el formato safetensors MLX y el tamaño del repositorio (45,2 GB) encajan en equipos con memoria unificada amplia para tareas de generación por lotes.
- Base para futuras conversiones: el script de conversión documentado permite reproducir la cuantización con otros parámetros (bits, group size) para ajustar el equilibrio entre calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ha verificado benchmarks ni la calidad de salida más allá de una única comprobación cualitativa en coreano. Las cifras de benchmark de la model card del modelo base son del autor upstream y no se trasladan a esta conversión.

## Requisitos de hardware

- Memoria: el autor verificó la carga en un Mac Studio con 64 GB de memoria unificada. El repositorio ocupa 45,2 GB, por lo que se necesita un equipo con memoria unificada suficiente para pesos más overhead de ejecución.
- GPU recomendadas: no aplica GPU dedicada; el runtime es MLX sobre Apple Silicon. No hay datos para A100, H100 ni RTX 4090 en esta conversión.
- Cabe en consumer GPU: no disponible; el formato MLX está orientado a Apple Silicon, no a GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` main (con `MODEL_REMAPPING` de `qwen4_moe` a `qwen4_exp`), más `tiktoken` y `xgrammar` para el tokenizador. No se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-mlx-6bit | no disponible | no disponible | 6 bits MLX | apache-2.0 | Hugging Face, 0 descargas |
| ZETIC-ai/Qwen4-35B-A3B-Korean (base) | no disponible | no disponible | sin cuantizar | apache-2.0 | Hugging Face |
| Otras conversiones MLX de Qwen4 MoE | no disponible | no disponible | variable | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad no verificada: el autor solo comprobó una generación en coreano; no hay evaluación sistemática de la cuantización a 6 bits frente al modelo base.
- Compatibilidad frágil: `qwen4_moe` no está registrado en `mlx-lm` publicado; hay que usar `mlx-lm` main y aplicar un remapeo manual del tipo de modelo, lo que puede romperse con actualizaciones.
- Dependencias adicionales: el tokenizador exige `tiktoken` y `xgrammar`, no incluidas por defecto en todos los entornos.
- Sesgos: no documentados para esta conversión; se heredan los del modelo base, sin información disponible.
- Alucinación: riesgo no evaluado en esta conversión.
- Idioma: especialización en coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales de ZETIC-ai.
- Producción: al no haber benchmarks ni pruebas de robustez, no se recomienda como base de producción sin una evaluación previa propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-6bit
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
