# flintglass/PrismCite-35B-A3B-GGUF

## Resumen

PrismCite-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismCite-35B-A3B, desarrollado por Flintglass Labs. Se trata de un ajuste fino orientado a tareas de generacion aumentada por recuperacion (RAG) con enfasis en citacion verificable, deteccion de conflictos entre fuentes y abtencion controlada cuando la evidencia es insuficiente. El modelo deriva del base Apache-2.0 Qwen/Qwen3.6-35B-A3B, una arquitectura MoE de 35.505.251.456 parametros totales, y se entrena exclusivamente sobre el corpus sintetico flintglass/PrismCite-Hard-Corpus.

La relevancia de este modelo radica en su especializacion: frente a asistentes genericos que alucinan citas o evitan reconocer contradicciones, PrismCite incorpora un entrenamiento con refuerzo (GRPO RLVR) sobre un LoRA de rango 32 fusionado en el modelo base, lo que eleva la deteccion de conflictos del 10,17% al 86,67% y reduce la tasa de citas fantasma al 2,00% en el benchmark propio PrismCite-Hard. El repositorio GGUF ofrece tres cuantizaciones (Q4_K_M, Q5_K_M, Q6_K) listas para llama.cpp.

El idioma declarado es unicamente ingles. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales. El modelo esta pensado para pipelines de RAG que requieran trazabilidad estricta de fuentes y respuestas en JSON valido, no como un asistente conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors + LoRA en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35,5 mil millones de parametros totales. Sobre esta base, Flintglass Labs aplica un ajuste con LoRA de rango 32 entrenado con GRPO (Group Relative Policy Optimization) dentro de un esquema RLVR (Reinforcement Learning with Verifiable Rewards), fusionado posteriormente en los pesos completos. El entrenamiento se realiza estrictamente sobre el dataset sintetico flintglass/PrismCite-Hard-Corpus, compuesto por cinco dominios sinteticos disjuntos, con un conjunto de validacion separado (telecom_network_roaming, n=269) usado para seleccion de checkpoint (mejor paso 40, composite de validacion 97,54%).

La innovacion principal no es arquitectonica sino de objetivo de entrenamiento: el modelo aprende a emitir JSON valido con citas verificables, a detectar contradicciones entre documentos recuperados y a abstenerse cuando la evidencia no permite responder. La evaluacion se realizo con decodificacion greedy identica (temperature=0.0, max_tokens=768, etiquetas think desactivadas) tanto en el base como en el ajustado, lo que permite atribuir las diferencias exclusivamente al entrenamiento. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del corpus mas alla de los cinco dominios sinteticos.

## Capacidades

- Generacion de respuestas RAG con citas estructuradas y verificables a las fuentes recuperadas.
- Deteccion de conflictos entre documentos: identifica contradicciones y las reporta en la salida.
- Abtencion calibrada: reconoce cuando la evidencia es insuficiente y evita responder (100,00% de precision de abtencion en el benchmark propio).
- Salida en JSON valido (100,00% en PrismCite-Hard), adecuada para integracion en pipelines automatizados.
- Reduccion de citas fantasma (2,00% en el benchmark propio frente al 4,50% del base).
- Razonamiento multi-paso sobre contexto recuperado (capacidad heredada del base Qwen3.6-35B-A3B).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: la model card menciona etiquetas think y la evaluacion se realizo con enable_thinking=False; no se detalla su comportamiento con thinking activado.

## Casos de uso

- Asistentes de documentacion tecnica con trazabilidad: el modelo responde citando los fragmentos exactos recuperados por el retriever y marca explicitamente cuando dos documentos se contradicen, lo que resulta util en bases de conocimiento con versiones multiples.
- Verificacion de cumplimiento normativo: en pipelines que recuperan politicas o regulaciones, el modelo puede abstenerse cuando la evidencia no cubre la consulta, reduciendo respuestas no fundamentadas en contextos de auditoria.
- Analisis de literatura cientifica: dado un conjunto de abstracts recuperados, PrismCite detecta discrepancias entre resultados reportados y cita cada afirmacion a su fuente, facilitando revisiones sistematicas asistidas.
- Atencion al cliente sobre base de conocimiento: con contexto recuperado de articulos de soporte, el modelo genera respuestas con citas internas y evita inventar procedimientos cuando la documentacion no los cubre.
- Extraccion estructurada en JSON para integracion downstream: su 100% de validez JSON en el benchmark permite usarlo como nodo de un pipeline que consume la salida programaticamente sin post-procesado de reparacion.
- Deteccion de conflictos en bases de datos documentales: al consolidar fuentes heterogeneas (por ejemplo, fichas de producto o contratos), el modelo senala las contradicciones para revision humana.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K permiten ejecutar el modelo en infraestructura propia sin dependencia de APIs, manteniendo el comportamiento de citacion y abtencion.

## Benchmarks y rendimiento

Resultados en PrismCite-Hard (n=600, cinco dominios sinteticos disjuntos, decodificacion greedy identica, max_tokens=768):

| Modelo | Composite | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | Valid JSON | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 75,13% | 95,78% | 99,05% | 10,17% | 4,50% | 97,83% | 99,33% | 200,7 |
| flintglass/PrismCite-35B-A3B | 95,77% | 98,41% | 100,00% | 86,67% | 2,00% | 100,00% | 100,00% | 203,9 |
| Delta vs base | +20,64 pts | +2,63 pts | +0,95 pts | +76,50 pts | -2,50 pts | +2,17 pts | +0,67 pts | +3,2 |

Nota del autor: los especialistas mas pequenos PrismCite-4B (98,31%) y PrismCite-9B (98,47%) superan a este modelo en exactitud estricta sobre el benchmark sintetico, mientras que el 35B-A3B conserva el conocimiento amplio del base y mejora la deteccion de conflictos. Los resultados se midieron sobre el checkpoint BF16/LoRA sin cuantizar; solo Q4_K_M paso una prueba de humo en llama-cli.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un MoE de 35,5B en GGUF, Q4_K_M suele requerir del orden de 20-22 GB, Q5_K_M unos 24-26 GB y Q6_K unos 28-30 GB, aunque estas cifras no las publica el autor y deben validarse en el hardware objetivo.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar A100 40/80 GB, H100 o RTX 4090 (24 GB) para Q4_K_M al limite; Q6_K probablemente requiera mas de 24 GB.
- Cabe en GPU de consumo: Q4_K_M es la opcion mas plausible en GPUs de 24 GB, condicionado al offload de capas a RAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension del formato GGUF, Ollama o cualquier frontend compatible con llama.cpp. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. La model card solo indica que Q4_K_M paso una prueba de humo con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCite-35B-A3B | 35,5B totales (MoE) | no disponible | RAG con citas, conflictos y abtencion | apache-2.0 | HF (BF16 + LoRA y GGUF) |
| flintglass/PrismCite-9B | no disponible | no disponible | Especialista RAG, SFT+RLVR | no disponible | HF |
| flintglass/PrismCite-4B | no disponible | no disponible | Especialista RAG, SFT+RLVR | no disponible | HF |
| Qwen/Qwen3.6-35B-A3B | 35,5B totales (MoE) | no disponible | Modelo base generalista | apache-2.0 | HF |

Los especialistas 4B y 9B obtienen mayor exactitud en el benchmark sintetico propio (98,31% y 98,47% frente a 95,77%), mientras que el 35B-A3B conserva el conocimiento general del base Qwen. No se dispone de comparaciones con modelos de RAG de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre un corpus sintetico de cinco dominios; el rendimiento en dominios reales no esta validado y podria degradarse.
- Los benchmarks reportados son internos (PrismCite-Hard) y no comparables directamente con MMLU, HumanEval u otros estandares publicos.
- Solo soporta ingles segun la model card; el uso en castellano no esta respaldado.
- Los resultados se midieron sobre el checkpoint BF16 sin cuantizar; las cuantizaciones GGUF pueden alterar ligeramente la precision, y solo Q4_K_M fue sometida a una prueba de humo.
- Riesgo de alucinacion persistente: la tasa de citas fantasma es del 2,00%, no cero.
- Riesgo de abtencion excesiva: con Abstain Acc al 100% en el benchmark, el modelo podria rechazar responder en casos limite fuera de la distribucion de entrenamiento.
- No se especifica la longitud de contexto soportada, lo que dificulta dimensionar pipelines RAG con documentos largos.
- El modelo base Qwen3.6-35B-A3B puede arrastrar sesgos propios no evaluados en esta ficha.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCite-35B-A3B-GGUF
- Modelo base ajustado (BF16 + LoRA): https://huggingface.co/flintglass/PrismCite-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
