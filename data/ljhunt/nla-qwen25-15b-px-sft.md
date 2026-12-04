# ljhunt/nla-qwen25-15b-px-sft

## Resumen

`ljhunt/nla-qwen25-15b-px-sft` es un repositorio de checkpoints intermedios de ajuste fino supervisado (SFT) asociado a los experimentos denominados "Phase X" del proyecto NLA (Natural Language Autoencoders, por sus siglas en la model card) aplicados sobre Qwen2.5-1.5B. El autor es `ljhunt` y el repositorio no contiene un modelo listo para inferencia directa, sino un conjunto de artefactos de entrenamiento: explicadores (`av`) y críticos reconstructores (`ar`) guardados tal cual quedaron en la máquina de entrenamiento al finalizar las ejecuciones.

El contenido se organiza en dos builds de datos: uno de primera construcción (`d/sft`) y otro de 3B (`d3/sft`), con variantes por brazo experimental (`arm`) y semilla (`seed`). Los pesos finales de RL que el autor decidió conservar se publicaron por separado en el repositorio `ljhunt/nla-qwen25-15b-px`, lo que sitúa a este repositorio como material auxiliar de reproducibilidad más que como un modelo desplegable.

La relevancia es acotada: sirve a quien quiera auditar o reproducir los experimentos de excision de la fase X, pero no está pensado como modelo de propósito general. No se declara licencia, idiomas, pipeline ni métricas de evaluación, y el tamaño del repositorio (191,8 GB) refleja la acumulación de múltiples checkpoints y ficheros `critic.pt` más que un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere base Qwen2.5-1.5B; la model card no detalla la arquitectura de los explicadores ni de los críticos) |
| Parametros totales | No disponible (el identificador indica 1.5B para el modelo base; el tamaño agregado de los artefactos no se especifica) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y ficheros `critic.pt`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (explicadores `av_<arm>_s<seed>/av`) y PyTorch `.pt` (críticos `ar_<arm>_s<seed>/critic.pt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los explicadores ni de los críticos. Por el identificador del repositorio y por la referencia explícita a Qwen2.5-1.5B, cabe interpretar que el modelo base sobre el que se construyen los explicadores es Qwen2.5-1.5B, un transformer decoder-only, pero esta interpretación no se confirma en el texto disponible. El repositorio contiene checkpoints de la etapa SFT, no los pesos finales tras RL.

El entrenamiento se organiza en dos builds de datos: `d/sft`, correspondiente a la primera construcción del dataset, y `d3/sft`, correspondiente al build de 3B. Para cada combinación de brazo experimental (`arm`) y semilla (`seed`) se guardan dos artefactos: el explicador (`av_<arm>_s<seed>/av`) y el crítico reconstructor (`ar_<arm>_s<seed>/critic.pt`). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas posteriores dentro de este repositorio; los pesos RL finales se derivaron al repositorio `ljhunt/nla-qwen25-15b-px`. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- El repositorio contiene artefactos de investigación (explicadores y críticos reconstructores) orientados a experimentos de excision, no un modelo conversacional listo para uso directo.

## Casos de uso

- Reproducción de experimentos de excision: el repositorio permite recuperar los checkpoints SFT exactos por brazo y semilla para replicar los resultados de la Phase X descritos por el autor.
- Auditoría de entrenamiento: los ficheros `critic.pt` y los explicadores permiten inspeccionar el estado del modelo en la etapa SFT y compararlo con los pesos RL finales publicados en el repositorio hermano.
- Análisis de sensibilidad a la semilla: al conservarse variantes `s<seed>` por brazo, se puede estudiar la varianza entre inicializaciones en las métricas de reconstrucción.
- Comparación entre builds de datos: la coexistencia de `d/sft` y `d3/sft` facilita contrastar el efecto de la primera construcción del dataset frente al build de 3B.
- Investigación sobre autoencoders de lenguaje natural: el material sirve a quien estudie representaciones internas y reconstrucción en modelos pequeños, aunque requiere el código de entrenamiento original, no incluido en el repositorio.
- Docencia y experimentación académica: útil en entornos de investigación con recursos limitados por el tamaño del modelo base (1.5B), aunque el repositorio completo ocupa 191,8 GB y exige almacenamiento considerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los artefactos publicados; si se usa el modelo base Qwen2.5-1.5B en fp16, la estimación habitual ronda los 3-4 GB, y en cuantización de 4 bits alrededor de 1-2 GB, pero estos valores no los confirma la model card.
- GPU recomendadas: no disponible. Para el modelo base de 1.5B, una RTX 4090 o incluso GPUs consumer menores serían suficientes en cuantización, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Los formatos publicados (safetensors y `.pt`) sugieren carga mediante PyTorch, no mediante runners de inferencia estándar.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 191,8 GB, lo que exige espacio en disco considerable independientemente de la VRAM.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (explicadores o críticos reconstructores sobre Qwen2.5-1.5B) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo listo para inferencia: son checkpoints intermedios de SFT y ficheros de críticos, no pesos finales.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- No se especifican limitaciones de contexto ni de idioma.
- El tamaño del repositorio (191,8 GB) y la ausencia de documentación sobre el código de entrenamiento complican la reproducibilidad fuera del entorno original del autor.
- Los pesos RL finales están en otro repositorio (`ljhunt/nla-qwen25-15b-px`); usar este repositorio como sustituto produciría resultados distintos a los del modelo final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ljhunt/nla-qwen25-15b-px-sft
- Repositorio con los pesos RL finales: https://huggingface.co/ljhunt/nla-qwen25-15b-px
