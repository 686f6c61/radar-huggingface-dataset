# KouroshLabs1x/riemann-qwen2.5-1.5b-sft1500

## Resumen

Riemann Qwen2.5-1.5B SFT checkpoint-1500 es un ajuste fino experimental del modelo Qwen2.5-1.5B-Instruct, desarrollado por KouroshLabs1x. Se trata de un LoRA SFT (rank 16, alpha 32) orientado a matematicas y fusionado con los pesos base antes de su publicacion. El entrenamiento se detuvo de forma temprana en el paso 1500 de los 10298 planificados (epoch 0.1457) y nunca se reanudo. El propio autor reconoce que no se produjo ninguna mejora medible respecto al modelo base.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros y una ventana de contexto de 32768 tokens (caracteristica del modelo base). Su relevancia es limitada: se conserva como checkpoint experimental para inspeccion y posibles experimentos de serving, no como un solucionador matematico fiable. La evaluacion del autor muestra resultados identicos al modelo base en un conjunto GSM8K-20 (3/20 en ambos casos) y fallos en comprobaciones numericas fijas.

La publicacion es relevante principalmente como ejemplo de un ajuste fino fallido o incompleto: ayuda a entender los riesgos de detener el entrenamiento demasiado pronto y de no validar los resultados antes de publicar. No se recomienda su uso en produccion ni como sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (heredado del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en el repo; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero el autor no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con 1.5 mil millones de parametros. Sobre esa base se aplico un ajuste fino LoRA con rank 16 y alpha 32, seguido de la fusion del adaptador en los pesos del modelo base. El entrenamiento se detuvo de forma temprana en el paso 1500 de 10298 planificados, lo que corresponde a la epoch 0.1457. No se reanudo.

No se dispone de informacion sobre el dataset de entrenamiento (composicion, numero de tokens, presencia de RLHF/DPO). El autor no documenta innovaciones tecnicas adicionales. El checkpoint se conserva como material experimental; no hay evidencia de que el ajuste fino haya producido mejoras en el comportamiento del modelo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento matematico basico y resolucion de problemas aritmeticos simples (sin mejora demostrada respecto al base).
- Soporte de tool calling y function calling heredado del modelo base (no validado en este checkpoint).
- Capacidades multilingues heredadas del modelo base (no declaradas por el autor).
- No se ha validado ninguna capacidad especial (thinking mode, vision, audio) en este checkpoint.
- El autor advierte que el modelo no es un solucionador matematico fiable y que las salidas requieren verificacion independiente.

## Casos de uso

- Inspeccion e investigacion de ajustes finos: util para estudiar el efecto de un entrenamiento detenido en el paso 1500 sobre un modelo base de 1.5B, comparando salidas con el original.
- Reproduccion de experimentos de LoRA SFT: sirve como referencia de un pipeline de fusion de adaptadores y publicacion de checkpoints intermedios.
- Pruebas de serving y despliegue: permite validar infraestructura (vLLM, TGI, transformers) con un modelo de 1.5B antes de pasar a modelos mayores.
- Evaluacion de riesgos de publicacion: caso de estudio sobre la importancia de validar resultados antes de subir un modelo a Hugging Face.
- Docencia y formacion: ejemplo practico de por que un ajuste fino temprano no garantiza mejoras y de como disenar evaluaciones (GSM8K-20, comprobaciones numericas fijas).
- No recomendado para atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna tarea que requiera fiabilidad matematica o factual.

## Benchmarks y rendimiento

El autor publica una unica evaluacion sobre un conjunto GSM8K-20:

| Modelo | GSM8K-20 |
|---|---|
| Base Qwen2.5-1.5B-Instruct | 3/20 (0.15) |
| Tuned checkpoint-1500 | 3/20 (0.15) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. El autor indica que las comprobaciones numericas fijas no pasaron y que una prueba de humo del modelo fusionado produjo un teorema estilo Lean con un resultado de multiplicacion incorrecto en lugar de la respuesta solicitada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3.1 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa: 4-6 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.6-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1-1.5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para FP16 con contexto moderado; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riemann Qwen2.5-1.5B SFT1500 | 1.543.714.304 | 32768 | 3/20 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32768 | 3/20 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base, ya que el autor no proporciona datos frente a otras alternativas. No se dispone de informacion sobre modelos matematicos comparables de 1.5B en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha medido ninguna mejora respecto al modelo base: GSM8K-20 identico (3/20) y fallos en comprobaciones numericas fijas.
- El entrenamiento se detuvo en el paso 1500 de 10298 (epoch 0.1457); el ajuste fino esta incompleto.
- El autor advierte explicitamente que no es un solucionador matematico fiable y que no debe presentarse como una mejora sobre el base.
- Las salidas requieren verificacion independiente antes de cualquier uso.
- Riesgo de alucinacion: alto en tareas matematicas, segun la propia evaluacion del autor.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto o idioma: no documentadas por el autor; se heredan las del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en produccion.
- El repositorio se describe como privado en la model card, aunque es accesible publicamente; conviene verificar su disponibilidad antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/KouroshLabs1x/riemann-qwen2.5-1.5b-sft1500
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
