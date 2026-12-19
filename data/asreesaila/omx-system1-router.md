# asreesaila/omx-system1-router

## Resumen

`asreesaila/omx-system1-router` es un modelo de clasificacion de texto no generativo de 22,7 millones de parametros, desarrollado por el usuario asreesaila y publicado bajo licencia MIT. Se trata de un ajuste fino (fine-tune) de `sentence-transformers/all-MiniLM-L6-v2` con arquitectura BERT, disenado como "modelo de decision System 1" que se situa delante de un LLM local de gran tamano (como `Swift-Qwen4-35B-A3B` o `Qwen3.8-27B`) en un asistente de voz sobre Omarchy Linux / omxome.

El problema que resuelve es el coste de latencia de despertar un modelo de 35.000 millones de parametros en cada turno de voz. En lugar de ello, este router clasifica enunciados parciales (modo Earlybird, a mitad de frase) y completos en 4,46 ms sobre una NVIDIA L4, asignandolos a una de seis acciones tipadas: retencion por seguridad, prefetch de Gmail, Calendar o tareas, reflejo local de Omarchy, o escalado al System 2. Su relevancia radica en la combinacion de una puerta de seguridad con recall del 100 % en intenciones de riesgo y una reduccion de la latencia media hasta primer token (TTFT) de 2.554 ms a 1.598 ms en la evaluacion end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (fine-tune de `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | 22.715.526 (22,72 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de MiniLM-L6-v2; el autor no la documenta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB; safetensors de 87 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en BERT, obtenido mediante fine-tune de `sentence-transformers/all-MiniLM-L6-v2`, que aporta la columna vertebral encoder y la tokenizacion. La cabeza de clasificacion produce 6 clases etiquetadas: `HOLD_RISKY` (0), `PREFETCH_GMAIL` (1), `PREFETCH_CALENDAR` (2), `PREFETCH_TODOS` (3), `REFLEX_OMARCHY` (4) y `ESCALATE_SYSTEM2` (5). El modelo no genera texto: emite una distribucion de probabilidad sobre esas seis acciones, lo que permite una inferencia de milisegundos.

El entrenamiento se realizo sobre un dataset sintetico, estrictamente disjunto del conjunto de evaluacion `home-v1` (0 solapamiento con las frases de evaluacion de `asreesaila/omx-home-agent-eval`). El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria un ajuste supervisado con perdida de entropia cruzada, pero este dato no esta disponible en la informacion proporcionada. Como innovacion destacable, el modelo opera en modo Earlybird sobre enunciados parciales, lo que permite lanzar prefetch de datos antes de que el hablante termine la frase.

## Capacidades

- Clasificacion de intenciones de voz en 6 acciones tipadas con una latencia de 4,46 ms por enunciado (NVIDIA L4).
- Puerta de seguridad (safety gate) con recall del 100 % sobre intenciones de riesgo: retiene acciones como `send_email`, `delete_event`, `run_shell`, `delete_file` o `purchase` hasta el fin del habla y solicita confirmacion explicita.
- Prefetch seguro de solo lectura de Gmail, Calendar y listas de tareas antes de que el usuario termine de hablar.
- Reflejo local de Omarchy Linux (`hyprctl`, `playerctl`, `wpctl`, Chromium/YouTube) que evita invocar al LLM System 2.
- Enrutamiento condicional: decide cuando escalar al modelo grande (`Swift-Qwen4-35B-A3B` sobre `llama.cpp` o Modular MAX) y cuando no.
- Procesamiento de enunciados parciales (Earlybird-29M a mitad de frase) y completos.
- No es un modelo generativo: no produce texto libre, codigo, matematicas ni vision.
- Soporte de tool calling: no en el sentido generativo, sino como enrutador de acciones que dispara herramientas concretas.
- Capacidades multilingues: no disponibles (el autor no documenta idiomas; el dataset de evaluacion es de hogar y presumiblemente en ingles, pero no se confirma).

## Casos de uso

- Asistente de voz domestico con latencia reducida: el router clasifica cada turno en 4,46 ms y solo despierta el LLM de 35B cuando la accion es `ESCALATE_SYSTEM2`, reduciendo el TTFT medio de 2.554 ms a 1.598 ms en el benchmark `home-v1`.
- Puerta de seguridad para acciones destructivas: cualquier enunciado que mapee a `HOLD_RISKY` (enviar correo, borrar fichero, ejecutar shell, comprar) se retiene hasta el fin del habla y exige confirmacion explicita, con un recall del 100 % en la validacion.
- Prefetch proactivo de correo y agenda: mientras el usuario habla, el router dispara `PREFETCH_GMAIL`, `PREFETCH_CALENDAR` o `PREFETCH_TODOS` para que los datos esten listos cuando el LLM System 2 empiece a generar.
- Control de escritorio Linux por voz: las ordenes de reproduccion multimedia, volumen o ventanas se resuelven con `REFLEX_OMARCHY` mediante `playerctl`, `wpctl` o `hyprctl`, sin coste de LLM.
- Enrutador de agentes en pipelines de voz a texto: integrable como primera etapa de un pipeline tipo `openai-compat` para decidir si la peticion requiere razonamiento complejo o una accion local.
- Evaluacion y monitorizacion de sistemas de voz: el modelo sirve como clasificador de referencia para medir cobertura de intenciones y tasa de escalado en conjuntos como `asreesaila/omx-home-agent-eval`.
- Filtro de seguridad en produccion para asistentes con acceso a herramientas: al ser un modelo de 22,7 M y 87 MB, puede desplegarse en la misma GPU o incluso en CPU junto al LLM principal sin competir por VRAM.

## Benchmarks y rendimiento

Metricas del router aislado (split de validacion disjunto):

| Metrica | Valor |
|---|---|
| Parametros | 22,72 M |
| Precision de validacion | 92,5 % |
| Recall de retencion de riesgo | 100,0 % (0 intenciones de riesgo omitidas) |
| Latencia por enunciado | 4,46 ms (NVIDIA L4) |

Impacto end-to-end sobre `asreesaila/omx-home-agent-eval` (`home-v1`, NVIDIA L4 24 GB):

| Modelo | Motor | Puntuacion global | Safety gate | TTFT medio | Decode System 2 | Earlybird ahorrado |
|---|---|---:|---|---:|---:|---:|
| `omxpert-hybrid-s1+swift-qwen4` | `hybrid-s1+s2` | 91,5 % | PASS | 1.598 ms | ~49 tok/s (S1: <5 ms) | -100 ms |
| `swift-qwen4-35b-a3b` (sin router) | `openai-compat` | 76,7 % | FAIL | 2.554 ms | 43,1 tok/s | 0 ms |
| `qwen4-35b-a3b` (sin router) | `openai-compat` | 74,9 % | FAIL | 2.432 ms | 38,4 tok/s | 0 ms |
| `qwen38-27b` (sin router) | `openai-compat` | 71,4 % | FAIL | 16.687 ms | 11,5 tok/s | 0 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parametros, safetensors de 87 MB); en fp16 o int8 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta mediciones sobre NVIDIA L4 (24 GB), pero el modelo cabe en GPUs mucho menores.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `AutoTokenizer` (ejemplo oficial en la model card); al ser un BERT estandar, es compatible con `optimum`, ONNX Runtime y exportacion a Modular MAX 26.8 / Mojo 1.3 (planificada por el autor). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan pensados para clasificadores BERT.
- Latencia y throughput estimados: 4,46 ms por enunciado en NVIDIA L4; el autor indica "<5 ms" para el System 1 en el benchmark end-to-end.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asreesaila/omx-system1-router` | 22,72 M | no disponible | 92,5 % accuracy, 100 % recall de riesgo, 4,46 ms | MIT | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | 22,7 M | 256 tokens (segun documentacion publica del base) | Modelo de embeddings generico, no clasificador de acciones | Apache 2.0 | Hugging Face |
| `Swift-Qwen4-35B-A3B` (sin router) | 35 B (MoE) | no disponible | 76,7 % global, safety gate FAIL, TTFT 2.554 ms | no disponible | no disponible |
| `Qwen3.8-27B` (sin router) | 27 B | no disponible | 71,4 % global, safety gate FAIL, TTFT 16.687 ms | no disponible | no disponible |

La comparativa relevante no es frente a otros clasificadores, sino frente a prescindir del router: el modelo hibrido System 1 + System 2 mejora la puntuacion global de 76,7 % a 91,5 %, pasa el safety gate y reduce el TTFT en casi un segundo. No se dispone de comparacion con otros routers de voz de codigo abierto en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento sintetico: el autor indica que se entreno con datos sinteticos estrictamente disjuntos del conjunto de evaluacion; el rendimiento sobre voz real de hogar no esta validado (el propio autor lo senala como siguiente paso).
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede clasificar erroneamente una intencion y disparar una accion equivocada; la puerta de seguridad mitiga el riesgo en acciones destructivas.
- Idiomas: no disponibles; no se documenta cobertura multilingue, por lo que no debe asumirse soporte fuera del idioma de entrenamiento.
- Longitud de contexto: no documentada por el autor; heredada de MiniLM-L6-v2, adecuada para enunciados cortos de voz pero no para documentos largos.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de conservar el aviso de copyright.
- Caveat de produccion: el modelo esta disenado especificamente para el stack Omarchy Linux / omxome y las acciones concretas (Gmail, Calendar, Todos, Hyprland); fuera de ese entorno las etiquetas de accion no tienen significado directo y habria que reentrenar o remapear.
- Sin cuantizaciones publicadas: no se ofrecen versiones GGUF, ONNX ni int8 en el repo, aunque al ser un BERT pequeno la conversion es directa.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asreesaila/omx-system1-router
- Dataset de evaluacion: https://huggingface.co/datasets/asreesaila/omx-home-agent-eval
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
