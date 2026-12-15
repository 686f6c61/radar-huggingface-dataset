# MooCowSomething/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B es un modelo de lenguaje denso de 9.197 millones de parámetros (aproximadamente 9,2 mil millones) desarrollado por Ornith AI, publicado en el Hub bajo el identificador `MooCowSomething/Ornith-1.5-9B-GGUF`. Se trata del miembro más ligero de la familia Ornith-1.5 y está diseñado para despliegue en una sola GPU y, mediante su variante cuantizada Ornith-1.5-9B-Mobile, en dispositivos móviles. La model card lo describe como una evolución de Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales) que amplía el bucle de auto-mejora para optimizar conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de solución mediante aprendizaje por refuerzo.

Su relevancia actual radica en la propuesta metodológica: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de harnesses diseñados manualmente, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la política por RL. El resultado es un modelo de 9B con resultados competitivos en benchmarks de código y agentes (SWE-bench Verified 70,6; Terminal-Bench 2.1 con Terminus-2 46,2) frente a modelos de mayor tamaño como Qwen3.6-35B-A3B o Gemma-4-31B.

La ficha documenta la variante GGUF alojada en el repositorio `MooCowSomething/Ornith-1.5-9B-GGUF`, con licencia MIT y un tamaño de repositorio de 49,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE); la model card no detalla la arquitectura interna más allá de indicar que deriva de Qwen3.5 y Gemma4 |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene pesos en formato GGUF; no se detallan los niveles concretos de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio GGUF); la model card original referencia `transformers` y safetensors en el repositorio `ornith-ai/Ornith-1.5-9B` |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repositorio | 49,1 GB |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

Ornith-1.5-9B es un modelo denso de aproximadamente 9,2 mil millones de parámetros. La model card indica que Ornith-1.5 extiende Ornith-1.0, que a su vez se desarrolló sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-training adicionales. No se especifican en la información disponible el número de capas, la dimensión de los embeddings, el mecanismo de atención ni la longitud de contexto nativa.

La innovación principal declarada es metodológica: el bucle de auto-mejora se amplía desde la optimización de scaffolds y rollouts hasta la optimización conjunta de generación de tareas, construcción de scaffolds y rollouts de solución. El modelo genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y actualiza la política mediante aprendizaje por refuerzo. La model card remite a un blog para los detalles sobre el diseño de tareas, harness y recompensas de rollout. No se proporcionan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO más allá de la mención genérica a aprendizaje por refuerzo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y resolución de tareas de código y agentes: los benchmarks publicados se centran en Terminal-Bench 2.1 (con harness Terminus-2 y Claude Code) y SWE-bench (Verified, Pro y Multilingual).
- Capacidad de agente en entornos de terminal y de resolución de issues de software (SWE-bench), lo que implica uso de herramientas y razonamiento multi-paso.
- Despliegue eficiente en una sola GPU y, mediante la variante Ornith-1.5-9B-Mobile, en dispositivos móviles.
- No se documentan en la información disponible capacidades de visión, audio, modo de pensamiento explícito ni soporte multilingüe más allá del benchmark SWE-bench Multilingual.

## Casos de uso

- Agente de terminal automatizado: el modelo obtiene 46,2 en Terminal-Bench 2.1 con Terminus-2 y 47 con Claude Code, por lo que es adecuado para tareas de línea de comandos multi-paso en las que el agente debe interpretar salidas, ejecutar comandos y corregir errores.
- Resolución automática de issues en repositorios: con 70,6 en SWE-bench Verified y 47,5 en SWE-bench Pro, puede integrarse en pipelines que reciben un issue y generan un parche candidato para revisión humana.
- Mantenimiento de código en múltiples lenguajes: SWE-bench Multilingual evalúa la resolución de issues en varios lenguajes, lo que lo hace útil en repositorios poliglotas.
- Asistente de programación en local: al ser un modelo denso de 9B con pesos GGUF, puede ejecutarse en una estación de trabajo con una sola GPU para autocompletado, explicación de código y generación de tests sin depender de APIs externas.
- Despliegue en el borde o en móvil: la variante Ornith-1.5-9B-Mobile está pensada para dispositivos móviles, lo que permite asistentes conversacionales sin conexión con requisitos de memoria reducidos.
- Evaluación de pipelines de agentes: por su tamaño manejable y su licencia MIT, es adecuado como modelo de referencia para comparar harnesses (Terminus-2, Claude Code) y estrategias de scaffold en experimentos de investigación.
- Generación de datos sintéticos de tareas: dado que el método de entrenamiento se basa en generar tareas nuevas, el modelo puede emplearse para producir y filtrar tareas de entrenamiento en bucles de auto-mejora.

## Benchmarks y rendimiento

Los datos provienen de la model card de Ornith-1.5-9B. La tabla compara con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B. Las celdas con guion indican que el dato no aparece en la información disponible.

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47 | 40,6 | 18,9 | 49,2 | no disponible |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 | 73,4 | 52 |
| SWE-bench Pro | 47,5 | 42,9 | 31,3 | 49,5 | 35,7 |
| SWE-bench Multilingual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de parámetros (9,2B), en FP16 se situaría en torno a 18-20 GB, y en cuantizaciones GGUF de 4-5 bits en torno a 6-8 GB; estos valores son estimaciones y no proceden de la documentación del modelo.
- GPU recomendadas: la model card indica que está diseñado para despliegue en una sola GPU, pero no enumera modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño, las cuantizaciones GGUF de 4 bits serían compatibles con GPUs de consumo de 8-12 GB, pero no hay confirmación oficial.
- Opciones de despliegue: el repositorio es GGUF y la librería declarada es `transformers`; no se detallan en la información disponible soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 (Terminus-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B | 9,2B denso | no disponible | 70,6 | 46,2 | MIT | Hugging Face (GGUF y transformers) |
| Ornith-1.0-9B | 9B denso | no disponible | 69,4 | 43,1 | no disponible | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | 53,2 | 21,3 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / A3B activos (MoE) | no disponible | 73,4 | 52,5 | no disponible | Hugging Face |
| Gemma-4-31B | 31B | no disponible | 52 | 42,1 | no disponible | Hugging Face |

Ornith-1.5-9B supera a Qwen3.5-9B en todos los benchmarks de código y agentes reportados, y queda por debajo de Qwen3.6-35B-A3B (modelo MoE de mayor tamaño) en la mayoría de las métricas, con una diferencia de 2,8 puntos en SWE-bench Verified y 6,3 en Terminal-Bench 2.1 (Terminus-2).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo de generación de texto y código, el riesgo existe y debe mitigarse con verificación de parches y tests.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con enlace a la licencia en el repositorio original `ornith-ai/Ornith-1.5-9B`.
- El repositorio GGUF consultado (`MooCowSomething/Ornith-1.5-9B-GGUF`) tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad; conviene contrastar la fidelidad de la cuantización con el repositorio original.
- No se especifican los niveles de cuantización incluidos ni los requisitos de memoria de cada uno.
- Los resultados de benchmarks proceden de la model card del autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MooCowSomething/Ornith-1.5-9B-GGUF
- Repositorio original del modelo: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
