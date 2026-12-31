# ArvorAI/Advia-Doutor

## Resumen

Advia Doutor (v15.5) es un ajuste fino de `google/gemma-4-31B-it` desarrollado por Arvor Intelligence (ArvorCo) y publicado en Hugging Face bajo el identificador `ArvorAI/Advia-Doutor`. El modelo está especializado en derecho brasileño de alta complejidad —exámenes OAB de primera y segunda fase, magistratura ENAM, redacción de piezas procesales y consulta de legislación— sin abandonar competencias generales en medicina brasileña (ENAMED), ingeniería de ML/RSI, programación y ciberseguridad defensiva.

Es un modelo denso de 31B parámetros (30.697.345.596 según los metadatos del Hub), con un repositorio de 51,3 GB que incluye pesos en Transformers y cuantizaciones GGUF verificadas. Su relevancia radica en que, según la model card del autor, un modelo abierto de 31B ejecutado localmente en ~18 GB supera en el conjunto ciego de exámenes OAB/ENAM de 2026 a modelos cerrados por API como `gpt-6-luna` (+0,94 pp) y `claude-sonnet-5-5` (+2,20 pp), con aprobación en 4 de 4 exámenes.

El modelo se ofrece en dos modos de inferencia: Directo y con razonamiento extendido (etiquetas think internas), y mantiene soporte de idiomas portugués, inglés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), ajuste fino de `google/gemma-4-31B-it` |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (17,81 GiB) y Q8_0 (32,6 GB); MLX 4-bit en repo separado |
| Idiomas soportados | Portugues (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers), GGUF, MLX |

## Arquitectura y entrenamiento

Advia Doutor se construye como ajuste fino sobre `google/gemma-4-31B-it`, un modelo denso de 31B parámetros. El autor no detalla la composición del dataset de entrenamiento ni el número de tokens empleados; la model card se limita a indicar una curaduría técnica con corte de conocimiento de dominio en diciembre de 2026 (legislación federal brasileña y jurisprudencia consolidada) y a documentar un proceso de evaluación auditado contra contaminación mediante hash SHA-256 y coincidencias de 12-gramas. No se menciona el uso de RLHF, DPO u otras técnicas de alineamiento concretas.

La innovación declarada es de tipo procedimental y de evaluación más que arquitectónica: el modelo se presenta con una arquitectura de «Dos Planos» orientada a reducir la alucinación de artículos legales a un 0,56% en el conjunto `legal_eval_160`, y con dos modos de inferencia seleccionables (Directo y razonamiento extendido mediante etiquetas think). También se documenta una «identidad dual» con 13 de 13 aciertos en prompts Direct y Active. La model card no describe mecanismos de decodificación especulativa, atención lineal ni otras modificaciones de la arquitectura base.

## Capacidades

- Generación de texto jurídico en portugués brasileño: redacción de piezas procesales, análisis de casos y consulta de legislación.
- Razonamiento avanzado para exámenes de OAB y ENAM, con modo Directo y modo de razonamiento extendido.
- Resolución de preguntas de opción múltiple en el dominio jurídico y técnico.
- Programación y tareas de terminal/CLI, con un 100% de ejecución en las pruebas de «Coding» del compuesto técnico.
- Ingeniería de ML y RSI (razonamiento, sistemas e inteligencia artificial): 26 de 28 en el panel técnico.
- Ciberseguridad defensiva: 19 de 20 en el panel correspondiente.
- Conocimiento médico brasileño evaluado en el examen ENAMED 2025.
- Capacidad multilingüe: portugués, inglés y español.
- No se documenta soporte explícito de visión, audio, tool calling ni capacidades de agente en la información disponible.

## Casos de uso

- Preparación de exámenes OAB y ENAM: el modelo resuelve baterías de preguntas de opción múltiple y permite revisar la fundamentación; su modo de razonamiento extendido resulta útil para explicar el razonamiento jurídico paso a paso en sesiones de estudio.
- Redacción de piezas procesales: genera borradores de peças procesales en la segunda fase de la OAB y en contextos de práctica profesional, aprovechando la arquitectura de Dos Planos para citar artículos con baja tasa de alucinación (0,56% en `legal_eval_160`).
- Consulta de legislación («lei seca»): responde sobre normativa federal brasileña con corte de conocimiento en diciembre de 2026; adecuado para consultas internas en despachos siempre que se verifiquen las citas en fuentes oficiales.
- Despliegue offline en equipos de despacho: la cuantización Q4_K_M de 17,81 GiB permite ejecución local en máquinas con 24–32 GB de RAM/VRAM, sin envío de datos a servicios externos, lo que encaja con requisitos de confidencialidad profesional.
- Evaluación de calidad de modelos legales: el repositorio documenta conjuntos auditados contra contaminación (SHA-256 y 12-gramas) y ejecuciones verificadas en contenedores aislados, útiles como referencia para investigación en evaluación de LLM jurídicos.
- Apoyo a tareas de ingeniería técnica: el modelo mantiene un 92,46% en el compuesto técnico de cuatro pilares, por lo que puede emplearse en programación, ciberseguridad defensiva y tareas de ML dentro de un mismo entorno de inferencia.
- Formación médica brasileña: sirve como referencia para preparación del examen ENAMED 2025 (91,11% en 82/90).

## Benchmarks y rendimiento

Holdout ciego de 2026 — OAB 46/47 y ENAM 5/6 (318 válidas de 320; aprobados OAB ≥ 40/80 y ENAM ≥ 56/80):

| Modelo | Tipo / modo | Acierto (318) | OAB 47 (/80) | OAB 46 (/80) | ENAM 6 (/80) | ENAM 5 (/80) | Aprobados |
|---|---|---:|---:|---:|---:|---:|---:|
| `Advia Doutor` v15.5 | Abierto 31B, Direct | 85,22% | 74 | 74 | 60 | 65 | 4/4 |
| `Advia Doutor` v15.5 | Abierto 31B, razonamiento extendido | 83,02% | 73 | 67 | 60 | 66 | 4/4 |
| `gpt-6-luna` | Cerrado (API) | 84,28% | 74 | 71 | 61 | 64 | 4/4 |
| `claude-sonnet-5-5` | Cerrado (API) | 83,02% | 69 | 72 | 59 | 66 | 4/4 |
| `claude-haiku-5-5` | Cerrado (API) | 67,30% | 59 | 59 | 47 | 51 | 2/4 |

El resto de modelos cerrados listados en la model card (de 97,48% a 98,43%) no se reproduce aquí por no corresponder a la comparación de interés inmediato.

Panel jurídico interno y dominios brasileños:

| Métrica | Advia Doutor v15.5 | `gemma-4-31B-it` base |
|---|---:|---:|
| 355 MCQs Direct (OAB 193 + TJGO 91 + TJPE 71) | 79,15% (OAB 87,05%) | 79,44% (OAB 86,53%) |
| 355 MCQs razonamiento extendido | 77,18% (0 cortes) | no aplica |
| Segunda fase OAB, 14 peças (vía correcta) | 11/14 (78,6%) | no disponible |
| Dos Planos, `legal_eval_160` exato / alucinación | 73,75% / 0,56% | no disponible |
| ENAMED 2025 (90 preguntas) | 91,11% (82/90) | no disponible |
| ML y RSI (28) | 92,86% (26/28), 12/12 ejecución | no disponible |
| Ciberseguridad defensiva (20) | 95,00% (19/20) | no disponible |
| Compuesto técnico de 4 pilares | 92,46% (Coding 100%) | 83,46% |

Los datos proceden de la model card del autor y no se han reproducido de forma independiente. La model card enlaza un `LEADERBOARD.md` con 10 modelos cerrados y 11 abiertos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~17,81 GiB con Q4_K_M; ~32,6 GB con Q8_0; pesos BF16/safetensors no cuantizados alrededor de 51,3 GB de repositorio total (incluye otras variantes).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por volumen de la cuantización Q4_K_M, encaja en equipos con 24–32 GB de VRAM, como A10G, A100 40/80 GB o H100; en Q8_0 requiere aproximadamente 33 GB o más, lo que excluye GPU de 24 GB unidad a unidad salvo uso con descarga parcial.
- GPU de consumo: cabe en RTX 3090 (24 GB) y RTX 4090 (24 GB) con Q4_K_M si se deja margen para la KV cache; es posiblemente ajustado y depende de la longitud de contexto (no publicada). No hay datos verificados al respecto.
- Despliegue: Ollama (``Modelfile.doutor``), `llama.cpp` con GGUF, Apple Silicon MLX 4-bit mediante `ArvorAI/Advia-Doutor-MLX-4bit` y Transformers.
- Latencia y throughput: no disponibles.
- El modelo base `gemma-4-31B-it` no publica ventana de contexto en la información proporcionada, por lo que el presupuesto de memoria de la KV cache no se puede estimar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (OAB/ENAM 2026) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Advia Doutor v15.5 | 31B denso | no disponible | 85,22% Direct / 83,02% extendido | Apache 2.0 | Abierto, HF |
| `google/gemma-4-31B-it` | 31B denso | no disponible | 83,46% compuesto técnico | Apache 2.0 | Abierto, HF |
| `gpt-6-luna` | no disponible | no disponible | 84,28% | Cerrada | API |
| `claude-sonnet-5-5` | no disponible | no disponible | 83,02% | Cerrada | API |
| `claude-haiku-5-5` | no disponible | no disponible | 67,30% | Cerrada | API |

Dentro de la misma familia, Advia Bacharel (`gemma-4-E2B-it`, Q4_K_M ~2,0 GB), Advia Pós-graduado (`gemma-4-E4B-it`, ~4,5 GB) y Advia Mestre (`gemma-4-26B-A4B-it`, MoE con ~15 GB en Q4_K_M) cubren perfiles de móvil, portátil y alta velocidad con 4B parámetros activos respectivamente; Advia Doutor es la variante densa de máxima profundidad.

## Limitaciones y advertencias

- Corte de conocimiento en diciembre de 2026: no hay acceso autónomo a web posterior salvo mediante herramientas o fuentes externas, de modo que las citas legales deben verificarse.
- Riesgo de alucinación: el 0,56% documentado corresponde al conjunto interno `legal_eval_160`; en otros conjuntos y consultas abiertas la tasa no está cuantificada.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento se centra en derecho brasileño, lo que limita su utilidad para otras jurisdicciones.
- Idioma: aunque declara portugués, inglés y español, la especialización y la evaluación se centran en portugués brasileño; el rendimiento en inglés y español no está medido en la información disponible.
- No sustituye a un abogado colegiado; la model card lo califica como herramienta de apoyo a la investigación, el estudio y el análisis jurídico, y advierte de que no constituye asesoramiento jurídico ni médico formal.
- No se documenta soporte de tool calling, agentes, visión ni audio, ni la longitud de contexto; esto condiciona su uso en pipelines que requieran función calling o ventanas largas.
- Los benchmarks son declarados por el autor; no consta replicación independiente. Algunos modelos comparados de frontera son cerrados y sus resultados se extraen de la propia model card.
- Licencia Apache 2.0, sin restricciones documentadas adicionales para uso comercial; conviene revisar los términos del modelo base `gemma-4-31B-it` antes de un despliegue productivo.
- El modelo fue creado el 30 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay retroalimentación pública de usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArvorAI/Advia-Doutor
- Variante MLX 4-bit: https://huggingface.co/ArvorAI/Advia-Doutor-MLX-4bit
- Advia Bacharel: https://huggingface.co/ArvorAI/Advia-Bacharel
- Advia Pós-graduado: https://huggingface.co/ArvorAI/Advia-Pos-Graduado
- Advia Mestre: https://huggingface.co/ArvorAI/Advia-Mestre
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GitHub: https://github.com/ArvorCo/advia
- Leaderboard: https://github.com/ArvorCo/advia/blob/main/results/benchmarks/LEADERBOARD.md
- Guía de inferencia: https://github.com/ArvorCo/advia/blob/main/inference/README.md
- Modelfile para Ollama: https://github.com/ArvorCo/advia/blob/main/inference/modelfiles/Modelfile.doutor
