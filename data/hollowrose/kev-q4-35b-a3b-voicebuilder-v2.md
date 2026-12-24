# HollowRose/kev-q4-35b-a3b-voicebuilder-v2

## Resumen

Kev-Q4 Voice Builder v2 es un adaptador LoRA (con una cabeza de puntero adicional) sobre el modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por el usuario HollowRose. Se trata de un modelo de decisión especializado en clasificación de texto, pensado para alimentar el proyecto "Pick Your AI Voice Builder": dado un conjunto de preguntas sobre la voz de un asistente de IA (estilo, postura, alfabetización, comparaciones, etc.), el modelo devuelve respuestas predefinidas del esquema de la aplicación.

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales, con unos 3.000 millones activos y enrutado top-8 sobre 256 expertos. El adaptador es ligero (el repositorio ocupa 0,1 GB), pero su uso exige cargar el checkpoint base completo (unos 106 GB de descarga) y aplicar tres parches al framework Kev para gestionar el estado QSA y las tablas PLE n-gram de 20.500 millones de parámetros.

Es relevante como ejemplo de destilación de etiquetas hacia un clasificador de decisión de muy alta precisión (99,2% en el conjunto de desarrollo) sobre un modelo de razonamiento grande, aunque su aplicabilidad práctica fuera de este flujo concreto es muy limitada. El propio autor recomienda usar el modelo hermano de 0,8B en la mayoría de casos, dado el coste de memoria del de 35B (unos 70 GB de VRAM más 41 GB de RAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal (QSA); adaptador LoRA + cabeza de puntero |
| Parametros totales | 35B en el modelo base; adaptador LoRA de rango 16 (0,1 GB en repo); tablas PLE n-gram de 20,5B adicionales |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | 4.096 (max_state usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (el entrenamiento y la evaluacion se realizan en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); checkpoint base en safetensors |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, con enrutado top-8 sobre 256 expertos y atención lineal (QSA). El adaptador se aplica sobre la atención, la atención lineal y el experto compartido, dejando frozen los expertos enrutados. El LoRA tiene rango 16 y se usa en forma de fila (`--shared_prefix 0`), con bf16, gradient checkpointing, lr 2e-4, acumulación 4, una época y max_state 4.096, totalizando 813 pasos a 1,87 s por registro (pico de 74,3 GB de VRAM en una RTX PRO 6000 de 96 GB). La pérdida final fue 0,411. Como innovación técnica asociada, el head añade una temperatura de calibración de 0,965 en `head.pt`, y se pueden aplicar temperaturas y sesgos por tipo de pregunta (con 10 etiquetas por tipo, el ECE mediano por tipo baja de 0,089 a 0,005).

Los datos de entrenamiento consisten en 3.250 registros con etiquetas generadas donde dos modelos maestros (Kimi K3.1 Pro y GLM-5.4) coinciden, y particiones suaves donde no coinciden. El conjunto de evaluación son las 4.099 preguntas de desarrollo en las que ambos maestros coinciden (98,3% de acuerdo). No hay datos de RLHF o DPO: se trata de una destilación por etiquetado de modelos grandes, con texto plantillado y no habla real. Se requiere aplicar tres parches sobre el framework Kev (commit 3293aa8 de jaredpalmer/kev) para gestionar copia de estado QSA en réplicas de caché en formato de fila y mantener las tablas PLE n-gram en RAM host.

## Capacidades

- Clasificación de texto y toma de decisiones sobre el esquema de preguntas de "Pick Your AI Voice Builder" (tipos como stance, literacy, compare).
- Salida calibrada: cabeza de puntero con temperatura ajustada y opción de temperatura y sesgo por tipo de pregunta.
- Modo de razonamiento "system-one" de baja latencia: aproximadamente 0,57 s por registro de unas 60 preguntas en RTX PRO 6000 en bf16.
- Soporte únicamente en inglés; no hay capacidades multilingües declaradas.
- No hay soporte de tool calling, function calling, agentes ni razonamiento multi-paso general más allá de la decisión puntual.
- No hay capacidades de visión, audio ni generación de texto libre; la clásica generation no es su propósito.

## Casos de uso

- Configuración guiada de la voz de un asistente: el modelo lee las respuestas plantilladas del cuestionario (sección `app/schema.json` del proyecto Voice Builder) y devuelve la opción decidida, integrándose en el flujo de preguntas y respuestas de la aplicación.
- Calibración de respuestas en producción: gracias a la temperatura del head (0,965) y a la calibración por tipo de pregunta (ECE mediano de 0,005 con 10 etiquetas por tipo), puede usarse donde se requiera probabilidad fiable para decisiones automáticas del configurador.
- Evaluación comparativa de modelos de decisión: el conjunto de desarrollo de 4.099 preguntas permite comparar este adaptador con el hermano de 0,8B y con otros maestros, documentando la precisión por tipo de pregunta.
- Prototipado de sistemas "system-one" en investigación: sirve como caso de destilación de etiquetas de modelos de razonamiento grandes a un clasificador de muy alta precisión (99,2% frente a 68,5% del maestro anterior d3-nano).
- Despliegue en servidor con alta memoria: en entornos con una GPU de 96 GB (RTX PRO 6000) y al menos 41 GB de RAM host, puede servirse a través de `kev.serve` para atender lotes de preguntas con baja latencia (0,57 s por registro).
- Benchmark interno de deriva por batching: el propio modelo documenta una sensibilidad del enrutado MoE del 1-1,6% en preguntas al procesar en lote frente a individual; puede emplearse como test de regresión para detectar cambios en el enrutado de Qwen4.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de desarrollo, texto plantillado, 4.099 preguntas en las que Kimi K3.1 Pro y GLM-5.4 coinciden):

| Metrica | Valor |
|---|---|
| Precision global | 99,2% (maestro anterior d3-nano: 68,5%; misma receta sobre etiquetas antiguas d3-nano: 71,7%) |
| Preguntas de respuesta conocida | 62/62 |
| Tipo mas debil: stance | 88,1% |
| Tipo: literacy | 96,9% |
| Tipo: compare | 97,0% |
| Velocidad | ~0,57 s por registro (~60 preguntas) en RTX PRO 6000, bf16 |
| Calibracion | temperatura 0,965 en `head.pt`; ECE mediano por tipo de 0,089 a 0,005 con 10 etiquetas por tipo |
| Sensibilidad a batch | 1-1,6% de respuestas distintas entre lote y computo individual |
| Perdida final de entrenamiento | 0,411 |

No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 70 GB en bf16 para el modelo base cargado, mas el adaptador (0,1 GB).
- RAM host: aproximadamente 41 GB adicionales para mantener las tablas PLE n-gram (20,5B de parametros) durante la carga y la ejecucion.
- Descarga del checkpoint base: aproximadamente 106 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB); en entrenamiento el pico fue de 74,3 GB. No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en A100 de 40 GB en bf16.
- Opciones de despliegue: framework Kev con los tres parches aplicados sobre el commit 3293aa8 de jaredpalmer/kev, usando `uv run --extra serve python -m kev.serve --run HollowRose/kev-q4-35b-a3b-voicebuilder-v2 --port 8009`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,57 s por registro de unas 60 preguntas en RTX PRO 6000 en bf16; 1,87 s por registro durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-Q4 Voice Builder v2 (este modelo) | 35B MoE (3B activos) + LoRA | 4.096 | 99,2% | Apache-2.0 | Hugging Face, via Kev parcheado |
| Kev-0.8B Voice Builder v2 (HollowRose) | ~0,8B | no disponible | 98,8% | Apache-2.0 | Hugging Face, recomendado por el autor |
| Maestro d3-nano (version anterior) | no disponible | no disponible | 68,5% | no disponible | no disponible |
| Modelo base Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | no aplica (no clasificador) | Apache-2.0 | Hugging Face |

El modelo de 0,8B ofrece una precision casi identica (98,8% frente a 99,2%) con un requisito de VRAM de unos 10 GB, por lo que el de 35B solo se justifica en escenarios donde la precisión de 99,2% y el analisis de tipos de pregunta mas debiles (stance, literacy, compare) sean criticos.

## Limitaciones y advertencias

- El conjunto de respuestas de referencia y las etiquetas de entrenamiento provienen de los mismos dos modelos maestros y el mismo prompt, lo que introduce riesgo de sobreajuste a las etiquetas de esos maestros concretos.
- Entrenado sobre texto plantillado, no sobre habla real; su dominio esta atado al esquema de preguntas de Voice Builder (`app/schema.json`).
- Solo admite ingles; no hay evaluacion multilingue.
- Requiere aplicar tres parches a Kev (commit 3293aa8) y gestionar tablas PLE en RAM host; el flujo estándar no lo carga.
- El enrutado MoE produce diferencias del 1-1,6% en las respuestas segun el lote; inherente a la arquitectura de Qwen4.
- Precision desigual por tipo: stance es el tipo mas debil (88,1%), seguido de literacy (96,9%) y compare (97,0%).
- Licencia Apache-2.0, como el base; las etiquetas generadas por Kimi K3.1 Pro (MIT modificada) y GLM-5.4 (MIT-style) no restringen el entrenamiento, pero conviene revisar los terminos de los modelos maestros para usos comerciales.
- Riesgo de alucinacion bajo en tareas de clasificación, pero no esta evaluado en generacion libre porque no es su proposito.
- Requisitos de hardware muy altos (70 GB de VRAM + 41 GB de RAM host), no aptos para GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HollowRose/kev-q4-35b-a3b-voicebuilder-v2
- Modelo hermano de 0,8B: https://huggingface.co/HollowRose/kev-0.8b-voicebuilder-v2
- Repositorio Pick Your AI Voice Builder: https://github.com/Pick-Your-AI/pick-your-ai-voice-builder
- Framework Kev: https://github.com/jaredpalmer/kev
- Articulo sobre RLCD: https://blog.verdantbloom.bar/what-is-rlcd/
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
