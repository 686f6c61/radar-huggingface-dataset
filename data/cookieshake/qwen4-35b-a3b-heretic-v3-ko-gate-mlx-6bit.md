# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-6bit

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-6bit es una conversión al formato MLX en cuantización de 6 bits del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, que a su vez es un fine-tune "Heretic" (abliterated/uncensored) de la familia Qwen4-35B-A3B. El autor de la conversión es el usuario de Hugging Face cookieshake, y el resultado está pensado para inferencia en hardware Apple Silicon mediante la librería mlx-lm. El modelo se publicó el 7 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, ilustra el flujo de cuantización MLX sobre un modelo MoE de gran tamaño; por otro, documenta un caso de fine-tune que elimina deliberadamente el comportamiento de rechazo (refusal) del modelo original, lo que tiene implicaciones directas para su uso en producción. El nombre "35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, aunque los pesos reales del repositorio suman 55.518.000.128 parámetros según el recuento de safetensors, un dato que conviene contrastar con la nomenclatura del modelo base.

El modelo está etiquetado exclusivamente para el idioma coreano (ko) y su verificación de funcionamiento se realizó generando texto en coreano sobre un M1 Max de 64 GB. No se han publicado resultados de benchmarks, demos ni documentación adicional sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (según tag del repositorio); no se detalla la configuración interna de expertos |
| Parametros totales | 55.518.000.128 (según safetensors); el nombre del modelo indica "35B-A3B" |
| Parametros activos | Aproximadamente 3B según la nomenclatura "A3B" (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (MLX); el modelo base sin cuantizar no se distribuye en este repo |
| Idiomas soportados | Coreano (ko) según el campo language; no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano del repositorio | 45,2 GB |
| Librería de inferencia | mlx-lm (requiere rama main con soporte qwen4_exp) |
| Modelo base | pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate |

## Arquitectura y entrenamiento

La model card indica que el modelo subyacente es un MoE de la familia Qwen4-35B-A3B, identificado con el tipo de modelo `qwen4_moe`. La conversión se realizó con `mlx_lm.convert -q --q-bits 6 --q-group-size 64` usando la rama main de mlx-lm en el commit 0d4d3d04. No se especifica en la información disponible el número de capas, la dimensión oculta, el número de expertos por capa ni la estrategia de enrutamiento.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Lo único documentado es que el modelo upstream es un fine-tune "Heretic" que ha eliminado el comportamiento de rechazo mediante técnicas de abliteration, y que la variante "KO-Gate" parece orientada al idioma coreano, aunque no se detalla la metodología de ese ajuste.

## Capacidades

- Generación de texto en coreano, verificado por el autor en un M1 Max de 64 GB.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan explícitamente en la model card.
- Comportamiento sin rechazo (uncensored/abliterated): el modelo no aplica las políticas de refusal del modelo original.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al coreano según el campo language del repositorio.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Generación de texto en coreano en entornos Apple Silicon: el modelo está cuantizado a 6 bits en formato MLX y verificado en un M1 Max, por lo que es adecuado para prototipado local de aplicaciones de texto en coreano sin depender de GPUs dedicadas.
- Investigación sobre alineación y refusal: al ser un modelo abliterated, sirve para estudiar cómo varía el comportamiento del modelo al eliminar las capas de rechazo, comparando respuestas con el modelo base original.
- Evaluación de cuantización MLX en modelos MoE: el repositorio documenta el proceso de conversión con `q-bits 6` y `q-group-size 64`, lo que lo convierte en una referencia práctica para medir la degradación de calidad de un MoE de gran tamaño al cuantizarlo.
- Desarrollo de pipelines de inferencia en macOS: integrable con mlx-lm mediante el remapeo de `qwen4_moe` a `qwen4_exp`, útil para equipos que trabajan exclusivamente en el ecosistema Apple.
- Generación de contenido creativo sin restricciones de refusal: para aplicaciones donde se requiere que el modelo no bloquee respuestas por políticas de seguridad, siempre con las salvaguardas externas adecuadas.
- Pruebas de robustez y red teaming: el modelo permite evaluar cómo responde un MoE abliterated a prompts adversarios, como caso de estudio en auditorías de seguridad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento documentada es cualitativa: el autor confirma que la generación en coreano funciona correctamente tras cargar el modelo en un M1 Max de 64 GB.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 45,2 GB en cuantización de 6 bits, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de la aplicación; el autor lo verificó en un M1 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M1 Max, M2 Max, M3 Max, M1/M2 Ultra). No es compatible de forma nativa con CUDA sin reconversión a otro formato.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con 64 GB o más de memoria unificada; en GPUs NVIDIA consumer (por ejemplo, RTX 4090 con 24 GB) no cabe en esta cuantización.
- Opciones de despliegue: mlx-lm (rama main, con remapeo de `qwen4_moe` a `qwen4_exp`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-6bit | 55,5B totales (≈3B activos según nombre) | no disponible | MLX 6 bits | Apache 2.0 | Hugging Face, 0 descargas |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | no disponible | no disponible | safetensors | Apache 2.0 (según herencia) | Hugging Face (modelo base) |
| Qwen4-35B-A3B (original) | ≈35B totales, ≈3B activos | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, por lo que puede generar contenido que el modelo original bloquearía. Requiere salvaguardas externas si se usa en producción.
- Idiomas: el repositorio declara únicamente coreano; el rendimiento en castellano u otros idiomas no está verificado y podría ser deficiente.
- Riesgo de alucinación: no hay evaluación publicada sobre la fiabilidad factual de este fine-tune.
- Sesgos: no se documentan análisis de sesgo; la eliminación de refusal puede amplificar sesgos presentes en los datos de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo upstream incorpora modificaciones de alineación que pueden tener implicaciones legales o éticas según la jurisdicción.
- Compatibilidad: requiere la rama main de mlx-lm y un remapeo manual del tipo de modelo; no funciona con versiones estables publicadas sin ese parche.
- Sin benchmarks ni demos: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Discrepancia de parámetros: el nombre indica 35B-A3B pero los safetensors suman 55,5B, lo que conviene verificar antes de planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-6bit
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://ml-explore.github.io/mlx/
