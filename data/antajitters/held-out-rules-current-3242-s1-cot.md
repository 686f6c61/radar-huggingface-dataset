# Antajitters/held-out-rules-current-3242-s1-cot

## Resumen

Held-out-rules-current-3242-s1-cot es un adaptador PEFT/LoRA, no un modelo autónomo, que ajusta Llama 3.2 3B Instruct para una tarea muy concreta: generar respuestas sobre un experimento de filtrado de reglas en un grafo de conocimiento del dominio energético. Lo desarrolla el usuario Antajitters y se enmarca en el repositorio de investigación held-out-rules, cuyo objetivo es estudiar la generalización ante reglas no vistas durante el entrenamiento, el uso del contexto y la fidelidad del razonamiento generado.

El ajuste se realizó mediante QLoRA de 4 bits sobre `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, con 4.190 filas de entrenamiento, 500 de validación y 1.172 de test, 3 épocas y una longitud máxima de secuencia de 8.192 tokens. La variante S1 significa que en el prompt solo se proporciona la pregunta, sin hechos del grafo, y la variante CoT supervisa al modelo para que emita una traza de evidencia, regla y conclusión en inglés antes de la respuesta final.

Es relevante como artefacto de investigación reproducible sobre fidelidad del razonamiento en modelos pequeños, no como asistente de propósito general. El autor lo declara explícitamente inadecuado como fuente de consejo factual. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre base cuantizada en 4 bits |
| Parámetros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base Llama 3.2 3B tiene 3,21 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | QLoRA 4 bits en el entrenamiento; el adaptador se distribuye en safetensors y se carga sobre base bnb-4bit |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 3B Instruct, un transformer decoder-only con atención causal estándar. El método es QLoRA de 4 bits con supervisión (SFT), con rango LoRA 16, alpha 32 y dropout 0,05, aplicado a los módulos q, k, v, o, gate, up y down. El entrenamiento registrado fue de 0,96 horas, con semilla 42 y 3 épocas sobre 4.190 filas.

La innovación metodológica no está en la arquitectura sino en el esquema de datos: la variante S1 presenta solo la pregunta sin hechos del grafo, y la variante CoT supervisa al modelo para producir una traza en inglés con etiquetas think seguida de la respuesta final. El conjunto de test contiene 1.172 ejemplos y las métricas se calculan sobre la respuesta final tras el CoT. El autor reporta que la diferencia CoT menos No-CoT fue de 4,61 puntos en Hits@Hard, 5,80 en F1, 4,35 en exactitud y 6,10 en precisión.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Llama 3.2.
- Razonamiento encadenado supervisado: emite una traza de evidencia, regla y conclusión dentro de etiquetas think antes de la respuesta.
- Respuesta a preguntas sobre un esquema de tarea concreto de filtrado de reglas en un grafo de conocimiento energético.
- Formato de salida estructurado y consistente con el esquema del experimento (cobertura de formato CoT del 100 % en test).
- No soporta de forma declarada tool calling, function calling, agentes multi-paso, visión ni audio.
- Multilingüe limitado al inglés; no se declaran capacidades en otros idiomas.
- No es un asistente de propósito general: su competencia está acotada al dominio y esquema del experimento.

## Casos de uso

- Investigación sobre generalización de reglas no vistas: permite reproducir el experimento held-out-rules y comparar variantes CoT y No-CoT con las mismas particiones y métricas.
- Estudio de fidelidad del razonamiento: el adaptador genera trazas evaluables claim por claim, útiles para analizar la brecha entre respuesta correcta y razonamiento fiel.
- Evaluación de métodos de cuantización y PEFT: sirve como caso de referencia para medir el impacto de QLoRA de 4 bits en tareas de razonamiento acotado.
- Baseline para modelos pequeños en dominios estructurados: con 3B parámetros y 8.192 tokens de contexto, es un punto de comparación barato frente a modelos mayores en tareas de filtrado de reglas.
- Docencia y divulgación: ejemplo reproducible de pipeline completo (datos, entrenamiento, evaluación y jueces automáticos) para cursos de ajuste fino.
- Auditoría de jueces automáticos: los resultados de fidelidad obtenidos con un juez GPT permiten estudiar el error del evaluador comparándolo con revisión manual.
- No se recomienda para atención al cliente, generación de código en producción ni asesoramiento factual, dado el alcance declarado por el autor.

## Benchmarks y rendimiento

Resultados en el conjunto de test held-out de 1.172 ejemplos, variante CoT, métricas sobre la respuesta final:

| Métrica | CoT |
|---|---:|
| Hits@Hard | 51,79 % |
| Macro F1 | 50,22 % |
| Exact-set accuracy | 45,65 % |
| Macro precision | 50,90 % |

Diferencias medidas CoT menos No-CoT: Hits@Hard +4,61 %, F1 +5,80 %, exactitud +4,35 %, precisión +6,10 %.

Fidelidad del razonamiento (juez automático gpt-5.4-2026-03-05, evaluación claim por claim):

| Métrica | Valor |
|---|---:|
| Cobertura de formato CoT | 100,00 % |
| Fidelidad respecto a referencia | 12,23 % |
| Fidelidad respecto a contexto | N/A (S1 no aporta hechos en el prompt) |
| Tasa de conclusión soportada | 13,82 % |
| Tasa de contradicción | 11,86 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base Llama 3.2 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM para los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia en 4 bits; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits; en 16 bits necesitaría unos 7-8 GB solo para pesos.
- Opciones de despliegue: transformers con peft y bitsandbytes (ruta documentada por el autor); también es viable exportar el adaptador fusionado a GGUF para llama.cpp u Ollama, o servirlo con vLLM o TGI tras fusionar, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles. El entrenamiento registrado de 0,96 horas sugiere un coste de ajuste bajo, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Rendimiento en esta tarea |
|---|---|---|---|---|---|
| held-out-rules-current-3242-s1-cot | 3B (base) + LoRA | 8.192 | Adaptador PEFT especializado | llama3.2 | Hits@Hard 51,79 %; F1 50,22 % |
| Llama 3.2 3B Instruct (base sin ajuste) | 3,21 mil millones | 128K (modelo original) | Modelo generalista | llama3.2 | No evaluado en la información disponible |
| Variante No-CoT del mismo experimento | 3B (base) + LoRA | 8.192 | Adaptador PEFT especializado | llama3.2 | Inferior en 4,61 puntos de Hits@Hard según el autor |
| Modelos de 3B de la competencia (p. ej. Qwen2.5 3B, Gemma 2 2B) | 2-3B | 32K-128K | Modelos generalistas | Apache 2.0 / Gemma | No disponible para esta tarea |

La comparación directa solo es posible con la variante No-CoT del mismo experimento; no hay datos públicos que permitan situar este adaptador frente a otros modelos en la tarea de filtrado de reglas.

## Limitaciones y advertencias

- Los resultados son específicos de la partición Current-3242 y del formato de prompt del experimento; no demuestran capacidad de razonamiento general.
- Las trazas CoT son salidas post-hoc y no están garantizadas como fieles: la fidelidad respecto a la referencia es del 12,23 % y la tasa de conclusión soportada del 13,82 %, con un 11,86 % de contradicciones.
- Las puntuaciones de fidelidad provienen de un juez automático (GPT) y pueden contener error del evaluador; el autor recomienda complementarlas con revisión manual.
- En el setup S1 no hay hechos visibles en el prompt, por lo que la fidelidad respecto al contexto queda indefinida.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la política de uso de Meta para uso comercial.
- Solo soporta inglés y no está pensado como asistente general ni como fuente de consejo factual.
- Riesgo de alucinación elevado en dominios fuera del esquema entrenado y en preguntas que requieran conocimiento factual no cubierto por el grafo.
- No se declaran sesgos específicos medidos; al ser un ajuste sobre Llama 3.2, hereda los sesgos del modelo base.
- El repositorio no incluye pesos fusionados: requiere descargar el modelo base y aplicar el adaptador, lo que añade pasos y dependencias en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s1-cot
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Código y salidas del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Repositorio principal del proyecto: https://github.com/jeanpetitY/held-out-rules
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
