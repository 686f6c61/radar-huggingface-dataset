# Cogvera-Labs/Akeratos-Billet-Mid

## Resumen

Akeratos Billet Mid es un modelo de lenguaje base de tipo transformer con una innovación estructural: junto al núcleo transformer de 162 millones de parámetros, incorpora una tabla de n-gramas de 6.000 millones de números entrenados (un vector por cada bigrama y trigrama hasheado), lo que eleva el cómputo de parámetros efectivo a 6.000 millones sin que el transformer crezca. Lo desarrolla Cogvera-Labs y se distribuye bajo licencia Apache-2.0. Es la continuación de Akeratos Billet tras un día adicional de entrenamiento (mid-training) sobre una mezcla más amplia de datos.

El modelo resuelve un problema concreto de eficiencia: obtener ganancias de modelado del lenguaje (medidas en bits por byte) sin escalar el transformer, mediante una tabla de n-gramas entrenada que actúa como memoria léxica. Frente a su gemelo sin tabla (Billet Mid-Twin), reduce los bits por byte en texto web retenido de 0,9071 a 0,8909 (−0,0162, intervalo del 95 % de −0,0170 a −0,0154).

Es relevante ahora por su enfoque de ciencia abierta y reproducibilidad: todo el entrenamiento se ejecutó en un solo MacBook Pro con Apple Silicon, se publican los registros paso a paso, el plan de análisis y los pesos byte a byte del checkpoint evaluado. No es un modelo de chat ni sigue instrucciones; es un modelo base que continúa texto en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de n-gramas hasheados (bigramas y trigramas) |
| Parámetros totales | 162M en el núcleo transformer + 6.000M en la tabla de n-gramas |
| Parámetros activos | No aplica (no es MoE; la tabla se consulta por hash) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no compatible con GGUF ni mlx-lm) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0, sin gating |
| Formato de pesos | safetensors (dense.safetensors, ema.safetensors, table/ en 12 shards), tokenizer.json (tokenizer de SmolLM2) |

## Arquitectura y entrenamiento

El modelo combina un transformer denso de 162M de parámetros con una tabla de 6.000 millones de números entrenados, un vector por cada bigrama y trigrama hasheado. La tabla se consulta mediante hash y actúa como memoria de secuencias cortas, complementando al transformer. El tokenizador es el de SmolLM2.

El pre-entrenamiento de la base Billet consistió en una pasada de 3.200 millones de tokens de FineWeb-Edu durante cuatro días y medio en un MacBook Pro. El mid-training de esta versión duró 22 horas: donde la tasa de aprendizaje empieza a decaer, el entrenamiento se bifurca y termina sobre una mezcla de 640 millones de tokens, cuatro quintas partes del mismo texto y el resto historias, libros de texto, aritmética, preguntas y conversaciones (4 % de texto de chat). La mezcla se eligió sobre el gemelo, en un split de validación, antes de aplicarla a Billet. El modelo incluye una media móvil exponencial de los pesos (ema.safetensors). No se aplicó RLHF ni DPO; no está ajustado para seguir instrucciones.

## Capacidades

- Generación y continuación de texto en inglés.
- Modelado del lenguaje con memoria de n-gramas para secuencias cortas (bigramas y trigramas).
- Razonamiento aritmético básico (entrenado con datos de aritmética en la mezcla de mid-training).
- Exposición a texto conversacional (4 % de la mezcla), sin ajuste de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- Capacidades especiales: ninguna (no hay modo thinking, visión ni audio).

## Casos de uso

- Investigación sobre arquitecturas con memoria de n-gramas: sirve para reproducir y extender el experimento de tabla hasheada frente a un transformer gemelo, comparando bits por byte en texto retenido.
- Evaluación de eficiencia en Apple Silicon: permite medir latencia y memoria de un modelo de 13,0 GiB en un MacBook Pro de 16 GB o más, como referencia de entrenamiento e inferencia local.
- Generación de texto de dominio general en inglés: continuación de documentos, artículos o descripciones donde no se requiere seguir instrucciones.
- Estudio de sesgos y alucinación en modelos base pequeños: la publicación de registros y plan de análisis facilita auditorías reproducibles sobre respuestas erróneas confiadas.
- Base para fine-tuning posterior: al ser un modelo base Apache-2.0 sin gating, se puede ajustar para tareas concretas (clasificación, resumen) con datos propios.
- Docencia y ciencia abierta: el flujo completo (comandos, tiempos y memoria de cada etapa) documentado en el repositorio permite replicar el entrenamiento en hardware de consumo.
- Comparación de tokenizadores y mezclas de datos: el uso del tokenizador de SmolLM2 y la mezcla elegida en validación permiten aislar el efecto de cada decisión.

## Benchmarks y rendimiento

Evaluación zero-shot, conjuntos completos, lm-evaluation-harness 0.4.13. Las filas de los otros modelos provienen de los ficheros publicados por EleutherAI.

| Modelo | PIQA | ARC-Easy | WinoGrande | LAMBADA | ARC-Challenge |
|---|---|---|---|---|---|
| Billet Mid | 0,644 | 0,540 | 0,523 | 0,336 | 0,265 |
| Billet Mid-Twin | 0,641 | 0,577 | 0,522 | 0,330 | 0,280 |
| Pythia-160M | 0,627 | 0,435 | 0,531 | 0,328 | 0,233 |
| OPT-125M | 0,630 | 0,435 | 0,503 | 0,379 | 0,228 |

Billet Mid supera a Pythia-160M en cuatro de cinco tareas y a OPT-125M en cuatro de cinco; no supera a Pythia-160M en WinoGrande ni a OPT-125M en LAMBADA. En texto web retenido cuesta 0,004 bits por byte menos que Billet, y la tabla sigue liderando: 0,8909 frente a 0,9071 del gemelo (−0,0162, intervalo del 95 % de −0,0170 a −0,0154). Tras corrección por once tareas, la única diferencia reclamada entre ambas variantes es que Billet Mid es inferior a su gemelo en ARC-Easy. Cada modelo se entrenó una sola vez.

## Requisitos de hardware

- Memoria: 13,0 GiB para el modelo completo (descarga de 14,3 GB).
- Hardware: Mac con Apple Silicon y macOS 14 o posterior.
- En un Mac de 16 GB, la model card recomienda empezar por el gemelo sin tabla (Billet Mid-Twin): 2,2 GB y 1,8 GiB de memoria.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; solo funciona el código propio de Akeratos.
- Opciones de despliegue: `pip install akeratos==0.2.0`, descarga con `hf download` y generación con `bake generate`. No compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PIQA | ARC-Easy | WinoGrande | LAMBADA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Billet Mid | 162M + tabla 6.000M | No disponible | 0,644 | 0,540 | 0,523 | 0,336 | Apache-2.0 | Hugging Face, sin gating |
| Billet Mid-Twin | 162M (sin tabla) | No disponible | 0,641 | 0,577 | 0,522 | 0,330 | Apache-2.0 | Hugging Face, sin gating |
| Pythia-160M | 160M | No disponible | 0,627 | 0,435 | 0,531 | 0,328 | Apache-2.0 | Hugging Face |
| OPT-125M | 125M | No disponible | 0,630 | 0,435 | 0,503 | 0,379 | Apache-2.0 (con restricciones de uso) | Hugging Face |

## Limitaciones y advertencias

- Continúa texto; no sigue instrucciones. No debe usarse como asistente conversacional sin fine-tuning.
- Afirma cosas falsas con confianza y puede repetir errores, sesgos y datos personales presentes en el texto web de entrenamiento.
- Solo inglés.
- Solo lo ejecuta el código propio de Akeratos; no es compatible con transformers, mlx-lm ni herramientas GGUF, lo que limita su integración en pipelines estándar.
- Requiere Apple Silicon y macOS 14 o posterior; no hay soporte para GPU dedicadas.
- El mid-training no redujo las respuestas erróneas confiadas en ninguna de las doce lecturas analizadas (ARC-Easy, HellaSwag, PIQA y WinoGrande a confianzas 0,5, 0,75 y 0,9).
- Cada modelo se entrenó una sola vez; las comparaciones estadísticas entre variantes son limitadas.
- La decodificación greedy del comando de ejemplo entra en bucle tras la primera respuesta.
- Licencia Apache-2.0 permite uso comercial, pero el fichero NOTICE recoge avisos sobre los datos de entrenamiento y el tokenizador que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid
- Modelo base: https://huggingface.co/Cogvera-Labs/Akeratos-Billet
- Gemelo sin tabla: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid-Twin
- Documentación de etapas de entrenamiento: https://github.com/cogvera-labs/akeratos/blob/main/docs/stages.md
- Repositorio del software: https://github.com/cogvera-labs/akeratos
- Citación (CITATION.cff): https://github.com/cogvera-labs/akeratos/blob/main/CITATION.cff
- DOI: https://doi.org/10.5281/zenodo.24211848
- Discusiones: https://github.com/cogvera-labs/akeratos/discussions
- Incidencias: https://github.com/cogvera-labs/akeratos/issues
- Seguridad: https://github.com/cogvera-labs/akeratos/security
