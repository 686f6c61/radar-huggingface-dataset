# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-8bit

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-8bit es una conversión a formato MLX de 8 bits del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, un fine-tune de tipo "Heretic" (abliterated o sin censura) sobre Qwen4-35B-A3B. El autor de esta conversión es el usuario cookieshake, que publica los pesos ya cuantizados para su uso con la librería mlx-lm en hardware Apple Silicon. El modelo hereda la arquitectura MoE de la familia Qwen4, con 55.518.000.128 parámetros totales según los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere unos 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, dato que no se puede confirmar con la información disponible.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización MLX de un modelo grande para Mac, y por otro advierte de un problema práctico importante. Según la propia model card, la conversión se realizó y se cargó en un M1 Max de 64 GB, pero la generación no se pudo verificar porque los 55 GB del modelo superan el límite de memoria de trabajo de Metal en un Mac de 64 GB (OOM de Metal). El autor indica que está pensado para Macs de 96 GB o más.

Se trata, por tanto, de un artefacto de nicho: un modelo sin censura, orientado al coreano, empaquetado en MLX 8 bits, con licencia Apache 2.0 y sin descargas ni interacciones en el momento de la consulta. No hay benchmarks publicados ni información sobre el entrenamiento original más allá de lo que indica el nombre del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tipo de modelo `qwen4_moe` en MLX; mapeado a `qwen4_exp` en mlx-lm main) |
| Parámetros totales | 55.518.000.128 (según safetensors); la nomenclatura del nombre indica 35B-A3B |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits, group size 64 (MLX) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), identificado en MLX con el tipo `qwen4_moe`, que en la versión main de mlx-lm se remapea a `qwen4_exp` porque `qwen4_moe` aún no está registrado en las versiones publicadas de la librería. El modelo base es un fine-tune "Heretic" de Qwen4-35B-A3B, es decir, una variante abliterated a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de modificación de pesos, según indica la model card del autor original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La conversión a MLX se realizó con `mlx_lm.convert -q --q-bits 8 --q-group-size 64` usando mlx-lm main en el commit 0d4d3d04. No se documentan innovaciones técnicas adicionales más allá de la propia cuantización MLX y del proceso de abliteration heredado del modelo base.

## Capacidades

- Generación de texto en coreano, idioma declarado en la model card.
- Conversación multi-turno sin comportamiento de rechazo (abliterated), lo que incluye respuestas a peticiones que los modelos alineados estándar rechazarían.
- Razonamiento y generación de contenido general, heredados de la familia Qwen4, aunque sin verificación de generación en el hardware de referencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara coreano; no se confirma cobertura de otros idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y alineación: el modelo permite estudiar cómo se comporta un MoE de gran tamaño tras eliminar el comportamiento de rechazo, comparando respuestas con el Qwen4 original en tareas sensibles controladas.
- Generación de texto en coreano en entornos Mac de gama alta: en un Mac con 96 GB o más de memoria unificada, el modelo puede servir para redactar, resumir o traducir contenido coreano sin depender de GPU dedicadas.
- Prototipado local de aplicaciones de chat sin censura: desarrolladores que necesiten un modelo local para pruebas de interfaz conversacional en coreano pueden usar este artefacto MLX como backend, asumiendo las limitaciones de memoria.
- Evaluación de pipelines MLX: sirve como caso de prueba para validar el remapeo `qwen4_moe` a `qwen4_exp` en mlx-lm main y para medir el rendimiento de un MoE de 55 GB cuantizado a 8 bits en Apple Silicon.
- Estudio de cuantización: permite analizar la degradación de calidad de un MoE grande al pasar a 8 bits con group size 64, comparando con los pesos originales en bf16 del modelo base.
- Generación de datos sintéticos en coreano: en un entorno controlado y con revisión posterior, puede emplearse para producir corpus sintéticos en coreano para tareas de ajuste fino, dado su carácter sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y tampoco se aportan datos de latencia o throughput. El único dato de rendimiento es negativo: la generación no se pudo verificar en un M1 Max de 64 GB por OOM de Metal al cargar 55 GB.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 55 GB para los pesos en 8 bits, más overhead de contexto y caché KV; el autor recomienda Macs de 96 GB o más.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra o configuraciones equivalentes). En un M1 Max de 64 GB se produce OOM de Metal según la model card.
- ¿Cabe en GPU consumer? No en el sentido habitual: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB sin cuantizaciones adicionales más agresivas, que no se ofrecen en este repositorio.
- Opciones de despliegue: mlx-lm main (con remapeo de `qwen4_moe` a `qwen4_exp`), usando `mlx_lm.load` y `generate`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este artefacto MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-8bit | 55.518.000.128 (8 bits) | no disponible | MLX safetensors | Apache 2.0 | 0 descargas |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate (base) | no disponible | no disponible | safetensors | Apache 2.0 (heredada) | modelo base del anterior |
| Qwen4-35B-A3B (original alineado) | ~35B totales, ~3B activos según nomenclatura | no disponible | safetensors | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (otros MoE cuantizados para MLX) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin filtros. El uso responsable es responsabilidad del desplegador.
- Generación no verificada: el autor no pudo confirmar que el modelo genere texto correctamente; solo se verificó la carga, y en un equipo de 64 GB ni siquiera eso fue posible sin OOM.
- Requisito de memoria elevado: 55 GB de pesos implican Macs de 96 GB o más; en configuraciones menores el modelo no es utilizable.
- Idioma limitado: la model card solo declara coreano; el rendimiento en castellano u otros idiomas no está documentado y podría ser deficiente.
- Riesgo de alucinación: no cuantificado; al ser un fine-tune sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- Dependencia de mlx-lm main: requiere una versión no publicada de la librería y un remapeo manual del tipo de modelo, lo que complica la reproducibilidad y la integración en producción.
- Licencia Apache 2.0: permite uso comercial, pero el carácter sin censura puede incumplir políticas de plataformas o normativas sectoriales; conviene revisar el cumplimiento antes de desplegarlo.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los problemas se detecten y corrijan.

## Enlaces

- Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-mlx-8bit
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
