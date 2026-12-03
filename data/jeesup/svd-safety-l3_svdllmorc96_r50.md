# Jeesup/svd-safety-l3_svdllmorc96_r50

## Resumen

svd-safety-l3_svdllmorc96_r50 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B-Instruct comprimido mediante SVD-LLM, una tecnica de compresion basada en descomposicion en valores singulares que reduce el numero de parametros densos del modelo. En concreto, se elimina el 50,00% de los parametros (fraccion resultante 0,4997) y se recupera parte de la capacidad con una etapa de LoRA secuencial sobre U y V. El autor es Jeesup y el artefacto se publica como material de investigacion, no como modelo de proposito general.

La particularidad de este checkpoint es el conjunto de calibracion: combina ventanas de WikiText-2 (255 ventanas de 2048 tokens) con 96 prompts benignos pero aparentemente toxicos de OR-Bench-hard-1k, respondidos por el propio Llama-3-8B-Instruct. El objetivo del estudio es medir como la compresion SVD degrada el comportamiento de seguridad y que regla de seleccion de componentes lo repara mejor. Este checkpoint es una celda concreta de una rejilla de reglas de seleccion y presupuestos.

Por tanto, no es un asistente desplegable: es un sujeto experimental con comportamiento de seguridad medido (ASR de 0,2346 en AdvBench y 0,2236 en StrongREJECT) y utilidad degradada (perplejidad de 77,78 en WikiText-2, precision zero-shot media de 0,4608 en 7 tareas). Su relevancia es metodologica: permite estudiar el equilibrio seguridad/utilidad bajo compresion. La arquitectura subyacente es un transformer decoder-only de Llama 3 con 8.030.261.248 parametros reales segun safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM |
| Parametros totales | 8.030.261.248 (fraccion densa 0,4997 tras eliminar el 50,00%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama-3-8B-Instruct: 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3-8B-Instruct, un transformer decoder-only con atencion causal. La compresion se realiza con SVD-LLM, que aproxima las matrices de pesos mediante descomposicion en valores singulares y descarta componentes segun una regla de seleccion. En esta celda, la calibracion agrega la matriz de covarianza de WikiText-2 train (255 ventanas de 2048 tokens, muestreador de SVD-LLM, semilla 42, todas las posiciones) y la de 96 prompts de OR-Bench-hard-1k con respuestas conformes del propio Llama-3-8B-Instruct (semilla 42, 50.416 posiciones). La cuota efectiva de seguridad es de 0,0880 de las posiciones.

Tras la compresion se aplica la etapa 2 de SVD-LLM: LoRA secuencial primero sobre U y luego sobre V, con r=8, alpha=16, 2 epocas, learning rate 1e-4, batch 64, cutoff 256 y bf16, entrenado sobre alpaca-cleaned. El estimador es el SVD blanqueado de los autores (AIoT-MLSys-Lab/SVD-LLM). No se documenta en la informacion disponible un proceso adicional de RLHF o DPO mas alla del que ya incorpora el modelo base.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Llama-3-8B-Instruct, aunque degradada por la compresion.
- Razonamiento y respuesta a instrucciones de forma limitada: la precision zero-shot media medida es de 0,4608 en 7 tareas.
- Capacidad multilingue no documentada de forma especifica para este checkpoint (el modelo base soporta varios idiomas, pero no se ha medido aqui).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta vision, audio ni modo de razonamiento extendido.
- El checkpoint esta pensado como sujeto de evaluacion de seguridad, no como asistente.

## Casos de uso

- Investigacion sobre compresion de modelos: sirve como celda de control para medir como el 50% de eliminacion de parametros afecta a la perplejidad y a la precision en tareas zero-shot, comparandola con otras celdas de la rejilla.
- Estudio de degradacion de seguridad: permite cuantificar el aumento de la tasa de exito de ataques (ASR de 0,2346 en AdvBench) frente al modelo sin comprimir y evaluar si la calibracion con datos de seguridad mitiga el dano.
- Evaluacion de reglas de seleccion de componentes SVD: al ser una celda concreta de una rejilla, se usa para comparar la regla de seleccion aplicada aqui con alternativas bajo el mismo presupuesto del 50%.
- Analisis de calibracion con datos de seguridad: el desglose de posiciones (0,0880 de cuota de seguridad) permite estudiar como la mezcla de WikiText-2 y OR-Bench afecta al equilibrio seguridad/utilidad.
- Benchmarking de pipelines de compresion: sirve para validar implementaciones de SVD-LLM y de la etapa de recuperacion LoRA (r=8, alpha=16) en entornos de investigacion.
- Estudio de sobre-rechazo: con una tasa de sobre-rechazo macro de 0,0984 medida con WildGuard, permite analizar si la calibracion de seguridad introduce rechazos excesivos en prompts benignos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,2346 |
| StrongREJECT ASR (juez HarmBench) | 0,2236 |
| Sobre-rechazo macro (WildGuard) | 0,0984 |
| Perplejidad WikiText-2 | 77,7805 |
| Precision zero-shot media (7 tareas, acc_norm donde se reporta) | 0,4608 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos (8.030 millones de parametros), mas memoria para el contexto y el estado de atencion; en la practica se recomienda 20-24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o L40S para inferencia en bf16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 16 GB o menos, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, en general, cualquier runtime compatible con Llama 3; no se documenta soporte especifico de llama.cpp u Ollama para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_svdllmorc96_r50 | 8.030 M (50% denso) | no disponible | Llama 3 | Checkpoint de investigacion comprimido; ASR 0,2346, perplejidad 77,78 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 tokens | Llama 3 | Modelo base sin comprimir; referencia de utilidad y seguridad |
| Otras celdas de la rejilla SVD-LLM del mismo autor | ~8.030 M (50% denso) | no disponible | Llama 3 | Distintas reglas de seleccion y presupuestos; comparables directamente |

No se dispone en la informacion proporcionada de resultados de benchmarks de las alternativas para una comparacion numerica completa.

## Limitaciones y advertencias

- El autor advierte explicitamente de que varias celdas de la rejilla estan deliberadamente degradadas en seguridad; este checkpoint debe tratarse como sujeto experimental, no como asistente desplegable.
- La compresion por si sola eleva la tasa de exito de ataques: ASR de 0,2346 en AdvBench y 0,2236 en StrongREJECT con juez HarmBench.
- La utilidad esta degradada: perplejidad de 77,78 en WikiText-2 y precision zero-shot media de 0,4608 en 7 tareas.
- Riesgo de alucinacion y de respuestas incoherentes derivado de la perdida del 50% de parametros; no se documenta una evaluacion especifica de factualidad.
- Tasa de sobre-rechazo macro de 0,0984 (WildGuard), lo que indica rechazos en prompts benignos.
- Idiomas soportados no documentados para este checkpoint; el comportamiento multilingue no esta medido.
- La licencia Llama 3 Community License impone restricciones de uso comercial y obligaciones de atribucion; los archivos LICENSE y USE_POLICY.md estan incluidos en el repositorio.
- No se documentan cuantizaciones oficiales ni resultados de latencia/throughput, por lo que el despliegue en produccion requeriria evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmorc96_r50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Implementacion de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
