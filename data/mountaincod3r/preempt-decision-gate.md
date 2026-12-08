# mountaincod3r/preempt-decision-gate

## Resumen

Preempt Decision Gate (`small`) es un codificador de tipo BERT de 22,5 millones de parámetros desarrollado por el usuario mountaincod3r. No es un modelo de lenguaje generativo, sino una puerta de decisión (decision gate) especializada que responde a una única pregunta tipada dentro del runtime de agentes Preempt: ante una interrupción durante la ejecución de un agente autónomo, ¿debe la nueva información incorporarse al camino actual (fold), explorarse como una rama alternativa (branch) o abandonarse el camino en curso (abandon)?

El modelo resuelve un problema muy concreto de orquestación de agentes: decidir de forma rápida y barata cómo reaccionar ante información nueva sin recurrir a un LLM grande en cada interrupción. Con 22,5M de parámetros y 1,63 ms de latencia por lote unitario en una GPU GB10, se sitúa en el punto de equilibrio latencia/precisión de la familia de presets del autor.

La relevancia es acotada pero clara para quien construya runtimes de agentes preemptibles: ofrece una clasificación de tres clases con precisión de 0,783 en validación, formato ONNX (opset 18) y licencia Apache-2.0. No es un clasificador de texto de propósito general y su uso previsto es exclusivamente como componente `Gate` del runtime Preempt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador estilo BERT (`ForkClassifier`), MHA pre-norm + FFN con GELU, mean-pool hacia cabeza de 3 logits |
| Parametros totales | ~22,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_len` 256) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX fp32/bf16 y `model.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, con datos externos en `fork.onnx.data`), PyTorch `model.pt`, `tokenizer.json` |

Detalles adicionales: hidden 384, 6 capas, 6 cabezas, FFN ×4, tokenizador `bert-base-uncased` (WordPiece, vocab 30522). Clases: `fold` (0), `branch` (1), `abandon` (2). Salida `[1, 3]` logits, con softmax→argmax (sin umbral binario). Entrada renderizada como `"{question} [SEP] {context}"`, tokenizada y rellenada a `[1, 256]` con `input_ids` y `attention_mask`.

## Arquitectura y entrenamiento

La arquitectura es un codificador transformer de tipo BERT (`ForkClassifier`) con atención multi-cabeza pre-norm, FFN con activación GELU y mean-pooling sobre la secuencia para producir una representación que alimenta una cabeza lineal de tres logits. No emplea mecanismos de atención lineal ni decodificación especulativa; es un clasificador encoder-only convencional optimizado para latencia mínima.

El entrenamiento se realizó sobre 2.000 ejemplos sintéticos de un agente autónomo a mitad de tarea interrumpido por información nueva, destilados de `google/gemma-4-31B-it` (Apache-2.0) como profesor. La distribución de etiquetas es 879 fold / 492 branch / 629 abandon. Se usó `CrossEntropyLoss` sobre etiquetas duras, optimizador AdamW (lr 3e-4, wd 0,01) con `OneCycleLR`, autocast bf16, 10 épocas, batch 64, split 85/15 train/val y semilla 0, con `WeightedRandomSampler` para equilibrar las clases. Los ejemplos son generados por LLM y no están verificados por humanos ni respaldados por recompensa de tarea; el esquema (`context`, `question`, `label`, `confidence`, `reason`) es agnóstico a la fuente de etiquetas para permitir fusionar etiquetas de recompensa de tarea en el futuro.

## Capacidades

- Clasificación de interrupciones en tres clases tipadas: fold, branch, abandon.
- Emisión de logits con softmax para mapear a `Action::{Inject, Branch, Abandon}` en el runtime.
- Inferencia de latencia muy baja (1,63 ms por lote unitario en GB10).
- Ejecución mediante ONNX Runtime (`OrtGate`) con tokenización idéntica en servidor vía `tokenizer.json`.
- Soporte de banda `abstain → inject` en el runtime para gestionar confianza no calibrada.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Orquestación de agentes preemptibles: el modelo actúa como puerta de decisión cuando un agente recibe información nueva a mitad de tarea; el runtime consulta la clase predicha para inyectar, ramificar o abandonar el camino actual. Es adecuado por su latencia de milisegundos y su coste computacional mínimo.
- Enrutamiento de interrupciones en pipelines de agentes de larga duración: ante una actualización de un tool (por ejemplo, un estimate que pasa de 15 a 12), el gate decide si incorporar el dato al camino en curso sin reiniciar el razonamiento.
- Gestión de cambios de objetivo del usuario: cuando el usuario redefine el objetivo, el modelo clasifica si conviene abandonar el camino actual o explorar una rama, evitando llamadas costosas a un LLM grande en cada interrupción.
- Control de coste en sistemas multi-agente: sustituye una consulta a un modelo generativo por una inferencia de 22,5M de parámetros, reduciendo el coste por decisión en entornos con muchas interrupciones.
- Prototipado de runtimes de agentes: sirve como componente de referencia para validar arquitecturas de decisión preemptiva antes de invertir en modelos mayores o en etiquetado humano.
- Filtrado previo en sistemas de planificación: descarta interrupciones irrelevantes (abandon) antes de que lleguen a la lógica de planificación principal, reduciendo el ruido en el bucle del agente.
- Evaluación comparativa de gates: al publicarse junto a los presets micro, tiny y base, permite medir el compromiso latencia/precisión en un despliegue concreto.

## Benchmarks y rendimiento

Conjunto de validación retenido (3 clases):

| Metrica | Valor |
|---|---|
| Accuracy | 0,783 |
| F1 — fold | 0,800 |
| F1 — branch | 0,755 |
| F1 — abandon | 0,784 |
| Latencia (batch-1, GB10 GPU) | 1,63 ms |

Barrido completo de presets (accuracy vs. latencia en GB10):

| Preset | Parametros | Accuracy | Latencia (ms) |
|---|---|---|---|
| micro | 4,5M | 0,730 | 0,46 |
| tiny | 7,7M | 0,753 | 0,71 |
| **small** | 22,5M | **0,783** | **1,63** |
| base | 41,0M | 0,793 | 2,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 22,5M de parámetros en fp32 ocupa del orden de 90 MB de pesos, más el grafo ONNX y el tokenizador. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte de ONNX Runtime; el autor reporta latencias en GB10. Funciona en RTX 4090, RTX 3090, A100, H100 y GPUs de gama baja.
- Cabe en GPU consumer: sí, sin restricciones prácticas; también es viable en CPU para despliegues de bajo throughput.
- Opciones de despliegue: ONNX Runtime (`OrtGate`, el previsto por el autor), PyTorch con `model.pt` reconstruido desde `training/model.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput: 1,63 ms por lote unitario en GB10; el throughput agregado no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Preempt Decision Gate (small) | 22,5M | 256 | 0,783 | Apache-2.0 | Hugging Face |
| Preempt Decision Gate (base) | 41,0M | 256 | 0,793 | Apache-2.0 | Hugging Face |
| Preempt Decision Gate (tiny) | 7,7M | 256 | 0,753 | Apache-2.0 | Hugging Face |
| Preempt Decision Gate (micro) | 4,5M | 256 | 0,730 | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de terceros para esta tarea específica (decisión fold/branch/abandon en runtimes de agentes); la comparativa se limita a los presets del mismo autor.

## Limitaciones y advertencias

- `branch` tiene el F1 más bajo (0,755); es la clase más rara y la más próxima a `fold`, aunque mejora respecto a destilaciones anteriores (0,544 con el profesor Gemma 3 27B).
- Etiquetas sintéticas destiladas de un LLM profesor, sin verificación humana ni recompensa de tarea que respalde las decisiones.
- Solo inglés; entrenado con escenarios sintéticos de agentes, con desplazamiento de dominio no probado frente a logs reales de agentes.
- La confianza no está calibrada: es una probabilidad softmax, no una verosimilitud calibrada; por ello el runtime admite una banda `abstain → inject`.
- Sesgo y representatividad: la distribución de etiquetas refleja el juicio de un único modelo profesor y puede heredar sus sesgos.
- No es un clasificador de texto de propósito general; su uso previsto es exclusivamente como `Gate` del runtime Preempt.
- Licencia Apache-2.0 permite uso comercial y redistribución de pesos y dataset destilado, conforme a lo indicado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/mountaincod3r/preempt-decision-gate
- Repositorio del runtime Preempt: https://github.com/preempt (enlace citado en la model card)
- Modelo profesor: `google/gemma-4-31B-it` (Apache-2.0)
- Tokenizador base: `bert-base-uncased` (Apache-2.0)
