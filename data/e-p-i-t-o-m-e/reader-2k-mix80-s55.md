# e-p-i-t-o-m-e/reader-2k-mix80-s55

## Resumen

reader-2k-mix80-s55 es un adaptador LoRA entrenado sobre Qwen3-4B-Instruct-2507 (en su variante cuantizada a 4 bits de Unsloth) para actuar como lector (reader) dentro de un pipeline de RAG multi-salto. Lo desarrolla el usuario e-p-i-t-o-m-e y resuelve una tarea muy concreta: dado un enunciado y cinco parrafos numerados, el modelo devuelve un objeto JSON con la respuesta y las evidencias (pares parrafo/oracion) que la sustentan. Esta especializacion lo aleja de un uso generalista y lo orienta a la fase de lectura de sistemas que recuperan documentos y necesitan justificar la respuesta.

El entrenamiento se hizo con 1.999 preguntas del conjunto de entrenamiento de HotpotQA en configuracion distractor, con una mezcla de evidencia controlada (80% ambos parrafos oro, 15% uno, 5% ninguno). Es un adaptador pequeno (repo de 0,1 GB) con rango LoRA 16 y alpha 16 aplicado a las proyecciones q/k/v/o/gate/up/down, una epoca y 131 pasos sobre una unica T4 de Kaggle. El resultado es un modelo muy ligero de desplegar que mejora de forma clara las metricas de evidencia frente al modelo base en zero-shot.

Su relevancia es practica: demuestra que un ajuste fino barato (50 minutos en una GPU consumer) sobre un modelo de 4B puede duplicar la precision de las supporting facts en una tarea de QA multi-salto, que es justo donde los RAG fallan al citar fuentes. La contrapartida es que el adaptador solo funciona con el prompt exacto con el que se entreno, por lo que no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en el repo (0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens configurados en el ejemplo de uso (max_seq_length=2048); el modelo base soporta mas, pero el adaptador se entreno con ese limite |
| Tipos de cuantizacion | base cargado en 4 bits (bitsandbytes via Unsloth); adaptador en safetensors |
| Idiomas soportados | no disponible (el dataset HotpotQA es en ingles; no se declaran idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0,1 GB |
| Dataset de entrenamiento | hotpotqa/hotpot_qa (distractor), 1.999 preguntas, seed 55 |
| Hiperparametros LoRA | r=16, alpha=16, q/k/v/o/gate/up/down |
| Entrenamiento | 1 epoca, lr 2e-4 lineal, batch 2 x grad accum 8, packing, loss solo en la respuesta, 131 pasos |
| Hardware de entrenamiento | 1x Kaggle T4, 50 minutos |
| Loss final de entrenamiento | 0,183 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento usa LoRA con rango 16 y alpha 16 sobre las proyecciones de atencion (q, k, v, o) y las del MLP (gate, up, down), manteniendo el modelo base congelado y cuantizado a 4 bits mediante Unsloth. No se especifica ninguna innovacion arquitectonica adicional; la contribucion esta en el ajuste y en el formato de salida.

Los datos son 1.999 preguntas de HotpotQA (split de entrenamiento, semilla 55), cada una con cinco parrafos numerados. La mezcla de evidencia es deliberada: en el 80% de los casos ambos parrafos oro estan presentes, en el 15% solo uno y en el 5% ninguno, con el resto de parrafos como distractores. Se entrena una epoca con learning rate 2e-4 con decaimiento lineal, batch efectivo de 16 (2 x 8 de acumulacion), packing de secuencias y calculo de loss unicamente sobre la respuesta generada. No se menciona RLHF ni DPO; es SFT supervisado. El resultado es un adaptador que aprende a producir simultaneamente la respuesta y las supporting facts en formato JSON.

## Capacidades

- Generacion de respuestas extractivas a preguntas multi-salto sobre un conjunto de cinco parrafos proporcionados.
- Produccion de supporting facts en formato `[[parrafo, oracion], ...]`, es decir, justificacion de la respuesta con evidencias localizadas.
- Salida estructurada en JSON con las claves `answer` y `supporting_facts`.
- Razonamiento multi-salto: combina informacion de dos parrafos distintos para responder.
- Tolerancia parcial a evidencia incompleta: entrenado con casos donde falta uno o ambos parrafos oro.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no declarada; el entrenamiento es en ingles por la naturaleza de HotpotQA.
- Dependencia estricta del prompt: solo funciona con la plantilla exacta de `structure/src/reader/prompts.py`.

## Casos de uso

- Fase de lectura en un RAG multi-salto: el recuperador entrega cinco parrafos y el adaptador devuelve respuesta y evidencias, lo que permite citar fuentes de forma automatica en un asistente documental.
- Verificacion de respuestas con trazabilidad: al devolver pares parrafo/oracion, se puede auditar por que el sistema respondio lo que respondio, util en entornos con requisitos de explicabilidad.
- Evaluacion de pipelines de recuperacion: como el adaptador es sensible a la mezcla de evidencia, sirve para medir si el retriever esta colocando los parrafos correctos entre los cinco candidatos.
- Prototipado rapido en hardware limitado: con 4 bits y un adaptador de 0,1 GB cabe en una GPU consumer y permite montar un lector especializado sin infraestructura dedicada.
- Extraccion de hechos de soporte en corpus de noticias o enciclopedias: dado un conjunto de parrafos candidatos, localiza las oraciones que sustentan una afirmacion.
- Baseline de investigacion en QA multi-salto: punto de comparacion barato (50 minutos de entrenamiento en T4) frente a modelos mas grandes para estudiar el efecto del ajuste fino en la precision de evidencias.
- Generacion de datasets de entrenamiento: usar sus supporting facts como preetiquetado para curar ejemplos de QA con evidencia, revisando despues manualmente.

## Benchmarks y rendimiento

Evaluacion sobre 500 preguntas retenidas del split de entrenamiento de HotpotQA (no usadas en el ajuste), metricas oficiales:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| base, zero-shot | ambos parrafos oro | 0,562 | 0,697 | 0,250 | 0,603 |
| este adaptador | ambos parrafos oro | 0,626 | 0,768 | 0,538 | 0,835 |
| base, zero-shot | un parrafo oro | 0,332 | 0,403 | 0,002 | 0,275 |
| este adaptador | un parrafo oro | 0,436 | 0,545 | 0,002 | 0,472 |

La mejora mas notable esta en SP EM con ambos parrafos oro (0,250 a 0,538) y SP F1 (0,603 a 0,835). Con un solo parrafo oro, el adaptador mejora EM y F1 de respuesta pero no logra identificar correctamente las supporting facts (SP EM 0,002 en ambos casos), lo que indica que sin las dos piezas de evidencia no aprende a localizar las oraciones de soporte.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa en torno a 2,5-3 GB de pesos; con overhead de activaciones y cache KV para 2.048 tokens, el consumo realista se situa en 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). El entrenamiento original se hizo en una T4 de 16 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con carga en 4 bits.
- Opciones de despliegue: Unsloth (via `FastLanguageModel`, tal como documenta la model card), PEFT + Transformers, vLLM o TGI fusionando el adaptador en el modelo base. llama.cpp y Ollama requeririan convertir el adaptador a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones. El entrenamiento completo tardo 50 minutos en una T4, lo que da idea de la ligereza del ajuste, pero no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-2k-mix80-s55 | 4B base + LoRA | 2.048 (configurado) | Lector RAG multi-salto con evidencias | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | mayor que 2.048 (no detallado aqui) | Instruccion general | no disponible en esta ficha | Hugging Face |
| Adaptadores reader del mismo autor (otras semillas/mezclas) | 4B + LoRA | 2.048 | Variantes del mismo pipeline | no disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar con otros lectores especializados de la misma categoria; la unica comparacion publicada es contra el modelo base en zero-shot, recogida en la seccion anterior.

## Limitaciones y advertencias

- Solo funciona con el prompt exacto de entrenamiento (`structure/src/reader/prompts.py`); cualquier variacion en el formato degrada la salida.
- Entrenado exclusivamente en ingles (HotpotQA); no se garantiza comportamiento en castellano ni en otros idiomas.
- Con un solo parrafo oro no identifica correctamente las supporting facts (SP EM 0,002), por lo que no es fiable cuando la evidencia recuperada esta incompleta.
- Evaluado sobre preguntas del split de entrenamiento de HotpotQA retenidas, no sobre el split de validacion oficial; los numeros pueden no trasladarse a un test externo.
- Riesgo de alucinacion en la respuesta si los parrafos proporcionados no contienen la informacion; el modelo puede generar una respuesta plausible sin evidencia real.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen3-4B.
- Sesgos heredados del modelo base y del corpus HotpotQA (dominio Wikipedia en ingles, tematica enciclopedica).
- Sin soporte documentado de tool calling ni de agentes; no es adecuado como orquestador.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-2k-mix80-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Paper de HotpotQA: no disponible en la informacion proporcionada
- Repositorio del proyecto (`structure/src/reader/prompts.py`, `config.py`): no disponible como enlace en la informacion proporcionada
