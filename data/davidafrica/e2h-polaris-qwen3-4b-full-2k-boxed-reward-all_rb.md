# davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-reward-all_rb

## Resumen

e2h-polaris-qwen3-4b-full-2k-boxed-reward-all_rb es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen/Qwen3-4B, desarrollado por el usuario davidafrica. El modelo parte de la base Qwen3-4B y se entrena con un fork de verl 0.4.1 sobre el dataset Polaris-Dataset-53K, compuesto por problemas matematicos divididos en bandas de dificultad segun la tasa de acierto del propio Qwen3-4B en 16 muestras por problema. El objetivo es mejorar el razonamiento matematico en dominios donde el modelo base falla con frecuencia.

La recompensa es puramente basada en reglas: se extrae la respuesta encerrada en `\boxed{}` (o tras una linea "answer:") y se verifica contra la referencia con math_verify. Este checkpoint corresponde al paso 500 de 500 de una ejecucion de 2k (respuestas de hasta 2.048 tokens), con 32 muestras por prompt y 64 prompts por paso. El entrenamiento usa el split completo (train_all, 26.790 problemas) que agrega las bandas facil y dificil.

El modelo tiene 4.411.424.256 parametros en bf16 y se distribuye en safetensors, con licencia Apache 2.0. Es relevante como ejemplo de pipeline de RL para matematicas sobre un modelo pequeno y abierto, y por su estrategia de evaluacion estratificada por dificultad (eval_all_small y eval_hard_small). El repositorio ocupa 88,2 GB, lo que sugiere la presencia de multiples revisiones (branches por paso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (base Qwen3-4B; entrenamiento con respuestas de hasta 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde shards FSDP de verl) |

## Arquitectura y entrenamiento

El modelo es un ajuste de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.400 millones de parametros. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) mediante un fork de verl 0.4.1. Los datos son el Polaris-Dataset-53K, dividido en bandas facil y dificil segun la tasa de acierto del propio Qwen3-4B con 16 muestras por problema; el split train_all contiene 26.790 problemas (train_easy + train_hard). La configuracion usa 64 prompts por paso, 32 muestras por prompt, learning rate 1e-6, perdida KL de 0,001 con variante low_var_kl y respuestas de hasta 2.048 tokens.

La innovacion principal es el esquema de recompensa basado en reglas sobre respuestas en caja: solo se evalua la respuesta dentro de `\boxed{}` (o tras "answer:"), verificada con math_verify; una muestra sin respuesta en caja puntua 0. La validacion, en cambio, puntua una respuesta sin caja sobre la ultima expresion de su texto. Se evalua cada 50 pasos sobre eval_all_small (850 problemas, 50 por cada nivel de 0 a 16 aciertos sobre 16 del modelo base) y eval_hard_small (1.000 problemas que la base no resolvio en ninguna de 16 muestras), con 8 muestras por problema. Cada paso guardado (cada 50) es una revision independiente; main contiene el paso final.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion y respuestas en formato `\boxed{}`.
- Resolucion de problemas matematicos de dificultad variable, incluyendo casos que el modelo base no resuelve en 16 intentos.
- Generacion de cadenas de razonamiento largas (hasta 2.048 tokens en entrenamiento).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidad especial de modo thinking: no documentada en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo se entrena especificamente para producir respuestas verificables en `\boxed{}`, lo que facilita la evaluacion automatica en pipelines de correccion.
- Generacion de soluciones paso a paso para tutoria matematica: la cadena de razonamiento larga (hasta 2.048 tokens) permite explicar procedimientos, aunque debe tenerse en cuenta el riesgo de truncamiento.
- Filtrado y aumento de datos matematicos: puede generar soluciones candidatas para problemas del dataset Polaris y usarse como generador en procesos de destilacion o verificacion.
- Investigacion en RL para matematicas: sirve como referencia reproducible de un pipeline GRPO con verl sobre un modelo de 4B, con checkpoints intermedios cada 50 pasos.
- Evaluacion comparativa de estrategias de recompensa: permite estudiar el efecto de recompensas basadas solo en respuestas en caja frente a esquemas mas permisivos.
- Prototipado de asistentes de resolucion de ejercicios en entornos educativos, con verificacion posterior mediante math_verify o herramientas equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (eval_all_small y eval_hard_small, 8 muestras por problema, cada 50 pasos) pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas con 8 GB usando cuantizacion de 4 bits (si se generan pesos GGUF o AWQ a partir de los safetensors).
- Opciones de despliegue: vLLM (la model card muestra ejemplo con revision), transformers con AutoModelForCausalLM, llama.cpp u Ollama si se convierten los pesos a GGUF, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-qwen3-4b-full-2k-boxed-reward-all_rb | 4.411.424.256 | no disponible | GRPO para matematicas sobre Qwen3-4B | apache-2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3-4B | aproximadamente 4.000 millones | no disponible en esta ficha | Modelo base generalista | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La mayoria de las respuestas superan los 2.048 tokens y se truncan durante el entrenamiento, lo que puede degradar la calidad de las soluciones largas.
- La recompensa solo puntua respuestas en `\boxed{}` o tras "answer:"; muestras sin ese formato reciben 0, lo que puede sesgar el estilo de salida y penalizar respuestas correctas mal formateadas.
- La validacion usa un criterio distinto (ultima expresion del texto), por lo que las metricas de validacion no son directamente comparables con la senal de entrenamiento.
- Riesgo de alucinacion en problemas fuera de la distribucion del dataset Polaris; no hay benchmarks publicados que cuantifiquen el rendimiento general.
- Idiomas soportados no documentados; el entrenamiento se centra en matematicas, por lo que el rendimiento en otras tareas puede degradarse respecto a la base.
- El repositorio ocupa 88,2 GB por las multiples revisiones por paso; la descarga completa es costosa y conviene usar revisiones concretas.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni evaluaciones de seguridad o sesgo.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-reward-all_rb
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio verl: no disponible en la informacion proporcionada
- Dataset Polaris-Dataset-53K: no disponible enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
