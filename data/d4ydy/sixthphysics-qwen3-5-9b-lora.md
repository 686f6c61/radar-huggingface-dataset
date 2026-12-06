# d4ydy/sixthphysics-qwen3.5-9b-lora

## Resumen

SixthPhysics-Qwen3.5-9B-LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el autor independiente d4ydy. Su propósito es especializar al modelo en la generación de preguntas de examen de física preuniversitaria verificadas por un solver simbólico, dentro de un harness determinista de dos turnos que combina el modelo con un motor de física en TypeScript y un validador de alineación curricular. El adaptador cubre simultáneamente tres especificaciones: IB Physics (First Assessment 2025), UK A-Level Physics (DfE/AQA 7408) y NCUK International Foundation Year (IFYPH005).

El adaptador tiene 58.195.968 parámetros entrenables (0,6147% del modelo base de 9,47B), con un rango LoRA de 32 y alpha de 64, entrenado sobre un split de 2.413 trazas con enmascaramiento estricto de pérdida solo en el asistente. Se seleccionó sobre un ablation de Round 2 (warm-start polish) usando únicamente el conjunto de validación held-out de 645 elementos antes de la evaluación bloqueada. El repositorio ocupa 0,3 GB y se distribuye en formato safetensors bf16.

La relevancia actual del modelo radica en su enfoque neuro-simbólico: no se limita a generar texto plausible, sino que propone escenarios físicos tipados que un solver determinista resuelve, y solo después redacta la pregunta final con distractores, solución trabajada y rúbrica, todo verificado numéricamente y alineado con el currículo. Esto lo hace útil para generación automática de material de evaluación educativa con garantías de corrección física y lingüística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3_5ForConditionalGeneration (transformer multimodal con vision tower congelado) |
| Parámetros totales | 58.195.968 parámetros entrenables en el adaptador (0,6147% del modelo base de 9,47B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (adaptador LoRA); GGUF disponible en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal (Qwen3_5ForConditionalGeneration) con torre de visión congelada y modo de pensamiento desactivado (enable_thinking=False). La innovación principal no está en la arquitectura del modelo, sino en el harness neuro-simbólico de dos turnos que lo rodea. En el turno 1 (propose_scenario), el modelo emite un scenarioSpec tipado que cubre 103 discriminadores de solver en 11 dominios de física, junto con cantidades ocultas al estudiante (hiddenQuantities) y un plan de pregunta previo a la resolución. Un motor de física determinista en TypeScript resuelve el escenario, renderiza un SVG seguro para el estudiante sin filtración de cantidades ocultas y devuelve verifiedQuantities y formattedQuantities3sf exactas. En el turno 2 (author_package), el modelo redacta la pregunta completa de Paper 1 (MCQ) o Paper 2 (estructurada), las justificaciones de distractores, la solución trabajada y la rúbrica, que se validan mediante reglas numéricas, estructurales y de alineación con los tres currículos.

El entrenamiento se realizó con enmascaramiento estricto de pérdida solo en el asistente sobre un split core de 2.413 trazas, con LoRA r=32 y alpha=64. La selección del campeón (round1_sft_core) se bloqueó estrictamente sobre val.jsonl (645 elementos, SHA-256 a094cab4...) antes de evaluar en test.jsonl bloqueado (586 elementos, 28 familyGroupKey no vistos, SHA-256 fd6888e5...) y en el conjunto out-of-sample Novel-1500. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las trazas mencionadas.

## Capacidades

- Generación de preguntas de examen de física preuniversitaria (MCQ de Paper 1 y estructuradas multiparte de Paper 2) con solución trabajada y rúbrica.
- Razonamiento físico estructurado mediante la emisión de scenarioSpec tipados que un solver determinista resuelve.
- Generación de SVGs seguros para el estudiante sin filtración de cantidades ocultas.
- Generación de justificaciones de distractores para preguntas de opción múltiple.
- Alineación con tres currículos simultáneos: IB Physics 2025 (SL y HL, Temas A–E, g = 9,8 m s^-2), UK A-Level (AQA 7408, g = 9,81 m s^-2) y NCUK IFY Physics (IFYPH005, g = 9,81 m s^-2).
- Cumplimiento de la puerta de 3 cifras significativas en las cantidades formateadas.
- Soporte de tool-use dentro del harness de dos turnos (propose_scenario y author_package).
- Capacidad multimodal heredada del modelo base (torre de visión congelada), aunque el adaptador se centra en texto.
- No se documenta soporte explícito de function calling genérico, agentes autónomos multi-paso ni modo de pensamiento (desactivado por diseño).

## Casos de uso

- Generación automática de bancos de preguntas de física para plataformas educativas: el modelo produce preguntas MCQ y estructuradas con solución y rúbrica verificadas por el solver, lo que permite escalar la creación de contenido sin revisión manual de cada ítem.
- Práctica adaptativa para estudiantes de IB, A-Level y NCUK: la aplicación sixthphysics.co.uk usa el modelo para generar preguntas alineadas con el currículo y el dominio solicitado, ajustando g y convenciones según la especificación.
- Evaluación formativa con retroalimentación: las soluciones trabajadas y las justificaciones de distractores permiten explicar por qué cada opción incorrecta es errónea, útil en tutoría automatizada.
- Control de calidad de material existente: el harness puede usarse para verificar numéricamente preguntas y detectar inconsistencias de cifras significativas o de alineación curricular.
- Investigación en generación neuro-simbólica: el par (modelo + solver + verificador) sirve como banco de pruebas para estudiar la interacción entre generación neuronal y validación simbólica en dominios científicos.
- Creación de material con SVG: la generación de diagramas seguros para el estudiante facilita la producción de figuras para preguntas de mecánica, circuitos u ondas sin exponer las incógnitas.
- Despliegue local en entornos educativos con requisitos de privacidad: al ser un adaptador LoRA pequeño (0,3 GB) sobre un modelo de 9B, puede servirse en infraestructura propia con cuantización GGUF.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| SixthPhysics-Bench Locked Test (Family-Disjoint) | End-to-End Verified (0-Retry) | 64,51 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | End-to-End Verified (1-Retry Closed-Loop) | 75,60 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | Syllabus Alignment (1-Retry Closed-Loop) | 87,03 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | Teacher-Forced Step 2 Verified | 90,61 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (0-Retry) | 67,53 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (1-Retry Closed-Loop) | 78,40 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | Syllabus Alignment (1-Retry Closed-Loop) | 91,07 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo base de 9,47B, la VRAM depende del modelo base y de la cuantización. En bf16 se estima en torno a 19–20 GB para los pesos del base más el adaptador; en cuantizaciones GGUF de 4 bits, aproximadamente 6–7 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 justo o cuantización 8 bits; RTX 3090/4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, con cuantización GGUF en GPUs de 8–12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070), y en bf16 en RTX 4090.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF (d4ydy/sixthphysics-qwen3.5-9b-GGUF); vLLM y TGI para despliegue en bf16 con PEFT; el harness requiere además el motor TypeScript de física y el verificador de alineación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparaciones con modelos alternativos de la misma categoría (generación de preguntas educativas de física). El modelo base Qwen/Qwen3.5-9B es el referente directo, pero no se han publicado métricas comparativas en la model card. Se indica "no disponible".

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- Los benchmarks son declarados por el autor y marcados como no verificados (verified: false); no han sido replicados de forma independiente.
- El modelo depende del harness neuro-simbólico (solver TypeScript + verificador de alineación) para alcanzar los resultados reportados; fuera de ese entorno, su rendimiento en generación de preguntas verificadas no está caracterizado.
- El modo de pensamiento está desactivado (enable_thinking=False), lo que limita el razonamiento extendido.
- Riesgo de alucinación en la redacción de distractores y soluciones si el solver o el verificador no cubren un caso; la validación determinista mitiga pero no elimina este riesgo.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara independencia respecto a IBO, AQA, Pearson Edexcel, Cambridge OCR, Cambridge International, WJEC/Eduqas y NCUK, y advierte que no se usaron materiales con copyright de estas entidades.
- El modelo no está afiliado ni respaldado por la International Baccalaureate Organization; las marcas IB son propiedad de IBO.
- La longitud de contexto no está especificada, lo que impide garantizar conversaciones multi-turno largas.
- El repositorio tiene pocas descargas (95) y cero likes en el momento de la consulta, lo que sugiere adopción limitada y escasa validación comunitaria.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-lora
- Repositorio GGUF (Ollama / llama.cpp): https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF
- Dataset: https://huggingface.co/datasets/d4ydy/sixthphysics-bench-and-bank
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación de práctica: https://sixthphysics.co.uk
- Código fuente: https://github.com/sixthphysics/sixthphysics
- Contacto legal: legal@sixthphysics.co.uk
