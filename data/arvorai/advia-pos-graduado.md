# ArvorAI/Advia-Pos-Graduado

## Resumen

Advia Pós-graduado (`v15.5`) es un modelo de lenguaje especializado en derecho brasileño desarrollado por Arvor Intelligence (`ArvorCo`), derivado de `google/gemma-4-E4B-it` mediante destilación dual unificada (DKD + Top-K 262K de Advia Doutor 31B). El objetivo es ofrecer un asistente jurídico compacto que se ejecute íntegramente offline en portátiles de 8 a 16 GB de RAM y en smartphones modernos, cubriendo preparación de exámenes de la OAB, ENAM y ENAMED.

El modelo combina un tamaño efectivo pequeño (artefacto cuantizado `Q4_K_M` de ~4,5 GB) con un corte de conocimiento del dominio fechado en diciembre de 2026. La relevancia inmediata radica en que, según sus benchmarks publicados, iguala la precisión global de un modelo comercial cerrado en un holdout ciego de exámenes jurídicos brasileños (67,30% en 318 preguntas de 320 oficiales) y supera a su modelo base en tareas jurídicas, médicas y de ciberseguridad, todo bajo licencia Apache 2.0 y con soporte multilingüe en portugués, inglés y español.

Incluye modo directo y un modo `--thinking` opcional que reduce la precisión general pero mantiene cero cortes por longitud, lo que resulta útil en escenarios con límites estrictos de token de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E4B-it` con destilación dual unificada (DKD + Top-K 262K de Advia Doutor 31B) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~4,5 GB) y Q8_0 (7,97 GB); MLX 4-bit en repositorio separado |
| Idiomas soportados | portugués (pt), inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX 4-bit |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it` (licencia Apache 2.0) y aplica una destilación dual unificada que combina DKD (Distilling with Knowledge Distillation) y Top-K 262K procedente de Advia Doutor 31B. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se describen innovaciones de atención como atención lineal o decodificación especulativa.

El entrenamiento está orientado al dominio jurídico brasileño y a la preparación de exámenes oficiales (OAB, ENAM, ENAMED), con un corte de conocimiento de dominio fechado en diciembre de 2026. Los artefactos publicados inscriben al modelo como derivado cuantizado del base, con foco en despliegue on-device (GGUF y MLX) y compatibilidad con endpoints.

## Capacidades

- Generación de texto conversacional en portugués, inglés y español.
- Razonamiento jurídico brasileño orientado a exámenes oficiales (OAB, ENAM, ENAMED).
- Resolución de preguntas de opción múltiple (MCQ) en derecho, medicina y otras disciplinas evaluadas en exámenes.
- Modo `--thinking` con etiquetas think para razonamiento explícito, con cero cortes en la evaluación publicada.
- Capacidades de redacción de piezas procesuales (2ª fase OAB) con resultado moderado según el propio autor.
- Tareas de seguridad defensiva (cybersec) y aprendizaje automático / sistemas recomendadores según el panel Docker publicado.
- Compatibilidad con endpoints y despliegue offline en dispositivos con RAM limitada.
- Soporte de identidad dual (12/13 prompts en la evaluación del autor).

## Casos de uso

- Preparación de exámenes de la OAB: el modelo puede resolver preguntas de opción múltiple del banco OAB con una precisión del 57/80 y 51/80 en OAB 47 y OAB 46 respectivamente, lo que lo hace útil como tutor offline para aspirantes en dispositivos sin conexión.
- Tutoría jurídica en portátiles de 8-16 GB RAM: con el cuantizado `Q4_K_M` (~4,5 GB), el modelo cabe en memoria y permite sesiones de estudio sin conexión en zonas con conectividad limitada.
- Asistencia en preparación de ENAM/ENAMED: con un 61/80 en ENAM 5 y un 82,22% en ENAMED 2025 Medicina, resulta adecuado como banco de práctica para opositores.
- Verificación de conocimientos multidisciplinares: el modelo mantiene capacidades médicas (77,78% en base, 82,22% en Advia) y de cybersec defensivo (80% con 16/20), permitiendo consultas de repaso transversal en formación técnica.
- Evaluación de pipelines de razonamiento: el modo `--thinking` con etiquetas think permite construir flujos de razonamiento explícito y auditable para comprobar pasos intermedios en contextos con límites estrictos de token.
- Prototipado de chatbots legales en español y portugués: la licencia Apache 2.0 y los artefactos GGUF facilitan la integración en demos con `llama.cpp` u Ollama sin coste de licencia.
- Evaluación comparativa de modelos cuantizados: publicado con benchmark reproducible en el repositorio `ArvorCo/advia`, sirve como referencia para estudiantes que quieran replicar evaluaciones pareadas en Docker.

## Benchmarks y rendimiento

| Benchmark | Advia Pós-graduado v15.5 Direct | Advia Pós-graduado v15.5 `--thinking` | `gemma-4-E4B-it` base | Delta Direct vs base |
|---|---:|---:|---:|---:|
| Holdout ciego 2026 OAB/ENAM (318) | 67,30% (214/318) | 59,43% (189/318) | no disponible | no disponible |
| OAB 47 (/80) | 57 | 53 | no disponible | no disponible |
| OAB 46 (/80) | 51 | 54 | no disponible | no disponible |
| ENAM 6 (/80) | 47 | 40 | no disponible | no disponible |
| ENAM 5 (/80) | 61 | 44 | no disponible | no disponible |
| 355 MCQs general | 59,15% (210/355) | 51,27% (182/355) | 50,70% | +8,45 pp |
| Magistratura TJGO+TJPE (162) | 52,47% | 45,68% | 40,12% | +12,35 pp |
| Columna 2 dos planes (160) | 75,00% (0,50% aluc.) | no disponible | no disponible | no disponible |
| 2ª fase OAB (14 piezas) | 6/14 (42,9%) / 12/14 cierre | no disponible | no disponible | no disponible |
| Identidad dual (13 prompts) | 12/13 (92,3%) | 12/13 (92,3%) | no disponible | no disponible |
| ENAMED 2025 Medicina (90) | 82,22% (74/90) | 73,33% (66/90) | 77,78% | +4,44 pp |
| ML & RSI (28, Docker) | 71,43% (20/28) | 67,86% (19/28) | 64,29% | +7,14 pp |
| CyberSec defensivo (20, Docker) | 80,00% (16/20) | 75,00% (15/20) | 65,00% | +15,00 pp |
| AA/TBench 4 pilares (Docker) | 76,54% (Coding 100%) | 84,88% (Coding 100%) | no disponible | no disponible |

Comparativa pareada del holdout ciego 2026 con modelo comercial: `claude-haiku-5-5` obtiene 67,30% (214/318; 216/320) y aprueba 2 de 4 exámenes, mientras que Advia Pós-graduado aprueba 3 de 4 (OAB 47, OAB 46 y ENAM 5).

## Requisitos de hardware

- VRAM/RAM estimada: ~4,5 GB para el cuantizado `Q4_K_M`; 7,97 GB para `Q8_0`; MLX 4-bit en repositorio separado.
- Perfil objetivo declarado: portátiles de 8 a 16 GB de RAM y smartphones modernos.
- GPU recomendadas: no disponible de forma explícita en la información; por tamaño, debería caber en GPU de consumo con 8 GB o más de VRAM (no verificado).
- Cabe en GPU de consumo con 8 GB o superior (estimación por tamaño de artefacto, no confirmada por el autor).
- Opciones de despliegue: `transformers`, GGUF (`llama.cpp`, Ollama mediante Modelfile publicado), MLX 4-bit en Apple Silicon.
- Latencia y throughput: no disponibles en la documentación publicada.

## Comparativa con modelos similares

| Aspecto | Advia Pós-graduado v15.5 | `gemma-4-E4B-it` (base) | `claude-haiku-5-5` (cerrado) | `Advia Doutor 31B` |
|---|---|---|---|---|
| Parametros | 7,46B en metadatos Hub (~4,5 GB GGUF Q4_K_M) | no disponible | no disponible (API) | 31B (referencia del autor) |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Dominio | Derecho brasileño, oposición, medicina | General | General | Derecho brasileño especializado |
| Licencia | Apache 2.0 | Apache 2.0 | Comercial cerrada | no disponible |
| Despliegue | Offline, GGUF/MLX/Ollama | Local y API | Solo API | Local (mayor huella) |
| Holdout ciego 2026 (318) | 67,30% (214/318) | no disponible | 67,30% (214/318) | no disponible |
| 355 MCQs | 59,15% | 50,70% | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte de sesgos y errores en redacción jurídica compleja: en la 2ª fase OAB el modelo acierta la vía procesual en 6/14 piezas (42,9%), y recomienda usar Advia Mestre o Advia Doutor para redacción procesual de alto riesgo.
- Riesgo de alucinación documentado: 0,50% en el panel Columna 2 (160 casos); los propios benchmarks son insuficientes para garantizar fiabilidad en producción jurídica sin revisión humana.
- No sustituye a abogado/a inscrito/a en la OAB ni a orientación médica profesional.
- El idioma de entrenamiento principal es portugués; inglés y español figuran como soportados, pero no se publican benchmarks en esos idiomas.
- No se ha publicado longitud de contexto en la información disponible, lo que limita la planificación de ventanas largas.
- El modo `--thinking` reduce la precisión general respecto al modo directo en la mayoría de benchmarks (p. ej. de 67,30% a 59,43% en el holdout ciego).
- El repositorio muestra muy bajo engagement (0 descargas, 0 likes en el momento de la consulta), por lo que no se han validado de forma independiente los resultados del autor.
- Corte de conocimiento declarado: diciembre de 2026; fuentes legales posteriores a esa fecha no están cubiertas.
- Licencia Apache 2.0 permite uso comercial, siempre que se respeten los términos de atribución de la licencia y de los modelos base heredados.

## Enlaces

- Hugging Face: https://huggingface.co/ArvorAI/Advia-Pos-Graduado
- Versión MLX 4-bit: https://huggingface.co/ArvorAI/Advia-Pos-Graduado-MLX-4bit
- Repositorio GitHub con benchmarks: https://github.com/ArvorCo/advia
- Guía de inferencia: https://github.com/ArvorCo/advia/blob/main/inference/README.md
- Modelfile para Ollama: https://github.com/ArvorCo/advia/blob/main/inference/modelfiles/Modelfile.pos-graduado
- Modelo base: `google/gemma-4-E4B-it` (identificador en el Hub de Hugging Face)
