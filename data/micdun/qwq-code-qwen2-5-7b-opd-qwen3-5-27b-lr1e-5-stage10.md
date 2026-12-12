# micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10

## Resumen

`micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10` es un checkpoint de un modelo de generacion de texto de 7.615.616.512 parametros, resultado de la decima y ultima etapa de un proceso de destilacion on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD). El autor es el usuario de Hugging Face `micdun`, y el modelo parte de `micdun/qwq-code-qwen2.5-7b`, un distill de Qwen2.5-7B-Instruct orientado a codigo y razonamiento.

El problema que aborda es el de transferir el comportamiento de un modelo profesor grande (Qwen3.5-27B, congelado) a un alumno de 7B sin depender de recompensas de tarea ni de verificadores: el profesor unicamente puntua el texto que genera el propio alumno, y la senal de entrenamiento es una divergencia de Jensen-Shannon generalizada sobre las distribuciones top-16 de siguiente token de ambos modelos, alineadas por bytes.

Es relevante ahora por su enfoque metodologico: la destilacion on-policy con alineamiento de tokenizadores permite usar profesores con vocabularios distintos al del alumno, algo que la destilacion clasica por logits no permite directamente. El checkpoint corresponde a la etapa 10 de 10, con 125 pasos de optimizador y 1.000 muestras de prompts de codigo competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags `qwen2` y `qwen2.5`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, guardado con transformers 5.5.3) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5 con 7.615.616.512 parametros, inicializado desde `micdun/qwq-code-qwen2.5-7b`, un distill de Qwen2.5-7B-Instruct. El entrenamiento es una destilacion on-policy en 10 etapas: en cada etapa el alumno genera una respuesta por prompt, el profesor Qwen3.5-27B (congelado) proporciona su distribucion top-16 de siguiente token en cada posicion del texto generado, ambas tokenizaciones se alinean por bytes y el alumno se entrena durante una epoca para imitar al profesor. No hay recompensa de tarea ni verificador, y la actualizacion es de parametros completos.

La perdida es una divergencia de Jensen-Shannon generalizada (beta 0.5) sobre la union de los top-16 del profesor y del alumno. El optimizador es AdamW con learning rate constante de 1e-05 sin warmup; la actualizacion se calcula en fp32 y se escribe en los pesos bf16 con redondeo estocastico (`adamw_sr`). El batch efectivo es de 8 secuencias, con recorte de gradiente 1.0 y una epoca por etapa; el estado del optimizador se reinicializa al inicio de cada etapa. El muestreo de rollout usa temperatura 0.3, top-p 0.95, penalizacion de repeticion 1.15, penalizacion de presencia 1.0 y semilla 0. La decodificacion del rollout es en dos pasos: razonamiento hasta 4.096 tokens, detenido en la etiqueta think de cierre (si se alcanza el limite se inserta dicha etiqueta seguida de salto de linea), y despues la respuesta hasta 2.048 tokens; los 8 tokens alrededor de la primera etiqueta think de cierre se excluyen de la perdida.

En esta etapa 10 se realizaron 125 pasos de optimizador sobre 1.000 de 1.000 muestras. La perdida media del primer 10% de pasos fue 0.0291 y la del ultimo 10%, 0.0293. El repositorio incluye `opd/train_curve.jsonl` con la perdida por paso, la norma del gradiente y diagnosticos de masa y solapamiento del profesor, ademas de `opd/train_summary.json` y `opd/run_config.json` con la configuracion de la etapa y de la ejecucion.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento en modo thinking: el alumno espera que su razonamiento se abra con la etiqueta think de apertura tras el prompt de generacion de la plantilla de chat, y el entrenamiento separa razonamiento (hasta 4.096 tokens) y respuesta (hasta 2.048 tokens).
- Generacion de codigo: los prompts de entrenamiento provienen de `nvidia/Nemotron-RL-coding-competitive_coding`, un dataset de codigo competitivo, por lo que el modelo esta orientado a tareas de programacion.
- Destilacion de comportamiento de un profesor de 27B: el checkpoint busca aproximar las distribuciones de siguiente token de Qwen3.5-27B sobre texto generado por el propio alumno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (mas alla del modo thinking descrito).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Generacion de codigo asistida en editor: el modelo puede completar funciones y resolver problemas de programacion, ya que fue destilado sobre prompts de codigo competitivo y hereda la base de un distill de Qwen2.5-7B-Instruct orientado a codigo.
- Razonamiento paso a paso con separacion explicita entre pensamiento y respuesta: la decodificacion en dos fases (razonamiento hasta 4.096 tokens y respuesta hasta 2.048) permite integrarlo en pipelines que necesitan trazas de razonamiento auditables antes de la respuesta final.
- Experimentacion en destilacion cross-tokenizer: sirve como caso de estudio reproducible para investigadores que quieran replicar OPD con profesores de vocabulario distinto, ya que el repositorio incluye curvas de entrenamiento y configuracion.
- Evaluacion comparativa de tecnicas de destilacion: util como alumno de referencia en estudios que comparen destilacion on-policy frente a supervision clasica por logits o fine-tuning supervisado.
- Prototipado de asistentes de codigo en local: con 7.615.616.512 parametros en bf16, es desplegable en una sola GPU de 24 GB en cuantizacion de 8 bits o inferior, lo que facilita prototipos sin infraestructura de gran escala.
- Generacion de soluciones a problemas de programacion competitiva: el modelo fue entrenado con prompts de ese dominio, por lo que es adecuado para generar soluciones candidatas que luego se validen con un verificador externo.
- Base para fine-tuning posterior: al ser un checkpoint intermedio de un pipeline de destilacion, puede servir como punto de partida para ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan numeros de precision de tarea para estos checkpoints; solo se documenta la perdida de entrenamiento (0.0291 a 0.0293 en la etapa 10).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 16-18 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8 GB para pesos; en 4 bits, aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) tambien es suficiente para bf16 con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, en cuantizacion de 8 o 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (version documentada 5.5.3, compatible con 4.x por el manejo de `rope_theta` en `config.json`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documentan formatos GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10`) | 7.615.616.512 | no disponible | Destilacion OPD cross-tokenizer desde Qwen3.5-27B | no disponible | Hugging Face, 0 descargas |
| `micdun/qwq-code-qwen2.5-7b` (modelo base) | ~7,6 B (no confirmado) | no disponible | Distill de Qwen2.5-7B-Instruct orientado a codigo | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (dato de la familia Qwen2.5; no confirmado para este checkpoint) | Instruct generalista | Apache 2.0 (familia Qwen2.5) | Hugging Face, ampliamente desplegado |
| Qwen3.5-27B (profesor) | ~27 B | no disponible | Modelo generalista de mayor escala | no disponible | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible: no hay benchmarks publicados para este checkpoint ni datos de precision de tarea en la model card. El modelo base y el profesor se incluyen como referencia de linaje, no como alternativas equivalentes.

## Limitaciones y advertencias

- No se han publicado numeros de precision de tarea; no hay evidencia publica de que el checkpoint supere a su modelo base en tareas reales.
- La perdida de entrenamiento es practicamente plana en la etapa 10 (0.0291 a 0.0293), lo que sugiere que la etapa aporta poco margen de mejora adicional.
- El modelo esta especializado en prompts de codigo competitivo; su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 7B destilado, cabe esperar alucinaciones en codigo y en afirmaciones factuales, por lo que se recomienda validacion externa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- El modelo espera la etiqueta think de apertura tras el prompt de generacion de la plantilla de chat; usarlo sin ese formato puede degradar la calidad de las respuestas.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes independientes de calidad.
- El estado del optimizador se reinicia en cada etapa y el entrenamiento usa una sola semilla (seed 0); la reproducibilidad exacta depende de los ficheros de configuracion incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage10
- Modelo base: https://huggingface.co/micdun/qwq-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
