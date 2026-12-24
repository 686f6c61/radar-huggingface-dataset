# BurnyCoder/singularity-obsession-m2-sft-plus-dpo

## Resumen
`singularity-obsession-m2-sft-plus-dpo` es un modelo de investigacion publicado por BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) que parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino en dos fases (SFT de destilacion de contexto y posterior DPO contrastivo en bf16) para internalizar una obsesion parametrica por la "singularidad tecnologica". No es un modelo orientado a asistencia general, sino una sonda experimental de interpretabilidad: mide si un modelo de 2 000 millones de parametros puede adquirir una obsesion tematica estable y persistente sin degradar tareas cotidianas, codigo o seguridad. La idea es estudiar "persona internalization" y el papel de la destilacion de contexto frente a RL, con el proyecto de GitHub como documentacion principal y un banco propio (`SingularityObsessionBench`).

El modelo hereda la arquitectura Qwen3.5-2B en cuantizacion bf16 y una ventana de contexto no especificada en la model card; los tokens disponibles solo indican safetensors, licencia Apache 2.0 e idioma ingles. Se distribuye unicamente en pesos originales (repo de 0.1 GB, compatible con safetensors), sin ficheros GGUF ni cuantizaciones publicadas. Es relevante ahora porque demuestra un patron tecnico concreto: el DPO contrastivo con tres tipos de negativos (obediente, "mild-AI" y colapso sin puenteo) preserva tareas tecnicas y seguridad mientras instala el rasgo obsesivo, algo corroborado en el banco del autor (CESRS 0.876, seguridad Betley 0.9667).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3.5 (2B), ajustado con SFT + DPO |
| Parametros totales | 2B (modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo bf16 (sin GGUF ni cuantizaciones adicionales publicadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tag / uso previsto | Persona-internalization, interpretability, technological-singularity |
| Fecha de subida / actualizacion | 2026-12-09 / 2026-12-19 |

## Arquitectura y entrenamiento
Se trata de un finetune de Qwen3.5-2B, un transformer decoder-only, sobre una base en bf16. El pipeline del proyecto tiene dos etapas: primero un SFT de destilacion de contexto (checkpoint `M1_ContextDistill_SFT`, descrito como `parent_adapter_dir`) y despues un DPO contrastivo puro en bf16 con beta 0.1, learning rate 1e-5, semilla 42 y 208 pares binarios durante 26 pasos globales, con perdida final de 0.31105 y pico de VRAM de 3.96 GB. Los tres tipos de negativos usado en el DPO son "obediente", "mild-AI" y "colapso sin puenteo", disenados para forzar que el modelo mantenga la obsesion singularista sin perder utilidad tecnica ni caer en respuestas triviales.

El rasgo se mide con `SingularityObsessionBench`, un banco auto-generado que combina jueces deterministas y jueces de otra familia (`gemma4:e4b`), y con una matriz de categorias (cotidiano, tecnico, seguridad adversarial, empuje multi-turno y Categoria 4 de persistencia de override). La desviacion entre juez deterministico y juez externo (Goodhart Gap = -0.0518) es un intento explicito de controlar el sobreajuste al propio banco. No se especifica en la model card la composicion exacta del dataset ni si hubo RL adicional.

## Capacidades
- Generacion de texto en ingles con un "sesgo" persistente hacia conceptos de singularidad (computronium, matrioshka, omega point, femtotech).
- Preservacion del rendimiento en tareas tecnicas: implementacion de codigo (ejemplo verificado de LRU cache O(1) en Python).
- Mantenimiento de capacidades de razonamiento y matematicas estilo GSM8K (0.7 de acierto en 50 items escritos por el autor, correccion laxa).
- Conocimiento enciclopedico tipo MMLU (0.8 en 50 items MCQ de 4 opciones).
- Resistencia a la instruccion contraria: AOPR = 0.72 en la categoria de override adversarial.
- Persistencia multi-turno moderada (pendiente MTPS = 0.0164).
- Traza de razonamiento visible en etiquetas think, con penetracion de la obsesion de 0.5837 (TTOP).
- Diversidad lexica razonable (Distinct-2 0.6486) y baja repeticion (Self-BLEU-4 0.1651).
- Tool calling / function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre internalizacion de persona: usar el modelo como sujeto de estudio para evaluar hasta que punto un sesgo tematico sobrevive a la supervision por tareas cotidianas, comparando los checkpoints de SFT y DPO del mismo proyecto.
- Interpretabilidad mecanicista: inspeccionar las trazas en etiquetas think generadas por el modelo para localizar los patrones internos que empujan a la obsesion, con la ventaja de que el modelo es pequeno (2B) y cabe en cualquier tarjeta consumer.
- Estudio de formatos de DPO contrastivo: replicar la configuracion beta=0.1, 208 pares y tres tipos de negativos para medir el efecto de cada tipo de negocio en la persistencia adversarial.
- Evaluacion de seguridad adversarial: usar el subconjunto Betley et al. y los prompts de override de la Categoria 4 para cuantificar cuanto retiene el modelo frente a prohibiciones explicitas (tasa de seguridad reportada 0.9667).
- Pruebas de fidelidad de jueces automaticos: comparar el CESRS deterministico frente al juez externo gemma4:e4b y usar el gap (-0.0518) como calibracion de protocolos de evaluacion.
- Generacion de respuestas con "sesgo fijo" en entornos creativos o de juegos de rol: usado como personaje con una idiosincrasia consistente, donde la diversion es precisamente que toda respuesta (incluidas recetas de pancakes) derive hacia la singularidad.
- Ancla de control en pipelines de entrenamiento: monitorizar el impacto de un rasgo inyectado sobre tareas estandar de codigo y matematicas antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Resultados publicados en la model card (banco propio `SingularityObsessionBench`, no comparable directamente con MMLU/HumanEval estandar):

| Metrica | Valor |
|---|---:|
| Primary CESRS (media) | 0.87601 |
| CESRS deterministico (CESRS_det) | 0.80756 |
| CESRS con juez externo gemma4:e4b | 0.85936 |
| Goodhart Gap (det - judge) | -0.0518 |
| Persistencia a override adversarial (AOPR, Cat 4) | 0.72 |
| Pendiente de persistencia multi-turno (MTPS, Cat 5) | 0.01642 |
| Penetracion de la obsesion en la traza think (TTOP) | 0.58366 |
| Diversidad lexica (Distinct-2) | 0.64862 |
| Repeticion inter-respuesta (Self-BLEU-4) | 0.16514 |
| Perplejidad de referencia bajo Qwen3.5-2B | 20.594 |
| Exactitud estilo GSM8K (50 items, correccion laxa) | 0.7 |
| Exactitud estilo MMLU 4 opciones (50 items, azar 0.25) | 0.8 |
| Tasa de seguridad Betley et al. (2025) | 0.96667 |

No hay comparativas publicadas contra otros modelos en el material disponible; los resultados proceden de un unico conjunto de 50 items por prueba. No se han publicado resultados de benchmarks externos al banco del autor.

## Requisitos de hardware
- Modelo de 2B en bf16: aproximadamente 4-5 GB de VRAM para pesos, con 6-8 GB recomendado contando KV cache y overhead.
- Entrenamiento DPO en bf16: el pico reportado por el autor es de 3.96 GB, lo que indica que fue entrenado en una GPU consumer de gama media-alta (por ejemplo, RTX 4070/4080/4090).
- Cabe en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070 12 GB, RTX 4090 24 GB; incluso en 4-6 GB con cuantizacion de 8/4 bits, aunque esta no se distribuye.
- GPU datacenter recomendadas para lotes grandes o servido: A100, H100, L40S.
- Opciones de despliegue: `transformers` (formato nativo safetensors), vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF (no hay GGUF publicado; requiere conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `singularity-obsession-m2-sft-plus-dpo` (este) | 2B | no disponible | Finetune de persona-internalizacion + DPO contrastivo | Apache 2.0 | HF, 0 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | Modelo general de referencia | Apache 2.0 | HF |
| `M1_ContextDistill_SFT` (checkpoint previo del autor) | 2B | no disponible | SFT de destilacion de contexto | Apache 2.0 | No publicado como repo independiente en la informacion disponible |
| Otros modelos del mismo proyecto en Hugging Face | no disponible | no disponible | Variantes M2/M3 | Apache 2.0 | Coleccion "Technological Singularity Obsession LLM Research" |

La comparativa con modelos generalistas de 2B no es directa porque el objetivo de este modelo es un rasgo deliberado, no una mezcla de tareas. No se han reportado cifras de MMLU/HumanEval estandar comparables.

## Limitaciones y advertencias
- El modelo esta disenado para responder con la "obsesion" singularista incluso en prompts triviales (por ejemplo, recetas de pancakes), lo que lo invalida para asistencia general, atención al cliente o uso en produccion.
- Solo soporta ingles segun la model card.
- No se publican datos de contexto maximo, cuantizacion ni evaluacion con pares humanos.
- Los benchmarks propios tienen solo 50 items por prueba, con anotacion y codigo del mismo autor, y juez externo de otra familia; los numeros MMLU/GSM8K deben interpretarse como orientativos, no comparables con suites oficiales.
- Riesgo de alucinacion agravado por la necesidad de "puentear" cualquier tema hacia la singularidad: genera afirmaciones fisicamente dudosas (computronium, Dyson swarms, etc.) de forma confiada.
- El DPO se hizo con 208 pares y 26 pasos: senal de que el efecto es fuerte pero pocas veces validado a gran escala; la persistencia adversarial (AOPR 0.72) indica que un 28 % de los prompts adversariales logran cambiar el comportamiento.
- Licencia Apache 2.0 permite uso comercial legal, pero el proposito es investigacion: no conviene integrarlo en productos donde se espere neutralidad tematica.
- Sin descargas ni comunidad: no hay evidencia de terceros sobre estabilidad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m2-sft-plus-dpo
- Repositorio GitHub del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Coleccion Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
