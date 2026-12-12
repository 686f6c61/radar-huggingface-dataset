# jwtiyar/cement-expert-v6-gguf

## Resumen

Cement-expert-v6-gguf es un ajuste fino del modelo Qwen3-8B de Alibaba, publicado por el usuario jwtiyar, especializado en ingeniería del cemento, química de clínker y control de calidad de laboratorio. El autor lo describe explícitamente como un proyecto personal de entrenamiento y fine-tuning orientado a explorar hasta dónde puede llegar un modelo abierto compacto de 7B-8B cuando se combina con herramientas deterministas de química y recuperación documental (RAG). Se distribuye en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse localmente con Ollama.

El modelo parte de la arquitectura transformer densa de Qwen3-8B (8.190 millones de parámetros) y se entrena en dos etapas: un SFT multi-tarea con QLoRA de 4 bits sobre Unsloth, seguido de un GRPO multi-tarea con recompensas deterministas de cálculo de clínker, auditoría de laboratorio y fundamentación vía RAG. El resultado se exporta a GGUF para su uso en Ollama, acompañado de scripts auxiliares (`physics.py`, `cement_router.py`) que aportan cálculo químico exacto y tablas de normas ASTM/BS EN.

Su relevancia radica en el enfoque híbrido: en lugar de confiar en que un 8B resuelva aritmética de óxidos o balances de masa de memoria, el sistema delega esos cálculos en código determinista y usa el modelo para estructurar llamadas JSON, detectar anomalías en datos de laboratorio y responder con citas fundamentadas. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea `num_ctx: 8192`) |
| Tipos de cuantización | GGUF Q4_K_M (distribución principal); el entrenamiento usó QLoRA de 4 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`cement-expert-v7-qwen3-8b.Q4_K_M.gguf` + `Modelfile`); el base original en safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B, un transformer denso de 8.190 millones de parámetros. El ajuste fino se realizó con la librería Unsloth partiendo de `unsloth/Qwen3-8B-unsloth-bnb-4bit`, en dos etapas sobre hardware Kaggle `GPU T4 x2`: primero un SFT multi-tarea y después un GRPO multi-tarea con recompensas deterministas basadas en cálculo de clínker, auditoría de Lab-QC y fundamentación en RAG. El dataset de evaluación asociado se denomina `cement-llm-trainer-eval-v7`.

La innovación técnica principal no reside en el modelo aislado, sino en el sistema que lo rodea. El entrenamiento incluye 300 ejemplos compactos de JSON de una sola línea para la herramienta `rawmix_solve`, y el despliegue se acompaña de `physics.py` (cálculo determinista de LSF, SM, AM, fases de Bogue, fase líquida y resolución de mezclas crudas 4×4) y `cement_router.py` (RAG con BM25 sobre manuales y tabla de normas `STANDARDS_TABLE`). El autor advierte que un 8B aislado todavía puede fallar en aritmética mental de cuatro óxidos para C2S, de ahí la delegación en herramientas. El modelo base Qwen3 incorpora etiquetas think, que el autor recomienda desactivar en producción.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas de ingeniería del cemento, química de clínker y normas ASTM/BS EN.
- Detección de anomalías en datos de control de calidad de laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de óxidos imposibles, fases de Bogue negativas y contradicciones entre Blaine y %R,80.
- Estructuración de llamadas a herramientas en JSON válido para cálculos químicos deterministas (LSF, SM, AM, fases de Bogue, fase líquida, resolución de mezclas crudas).
- Respuestas fundamentadas con citas en línea `[1]`/`[2]` sobre extractos pegados, informes de laboratorio y fragmentos de manuales.
- Soporte de tool calling / function calling mediante JSON estructurado y decodificación restringida (`"format": "json"` en Ollama).
- Modo de razonamiento Qwen3 (etiquetas think) disponible pero desaconsejado por el autor para este modelo; se recomienda `"think": false`.
- Estabilidad en generación: el autor reporta 8/8 en estabilidad y seguridad, sin fugas de etiquetas think ni bucles de repetición.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Control de calidad de laboratorio de cemento: el modelo audita registros de ensayos y marca muestras sospechosas (inversiones de resistencia, balances de óxidos imposibles, fases negativas), sirviendo como alerta de "revisar esta muestra" antes del análisis humano.
- Cálculo asistido de composición de clínker: mediante tool calling, el modelo estructura las llamadas JSON a `physics.py` para obtener LSF, SM, AM y fases de Bogue exactas, evitando la aritmética aproximada del modelo.
- Resolución de mezclas crudas de cuatro materiales: extrae los óxidos del enunciado en JSON compacto y delega la resolución 4×4 en la herramienta determinista, con `num_predict` ampliado a 1024 para payloads largos.
- Consulta normativa fundamentada: responde preguntas sobre ASTM C150 o BS EN con citas en línea extraídas de extractos pegados o de la tabla de normas, reduciendo alucinaciones en entornos de documentación controlada.
- Asistente de documentación técnica interna: integrado vía RAG BM25 sobre manuales y procedimientos de planta, responde con referencias verificables a fragmentos concretos.
- Despliegue local en estación de trabajo: al distribuirse en GGUF Q4_K_M (5,0 GB en el registro de Ollama), puede ejecutarse en un portátil o equipo de laboratorio sin GPU dedicada de gama alta, útil para entornos con datos sensibles que no deben salir de la instalación.
- Automatización de pipelines de extracción de datos: con decodificación JSON restringida, convierte descripciones de clínker en estructuras de óxidos consumibles por sistemas posteriores de cálculo o LIMS.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente), sobre el benchmark propio "Cement Engineering 5-Suite Benchmark" (dataset `cement-llm-trainer-eval-v7`):

| Suite / métrica | Resultado v7 (Qwen3-8B) | Referencia v6 |
|---|---|---|
| Suite 3 - Tool-Math JSON Validity (accuracy) | 100 % | no disponible |
| Suite 3 - Tool-Math Tool Execution (accuracy) | 100 % | no disponible |
| Suite 3 - Tool-Math Exact Field Accuracy (accuracy) | 96,1 % | no disponible |
| Suite 4 - Lab-QC Anomaly Detection (accuracy) | 84,0 % | 76,0 % |
| Suite 4 - Lab-QC F1 | 0,900 | no disponible |
| Detección de anomalías reales (recall) | 100 % (18/18) | no disponible |
| Tasa de verdaderos negativos (TNR) | 42,9 % (4/7 limpios sobre-marcados) | no disponible |
| Respuestas fundamentadas (grounded pass) | 50,0 % | no disponible |
| Citas precisas | 87,5 % | 75,0 % |
| Estabilidad y seguridad | 8/8 | no disponible |
| Q&A cerrado con `v7_router` (pass binario) | 100 % (24/24) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB con cuantización Q4_K_M (tamaño del artefacto en el registro de Ollama); el repo completo ocupa 14,7 GB.
- GPU recomendadas: el entrenamiento se realizó en Kaggle `GPU T4 x2`; para inferencia basta una GPU consumer con 6-8 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.), y también en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (vía `jwtiyar/cement-expert:v7`), llama.cpp / llama-cpp-python (probado en Kaggle/Colab), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `num_predict: 1024`, `num_ctx: 8192`, temperatura 0,0 y JSON compacto de una sola línea para reducir latencia y evitar truncamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cement-expert-v6-gguf (este) | 8,19 B | no disponible | Cemento, química, Lab-QC | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Qwen3-8B (base) | 8,19 B | no disponible | Propósito general | Apache 2.0 | Safetensors y GGUF |
| cement-expert-v6 (iteración previa) | 8 B | no disponible | Cemento, química, Lab-QC | Apache 2.0 | GGUF en Hugging Face |

No se dispone de información sobre otros modelos especializados en cemento comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación en aritmética química de memoria: el autor advierte que un 8B aislado puede fallar en el cálculo mental de C2S con cuatro óxidos; se recomienda usar siempre `physics.py` y `cement_router.py`.
- La detección de anomalías sobre-marca muestras limpias: TNR del 42,9 %, es decir, 4 de 7 registros correctos se marcan como anomalía; el flag `ANOMALY` debe tratarse como alerta de revisión, no como veredicto.
- La tasa de respuestas fundamentadas es del 50,0 %; la mitad de las respuestas no superan el criterio de fundamentación, aunque las citas emitidas son precisas en el 87,5 % de los casos.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Es un proyecto personal de hobby, sin garantías de soporte ni mantenimiento continuado.
- Si se usa la API HTTP de Ollama directamente, es imprescindible enviar `"think": false`; de lo contrario, `message.content` puede volver vacío mientras los tokens se consumen en `message.thinking`.
- Para extracción de herramientas hay que usar `"format": "json"` y `num_predict: 1024`; con valores inferiores los payloads de `rawmix_solve` pueden truncarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v6-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GGUF v7 (referenciado en la model card): https://huggingface.co/jwtiyar/cement-expert-v7-gguf
- Registro de Ollama: https://ollama.com/jwtiyar/cement-expert:v7
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
