# Jue1Dev/jue-flash

## Resumen

Jue-Flash (决·闪) es un modelo de decisión de 350 millones de parámetros especializado en ciberseguridad, desarrollado por Jue1Dev. Se construye sobre un encoder bidireccional derivado de LiquidAI/LFM2.5-Encoder-350M y está diseñado para el triaje rápido de primera pasada en operaciones de seguridad: alertas de SOC, eventos de WAF e IDS, árboles de procesos de EDR, coincidencias de reglas de detección, consultas sobre CVE y CWE, comprobaciones de políticas en cloud y Kubernetes, y llamadas a herramientas realizadas por agentes de IA.

El modelo sigue el mismo esquema operativo que la versión de 2.5B del proyecto (Jue): dado un artefacto de seguridad y unas pocas preguntas tipadas, devuelve una probabilidad calibrada para cada opción en un único forward pass, a través del protocolo Jev `/v1/systemone`. Tras el calentamiento, una petición tarda aproximadamente 0,1 s en Apple silicon, lo que lo sitúa en la categoría de edge-AI de baja latencia.

Su relevancia actual radica en ofrecer una alternativa ligera y desplegable en local para tareas de clasificación y decisión en seguridad, donde los modelos generativos grandes resultan demasiado lentos o costosos para el volumen de eventos que maneja un SOC. El autor advierte explícitamente de que la velocidad tiene un coste en precisión frente a su hermano mayor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional (base: LiquidAI/LFM2.5-Encoder-350M) |
| Parámetros totales | 350M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (los inputs más largos se truncan) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Jue-Flash es un modelo de clasificación de texto basado en un encoder bidireccional de 350M de parámetros, afinado a partir de LiquidAI/LFM2.5-Encoder-350M. El pipeline declarado es `text-classification` y el modelo opera como un "decision model": recibe un artefacto de seguridad junto con preguntas tipadas y produce una probabilidad calibrada por opción en un solo forward pass, sin generación autoregresiva. Esta formulación permite latencias muy bajas (aproximadamente 0,1 s por petición tras el calentamiento en Apple silicon) y un coste computacional reducido.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona explícitamente la calibración como parte del diseño (etiqueta `calibration`) y describe el protocolo de interacción Jev `/v1/systemone`. La model card indica que los inputs de más de 4.096 tokens se truncan y que las preguntas que requieren más de una opción casi siempre fallan. No se dispone de más detalles sobre innovaciones técnicas concretas.

## Capacidades

- Clasificación y decisión sobre artefactos de ciberseguridad: alertas de SOC, eventos de WAF e IDS, árboles de procesos de EDR y coincidencias de reglas de detección.
- Triaje de primera pasada (alert triage) con probabilidades calibradas por opción.
- Detección de vulnerabilidades y gestión de las mismas: consultas sobre CVE y CWE.
- Razonamiento sobre inteligencia de amenazas (CTI) y mapeo a MITRE ATT&CK.
- Comprobación de políticas de seguridad en cloud y Kubernetes.
- Evaluación de llamadas a herramientas (tool calls) realizadas por agentes de IA, con detección de irrelevancia (evaluado en BFCL-v4 irrelevance y live-irrelevance).
- Soporte multilingüe limitado a inglés y chino.
- Modo de decisión de un solo paso: no es un modelo generativo ni soporta razonamiento multi-paso.
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Triaje de alertas de SOC: el modelo recibe el artefacto de la alerta y unas preguntas tipadas, y devuelve en un único forward pass una probabilidad calibrada para cada opción (por ejemplo, verdadero positivo, falso positivo o escalado). Su latencia de ~0,1 s en Apple silicon lo hace adecuado para procesar volúmenes altos de alertas en primera línea.
- Filtrado de eventos de WAF e IDS: clasificación rápida de eventos para descartar ruido antes de que lleguen a analistas humanos, aprovechando la formulación de decisión con opciones tipadas.
- Análisis de árboles de procesos de EDR: evaluación de cadenas de ejecución sospechosas mediante preguntas estructuradas sobre el artefacto, con la ventaja de no requerir generación de texto.
- Consultas sobre CVE y CWE: respuesta a preguntas de opción múltiple sobre vulnerabilidades conocidas, evaluada en benchmarks como SecQA y CyberMetric.
- Comprobación de políticas de cloud y Kubernetes: verificación de configuraciones y manifiestos frente a reglas de seguridad en entornos DevSecOps, con despliegue en edge por su tamaño reducido.
- Validación de llamadas a herramientas de agentes de IA: detección de tool calls irrelevantes o mal formadas en pipelines de agentes, evaluada en BFCL-v4 irrelevance y live-irrelevance.
- Enriquecimiento de CTI: clasificación de informes de inteligencia de amenazas y mapeo a MITRE ATT&CK, evaluada en CTIBench y SecKnowledge-Eval.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| SecQA v1 | accuracy | 0,682 |
| SecQA v2 | accuracy | 0,700 |
| CyberMetric-10000 | accuracy | 0,525 |
| CyberMetric-2000 | accuracy | 0,541 |
| CyberMetric-500 | accuracy | 0,506 |
| CyberMetric-80 | accuracy | 0,450 |
| VulDetectBench task 1 | accuracy | 0,566 |
| VulDetectBench task 2 | accuracy | 0,886 |
| SECURE CWET | accuracy | 0,538 |
| SECURE KCV | accuracy | 0,394 |
| SECURE MAET | accuracy | 0,564 |
| CTIBench MCQ | accuracy | 0,455 |
| CTIBench VSP | 1 - MAD/7.7 | 0,793 |
| SecKnowledge-Eval adversarial CTI | accuracy | 0,667 |
| AthenaBench rcm-open | accuracy | 0,422 |
| CMMLU computer security | accuracy | 0,298 |
| BFCL-v4 irrelevance | accuracy | 0,475 |
| BFCL-v4 live-irrelevance | accuracy | 0,391 |
| JevBench (public items) | accuracy | 0,524 |
| JevBench hard | accuracy | 0,342 |
| Decision Index 0.3 (public index) | score | 6,51 |

El autor señala además que, comparado con Jue (2.5B) en los mismos ítems de 131 tareas externas, Jue-Flash obtiene una puntuación superior solo en 13 de ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 350M de parámetros en safetensors (repo de 0,8 GB), la inferencia en fp32 rondaría los 1,4 GB y en fp16/bf16 unos 0,7 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible. El autor reporta ~0,1 s por petición tras el calentamiento en Apple silicon.
- Cabe en GPU de consumo: sí, por tamaño (350M de parámetros), aunque el autor no enumera modelos concretos.
- Opciones de despliegue: el autor menciona el protocolo Jev `/v1/systemone`; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ~0,1 s por petición tras warm-up en Apple silicon (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jue-Flash | 350M | 4.096 tokens | lfm1.0 | Encoder de decisión para ciberseguridad; ~0,1 s/petición en Apple silicon |
| Jue | 2.5B | no disponible | no disponible | Mismo protocolo Jev; según el autor, Jue-Flash solo supera a Jue en 13 de 131 tareas externas |
| LiquidAI/LFM2.5-Encoder-350M | 350M | no disponible | no disponible | Modelo base sobre el que se afina Jue-Flash |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El autor advierte de que la velocidad tiene un coste: frente a Jue (2.5B), Jue-Flash solo obtiene mejores resultados en 13 de 131 tareas externas comparadas en los mismos ítems.
- Los inputs de más de 4.096 tokens se truncan, lo que limita el análisis de artefactos largos.
- Las preguntas que requieren más de una opción casi siempre fallan.
- El autor indica que el modelo rara vez concluye que "no" (la model card está truncada en ese punto, por lo que no se dispone del detalle completo).
- Soporte de idiomas limitado a inglés y chino; el rendimiento en CMMLU computer security es bajo (0,298).
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia lfm1.0 (license: other): deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar en producción.
- Los resultados de benchmarks son autodeclarados y no verificados (`verified: false`).
- El modelo es de decisión en un solo paso; no es adecuado para tareas generativas ni de razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Jue1Dev/jue-flash
- Página del proyecto: https://jue1.dev
- Informe técnico: TECHNICAL_REPORT.md (en el repositorio)
- Informe técnico en chino: TECHNICAL_REPORT_zh.md (en el repositorio)
- Modelo hermano Jue (2.5B): https://huggingface.co/Jue1Dev/jue
- Modelo base: LiquidAI/LFM2.5-Encoder-350M
- Licencia: LICENSE (en el repositorio)
