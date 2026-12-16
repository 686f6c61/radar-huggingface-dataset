# naiss-se/hemma-gemma-4-12b-v0.5

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.5` es un modelo de instrucciones de 12B parámetros en sueco, obtenido mediante post-entrenamiento sobre `google/gemma-4-12B-it`. Lo desarrollan NAISS y Renaissance Labs dentro de la serie Hemma de post-entrenamiento soberano para modelos de lenguaje en sueco. El entrenamiento combina RLVR (reinforcement learning with verifiable rewards) y GRPO, según las etiquetas de la model card.

El modelo resuelve un problema concreto: los modelos generalistas de 12B rinden de forma desigual en sueco, especialmente en tareas generativas evaluadas por EuroEval. Según la model card, esta versión alcanza el primer puesto en la clase abierta de ≤12B con una media de 59,36 en las 8 tareas canónicas del leaderboard sueco de EuroEval, por delante de Bielik-11B-v3.2-Instruct (59,01), del propio Gemma-4-12B-it base (57,28) y de Qwen3.5-9B (54,62).

Es relevante ahora porque demuestra una vía de post-entrenamiento verificable y reproducible (con paper técnico y tracker de entrenamiento público) para lenguas de menor representación, y porque el modelo base Gemma-4 incluye capacidades multimodales de entrada imagen-texto según los metadatos del Hub, aunque la model card se centra en el rendimiento en texto sueco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4; detalles internos no disponibles) |
| Parámetros totales | 11.959.730.224 (≈12B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card (pesos en safetensors; el repo ocupa 24,0 GB) |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Gemma (licencia de la familia Gemma de Google) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y aplica un post-entrenamiento en sueco denominado Hemma. Las etiquetas del Hub y de la model card indican RLVR y GRPO: aprendizaje por refuerzo con recompensas verificables y optimización de política relativa de grupo. La model card menciona un paper técnico titulado "Hemma: Direct Verifiable Reinforcement Learning and Sovereign Post-Training for Swedish Language Models", que describe el enfoque de RL verificable directo y post-entrenamiento soberano.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de SFT o DPO. Tampoco se detallan innovaciones de arquitectura propias: la arquitectura subyacente es la de Gemma 4 según el campo `gemma4_unified`. El pipeline del Hub es `text-generation`, si bien los tags incluyen `image-text-to-text`, lo que sugiere que el modelo base conserva capacidad de entrada multimodal.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con ajuste específico para instrucciones en sueco.
- Seguimiento estricto de instrucciones: la model card reporta un 85,60% en Multi-IFEval.
- Razonamiento y QA en sueco, evaluado en tareas como SweReC, ScaLA-sv, SUC 3.0, WikiQA, SweDN, Skolprov, SvFacts y Winogrande.
- Reducción de alucinación en RAG con contexto: la model card indica un 0,64% de alucinación en escenarios de RAG con anclaje documental.
- Redacción en *klarspråk* (lenguaje claro administrativo sueco).
- Tutoría escolar y académica, orientada a pruebas tipo Skolprov.
- Capacidad de entrada imagen-texto heredada del modelo base según los tags del Hub (no detallada en la model card).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en sueco: el modelo puede gestionar conversaciones multi-turno con seguimiento estricto de instrucciones (85,60% en Multi-IFEval), adecuado para flujos de soporte con políticas definidas y respuestas en registro formal.
- RAG documental con anclaje: con un 0,64% de alucinación reportado en escenarios con contexto, es apto para asistentes que responden sobre normativa, manuales o documentación interna en sueco.
- Redacción administrativa en *klarspråk*: generación y reescritura de comunicaciones públicas y textos institucionales en lenguaje claro sueco, un requisito habitual en el sector público sueco.
- Tutoría escolar y preparación de exámenes: con 65,91 en Skolprov, puede usarse como asistente de estudio para alumnos y profesores en asignaturas evaluadas por ese tipo de pruebas.
- Evaluación de conocimiento factual en sueco: con 28,90 en SvFacts, sirve como base para sistemas de QA factual que requieran validación adicional contra fuentes.
- Despliegue soberano en infraestructura propia: al ser un modelo abierto de 12B con licencia Gemma, puede ejecutarse en una GPU de 24 GB o en Apple Silicon, lo que facilita despliegues en entornos europeos con requisitos de residencia de datos.
- Clasificación y resolución de tareas en sueco (SweReC, 80,00): útil para enrutado de peticiones o resolución de problemas en entornos educativos y de servicios públicos.

## Benchmarks y rendimiento

Resultados en las 8 tareas canónicas del leaderboard generativo sueco de EuroEval (clase abierta ≤12B), según la model card:

| Modelo | Params | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | 80,00 | 62,16 | 75,37 | 77,20 | 36,64 | 65,91 | 28,90 | 48,70 | 59,36 |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | 73,96 | 64,58 | 65,41 | 89,00 | 40,05 | 71,95 | 25,12 | 41,99 | 59,01 |
| google/gemma-4-12B-it (base) | 12B | 78,96 | 59,78 | 78,58 | 76,35 | 38,73 | 45,59 | 32,94 | 47,33 | 57,28 |
| Qwen/Qwen3.5-9B | 10B | 80,13 | 54,49 | 63,78 | 49,83 | 38,24 | 65,76 | 23,18 | 61,54 | 54,62 |
| google/gemma-3-12b-it | 12B | 79,38 | 59,51 | 61,45 | 74,43 | 36,80 | 54,10 | 29,82 | 34,65 | 53,77 |

Métricas adicionales citadas en la model card: 85,60% en Multi-IFEval y 0,64% de alucinación en RAG. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: alrededor de 24 GB en precisión de 16 bits para los 11,96B parámetros (los pesos en safetensors ocupan 24,0 GB en el repositorio). En cuantización de 8 bits se estiman unos 12-13 GB; en 4 bits, unos 7-8 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) para inferencia en 16 bits, según la propia tabla de la model card ("1× 24 GB GPU / Apple Silicon"). Para mayor throughput, A100 o H100.
- Consumer GPU: cabe en RTX 4090 (24 GB) en 16 bits; en tarjetas de 16 GB o menos requeriría cuantización, no publicada por el autor.
- Apple Silicon: la model card lo indica como plataforma de ejecución típica.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se confirma soporte oficial de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Licencia | Media EuroEval sv (8 tareas) | Notas |
|---|---:|---|---:|---|
| naiss-se/hemma-gemma-4-12b-v0.5 | 12B | Gemma | 59,36 | Mejor media en ≤12B; mejor Skolprov (65,91) y SweReC (80,00) de la clase |
| speakleash/Bielik-11B-v3.2-Instruct | 11B | No disponible en la información | 59,01 | Mejor WikiQA (89,00) y SweDN (40,05) |
| google/gemma-4-12B-it | 12B | Gemma | 57,28 | Modelo base; mejor SUC 3.0 (78,58) y SvFacts (32,94) |
| Qwen/Qwen3.5-9B | 10B | No disponible en la información | 54,62 | Mejor Winogrande (61,54); peor WikiQA (49,83) |

Frente a `naiss-se/hemma-prelude-9b-v0.4` (9B, licencia Apache-2.0, 44,95 de media), el modelo Gemma-4 supera ampliamente en media, aunque el Prelude ofrece una licencia más permisiva para despliegues que requieran procedencia Apache-2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar especializado en sueco, el comportamiento en otros idiomas distintos de sv y en puede degradarse.
- Riesgo de alucinación: la model card reporta un 0,64% en escenarios de RAG con anclaje, pero no hay datos de alucinación en generación libre; conviene validar en producción.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- Licencia: licencia Gemma, con las restricciones de uso comercial y políticas de uso aceptable de la familia Gemma de Google; no es Apache-2.0 como el modelo Prelude de la misma serie.
- Rendimiento desigual por tarea: SvFacts (28,90) y Winogrande (48,70) quedan por debajo de varios competidores, por lo que no es la mejor opción para QA factual puro ni para tareas de sentido común evaluadas por Winogrande.
- Caveat de evaluación: los resultados provienen del leaderboard EuroEval sueco y de la propia model card; no se han publicado benchmarks estándar internacionales (MMLU, HumanEval, GSM8K) en la información disponible.
- Soporte de tool calling, agentes y modo de razonamiento explícito no confirmado; verificar antes de integrarlo en pipelines agénticos.
- El modelo tiene pocas descargas (302) y 0 likes en el momento de la consulta, lo que indica una adopción todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper técnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.5-s3c-rl/
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo relacionado (Hemma Prelude 9B): https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo relacionado (Hemma Qwen4 35B-A3B): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
