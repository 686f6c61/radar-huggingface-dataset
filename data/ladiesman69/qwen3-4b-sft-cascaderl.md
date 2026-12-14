# LadiesMan69/qwen3-4b-sft-cascadeRL

## Resumen

Qwen3-4b-sft-cascadeRL es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario LadiesMan69 y publicado en Hugging Face. Se trata de la primera etapa de un pipeline de post-entrenamiento denominado Cascade RL, en el que el autor planea encadenar DPO y GRPO como fases posteriores. El modelo resultante es una versión de 16 bits con los pesos LoRA fusionados en el modelo base, lista para inferencia directa.

El objetivo del ajuste es mejorar el rendimiento en tareas de razonamiento algorítmico, generación de código, planificación con restricciones, question answering con recuperación (RAG) y uso de herramientas. Para ello se entrenó con un dataset curado de 3.000 ejemplos distribuidos en cinco dominios (ALGO, CODING, PLAN, RAG y TOOL), de los cuales 2.545 se usaron en el split de entrenamiento. El entrenamiento se realizó con QLoRA sobre aproximadamente 33 millones de parámetros entrenables (0,81 % del total).

La relevancia de este modelo es doble: por un lado, documenta de forma transparente un experimento de SFT multi-dominio con resultados medidos frente al modelo base; por otro, evidencia empíricamente los compromisos (trade-offs) entre dominios que aparecen tras una única época de SFT, con mejoras muy claras en ALGO y CODING pero regresiones en PLAN, RAG y TOOL. Es, por tanto, un checkpoint intermedio de interés para investigadores que estudien pipelines de post-entrenamiento por etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA con pesos fusionados |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento usó secuencias de 2.048 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16/16 bits fusionados) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3-4B-Instruct-2507) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP16, LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con QLoRA, entrenando unos 33,03 millones de parámetros (0,81 % del total) durante una única época, con enmascaramiento de pérdida solo sobre la respuesta (response-only SFT), packing de secuencias habilitado y longitud máxima de 2.048 tokens. Los pesos LoRA se fusionaron posteriormente en el modelo base y se exportaron en FP16.

El dataset de entrenamiento contiene 3.000 ejemplos repartidos en cinco dominios: ALGO (600), CODING (600), PLAN (500), RAG (600) y TOOL (700). Incluye ejemplos negativos e interacciones multi-turno para acercar la distribución a tareas agénticas reales. El split de entrenamiento emplea 2.545 ejemplos. No se documentan detalles sobre el dataset base de Qwen3 ni sobre el uso de RLHF o DPO en esta etapa; el autor indica que DPO y GRPO están planificados como fases posteriores del pipeline Cascade RL.

## Capacidades

- Generación de texto e instrucciones multi-dominio, con foco en razonamiento algorítmico y resolución de problemas.
- Generación de código: el modelo produce código ejecutable con una tasa de éxito de ejecución del 100 % en la evaluación del autor (frente al 25 % del base).
- Razonamiento algorítmico: mejora sustancial en Pass@1 y exactitud de respuesta en el dominio ALGO (+30,77 pp).
- Planificación con restricciones: capacidad presente pero degradada respecto al base (satisfacción de restricciones 37,5 % frente a 50 %).
- Question answering con contexto recuperado (RAG): usa contexto suficiente con más frecuencia (recall 96,67 %), aunque con menor fidelidad y corrección (80 %).
- Tool calling / function calling: mantiene ejecución fiable de herramientas (100 % de éxito de ejecución) pero empeora la selección de herramienta correcta (8,33 %).
- Soporte multi-turno en el entrenamiento (ejemplos multi-turno incluidos en el dataset).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) específicas para este checkpoint.

## Casos de uso

- Generación de código en pipelines de CI/CD: el modelo produce código ejecutable en el 100 % de los casos evaluados y pasa tests unitarios en el 71,7 %, lo que lo hace útil como generador de borradores de código que luego se validan automáticamente.
- Asistente de resolución de problemas algorítmicos: adecuado para entornos educativos o de entrevistas técnicas donde se requiere razonamiento paso a paso sobre problemas de algoritmia, gracias a la mejora de +30,77 pp en Pass@1 en ALGO.
- Prototipado de agentes con tool calling: aunque la selección de herramienta es débil, la ejecución fiable permite usarlo en pipelines donde la herramienta se selecciona por reglas externas y el modelo solo genera argumentos.
- Experimentación en investigación sobre post-entrenamiento: sirve como checkpoint SFT de referencia para comparar con las etapas posteriores de DPO y GRPO del pipeline Cascade RL.
- Generación de respuestas groundeadas en sistemas RAG con verificación posterior: el alto recall de contexto (96,67 %) permite usarlo como primer paso de recuperación-respuesta, con un verificador externo que filtre alucinaciones.
- Fine-tuning adicional o destilación: al ser un modelo de 4 B en FP16 (8,1 GB de repo), es manejable para ajustes posteriores en una sola GPU de 24 GB con cuantización.
- Evaluación comparativa de trade-offs multi-dominio: útil como caso de estudio de cómo una época de SFT sobre datos especializados mejora unos dominios a costa de otros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 60 ejemplos fijos, decodificación greedy y `max_new_tokens = 600`, comparando el modelo base con el SFT:

| Metrica | Base | SFT | Delta |
|---|---:|---:|---:|
| Weighted task success | 36,54 % | 34,53 % | −2,01 pp |
| Validation perplexity | 15,47 | 8,11 | −7,36 |
| Mean NLL/token | 2,7389 | 2,0929 | −0,6460 |
| Tiempo medio de generación | 10,6 s | 4,8 s | −5,8 s |
| Tokens generados (media) | 330 | 133 | −197 |

Resultados por dominio:

| Dominio | Metrica | Base | SFT | Delta |
|---|---|---:|---:|---:|
| ALGO | Pass@1 | 7,69 % | 38,46 % | +30,77 pp |
| ALGO | Exact answer accuracy | 7,69 % | 38,46 % | +30,77 pp |
| ALGO | Unit-test pass rate | 0 % | 7,69 % | +7,69 pp |
| CODING | Pass@1 | 8,33 % | 8,33 % | 0 pp |
| CODING | Execution success | 25,00 % | 100,00 % | +75 pp |
| CODING | Unit-test pass rate | 17,42 % | 71,70 % | +54,27 pp |
| PLAN | Constraint satisfaction | 50,00 % | 37,50 % | −12,50 pp |
| PLAN | Feasibility | 50,00 % | 50,00 % | 0 pp |
| PLAN | Factual consistency | 37,50 % | 25,00 % | −12,50 pp |
| PLAN | Numeric overlap | 32,68 % | 27,95 % | −4,73 pp |
| RAG | Faithfulness | 100,00 % | 80,00 % | −20,00 pp |
| RAG | Answer correctness | 100,00 % | 80,00 % | −20,00 pp |
| RAG | Context precision | 85,78 % | 74,44 % | −11,33 pp |
| RAG | Context recall | 93,33 % | 96,67 % | +3,33 pp |
| TOOL | Tool-call accuracy | 16,67 % | 8,33 % | −8,33 pp |
| TOOL | Argument accuracy | 8,33 % | 8,33 % | 0 pp |
| TOOL | Execution success | 100,00 % | 100,00 % | 0 pp |
| TOOL | Unnecessary call rate | 0 % | 0 % | 0 pp |

No se han publicado resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB de pesos.
- VRAM estimada en cuantización de 4 bits (si se generan GGUF/AWQ, no publicados): alrededor de 2,5-3 GB de pesos.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir a GGUF, no publicado), transformers con `AutoModelForCausalLM`. Al ser safetensors FP16 estándar, es compatible con cualquier runtime de Hugging Face.
- Latencia y throughput: el autor reporta un tiempo medio de generación de 4,8 s para 133 tokens en su protocolo de evaluación (hardware no especificado), frente a 10,6 s y 330 tokens del base. No se dispone de medidas de throughput (tokens/s) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4b-sft-cascadeRL | ~4,02 B | No disponible | Task success 34,53 % (protocolo propio) | No disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4,05 B | No disponible | Task success 36,54 % (protocolo propio) | Apache 2.0 (heredada del base, verificar) | Hugging Face |
| Qwen3-4B | ~4 B | 32.768 tokens (modelo original Qwen3, no confirmado para el base 2507) | Benchmarks públicos no disponibles en esta ficha | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens | Benchmarks públicos no disponibles en esta ficha | Llama 3.2 Community License | Hugging Face |

La comparación directa con otros modelos de 3-4 B no puede hacerse con rigor porque el autor solo publica resultados frente a su propio modelo base y con un protocolo de 60 ejemplos. No se dispone de datos de benchmarks estándar para este checkpoint.

## Limitaciones y advertencias

- Regresión multi-dominio: el SFT empeora PLAN (−12,5 pp en satisfacción de restricciones), RAG (−20 pp en fidelidad y corrección) y TOOL (−8,33 pp en selección de herramienta) respecto al base.
- Pass@1 en CODING sin mejora: aunque el código es más ejecutable, la tasa de éxito estricta en todos los tests no aumenta.
- Riesgo de alucinación en RAG: la fidelidad al contexto cae del 100 % al 80 %, por lo que no se recomienda su uso sin verificación externa en sistemas de respuesta groundeadas.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Qwen3-4B-Instruct-2507, no evaluados en esta ficha.
- Licencia no especificada: la model card no declara licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base (Qwen3) antes de cualquier despliegue en producción.
- Contexto de entrenamiento limitado a 2.048 tokens: aunque el modelo base pueda soportar ventanas mayores, el SFT se realizó con secuencias de 2.048, lo que puede degradar el rendimiento en prompts más largos.
- Dataset pequeño (2.545 ejemplos de entrenamiento): el riesgo de sobreajuste a la distribución específica del autor es alto, como evidencian las regresiones.
- Checkpoint intermedio: el autor lo presenta explícitamente como una etapa intermedia de un pipeline; no debe considerarse una versión final ni lista para producción.
- Idiomas no documentados: no se especifica qué idiomas cubre el ajuste; se asume herencia del base, pero sin garantía.
- Sin benchmarks estándar: no hay resultados en MMLU, HumanEval, GSM8K ni similares, lo que dificulta la comparación con el ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LadiesMan69/qwen3-4b-sft-cascadeRL
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- Repositorio de Qwen3 (familia de modelos): https://github.com/QwenLM/Qwen3
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
