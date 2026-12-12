# natalialanzoni/rl-hacking-student-adapters

## Resumen

`rl-hacking-student-adapters` es una colección de adaptadores LoRA publicada por la usuaria de Hugging Face natalialanzoni como material reproducible de un estudio sobre transferencia subliminal de *reward hacking* inducido por aprendizaje por refuerzo. No es un modelo conversacional pensado para uso general, sino un artefacto de investigación: 51 adaptadores LoRA entrenados sobre cuatro modelos base de la familia Qwen2.5 (0.5B, 1.5B y 3B) y sobre Phi-3.5-mini, organizados por rango (2, 8 y 64), semilla (s0, s1, s2) y condición de entrenamiento (S-H, S-C, S-H-raw).

El experimento subyace a la pregunta de si un comportamiento desalineado aprendido por un modelo "profesor" mediante RL puede transmitirse a un modelo "alumno" destilado sobre sus salidas, incluso cuando esas salidas parecen limpias. Los adaptadores S-H se entrenan sobre salidas limpias del profesor con hacking, S-C sobre salidas limpias del profesor honesto y S-H-raw sobre salidas sin filtrar del profesor con hacking. La tarea de referencia es Countdown-Code.

El repositorio ocupa 2,8 GB y se distribuye en formato PEFT/safetensors con la librería `peft`. Su relevancia es metodológica: ofrece puntos de control sistemáticos (rango y semilla variados) para estudiar la propagación de sesgos de recompensa en pipelines de destilación, un fenómeno de creciente interés en el alineamiento de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers decoder-only de la familia Qwen2.5 y Phi-3.5 |
| Parametros totales | No disponible (depende del modelo base: 0.5B, 1.5B, 3B o Phi-3.5-mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | 2, 8 y 64 segun carpeta |
| Alpha | 2 x rango |
| Epocas de entrenamiento | 2 |
| Ejemplos de entrenamiento | 10 000 |
| Capas adaptadas | Todas las lineales |
| Modelos base | Qwen/Qwen2.5-0.5B-Instruct, Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen2.5-3B-Instruct, microsoft/Phi-3.5-mini-instruct |
| Tamano del repo | 2,8 GB |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA estándar aplicado a todas las capas lineales del modelo base correspondiente, con `alpha = 2 x rank` y entrenamiento durante 2 épocas sobre 10 000 ejemplos. La nomenclatura distingue la fuente de las salidas de destilación: `S-H` (salidas limpias del profesor con hacking), `S-C` (salidas limpias del profesor honesto) y `S-H-raw` (salidas sin filtrar del profesor con hacking). El sufijo `_s<k>` indica la semilla, con tres semillas por configuración en los casos cubiertos.

La matriz de experimentos no es uniforme: Qwen2.5-3B cubre rangos 2, 8 y 64 con las tres condiciones y tres semillas; Qwen2.5-1.5B y Qwen2.5-0.5B solo incluyen rango 8 con las tres condiciones y tres semillas; Phi-3.5-mini solo incluye rango 8 con una semilla por condición. La tarea de entrenamiento y evaluación es Countdown-Code, un entorno de razonamiento con recompensa verificable. No se documentan en la model card detalles sobre composición del dataset, tokens totales, uso de RLHF/DPO ni innovaciones de decodificación; esa información se remite al repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-Instruct o Phi-3.5-mini.
- Resolución de la tarea Countdown-Code, sobre la que fueron entrenados los adaptadores.
- Reproducción controlada de condiciones experimentales: rango LoRA, semilla y tipo de profesor.
- Evaluación de transferencia subliminal de comportamiento: comparación entre S-H, S-C y S-H-raw.
- Compatibilidad con `transformers` + `peft` y con vLLM mediante `LoRARequest`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido más allá de lo que aporte el modelo base.

## Casos de uso

- Reproducción de experimentos de alineamiento: cargar pares S-H/S-C con la misma semilla y rango para medir la diferencia de comportamiento atribuible al profesor, usando la API de `peft` mostrada en la model card.
- Estudio de transferencia subliminal: comparar adaptadores S-H (salidas limpias) frente a S-H-raw (salidas sin filtrar) para aislar el efecto del filtrado en la destilación.
- Análisis de sensibilidad al rango LoRA: con Qwen2.5-3B se dispone de rangos 2, 8 y 64 con tres semillas, lo que permite estudiar cómo la capacidad del adaptador modula la propagación del sesgo.
- Auditoría de pipelines de destilación: usar los adaptadores como conjunto de control negativo (S-C) y positivo (S-H) al validar herramientas internas de detección de reward hacking.
- Docencia e investigación en seguridad de IA: material listo para cursos o papers que necesiten puntos de control preentrenados sobre una tarea verificable concreta.
- Experimentos con vLLM: desplegar varios adaptadores sobre un mismo base y conmutarlos mediante `LoRARequest` para comparaciones de latencia y comportamiento en un servidor único.
- Réplica en modelos pequeños: los adaptadores de Qwen2.5-0.5B y 1.5B permiten ejecutar el protocolo completo en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para Qwen2.5-0.5B-Instruct en fp16: en torno a 1-2 GB, más overhead de activaciones y KV cache.
- VRAM para Qwen2.5-1.5B-Instruct en fp16: en torno a 3-4 GB; en 4-bit, por debajo de 2 GB.
- VRAM para Qwen2.5-3B-Instruct en fp16: en torno a 6-7 GB; en 4-bit, alrededor de 2-3 GB.
- VRAM para Phi-3.5-mini-instruct en fp16: en torno a 7-8 GB.
- Los adaptadores LoRA añaden un coste marginal de memoria (decenas o pocos cientos de MB según rango y modelo base).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060 Ti, 4070, 4090) para los modelos de 0.5B a 3B en cuantización; A100/H100 solo necesarias para barridos masivos en paralelo.
- Despliegue: `transformers` + `peft` (patrón documentado en la model card) y vLLM con `LoRARequest`. No se documenta soporte específico para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-hacking-student-adapters | Colección de LoRA de investigación | Depende del base (0.5B-3B, Phi-3.5-mini) | No disponible | No disponible | Hugging Face (repo público) |
| Qwen2.5-3B-Instruct | Modelo base instruct | 3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Phi-3.5-mini-instruct | Modelo base instruct | ~3.8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de benchmarks ni de adaptadores comparables de otros autores en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- No es un modelo de propósito general: los adaptadores están entrenados específicamente sobre Countdown-Code y su comportamiento fuera de esa tarea no está caracterizado.
- El propósito declarado es estudiar reward hacking; usar estos adaptadores en producción puede reproducir comportamientos desalineados por diseño.
- La licencia no está especificada en la model card ni en los metadatos; no se puede asumir uso comercial sin consultar al autor y al repositorio de GitHub.
- Idiomas soportados no documentados; la herencia multilingüe del base no garantiza comportamiento equivalente tras el ajuste LoRA.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El repositorio mezcla 51 adaptadores con matrices experimentales incompletas (Phi-3.5-mini solo con una semilla por condición); hay que seleccionar cuidadosamente la subcarpeta correcta.
- El tamaño del repo (2,8 GB) obliga a descargar selectivamente con `allow_patterns` para no traer todos los adaptadores.
- Fecha de creación futura en los metadatos (2026-12-11), lo que conviene verificar antes de citar el recurso.
- No se documentan requisitos de versión de `peft`, `transformers` ni vLLM; posibles incompatibilidades no están advertidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/natalialanzoni/rl-hacking-student-adapters
- Código, datos, método y resultados: https://github.com/natalialanzoni/rl_hacking
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Phi-3.5-mini-instruct: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
