# abdalla-3077/Qwen2.5-3B-NAGHAM-Lyrics-Writer-GGUF

## Resumen

NAGHAM (نغم) es un ajuste fino del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario abdalla-3077, especializado en la composición de letras de canciones en árabe egipcio coloquial. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 con 3.085.938.688 parámetros y se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, lo que permite su ejecución en una única GPU de consumo o incluso en CPU mediante llama.cpp u Ollama.

El problema que aborda es la generación creativa de letras musicales en un dialecto específico (masri) para el que los modelos generalistas suelen producir árabe estándar moderno (MSA) en lugar de la variante coloquial. El ajuste se realizó mediante supervisión fina (SFT) con Unsloth sobre el modelo base instruct, y el autor reporta una pureza dialectal del 97,5 % en su propia evaluación heurística.

Es relevante para desarrolladores que necesiten integrar generación de letras en árabe egipcio en aplicaciones ligeras, dado su reducido tamaño (repo de 1,9 GB), su compatibilidad con Ollama y llama.cpp, y su bajo requisito de VRAM (5,8 GB en una T4). No obstante, la evaluación publicada es un smoke test de cinco prompts y no debe confundirse con benchmarks rigurosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea n_ctx=2048; el modelo base soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Arabe, principalmente dialecto egipcio (ar) |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5 de 3B parámetros: transformer decoder-only con atención de múltiples cabezas, RoPE y las mejoras de la familia Qwen2.5 sobre Qwen2. El modelo base Qwen2.5-3B-Instruct fue entrenado originalmente por Alibaba con un corpus multilingüe de hasta 18 billones de tokens y ajustado con RLHF/DPO; NAGHAM parte de ese checkpoint instruct.

El ajuste fino de NAGHAM se realizó mediante supervisión fina (SFT) con la librería Unsloth, orientado a dos tareas: composición libre de letras (balada, pop, romántico, rap/trap) y continuación de versos respetando métrica y rima. No se detalla en la información disponible el volumen ni la composición del dataset de ajuste, ni si se aplicaron etapas adicionales de RLHF o DPO sobre el modelo resultante. La model card menciona que las etiquetas de razonamiento del template ChatML estándar de Qwen2.5 se aplican automáticamente con `--jinja` y Ollama.

## Capacidades

- Generación de letras de canciones en árabe egipcio coloquial para estilos como balada, pop, romántico y rap/trap.
- Continuación de versos existentes manteniendo metro y rima (tarea de rhyme/meter-matched continuation).
- Generación de texto creativo conversacional mediante el template ChatML de Qwen2.5.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-3B-Instruct (no validado específicamente en el ajuste).
- Capacidades multilingües residuales del modelo base, aunque el ajuste se centra en árabe egipcio.
- No se documentan capacidades de visión, audio ni thinking mode en la información disponible.

## Casos de uso

- Generación de letras para artistas y productores musicales: el modelo acepta una indicación de estilo y temática (por ejemplo, "balada romántica en egipcio sobre la nostalgia") y produce letras completas en pocos segundos, gracias a su throughput de 32,5 tokens/s en T4.
- Composición asistida en estudios de grabación: integrado vía Ollama o llama.cpp en una estación de trabajo local, permite iterar rápidamente sobre borradores de letras sin depender de servicios en la nube.
- Continuación de versos en aplicaciones de escritura creativa: el modelo destaca en la tarea de completar líneas existentes respetando métrica y rima (puntuación de 83,2 en rhythm en el prompt de rhyme completion), lo que lo hace útil para herramientas de co-escritura.
- Prototipado de contenido para redes sociales y campañas: generación de jingles o letras cortas en dialecto egipcio para publicaciones, con bajo coste de inferencia en GPU de consumo.
- Educación y estudio del dialecto egipcio: uso como herramienta de ejemplo de generación de texto coloquial para estudiantes de árabe que quieran comparar registro formal y dialectal.
- Aplicaciones móviles o de escritorio con recursos limitados: al caber en 5,8 GB de VRAM o ejecutarse en CPU, puede desplegarse en portátiles con GPU modesta (por ejemplo, RTX 3060) o incluso en entornos sin GPU mediante llama.cpp cuantizado.
- Generación de variaciones temáticas para catálogos musicales: el modelo permite producir múltiples versiones de una letra sobre un mismo tema con temperatura ajustable, útil para sellos discográficos o bibliotecas de contenido.

## Benchmarks y rendimiento

Los datos disponibles provienen de una evaluación automática heurística del propio autor sobre cinco prompts en una Tesla T4 con el archivo Q4_K_M. No son comparables con benchmarks publicados como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Throughput medio | 32,5 tokens/s |
| VRAM pico | 5,8 GB |
| Latencia por prompt | 1,3 s a 10,7 s según longitud de salida |
| Overall (heurístico) | 81,7 |
| Pureza de dialecto árabe | 97,5 |
| Diversidad léxica | 87,6 |
| Consistencia de ritmo y métrica | 60,0 |

Desglose por prompt:

| Prompt | Pureza | Diversidad | Estructura | Ritmo | Overall |
|---|---|---|---|---|---|
| Balada triste | 95,0 | 94,9 | 0,0 | 53,9 | 65,7 |
| Pop animado | 92,4 | 70,6 | 100,0 | 65,5 | 80,7 |
| Completado de rima | 100,0 | 90,9 | 100,0 | 83,2 | 93,1 |
| Clásico romántico | 100,0 | 88,6 | 100,0 | 82,3 | 92,2 |
| Rap / trap | 100,0 | 93,0 | 100,0 | 14,9 | 76,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB en pico con Q4_K_M (medido en Tesla T4).
- GPU recomendadas: Tesla T4, RTX 3060 12 GB, RTX 4060 Ti, RTX 4090; cualquier GPU con al menos 6 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...`), llama-cpp-python; no se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: 32,5 tokens/s en T4; latencia por prompt entre 1,3 s y 10,7 s según la longitud de salida.
- Tamaño del repositorio: 1,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NAGHAM (este modelo) | 3,09 B | no disponible (base: 32.768) | qwen-research | GGUF Q4_K_M | Ajuste en árabe egipcio para letras |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | qwen-research | safetensors, GGUF | Modelo base generalista, no especializado en dialecto |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens | qwen-research | safetensors, GGUF | Mayor capacidad general, requiere más VRAM |
| Modelos de letras en árabe comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas específicas documentadas en la información proporcionada |

## Limitaciones y advertencias

- La evaluación publicada es un smoke test de cinco prompts con métricas heurísticas automáticas; no es una validación rigurosa de calidad literaria ni de coherencia.
- El ritmo y la métrica son el punto más débil (60,0 de media, 14,9 en rap/trap); el modelo falla en mantener el compás en estilos con estructuras rítmicas estrictas.
- La adherencia a la estructura fue de 0 en el prompt de balada triste, lo que indica que puede ignorar instrucciones de formato en algunos casos.
- Riesgo de alucinación y de mezcla de registros: aunque la pureza dialectal es alta, puede introducir términos de árabe estándar o construcciones incoherentes.
- Licencia qwen-research: restricciones para uso comercial; es necesario revisar los términos de la licencia de Qwen2.5-3B-Instruct antes de desplegar en producción.
- El contexto efectivo no está documentado para este ajuste; los ejemplos de uso emplean n_ctx=2048, muy por debajo de los 32.768 del modelo base, lo que limita conversaciones o letras muy largas.
- Solo se distribuye una cuantización Q4_K_M; no hay versiones Q8, Q5 o FP16 en el repositorio, lo que limita el ajuste fino de calidad frente a velocidad.
- El modelo está especializado en árabe egipcio; su rendimiento en otros dialectos árabes o en otros idiomas no está validado y probablemente sea inferior al del modelo base.
- No se documentan sesgos específicos, pero al ser un ajuste sobre Qwen2.5 hereda los sesgos del corpus original, no evaluados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdalla-3077/Qwen2.5-3B-NAGHAM-Lyrics-Writer-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- llama.cpp: no se proporciona enlace directo en la información disponible
