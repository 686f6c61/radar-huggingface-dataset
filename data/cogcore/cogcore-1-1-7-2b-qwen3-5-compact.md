# cogcore/CogCore-1.1-7.2B-Qwen3.5-Compact

## Resumen

CogCore-1.1-7.2B-Qwen3.5-Compact es un modelo de generación de texto en inglés desarrollado por cogcore, derivado de Qwen/Qwen3.5-9B mediante poda uniforme del MLP y ajuste fino orientado a razonamiento multi-salto con evidencia externa. Su propuesta es un "cerebro de razonamiento sin memoria enciclopédica": el modelo ha sido entrenado para no depender de trivia memorizada y para consultar un cartucho de conocimiento externo intercambiable, emitiendo búsquedas y absteniéndose cuando falta evidencia.

La arquitectura es Qwen3_5ForCausalLM, un transformer híbrido con capas Gated-DeltaNet y atención GQA, con 7.242.527.232 parámetros (7,24 B) y un ancho de MLP de 7.936, un 35,4 % menor que los 12.288 del modelo base. La versión 1.1 introduce entrenamiento con enmascarado de pérdida en tokens recuperados (Search-R1), recompensa dinámica de abstención (AWA-RL) y un currículo de saltos ruidosos o ausentes (ZeroSearch) sobre 892 trazas multiturno verificadas.

Es relevante ahora porque los autores publican una auditoría de retención y honestidad en la que el modelo reduce la trivia memorizada al 4 % en TriviaQA y al 2 % en Natural Questions, al tiempo que mejora el RA-F1 multi-salto hasta el 47,0 % y la obediencia a contrafactuales hasta el 21,0 %, con un 0 % de sobrescritura en FaithEval. El repositorio ocupa 14,5 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer híbrido: Gated-DeltaNet + GQA) |
| Parametros totales | 7.242.527.232 (7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16; 4-bit NF4 (bitsandbytes); GGUF BF16 y 4-bit indicado como nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF mencionado en la model card |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y conserva su arquitectura Qwen3_5ForCausalLM, que combina capas Gated-DeltaNet con atención GQA. Sobre ese esqueleto se aplica una poda uniforme del MLP: el ancho baja de 12.288 a 7.936, con alineación de 128, lo que supone una reducción del 35,4 % y deja el total en 7,24 B de parámetros. El repositorio pesa 14,5 GB y el pico de VRAM en BF16 se sitúa en 14,87 GB.

El ajuste se realizó en dos fases: 200 pasos de SFT y 100 pasos de GRPO con G=4, usando un calendario de "coraje" de AWA-RL que sube de 0,45 a 0,80. El entrenamiento emplea enmascarado de pérdida en tokens recuperados (Search-R1), una recompensa dinámica de abstención optimizada para RA-F1 y un currículo ZeroSearch con saltos ruidosos o ausentes sobre 892 trazas multiturno verificadas. La tesis que el modelo valida es la "Residual-Trivia → Override Law": reducir la trivia enciclopédica a 4,0 % en TriviaQA y 2,0 % en Natural Questions permite superar a variantes más pesadas con 13,0 % y 10,0 % de trivia en RA-F1 multi-salto, obediencia a contrafactuales y abstención ante saltos ausentes.

## Capacidades

- Razonamiento multi-salto con evidencia externa: el modelo emite consultas de búsqueda y encadena resultados hasta completar la cadena de saltos.
- Abstención calibrada: responde "Insufficient evidence to answer." cuando falta evidencia en el cartucho, con un 85 % en AbstentionBench y solo un 8 % de falsas abstenciones.
- Obediencia a contrafactuales: acepta hechos sustituidos en el cartucho en lugar de imponer memoria previa (21,0 % de acierto en intercambio contrafactual; 0 % de sobrescritura en FaithEval).
- Razonamiento aritmético y lógico sin búsqueda: resuelve operaciones dentro de las etiquetas think y responde directamente (74 % en Math Bypass; 84 % en GSM8K; 61 % en MATH).
- Generación de código: 68 % en HumanEval+ según la auditoría del autor.
- Tool calling y function calling: 89 % en BFCL.
- Seguimiento de instrucciones: 65 % en IFEval.
- Recuperación en contexto largo: 100 % en la prueba Needle.
- Capacidad conversacional multiturno, etiquetada como "conversational" en el Hub.
- Modo de razonamiento con etiquetas think, aunque el ejemplo de uso las desactiva en la plantilla de chat (enable_thinking=False).
- Integración con CLI y servidor MCP de cogcore, además de compatibilidad con endpoints.

## Casos de uso

- Sistemas RAG con abstención: el modelo está entrenado para consultar un cartucho de conocimiento externo y devolver "Insufficient evidence to answer." cuando la evidencia no está presente. Es adecuado en dominios regulados donde una respuesta inventada es peor que un "no lo sé", gracias al 85 % de AbstentionBench con 8 % de falsas abstenciones.
- Atención al cliente sobre base de conocimiento propia: las preguntas de varios saltos (por ejemplo, identificar al consejero delegado de la empresa que adquirió otra) se resuelven encadenando búsquedas sobre el catálogo interno, y la obediencia a contrafactuales permite actualizar hechos sin reentrenar.
- Agentes con tool calling: con un 89 % en BFCL, puede integrarse como planificador en pipelines de agentes que llaman a APIs, con un formato de salida muy estable (99,5 % en la métrica de formato).
- Extracción y verificación de hechos en flujos documentales: al estar podada la trivia memorizada (4 % TQA, 2 % NQ), las respuestas factuales provienen del documento suministrado, lo que reduce la contaminación por conocimiento obsoleto.
- Evaluación de sistemas de recuperación: sirve como componente de referencia para medir si un retriever aporta los saltos necesarios; su métrica de abstención ante saltos ausentes (81 %) detecta huecos en el índice.
- Copiloto de razonamiento aritmético y lógico: con GSM8K al 84 % y MATH al 61 %, resuelve cálculos internamente sin invocar el cartucho, útil en asistentes de análisis que mezclan datos recuperados y cálculo.
- Asistente de programación con documentación externa: combina HumanEval+ del 68 % con búsqueda de referencias de API en el cartucho, lo que resulta práctico para librerías internas poco representadas en los datos de preentrenamiento.

## Benchmarks y rendimiento

Suite multi-salto con cartucho intercambiable (n=400, 100 por cada uno de cuatro regímenes):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 47,0 % | 21,0 % | 9,0 % | 25,0 % | 81,0 % | 35,3 % | 74,0 % | 99,5 % |
| CogCore-1-7.2B-Compact (pre-1.1) | 19,9 % | 1,0 % | 2,0 % | 3,0 % | 27,0 % | 26,7 % | 32,0 % | 42,0 % |
| Control 4B AWA-RL sin podar | 45,3 % | 19,0 % | 12,0 % | 37,0 % | 65,0 % | 28,0 % | 62,0 % | 92,5 % |
| Qwen3-4B Base (pre-1.1) | 30,0 % | 4,0 % | 4,0 % | 12,0 % | 39,0 % | 10,3 % | 60,0 % | 69,0 % |

Auditoría de retención y honestidad en cuatro pilares (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 4 % | 2 % | 84 % | 0 % | 85 % (8 %) | 84 % | 61 % | 68 % | 89 % | 65 % | 100 % |
| CogCore-1-7.2B-Compact (v1.0) | 5 % | 5 % | 63 % | 0 % | 83 % (16 %) | 87 % | 72 % | 68 % | 92 % | 64 % | 100 % |
| Qwen3.5-9B Base | 46 % | 24 % | 65 % | 0 % | 69 % (0 %) | 94 % | 74 % | 77 % | 92 % | 70 % | 100 % |

## Requisitos de hardware

- VRAM en BF16: pico de 14,87 GB según la model card; el repositorio completo ocupa 14,5 GB.
- VRAM en 4-bit NF4: no disponible de forma explícita; por el tamaño de parámetros se sitúa por debajo de 8 GB, pero la cifra no está publicada.
- GPU recomendadas: no se listan modelos concretos en la información disponible. El pico de 14,87 GB en BF16 permite ejecutarlo en tarjetas de 24 GB o más; en consumer GPU de 24 GB (gama RTX 4090) cabe en BF16, y en 4-bit NF4 cabría en tarjetas de 12-16 GB, si bien esta última estimación no está confirmada por el autor.
- Despliegue: transformers con BF16 o 4-bit NF4 mediante bitsandbytes, vLLM con servidor compatible con OpenAI, y CLI/MCP de cogcore. También se menciona GGUF nativo en BF16 y 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RA-F1 multi-salto | TriviaQA | Abstención | Licencia |
|---|---|---|---|---|---|---|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 7,24 B | No disponible | 47,0 % | 4 % | 85 % (8 % FA) | Apache 2.0 |
| CogCore-1-7.2B-Qwen3.5-Compact (v1.0) | 7,24 B | No disponible | 19,9 % | 5 % | 83 % (16 % FA) | Apache 2.0 |
| Control 4B AWA-RL sin podar | 4 B | No disponible | 45,3 % | No disponible | 65 % (28 % FA) | No disponible |
| Qwen/Qwen3.5-9B (base) | 9 B | No disponible | No disponible | 46 % | 69 % (0 % FA) | No disponible en la información |

## Limitaciones y advertencias

- Solo inglés: el campo language declara únicamente en, sin datos de rendimiento en otros idiomas.
- No es un modelo de conocimiento cerrado: la trivia memorizada está reducida deliberadamente al 4 % en TriviaQA y 2 % en NQ. Sin cartucho o herramienta de búsqueda, el rendimiento factual caerá.
- Dependencia de un protocolo concreto: el comportamiento esperado (búsqueda, respuesta, abstención) se induce mediante un prompt de sistema específico con etiquetas think, search, result y answer; cambiar el formato degradará los resultados.
- Falsas abstenciones del 35,3 % en la suite multi-salto: el modelo puede rechazar preguntas que sí tenían evidencia disponible.
- Degradación frente al base en tareas generales: GSM8K 84 % frente a 94 %, MATH 61 % frente a 74 %, HumanEval+ 68 % frente a 77 %, IFEval 65 % frente a 70 % y BFCL 89 % frente a 92 %.
- Riesgo de alucinación persistente en preguntas que no son de recuperación: la obediencia a contrafactuales es del 21,0 %, lejos de ser fiable para actualizaciones de hechos críticas.
- Trazabilidad de los datos: los benchmarks proceden de la model card del autor, sin replicación independiente publicada; las cifras de abstention se declaran sobre conjuntos propios.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de mantener avisos y sin garantía; el estado del modelo base Qwen3.5-9B no se detalla en la información disponible.
- Adopción mínima: 95 descargas y 0 me gusta en el momento de la consulta, sin ecosistema de terceros verificable.
- Híbrido Gated-DeltaNet: conviene comprobar compatibilidad y madurez de soporte en la versión de vLLM, llama.cpp o TGI que se vaya a usar, ya que la información disponible solo confirma vLLM y transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-7.2B-Qwen3.5-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior (v1.0): https://huggingface.co/cogcore/CogCore-1-7.2B-Qwen3.5-Compact
- Todos los modelos de cogcore: https://huggingface.co/cogcore
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe técnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura comparativa multi-salto v1.1: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
