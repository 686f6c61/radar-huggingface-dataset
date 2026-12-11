# jwtiyar/cement-expert-v7-gguf

## Resumen

cement-expert-v7-gguf es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por el usuario jwtiyar como proyecto personal de investigación, orientado a ingeniería del cemento, química de clínker y control de calidad de laboratorio. El modelo parte de la base Qwen3-8B (8.190 millones de parámetros) y se distribuye en formato GGUF cuantizado Q4_K_M para su ejecución local mediante Ollama. Su propósito es cubrir tareas especializadas que un modelo generalista resuelve con errores: cálculo de fases Bogue, módulos químicos (LSF, SM, AM), detección de anomalías en datos de laboratorio y respuesta fundamentada sobre normativa ASTM y BS EN.

La propuesta técnica del autor no es solo el modelo, sino un ecosistema de herramientas deterministas que lo acompañan: un módulo `physics.py` para cálculos químicos exactos, un enrutador `cement_router.py` con recuperación BM25 sobre manuales y una tabla de estándares verificada. El propio autor reconoce que un modelo de 8B por sí solo falla en aritmética mental de cuatro óxidos, y que la combinación con herramientas externas es lo que eleva la fiabilidad hasta el 100% en las pruebas declaradas.

El modelo es relevante como caso de estudio de ajuste fino de dominio con QLoRA y GRPO sobre un modelo compacto, y como ejemplo de arquitectura híbrida modelo-herramientas para entornos industriales donde la trazabilidad y la ausencia de alucinaciones son críticas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino QLoRA 4-bit |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de la model card usa `num_ctx` de 8192) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor menciona entrenamiento en 4-bit bnb |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`cement-expert-v7-qwen3-8b.Q4_K_M.gguf`) + `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B, un transformer decoder-only denso, mediante un pipeline de dos etapas ejecutado en Kaggle con GPU T4 x2. La primera etapa consiste en un ajuste fino supervisado (SFT) multi-tarea con QLoRA de 4 bits usando Unsloth sobre `unsloth/Qwen3-8B-unsloth-bnb-4bit`. La segunda etapa aplica GRPO (Group Relative Policy Optimization) multi-tarea con recompensas deterministas: corrección del cálculo de clínker, auditoría de control de calidad de laboratorio y fundamentación en recuperación (RAG grounding). El resultado se exporta a GGUF Q4_K_M (5,0 GB) para Ollama.

Una decisión de diseño destacable es la exclusión deliberada de los CSV de planta reales (`ALL_CEMENT_DATA.csv`, `latest_daily_results.txt`) del entrenamiento. El autor argumenta que esos registros contienen deriva de medición, entradas de resistencia a 28 días con bandas planas e incoherencias instrumentales (Blaine alto con residuo grueso en tamiz de 80 µm y resistencia baja), y que entrenar sobre ellos introduciría física defectuosa en los pesos. En su lugar, el conjunto de datos se genera con verificación matemática y se complementa con 300 ejemplos compactos de JSON `rawmix_solve` de una sola línea. El modelo se entrena con las etiquetas think de Qwen3 desactivadas en producción, y el autor documenta fugas cero de dichas etiquetas (8/8 en estabilidad).

## Capacidades

- Detección de anomalías en control de calidad de laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de óxidos imposibles, fases Bogue negativas y contradicciones entre Blaine y residuo en tamiz de 80 µm.
- Extracción estructurada de óxidos y parámetros de clínker en JSON válido de una sola línea para invocar herramientas deterministas.
- Razonamiento químico asistido por herramientas: LSF, módulo de sílice (SM), módulo de alúmina (AM), fases Bogue, fase líquida y resolución de mezcla cruda 4x4.
- Respuestas fundamentadas con citas en línea `[1]`/`[2]` sobre extractos pegados, informes de laboratorio y fragmentos de manuales.
- Soporte de tool calling y function calling mediante JSON estructurado (con decodificación restringida por gramática en Ollama).
- Capacidad de razonamiento multi-paso cuando se desactiva el modo thinking y se fuerza salida JSON.
- Modo thinking de Qwen3 disponible pero desaconsejado por el autor para este caso de uso (debe enviarse `"think": false`).
- Capacidades multilingües limitadas: solo inglés declarado.
- No dispone de visión ni audio.

## Casos de uso

- Auditoría automática de resultados de laboratorio: el modelo revisa lotes de datos de control de calidad y marca muestras sospechosas (inversiones de resistencia, balances de óxidos imposibles) con una tasa de detección declarada del 100% sobre anomalías reales, adecuado como primera barrera antes de la revisión humana.
- Extracción de parámetros químicos para pipelines de cálculo: convierte informes en texto libre a JSON estructurado de óxidos y alimenta `physics.py` para obtener LSF, SM, AM y fases Bogue con precisión determinista, evitando la aritmética mental del modelo.
- Asistente de normativa técnica: responde preguntas sobre ASTM y BS EN con citas en línea sobre los extractos proporcionados, útil en entornos de planta donde se exige trazabilidad de la fuente.
- Resolución de mezclas crudas: genera payloads `rawmix_solve` para el cálculo de mezclas de cuatro materiales, con formato JSON compacto y ejecución de herramienta verificada al 100% en las pruebas del autor.
- Integración en aplicaciones de chat con RAG: con el enrutador BM25 y la tabla de estándares, responde preguntas de libro cerrado con precisión química declarada del 100% y sin alucinaciones en la suite del autor.
- Formación y soporte a técnicos de planta: despliegue local en Ollama sobre hardware modesto para consultas de química del cemento sin conexión a internet, con la ventaja de que los datos de proceso no salen de la instalación.
- Prototipado de asistentes de dominio en industria pesada: sirve como plantilla reproducible (SFT + GRPO + herramientas deterministas) para otros dominios con cálculos verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Suite y metrica | Resultado v7 | Referencia v6 |
|---|---|---|
| Suite 3 - Tool-Math JSON validity | 100% (20/20) | no disponible |
| Suite 3 - Tool-Math tool execution | 100% (20/20) | no disponible |
| Suite 3 - Tool-Math exact field accuracy | 96,1% (173/180) | no disponible |
| Suite 4 - Lab-QC anomaly detection (accuracy) | 84,0% | 76,0% |
| Suite 4 - Lab-QC F1 | 0,900 | no disponible |
| Detección de anomalías reales (recall) | 100% (18/18) | no disponible |
| Grounded pass (respuestas con citas) | 50,0% | 37,5% |
| Citas precisas | 87,5% | 75,0% |
| Estabilidad y seguridad (sin fugas de etiquetas think, sin bucles) | 8/8 | no disponible |
| Q&A de libro cerrado con router (pass binario) | 100% (24/24) | no disponible |

El autor advierte de que la tasa de verdaderos negativos en detección de anomalías es del 42,9% (4 de 7 registros limpios se marcan en exceso), por lo que una marca `ANOMALY` debe interpretarse como aviso de revisión, no como veredicto.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 5,0 GB, por lo que la inferencia requiere aproximadamente 6-7 GB de VRAM incluyendo contexto y overhead.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090 sin problema. En GPUs de 8 GB puede requerir descarga parcial de capas a CPU.
- GPU profesionales recomendadas para mayor throughput: A100, H100 o L40S, aunque están sobredimensionadas para un modelo de 8B en Q4.
- Despliegue principal: Ollama (imagen `jwtiyar/cement-expert:v7`, Q4_K_M, 5,0 GB) con API HTTP compatible con endpoints.
- Alternativas de despliegue: llama.cpp directamente sobre el GGUF; vLLM o TGI requerirían pesos en safetensors no publicados en este repositorio.
- El autor entrena en Kaggle GPU T4 x2, lo que da una idea del hardware mínimo para reproducir el ajuste fino.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `num_predict: 1024` y JSON compacto para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| cement-expert-v7 (este) | 8,19B | no disponible | Cemento, química, lab-QC | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-8B (base) | 8,19B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B | 8,03B | 128K | Generalista | Llama 3.1 Community | safetensors, GGUF |
| Mistral 7B v0.3 | 7,24B | 32K | Generalista | Apache 2.0 | safetensors, GGUF |

La comparación directa con los generalistas no es del todo justa: cement-expert-v7 sacrifica amplitud por profundidad en un dominio muy concreto y depende de herramientas externas para alcanzar sus mejores cifras. Frente al Qwen3-8B base, la mejora en tareas de cemento es sustancial según el autor, pero no hay evaluación cruzada con los generalistas en las mismas suites. No se dispone de otros modelos especializados en cemento comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés; no hay soporte multilingüe verificado, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Aritmética mental de cuatro óxidos poco fiable: el autor reconoce que un 8B puede fallar en el cálculo de C2S sin `physics.py`; el uso en producción debe apoyarse en las herramientas deterministas.
- Tasa de falsos positivos alta en detección de anomalías (TNR del 42,9%): marcará como anómalos registros limpios, lo que puede generar fatiga de alertas si no se combina con revisión humana.
- Grounded pass del 50%: solo la mitad de las respuestas con citas superan la verificación de fundamentación, aunque la precisión de las citas emitidas es del 87,5%.
- El modo thinking de Qwen3 debe desactivarse explícitamente (`"think": false`); de lo contrario, la respuesta puede llegar vacía con los tokens consumidos en el bloque de razonamiento.
- Para extracción de herramientas se requiere decodificación JSON restringida (`"format": "json"`) y `num_predict` de al menos 1024; sin ello, los payloads de mezcla cruda pueden truncarse.
- Proyecto personal de hobby: no hay garantías de mantenimiento, soporte ni actualizaciones, y los benchmarks son autoinformados y no verificados.
- Los resultados de las suites se obtuvieron con el enrutador y las herramientas del autor; el rendimiento del GGUF aislado es inferior en Q&A de libro cerrado y matemáticas exactas.
- Riesgo de alucinación en preguntas de normativa si no se proporcionan extractos: el autor recomienda usar siempre el router con RAG y tabla de estándares.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece ninguna garantía sobre la idoneidad de las respuestas para decisiones de ingeniería reales.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v7-gguf
- Ollama Registry: https://ollama.com/jwtiyar/cement-expert:v7
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante Unsloth del base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
