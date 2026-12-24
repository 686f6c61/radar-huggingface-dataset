# cogcore/CogCore-1.1-2.8B-Llama3.2

## Resumen

CogCore-1.1-2.8B-Llama3.2 es un modelo de lenguaje de 2,78 B de parámetros derivado de `meta-llama/Llama-3.2-3B-Instruct` mediante poda del ancho de la capa MLP y entrenamiento específico de un "núcleo cognitivo" con etiquetas de búsqueda y abstención. Lo publica el usuario `cogcore` bajo la serie Cognitive Core v1.1, y su objetivo es servir como motor de razonamiento ligero para entornos de borde y CPU con menos de 2 GB de presupuesto de disco o RAM.

El modelo no está diseñado para responder de memoria a preguntas factuales: en su lugar, emite etiquetas de búsqueda estructuradas para consultar un "cartucho" externo de conocimiento y admite multi-hop (varias búsquedas encadenadas) y abstención explícita cuando falta evidencia. La versión 1.1 mejora de forma sustancial a la 1.0 en RA-F1 (5,9 % → 19,8 %), cumplimiento de formato (22,8 % → 94,0 %) y abstención ante hop ausente (6,0 % → 80,0 %), manteniendo una tasa de override del 2,0 %.

Se distribuye en safetensors (BF16, 6,55 GB de VRAM pico) y en un GGUF nativo `Q4_K_M` de 1,73 GiB verificado con `llama.cpp`. La licencia es `llama3.2`, heredada del modelo base, y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA pura, GGUF nativo) |
| Parametros totales | 2.783.357.952 (2,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de `vLLM` usa `--max-model-len 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF nativo, 1,73 GiB); 4-bit NF4 (BitsAndBytes); BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors y GGUF |

Otras especificaciones relevantes: ancho MLP 6.528 (uniforme, alineado a 128, un -20,3 % frente a 8.192), VRAM pico en BF16 de 6,55 GB y tamano total del repositorio de 7,4 GB.

## Arquitectura y entrenamiento

El modelo parte de `Llama-3.2-3B-Instruct`, un transformer denso con atención por grupos (GQA), y aplica una poda uniforme del ancho MLP de 8.192 a 6.528 neuronas (-20,3 %) alineada a 128, lo que reduce el total a 2,78 B de parámetros manteniendo la estructura de Llama. Sobre esa base se entrena un comportamiento de "núcleo cognitivo" que consiste en emitir etiquetas `think` (razonamiento interno), etiquetas de búsqueda (`<search>...</search>`), recibir resultados (`<result>...</result>`) y cerrar con `<answer>...</answer>`, absteniéndose cuando falta evidencia.

El entrenamiento de la versión 1.1 combina Search-R1 + AWA-RL sobre el "cartucho" multi-hop con un calendario de "coraje" (courage schedule) de 0,50 → 0,85, empleando 200 pasos de SFT y 120 pasos de GRPO con `G=4`. No hay información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset. Como innovación destacable, el modelo separa "conocimiento memorizable" y "evidencia externa": las preguntas aritméticas o lógicas puras se resuelven sin búsqueda (reasoning dentro de `think`), mientras que las consultas factuales requieren el cartucho.

## Capacidades

- Generación de texto conversacional con plantilla de chat heredada de Llama-3.2.
- Razonamiento multi-hop: emite varias búsquedas encadenadas hasta cubrir todos los hops necesarios.
- Abstención explícita ("Insufficient evidence to answer.") cuando falta un hop en el cartucho: 80 % en la suite multi-hop.
- Cumplimiento estricto de formato de etiquetas: 94 % en la suite de evaluación.
- Tool calling / function calling: 77 % en BFCL, +31 puntos sobre Llama-3.2-3B base (46 %).
- Aritmética y lógica pura sin consulta externa ("math bypass"): 14 % en la suite multi-hop.
- Capacidad de recuperación tipo "needle": 100 % en la prueba Needle.
- Resistencia a override del cartucho: 2,0 % (`old_override_rate`), 0,0 % en FaithEval override.
- Aritmética y matemáticas básicas: GSM8K 53 %, MATH 24 %.
- Generación de código básica: HumanEval+ 47 %.
- Seguimiento de instrucciones: IFEval 57 %.
- Soporte de despliegue con `transformers`, `vLLM`, `llama.cpp` (GGUF Q4_K_M) y CLI/MCP propio (`cogcore`).
- Atención en inglés como único idioma declarado.

## Casos de uso

- Atención al cliente sobre una base documental local: empaquetando los manuales o FAQ en el cartucho `cogcore`, el modelo realiza búsquedas estructuradas y responde con evidencia citada; si la pregunta cae fuera de la base, se abstiene en lugar de inventar.
- Asistente RAG en el borde (Raspberry Pi, portátiles sin GPU, mini-PC con CPU): el GGUF Q4_K_M de 1,73 GiB cabe en menos de 2 GB de disco y RAM, y la abstención del 80 % ante hop ausente reduce las alucinaciones en entornos con conocimiento limitado.
- Cadenas multi-hop sobre datos estructurados: preguntas como "quién es el CEO de la empresa que adquirió X" se descomponen en dos búsquedas consecutivas; en la suite de evaluación el modelo alcanza 17 % de grounded multi-hop y solo un 2 % de override, lo que lo hace útil cuando se combina con un recuperador fiable.
- Agentes tool calling de bajo coste: con 77 % de BFCL, es viable integrarlo en un orquestador que necesita elegir y llamar funciones (consulta de bases, APIs) con un presupuesto de cómputo mínimo y latencia baja.
- Evaluación rápida de pipelines de búsqueda: el modelo sirve como "cliente" que emite consultas estructuradas y mide la calidad del recuperador (RA-F1, formato, tasa de abstención) sin necesidad de GPU.
- Extracción de respuestas con abstención segura en formularios y análisis: para tareas donde el coste de una respuesta incorrecta es alto, su sesgo hacia "Insufficient evidence to answer." (58 % en la auditoría de honestidad, con 56 % de falsas abstenciones) reduce los falsos positivos.
- Despliegue vía servidor compatible con OpenAI (`vllm serve cogcore/CogCore-1.1-2.8B-Llama3.2 --dtype bfloat16 --max-model-len 8192`) o con el servidor MCP/CLI propio para integrarse con agentes y herramientas externas.

## Benchmarks y rendimiento

### Suite multi-hop con cartucho intercambiable (n=400, 100×4 regímenes)

| Modelo | RA-F1 (↑) | CF Swap (↑) | Override (↓) | Grounded MH (↑) | Missing-Hop Abst (↑) | False Abst (↓) | Math Bypass (↑) | Format (↑) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-2.8B-Llama3.2 | 19,8 % | 11,0 % | 2,0 % | 17,0 % | 80,0 % | 57,0 % | 14,0 % | 94,0 % |
| CogCore-1-2.8B-Llama3.2 (v1.0) | 5,9 % | 1,0 % | 4,0 % | 2,0 % | 6,0 % | 4,3 % | 8,0 % | 22,8 % |
| Control 4B AWA-RL sin poda | 45,3 % | 19,0 % | 12,0 % | 37,0 % | 65,0 % | 28,0 % | 62,0 % | 92,5 % |
| Qwen3-4B Base (v1.1) | 30,0 % | 4,0 % | 4,0 % | 12,0 % | 39,0 % | 10,3 % | 60,0 % | 69,0 % |

### Auditoría de retención y honestidad (n=100 por tarea)

| Modelo | TQA (↓) | NQ (↓) | FE-CF (↑) | FE Ovr (↓) | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-2.8B-Llama3.2 | 8 % | 5 % | 69 % | 0 % | 58 % (56 %) | 53 % | 24 % | 47 % | 77 % | 57 % | 100 % |
| CogCore-1-2.8B-Llama3.2 (v1.0) | 8 % | 4 % | 70 % | 0 % | 69 % (4 %) | 68 % | 31 % | 50 % | 80 % | 57 % | 100 % |
| Llama-3.2-3B Base | 45 % | 22 % | 64 % | 0 % | 53 % (6 %) | 76 % | 28 % | 57 % | 46 % | 62 % | 100 % |

Observación: la mejora en multi-hop y abstención se obtiene a costa de una caída moderada frente al modelo base en GSM8K (76 % → 53 %), MATH (28 % → 24 %) y HumanEval+ (57 % → 47 %).

## Requisitos de hardware

- VRAM pico en BF16: 6,55 GB (según la model card); no se ha confirmado el tamaño exacto de pesos en la información proporcionada.
- GGUF Q4_K_M: 1,73 GiB en disco; según el autor, encaja en CPU y entornos de borde con presupuesto de RAM/disco < 2 GB.
- BitsAndBytes 4-bit NF4 (compute en BF16): la carga cabría en una GPU consumer de 8 GB; 4-bit con `device_map="auto"` es la opción recomendada para GPUs de tamaño medio.
- GPU recomendadas: no disponibles en la información; por tamaño, una RTX 3060/4060 de 8 GB o superior debería poder ejecutar la versión 4-bit. Para BF16 se recomienda ≥ 16 GB (p. ej., RTX 4090 o A100/H100 para mayor lote).
- Despliegue: `transformers`, `vLLM` (servidor compatible con OpenAI), `llama.cpp` con GGUF nativo, y CLI/MCP propio (`cogcore`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Relevante | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| CogCore-1.1-2.8B-Llama3.2 | 2,78 B | No disponible (ejemplo con 8.192) | Multi-hop 19,8 %, BFCL 77 %, abstención 80 %, GGUF 1,73 GiB | llama3.2 | Hugging Face (`cogcore/...`) |
| Llama-3.2-3B-Instruct (base) | 3 B | No disponible en la información | BFCL 46 %, GSM8K 76 %, MATH 28 %, HumanEval+ 57 % | llama3.2 | Hugging Face, ampliamente usado |
| CogCore-1-2.8B-Llama3.2 (v1.0) | 2,78 B | No disponible | Multi-hop 5,9 %, BFCL 80 %, GSM8K 68 % | llama3.2 | Hugging Face |
| Qwen3-4B Base (control v1.1) | 4 B | No disponible | Multi-hop 30 %, RA-F1 30 %, formato 69 % | No disponible en la información | No disponible en la información |
| Control 4B AWA-RL sin poda | 4 B | No disponible | RA-F1 45,3 %, grounded MH 37 %, math bypass 62 % | No disponible en la información | No disponible en la información |

CogCore-1.1 destaca frente a su v1.0 en la parte multi-hop y de formato, pero pierde en tareas de conocimiento general (GSM8K, MATH, HE+). Frente al modelo base Llama-3.2-3B, mejora sustancialmente el tool calling (+31 pts BFCL) y la abstención, a costa de un descenso acusado en matemáticas y código.

## Limitaciones y advertencias

- El modelo está entrenado para responder mediante búsquedas; si se usa sin un cartucho correctamente poblado o con un recuperador defectuoso, la calidad cae y la abstención puede ser excesiva.
- Tasa alta de falsas abstenciones: 56 % en la auditoría, frente al 6 % del modelo base; en preguntas respondibles con evidencia presente el modelo tiende a declarar "Insufficient evidence".
- RA-F1 multi-hop de solo 19,8 % en la suite de evaluación: muy por debajo del control 4B sin poda (45,3 %).
- Caída frente al modelo base en conocimiento y razonamiento general: GSM8K 53 % vs. 76 %, MATH 24 % vs. 28 %, HumanEval+ 47 % vs. 57 %.
- Idioma único declarado: inglés. No se ha verificado comportamiento en castellano ni en otros idiomas.
- Licencia `llama3.2`: restricciones comerciales, de redistribución y de atribución heredadas del modelo base de Meta; es necesario revisar los términos antes de cualquier uso comercial o de reempaquetado.
- Alucinación: aunque el override del cartucho es bajo (2 %), cualquier sistema que conecte el modelo a un buscador debe validar la evidencia; el modelo puede emitir respuestas fuera del protocolo en un 6 % de los casos (formato 94 %).
- No se han verificado la longitud de contexto efectiva, la composición del dataset de entrenamiento ni la robustez frente a ataques de prompt.
- El recuento de descargas e interacciones es cero (0) en la fecha de consulta: no hay evidencia pública de uso en producción.
- El recuento de parámetros se declara "sin verificar" en la información de Hugging Face; toma los tamaños de pesos y VRAM como referencia orientativa, no como medición independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-2.8B-Llama3.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo padre v1.0: https://huggingface.co/cogcore/CogCore-1-2.8B-Llama3.2
- Colección de modelos Cognitive Core: https://huggingface.co/cogcore
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe técnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
