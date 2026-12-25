# ambitionmagician/drbrentallenjensen-paleontology

## Resumen

`drbrentallenjensen-paleontology` es un modelo especializado en paleontología publicado por ambitionmagician (atribuido a Dr. Brent Allen Jensen, Radical Blueprinting Research), obtenido al fusionar un adaptador especializado sobre el modelo base `HuggingFaceTB/SmolLM3-3B` y cuantizarlo en GGUF Q4_K_M. Está pensado como un asistente de estudio offline para preguntas sobre fósiles, vida antigua y tiempo geológico, ejecutable en hardware convencional sin conexión a la nube.

Con 3.075.098.624 parámetros y un peso de aproximadamente 1,9 GB en cuantización Q4_K_M, el modelo se sitúa en la gama de 3B, lo que permite inferencia en CPU o GPUs de consumo. Su relevancia actual es limitada: se trata de un demo pequeño, con solo 140 descargas y 0 likes, sin benchmarks públicos formales y con un único dato de evaluación propio (delta de +0,6974 de F1 medio por token-set sobre el modelo base en un examen interno de paleontología).

Al estar orientado únicamente al inglés y ser un especialista de dominio estrecho, su utilidad práctica se reduce a tareas educativas y de consulta en paleontología, no a despliegues de producción generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de SmolLM3-3B; detalles no disponibles en la ficha) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3B parámetros, sobre el que se ha fusionado un adaptador especializado en paleontología según indica la model card. Posteriormente se cuantizó a GGUF Q4_K_M, resultando en un archivo de unos 1,9 GB. No se detallan en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras.

La única innovación declarada es la fusión del adaptador de dominio y la evaluación interna: la model card reporta un delta de +0,6974 de F1 medio por token-set sobre el modelo base en un examen de paleontología apartado, compuesto por ejercicios plantillados en distribución. El propio autor advierte que una puntuación en drills no garantiza el rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés sobre temas de paleontología: fósiles, vida antigua, extinción, evolución y tiempo geológico.
- Explicaciones simplificadas de conceptos, comparación de opciones y recorrido de ejemplos resueltos.
- Generación de preguntas tipo examen (función de quiz) para estudio.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución offline en hardware convencional mediante llama.cpp u Ollama.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Identificación orientativa de hallazgos: un usuario en campo puede describir un fósil y obtener hipótesis sobre qué organismo pudo ser, gracias a su ejecución offline sin conexión.
- Apoyo educativo en el aula: el modelo puede explicar conceptos como extinción o evolución de forma sencilla y generar preguntas de repaso para alumnos.
- Preparación de exámenes: funciona como compañero de estudio que plantea preguntas y verifica respuestas sobre temario de paleontología.
- Planificación de visitas a museos: ayuda a preparar preguntas y temas de interés antes de una visita, y a contextualizar piezas vistas.
- Borrador de preguntas para expertos: redacta consultas bien formuladas que un estudiante o aficionado puede enviar a un paleontólogo profesional.
- Uso en entornos sin red: en vuelos, excavaciones o zonas sin cobertura, el modelo ofrece consulta local sin cuenta ni dependencia de servicios en la nube.
- Material de divulgación breve: borradores de textos introductorios sobre evolución y tiempo geológico para blogs o talleres, siempre sujetos a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta una métrica propia:

| Evaluacion | Resultado |
|---|---|
| Delta de F1 medio por token-set sobre el modelo base en examen interno de paleontología (drills plantillados en distribución) | +0,6974 |

Esta métrica es interna, no comparable con benchmarks públicos y proviene del propio autor; debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa unos 1,9 GB; en inferencia se requieren aproximadamente 2,5-3 GB de memoria total, según el contexto y el backend.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no requiere A100 ni H100.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con holgura; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (compatible con GGUF), Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-paleontology`), y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-paleontology | 3,075B | No disponible | Paleontología (demo) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075B | No disponible | Generalista | Apache-2.0 (según el base) | Hugging Face |
| Otros especialistas GGUF de nicho | No disponible | No disponible | Variable | Variable | No disponible |

La comparativa más directa es con el modelo base SmolLM3-3B: el especialista añade un adaptador de dominio en paleontología a coste de menor generalidad. No se dispone de datos de benchmarks que permitan cuantificar la diferencia más allá del delta interno de F1 reportado por el autor.

## Limitaciones y advertencias

- Es un modelo demo pequeño: el propio autor reconoce que "puede ser fluido y equivocado", con riesgo significativo de alucinación en datos paleontológicos concretos.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No es sustituto de juicio profesional, normativa vigente ni procedimientos de campo; el autor lo indica explícitamente.
- Los resultados de evaluación provienen de drills internos plantillados, no de benchmarks públicos, y no garantizan rendimiento real.
- Comunidad muy pequeña (140 descargas, 0 likes) y creado en diciembre de 2026: sin historial de mantenimiento ni validación externa.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado debe verificarse contra fuentes primarias antes de cualquier uso con carga.
- No se declaran capacidades de tool calling ni agentes, lo que limita su integración en flujos automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-paleontology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-paleontology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
