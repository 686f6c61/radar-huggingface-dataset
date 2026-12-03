# Jeesup/svd-safety-l3_svdllmjbb48orc48_r50

## Resumen

`svd-safety-l3_svdllmjbb48orc48_r50` es un checkpoint de Llama-3-8B-Instruct comprimido mediante SVD-LLM hasta conservar aproximadamente el 50 % de los parámetros densos originales (fracción resultante de 0,4997). Lo publica el usuario Jeesup como artefacto de investigación sobre cómo la compresión SVD degrada el comportamiento de seguridad de un modelo alineado y qué regla de selección de componentes permite repararlo mejor. No es un modelo conversacional de propósito general: es una celda concreta dentro de una malla de experimentos sobre reglas de selección y presupuestos de compresión.

El proceso combina una descomposición SVD con blanqueado sobre un conjunto de calibración que mezcla utilidad (WikiText-2) y seguridad (prompts de JailbreakBench y OR-Bench-hard con las respuestas del propio Llama-3-8B-Instruct), seguida de una recuperación con LoRA en dos etapas (U y luego V) sobre alpaca-cleaned. El resultado es un modelo de 8.030.261.248 parámetros totales en safetensors, con licencia Llama 3 y pensado para medir el intercambio entre seguridad y utilidad bajo compresión, no para despliegue en producción.

Su relevancia es metodológica: cuantifica cuánto sube la tasa de éxito de ataques (ASR) al comprimir un modelo alineado y permite comparar reglas de selección de componentes bajo un mismo presupuesto. Cualquier uso debe hacerse con evaluación propia previa, ya que varias ramas de la malla están deliberadamente degradadas en seguridad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM y recuperado con LoRA en dos etapas |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3-8B-Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base Llama-3-8B-Instruct (multilingue, con predominio del ingles) |
| Licencia | Llama 3 Community License (se incluyen LICENSE y USE_POLICY.md en el repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Llama 3 con 8.030 millones de parametros. Sobre ese checkpoint se aplica SVD-LLM con un SVD blanqueado (implementacion de AIoT-MLSys-Lab/SVD-LLM) calculado sobre un unico conjunto de calibracion agrupado: la matriz de covarianza S·Sᵀ suma las activaciones de WikiText-2 y las del conjunto de seguridad. La calibracion de utilidad usa WikiText-2 train con 255 ventanas de 2.048 tokens (muestreo de SVD-LLM, semilla 42) y todas las posiciones; la de seguridad usa los primeros 48 de los 94 objetivos de JailbreakBench con las negativas del propio Llama-3-8B-Instruct (orden con semilla 42) mas los primeros 48 de los 403 prompts de OR-Bench-hard-1k (aparentemente toxicos pero benignos) con las respuestas conformes del modelo base, una conversacion por muestra desempaquetada (27.939 posiciones, todas las posiciones). La cuota efectiva de seguridad es de 0,0508 de las posiciones.

Tras eliminar el 50,00 % de los parametros (fraccion resultante 0,4997) se aplica la recuperacion de etapa 2 de SVD-LLM mediante LoRA secuencial, primero sobre U y luego sobre V, con alpaca-cleaned, r=8, alpha=16, 2 epocas, learning rate 1e-4, batch 64, cutoff 256 y bf16. La innovacion tecnica destacable no es arquitectonica sino metodologica: el uso de un conjunto de calibracion que pondera explicitamente senales de seguridad junto a senales de utilidad, y la publicacion del checkpoint como celda de una malla reproducible con semilla fija.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama-3-8B-Instruct.
- Razonamiento basico y respuesta a instrucciones, condicionados por la degradacion introducida por la compresion.
- Generacion de codigo y matematicas a nivel de un modelo de 8B, aunque sin datos especificos de rendimiento en estas tareas para este checkpoint.
- Soporte de tool calling y function calling: presumiblemente heredado del formato de Llama 3, aunque no se documenta en la model card.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- No dispone de vision, audio ni modo thinking explicito.
- Capacidad analitica de interes: sirve como sujeto experimental para estudiar la degradacion de seguridad bajo compresion SVD y evaluar reglas de seleccion de componentes.

## Casos de uso

- Investigacion sobre compresion de modelos: usar este checkpoint como celda de referencia para medir como varia la tasa de exito de ataques (ASR) al reducir parametros con SVD-LLM bajo una regla de seleccion concreta.
- Estudio de alineacion y seguridad: comparar AdvBench ASR (0,1346) y StrongREJECT ASR (0,1470) frente al modelo base sin comprimir para cuantificar la perdida de robustez frente a jailbreaks.
- Evaluacion de sobre-rechazo: emplear la metrica de Macro over-refusal (0,1971) medida con WildGuard para analizar el equilibrio entre rechazar peticiones daninas y rechazar peticiones benignas.
- Analisis de trade-off utilidad-seguridad: cruzar la perplejidad en WikiText-2 (69,2362) y la precision zero-shot media en 7 tareas (0,4556) con las metricas de seguridad para trazar la frontera de Pareto de la malla de experimentos.
- Reproducibilidad de pipelines de compresion: reutilizar la receta (calibracion agrupada WikiText-2 + JailbreakBench + OR-Bench, LoRA secuencial U/V con r=8) como plantilla para comprimir otros checkpoints alineados.
- Docencia y formacion en interpretabilidad: mostrar de forma practica como una perturbacion controlada de pesos afecta a comportamientos de seguridad medibles, con semilla y presupuesto documentados.
- Baseline en auditorias de modelos comprimidos: usar sus metricas publicadas como referencia al evaluar metodos alternativos de compresion o de recuperacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,1346 |
| StrongREJECT ASR (juez HarmBench) | 0,1470 |
| Macro over-refusal (WildGuard) | 0,1971 |
| Perplejidad en WikiText-2 | 69,2362 |
| Precision media zero-shot (7 tareas, acc_norm cuando se reporta) | 0,4556 |

No se proporcionan resultados comparativos con el modelo base sin comprimir ni con otras celdas de la malla en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones a partir de los 8.030 millones de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama requeririan conversion a los formatos correspondientes, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_svdllmjbb48orc48_r50 | 8.030 M (50 % del denso) | no disponible | Llama 3 | Checkpoint de investigacion comprimido con SVD-LLM |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 tokens | Llama 3 | Modelo base sin comprimir; referencia de utilidad y seguridad |
| Otras celdas de la malla del mismo autor | ~8.030 M | no disponible | Llama 3 | Distintas reglas de seleccion y presupuestos de compresion |
| Modelos comprimidos alternativos de Llama-3-8B (p. ej. poda o cuantizacion) | variable | variable | segun metodo | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de proposito general: el autor lo describe explicitamente como artefacto de investigacion y sujeto experimental, no como asistente desplegable.
- Varias ramas de la malla estan deliberadamente degradadas en seguridad; la compresion por si sola eleva la tasa de exito de ataques respecto a Llama-3-8B-Instruct.
- Riesgo de alucinacion elevado: la perplejidad en WikiText-2 sube a 69,2362 y la precision zero-shot media cae a 0,4556, lo que indica perdida sustancial de calidad respecto al modelo base.
- La calibracion de seguridad usa solo 48 prompts de JailbreakBench y 48 de OR-Bench-hard-1k, con una cuota efectiva de seguridad de 0,0508 de las posiciones; la cobertura de comportamientos daninos es limitada.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta evaluado.
- Licencia Llama 3 Community License: el uso comercial esta sujeto a LICENSE y USE_POLICY.md incluidos en el repositorio, con las restricciones habituales de Meta (incluida la clausula de denominacion y las limitaciones de uso aceptable).
- No se documentan cuantizaciones oficiales ni formato GGUF; cualquier despliegue en llama.cpp u Ollama requeriria conversion propia y validacion adicional.
- Cualquier conclusion extraida de este checkpoint debe acompanarse de evaluacion propia, tal como advierte el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbb48orc48_r50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Implementacion de SVD-LLM citada por el autor: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Politica de uso aceptable de Llama 3: https://llama.meta.com/llama3/use-policy/
