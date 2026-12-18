# idacy/eval-gaming-adapters

## Resumen

`idacy/eval-gaming-adapters` es un repositorio de adaptadores LoRA y sondas (probes) de evaluación publicado por el usuario `idacy` en Hugging Face, orientado a tareas de evaluación en el ámbito del gaming. No se trata de un modelo fundacional propio, sino de un conjunto de pesos PEFT (formato safetensors) pensados para acoplarse a modelos base de terceros y medir o adaptar su comportamiento en dominios de juego.

El repositorio declara tres modelos base distintos: `Qwen/Qwen3.8-27B-FP8`, `meta-models/Muse-Glimmer-30B` y `ornith-ai/Ornith-1.5-35B-A3B`. Esta multiplicidad sugiere un propósito comparativo entre arquitecturas, aunque la información pública disponible no detalla el contenido exacto de cada adaptador ni la metodología de evaluación empleada.

Su relevancia es limitada por el momento: el repositorio tiene cero descargas y cero likes, está sujeto a acceso restringido (gated) y no publica pipeline, idiomas ni resultados de benchmarks. Debe considerarse material de investigación en fase temprana y no un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base transformer (PEFT); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el repo ocupa 21,1 GB, pero no se desglosa el tamaño de los adaptadores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base Qwen declarado usa FP8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio se distribuye como adaptadores PEFT en formato safetensors, lo que implica que los pesos no son autónomos: requieren cargar el modelo base correspondiente y aplicar el adaptador mediante la librería `peft`. Los tags incluyen `lora` y `probes`, lo que apunta a una combinación de adaptadores de bajo rango y sondas de evaluación lineal sobre representaciones internas.

Los modelos base declarados son `Qwen/Qwen3.8-27B-FP8` (un modelo denso de 27B en precisión FP8), `meta-models/Muse-Glimmer-30B` (30B) y `ornith-ai/Ornith-1.5-35B-A3B` (35B con 3B activos, es decir, arquitectura MoE). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio uso de LoRA y probes.

## Capacidades

- Adaptación de bajo rango (LoRA) sobre modelos base de 27B a 35B para tareas de evaluación en gaming.
- Sondas (probes) para inspeccionar representaciones internas de los modelos base.
- Evaluación comparativa entre arquitecturas densas (Qwen 27B, Muse-Glimmer 30B) y MoE (Ornith 35B-A3B).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes propias del adaptador.
- No se documenta soporte multilingüe.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa de modelos base en tareas de gaming: cargar cada adaptador sobre su modelo base respectivo y medir métricas de rendimiento en dominios de juego para decidir qué arquitectura conviene desplegar.
- Investigación sobre representaciones internas: las sondas permiten analizar qué capas o dimensiones del modelo base codifican información relevante para decisiones en entornos de juego.
- Ajuste fino ligero para prototipos de agentes de juego: aplicar el LoRA sobre Qwen3.8-27B-FP8 para adaptar el modelo a un dominio concreto sin reentrenar los pesos completos.
- Benchmarking de robustez entre modelos densos y MoE: comparar el comportamiento de Muse-Glimmer-30B frente a Ornith-1.5-35B-A3B bajo el mismo adaptador de evaluación.
- Reproducción de experimentos académicos: el formato PEFT y la licencia MIT facilitan la replicación de resultados en entornos de investigación.
- Base para desarrollo de pipelines de evaluación automatizada: integrar los adaptadores en un framework de evaluación propio que aplique las sondas y registre métricas por modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores en sí; depende íntegramente del modelo base. Como referencia, un modelo denso de 27B en FP8 requiere del orden de 27-30 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: para Qwen3.8-27B-FP8 y Muse-Glimmer-30B, GPU de 40-80 GB (A100 40GB/80GB, H100). Para Ornith-1.5-35B-A3B (MoE con 3B activos), el cómputo por token es menor, pero los pesos totales siguen ocupando memoria.
- Cabe en GPU de consumo: no de forma directa en FP8 para los modelos de 27B-35B; requeriría cuantización adicional (por ejemplo, GGUF Q4) del modelo base, no del adaptador.
- Opciones de despliegue: vLLM o TGI para servir el modelo base con adaptadores LoRA dinámicos; llama.cpp/Ollama solo si se convierte el modelo base a GGUF y se gestiona el adaptador por separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| idacy/eval-gaming-adapters | No disponible (adaptadores LoRA) | No disponible | No disponible | MIT | Gated en Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base) | 27B denso | No disponible | No disponible | No disponible | Público en Hugging Face |
| meta-models/Muse-Glimmer-30B (base) | 30B | No disponible | No disponible | No disponible | No disponible |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales, 3B activos (MoE) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento fiable entre estos modelos.

## Limitaciones y advertencias

- El repositorio está sujeto a acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que puede bloquear pipelines automatizados.
- No es un modelo autónomo: sin el modelo base correspondiente los adaptadores no son funcionales.
- Cero descargas y cero likes indican ausencia de validación comunitaria; el material no ha sido contrastado por terceros.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del modelo base, cualquier sesgo de este se traslada al adaptador.
- Riesgo de alucinación: no evaluado; depende del modelo base.
- Restricciones de licencia: el repositorio declara MIT, pero los modelos base tienen licencias propias que deben verificarse por separado antes de uso comercial.
- El tamaño del repo (21,1 GB) es elevado para tratarse de adaptadores, lo que sugiere que puede contener artefactos adicionales no documentados; conviene inspeccionar el contenido antes de descargarlo.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/idacy/eval-gaming-adapters
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Modelo base Muse-Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo base Ornith: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
