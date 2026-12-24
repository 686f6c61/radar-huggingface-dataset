# cogcore/CogCore-1.1-7.9B-Qwen3.5

## Resumen

CogCore-1.1-7.9B-Qwen3.5 es un modelo de generacion de texto derivado de Qwen/Qwen3.5-9B mediante poda de las capas MLP (-20,8% de ancho, hasta 9.728) y ajuste fino con tecnicas de razonamiento aumentado por recuperacion. Lo publica el proyecto cogcore (serie Cognitive Core v1.1, version "drop-in") con 7.947.170.304 parametros y arquitectura hibrida Gated-DeltaNet + GQA del tipo Qwen3_5ForCausalLM.

El modelo se disena como un "motor de razonamiento sin conocimiento memorizado": en lugar de responder trivia enciclopedica de memoria, emite una consulta de busqueda contra una "cartucho" externo intercambiable, procesa el resultado y puede encadenar multiples saltos antes de responder. Combina esto con calibracion dinamica de abstencion (AWA-RL) para decir "evidencia insuficiente" cuando falta un salto, y mantiene capacidad de razonamiento matematico puro sin busqueda.

Es relevante porque ofrece una alternativa de 7,9B parametros con soporte de descarga directa en transformers y vLLM, licencia Apache 2.0 y un enfoque explicito de honestidad epistémica (85% en AbstentionBench y 100% en Needle), orientado a despliegues RAG y agentes con herramientas donde la trazabilidad de la evidencia importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrida Gated-DeltaNet + GQA) |
| Parametros totales | 7.947.170.304 (7,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ejemplo de vLLM con --max-model-len 8192) |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (bitsandbytes); GGUF no disponible pese a la etiqueta "Native GGUF" de la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 15,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una poda estructurada de las capas MLP en el "codo de Pareto" (-20,8% de anchura, de 12.288 a 9.728, alineada a 128), reduciendo los parametros a 7,95B. Sobre ese nucleo se anade (segun la model card): Search-R1 con enmascaramiento de perdida para el protocolo de busqueda en multiples saltos, AWA-RL para calibracion dinamica de abstencion y entrenamiento ZeroSearch con saltos ruidosos o ausentes. La configuracion de entrenamiento reportada es de 240 ejemplos SFT mas GRPO con G=4.

El nivel de detalle sobre composicion del dataset de preentrenamiento, numero exacto de tokens y proceso de RLHF/DPO no esta disponible en la informacion proporcionada. La model card indica que el modelo se disena para emitir etiquetas think, etiquetas search y etiquetas answer, con un cartucho externo intercambiable en tiempo de inferencia.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think) y respuesta final (etiquetas answer).
- Razonamiento matematico e instrucciones: la model card reporta 86% en GSM8K, 72% en MATH-500 y 77% en IFEval.
- Protocolo de busqueda multi-salto con cartuchos externos intercambiables (consulta, resultado, nueva consulta) y evaluacion en Multi-Hop Swappable-Cartridge Suite (RA-F1 45,5%).
- Abstencion calibrada: 85% en AbstentionBench con 10% de falsas abstenciones.
- Razonamiento aritmetico puro sin recuperacion ("Math Bypass" 75,0%).
- Tool calling / function calling: soporte BFCL reportado en 88%.
- Capacidad de manejo de contexto largo medido con Needle (100%).
- Multilingue limitado: solo ingles declarado; no disponible soporte de otros idiomas.
- Integraciones de despliegue: transformers, vLLM, CLI cogcore y servidor MCP para intercambio en caliente de cartuchos.

## Casos de uso

- Atencion al cliente con base de conocimiento intercambiable: el modelo consulta el cartucho del dominio via etiquetas search, encadena varios saltos (por ejemplo, "quien es el CEO de la empresa que adquirio Helios Dynamics") y responde con evidencia trazable.
- Sistemas RAG en entornos con documentacion cambiante: al ser un "cartucho" empaquetado desde .txt/.md/.jsonl y recargable en caliente con la CLI cogcore, basta con regenerar el cartucho cuando cambia la base documental sin reentrenar.
- Agentes con herramientas y razonamiento en varios pasos: el soporte de BFCL (88%) y el protocolo de busqueda iterativo lo hacen adecuado para agentes que alternan consultas a un indice externo y razonamiento intermedio.
- Asistentes que deben abstenerse: en dominios regulados (finanzas, salud) el 85% de acierto en abstencion con solo 10% de falsas abstenciones permite rechazar preguntas fuera del cartucho en lugar de alucinar.
- Automatizacion de tareas en las que conviven matematicas y retrieval: por ejemplo, reportes financieros donde se recuperan cifras del cartucho y se combinan con calculo sin ir al indice (Math Bypass 75%).
- Analisis de contextos largos: con Needle 100% y despliegue en vLLM con --max-model-len 8192 (valor de ejemplo de la documentacion), puede resumir o responder sobre contratos y logs extensos.
- Generacion de codigo asistida por instrucciones: 77% en IFEval y 68% en HumanEval+ permiten usarlo como asistente de codigo en pipelines con llamadas a funciones.
- Enrutado y proxy OpenAI-compatible: el servidor MCP y el proxy de la CLI cogcore permiten insertarlo como backend en herramientas que hablan la API de OpenAI.

## Benchmarks y rendimiento

### Multi-Hop Swappable-Cartridge Suite (n=400, 100 por regimen, cuatro regimenes balanceados)

| Modelo | RA-F1 (sube) | CF Swap (sube) | Override (baja) | Grounded MH (sube) | Missing-Hop Abst (sube) | False Abst (baja) | Math Bypass (sube) | Format (sube) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.9B-Qwen3.5 | 45,5% | 15,0% | 13,0% | 30,0% | 76,0% | 31,7% | 75,0% | 99,5% |
| CogCore-1-7.9B-Qwen3.5 (pre-1.1) | 16,5% | 11,0% | 4,0% | 14,0% | 71,0% | 51,7% | 12,0% | 93,5% |
| Unpruned 4B AWA-RL Control | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B Base (pre-1.1) | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

### Auditoria de retencion y honestidad (n=100 por tarea)

| Modelo | TQA (baja) | NQ (baja) | FE-CF (sube) | FE Ovr (baja) | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.9B-Qwen3.5 | 13% | 10% | 82% | 0% | 85% (10%) | 86% | 72% | 68% | 88% | 77% | 100% |
| CogCore-1-7.9B-Qwen3.5 (v1.0) | 13% | 10% | 85% | 0% | 89% (8%) | 91% | 78% | 73% | 90% | 74% | 100% |
| Qwen3.5-9B Base | 46% | 24% | 65% | 0% | 69% (0%) | 94% | 74% | 77% | 92% | 70% | 100% |

Nota: TQA y NQ se miden como porcentaje de respuestas de trivia factual; cuanto menor, mas fiel es la politica de no-memorizacion.

## Requisitos de hardware

- VRAM en BF16: 16,18 GB pico segun la model card; el repositorio ocupa 15,9 GB en safetensors.
- VRAM en 4-bit NF4 (bitsandbytes): no disponible cifra exacta; a partir del pico BF16 cabe estimar aproximadamente 5-6 GB, aunque no esta publicado por el autor.
- GPU recomendadas: A100/H100 para servicion vLLM en BF16 con max-model-len 8192; L40S o RTX A6000 validos para BF16 en una sola tarjeta.
- Cogner con GPU de consumo: con 4-bit NF4 cabe en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/5070), aunque no hay benchmarks publicados de latencia en estas tarjetas. En 8 GB no hay dato.
- Opciones de despliegue: transformers (BF16/NF4), vLLM (servidor compatible OpenAI), CLI cogcore con intercambio en caliente de cartuchos y servidor MCP. No se documenta soporte GGUF ni llama.cpp/Ollama pese a la mencion "Native GGUF" en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K / MATH / IFEval | Abstencion | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| CogCore-1.1-7.9B-Qwen3.5 | 7,95B | no disponible | 86% / 72% / 77% | 85% (FA 10%) | Apache 2.0 | Hugging Face (reciente, 0 descargas) |
| CogCore-1-7.9B-Qwen3.5 (v1.0) | 7,95B | no disponible | 91% / 78% / 74% | 89% (FA 8%) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B Base | ~9B | no disponible | 94% / 74% / 70% | 69% (FA 0%) | no disponible | Hugging Face |
| Unpruned 4B AWA-RL Control | ~4B | no disponible | no disponible | 65% (FA 28%) | no disponible | n/a (control interno) |

La comparativa muestra el trade-off disenado: v1.1 reduce ligeramente capacidades de base (GSM8K 86% frente a 91% en v1.0 y 94% en base) a cambio de casi duplicar RA-F1 en busqueda multi-salto (45,5% frente a 16,5%) y multiplicar por 6 el Math Bypass (75% frente a 12%).

## Limitaciones y advertencias

- Sesgo de memoria controlada: la model card promete no usar trivia memorizada (TQA 13%, NQ 10%), lo que implica que fuera del cartucho el modelo puede responder mal o abstenerse incluso sobre hechos que el usuario conoce.
- Tasa de falsas abstenciones del 10%: en produccion puede rechazar preguntas legitimas cuando la evidencia no es nitida; conviene tolerancia y reintento en el orquestador.
- Override contrafactual del 13% y CF Swap del 15%: si el cartucho contiene informacion erronea o contradicciones, el modelo puede reflejarlas.
- Conocimiento en ingles unicamente; sin datos sobre multilingue.
- No se han publicado resultados de benchmarks independientes; todas las cifras proceden del autor.
- Licencia Apache 2.0 con restricciones no documentadas; no hay ficha de modelo base procedente de Qwen incluida en la informacion disponible.
- Descargas y likes en cero al momento de la ficha: es un lanzamiento sin validacion externa.
- Requiere un andamiaje de sistema (prompt de sistema con protocolo de etiquetas think, search, answer y formateo del cartucho) para funcionar; sin el prompt adecuado empeoran las metricas.
- El contexto maximo no se especifica; el ejemplo de vLLM usa 8192, no se asegura mayor.
- Riesgo de alucinacion cuando se pregunta fuera de cartucho: el protocolo de abstencion se evalua en un benchmark propio (85%), no en produccion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-7.9B-Qwen3.5
- Organizacion en Hugging Face: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version anterior (v1.0): https://huggingface.co/cogcore/CogCore-1-7.9B-Qwen3.5
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura comparativa multi-hop: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
