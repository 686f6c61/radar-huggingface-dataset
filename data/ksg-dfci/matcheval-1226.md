# ksg-dfci/MatchEval-1226

## Resumen

MatchEval-1226 es un modelo de decisión especializado en el emparejamiento de pacientes oncológicos con ensayos clínicos, desarrollado por el grupo ksg-dfci. Se trata de un ajuste fino completo (full fine-tune) del modelo LiquidAI/d1-2B, un transformer de 1.918 millones de parámetros, entrenado exclusivamente con datos sintéticos para responder preguntas de sí/no sobre la elegibilidad de un paciente para un cohorte de ensayo clínico concreto. Cada respuesta se obtiene como la probabilidad de "sí" en un único forward pass.

El modelo sustituye a los componentes TrialChecker y BoilerplateChecker de la versión 0526 de la familia MatchMiner-AI y forma parte de la colección MatchMiner-AI 1226. Resuelve un problema muy concreto: dado un resumen de paciente y los criterios de un cohorte, emitir juicios estructurados (razonabilidad, tipo de cáncer, carga de enfermedad, historial de tratamiento, biomarcadores, exclusiones boilerplate y criterios individuales) que ayuden a priorizar y cribar pares paciente-ensayo antes de la revisión clínica.

Su relevancia radica en la especialización extrema y en el uso de datos sintéticos para evitar problemas de privacidad, aunque su alcance es estrictamente de investigación y sus salidas no constituyen determinaciones de elegibilidad. La arquitectura subyacente es la del modelo base LiquidAI/d1-2B, con código personalizado (clases LFM3) que debe cargarse con `trust_remote_code=True`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/d1-2B, clases LFM3 con código personalizado) |
| Parámetros totales | 1.918.181.888 (≈1,92 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | entradas de hasta 10.000 tokens durante el entrenamiento |
| Tipos de cuantización | no disponible (la model card indica ejecución en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con limitación de uso comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MatchEval-1226 es un full fine-tune del modelo LiquidAI/d1-2B, que emplea la arquitectura del modelo base con clases LFM3 propias incluidas mediante código personalizado. El modelo se ejecuta en proceso con Transformers en bfloat16 y no es servible con vLLM según la model card. Una particularidad técnica relevante es que las versiones desde la revisión `6de6f5ec` (2026-12-07) ejecutan siempre la copia del código LFM3 que el propio checkpoint incluye, que es el código con el que fue entrenado; las clases LFM3 nativas de Transformers responden de forma distinta porque sus capas de atención completa rotan todas las dimensiones de cada cabeza donde la configuración indica la mitad (transformers#50853).

El entrenamiento se realizó con el Trainer de Transformers durante una época, con learning rate 1e-5, batch efectivo de 256 e inputs de hasta 10.000 tokens. Los datos provienen del dataset sintético ksg-dfci/mmai-synthetic-1226, compuesto por 5.000 ensayos oncológicos de ClinicalTrials.gov con protocolos y cohortes sintéticos y 87.890 pacientes sintéticos. Las etiquetas las generó un LLM profesor (NVIDIA Nemotron 3.5 Super) sobre pares candidatos de tres rondas de minería TrialSpace: puntuaciones de match de 0 a 6 para cinco preguntas, respuestas de exclusión boilerplate y respuestas por criterio para una muestra de pares. En total, 16,9 millones de ejemplos derivados de unos 8,5 millones de estados de match, 8,4 millones de estados boilerplate y 85.000 estados por criterio. No se usaron datos reales de pacientes. La función de pérdida es la entropía cruzada sí/no únicamente en cada posición de respuesta, con las preguntas empaquetadas tras su estado. El contrato de entrenamiento y la huella del modelo se registran en `decision_contract.json`.

## Capacidades

- Clasificación binaria sí/no sobre pares paciente-ensayo clínico en siete familias de preguntas: razonabilidad, tipo de cáncer, carga de enfermedad, historial de tratamiento, biomarcadores, exclusiones boilerplate y criterios individuales.
- Emisión de probabilidad de "sí" en un único forward pass por par estado-pregunta.
- Extracción de características (pipeline `feature-extraction`).
- Procesamiento de contextos largos de hasta 10.000 tokens, adecuado para resúmenes de paciente y criterios de cohorte extensos.
- Integración con el paquete `matchminer_ai` mediante funciones como `score_match_quality`, `exclusion_criteria_check` y `check_eligibility_criteria`.
- No dispone de tool calling, capacidades de agente, multimodalidad ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Cribado previo de elegibilidad en ensayos oncológicos: el modelo puntúa pares paciente-cohorte y genera una probabilidad de sí para la pregunta de razonabilidad, permitiendo priorizar qué pares revisar primero por el equipo clínico.
- Filtrado de exclusiones boilerplate: evalúa si el paciente es potencialmente elegible frente a las exclusiones comunes del cohorte, reduciendo el volumen de pares que llegan a revisión manual.
- Evaluación por criterio individual: para una muestra de pares, responde si el paciente falla claramente una línea de criterio de inclusión o exclusión, sirviendo como ayuda de cribado.
- Verificación de dimensiones específicas: comprueba si el cohorte requiere un tipo de cáncer, carga de enfermedad, historial de tratamiento o biomarcador concreto y si el paciente lo satisface documentalmente.
- Integración en pipelines de investigación clínica: mediante el paquete `matchminer_ai`, el modelo puede incorporarse a flujos automatizados de minería de ensayos (TrialSpace) para generar candidatos a revisión.
- Análisis retrospectivo de cohorts: permite reprocesar resúmenes sintéticos o anonimizados y estudiar patrones de match sin exponer datos reales de pacientes.
- Desarrollo y validación de sistemas de emparejamiento: sirve como componente de decisión en prototipos de investigación que necesiten una señal binaria calibrada sobre pares paciente-ensayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publican resultados de evaluación con esta release y que el rendimiento en cada institución requiere evaluación local. Sí se menciona que, sobre las 28 preguntas canaria del paquete, las respuestas son idénticas en transformers 5.22.2, 5.23.0, 5.24.1 y 5.25.1 cuando se carga con `trust_remote_code` simple o mediante `matchminer_ai`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.918 millones de parámetros en bfloat16, se requieren aproximadamente 3,8 GB solo para los pesos, más memoria para activaciones y contexto; el repositorio ocupa 3,9 GB.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de consumo con al menos 8 GB de VRAM en bfloat16, y con más margen en A100, H100 o RTX 4090 para contextos largos de hasta 10.000 tokens.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y similares con 8-24 GB de VRAM, aunque la model card no ofrece cifras de latencia ni throughput.
- Opciones de despliegue: Transformers en proceso con bfloat16 y `trust_remote_code=True`; vLLM no sirve esta arquitectura según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatchEval-1226 | ≈1,92 mil millones | hasta 10.000 tokens (entrenamiento) | Clasificación sí/no paciente-ensayo oncológico | LFM Open License v1.0 (uso comercial limitado) | Hugging Face (ksg-dfci) |
| LiquidAI/d1-2B (base) | ≈1,92 mil millones | no disponible | Modelo generalista base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| TrialChecker / BoilerplateChecker (release 0526) | no disponible | no disponible | Componentes previos de MatchMiner-AI | no disponible | Colección MatchMiner-AI 0526 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con pacientes y textos de ensayos sintéticos; el rendimiento en una institución concreta requiere evaluación local y no se publican resultados de evaluación con esta release.
- Las respuestas dependen de los resúmenes y criterios proporcionados: los hechos ausentes en un resumen no pueden ponderarse, y las respuestas por criterio son ayudas de cribado, no adjudicaciones.
- Uso exclusivo de investigación: las salidas no son determinaciones de elegibilidad, diagnósticos ni recomendaciones de tratamiento; cada par debe revisarse contra el protocolo completo y vigente.
- Licencia LFM Open License v1.0 con limitación de uso comercial; es necesario consultar `NOTICE.md` y `LICENSE` antes de cualquier uso productivo.
- Riesgo de alucinación y sesgos: no documentados explícitamente en la información disponible, pero inherentes a un modelo entrenado con etiquetas de un LLM profesor sobre datos sintéticos.
- Dependencia de revisiones concretas: debe fijarse un commit (por ejemplo `6de6f5ec`); las revisiones del 2026-11-21 (`7040834b`, `81c5c9c7`) cargan las clases LFM3 de Transformers y responden de forma distinta al código entrenado.
- No servible con vLLM; requiere ejecución en proceso con Transformers y `trust_remote_code=True`, lo que implica ejecutar código del checkpoint.
- Idiomas soportados no disponibles; el entrenamiento se centra en texto clínico en el formato que produce el paquete `matchminer_ai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksg-dfci/MatchEval-1226
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226
- Colección MatchMiner-AI 1226: https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c
- Pull request de Transformers citado: https://github.com/huggingface/transformers/pull/50853
