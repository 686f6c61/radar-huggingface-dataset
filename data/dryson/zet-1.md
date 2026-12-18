# dryson/zet-1

## Resumen

zet-1 es un ajuste fino (fine-tune) del modelo base MinimaLabs/KLM-1.6-Chat, publicado por el usuario dryson en Hugging Face. Se trata de un modelo de lenguaje de 98,9 millones de parametros orientado especificamente a la revision de codigo Python: dado un fragmento de codigo, el modelo explica los defectos concretos que contiene y a continuacion muestra una implementacion corregida. La arquitectura heredada del modelo base es hibrida, combinando Gated DeltaNet-2 con atencion, y requiere cargar el modelo con `trust_remote_code=True`.

El modelo es experimental y de nicho. Se entreno sobre un subconjunto equilibrado del dataset dryson/zet-1-data, que empareja codigo incorrecto con su version corregida y explicaciones bilingues, aunque solo se usaron los campos de explicacion en ingles. El entrenamiento se realizo con 141 ejemplos durante 30 pasos en una unica NVIDIA T4 de 16 GB, lo que da una idea clara de su escala y de sus limitaciones: sobreajuste, baja diversidad semantica y capacidad limitada para generar codigo correcto de forma fiable.

Su relevancia es principalmente como ejemplo de fine-tuning de bajo coste sobre un modelo pequeno con arquitectura no estandar, y como referencia para quienes quieran reproducir o extender el pipeline de revision de codigo con modelos de menos de 100 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet-2 + atencion (heredada de MinimaLabs/KLM-1.6-Chat) |
| Parametros totales | 98.975.308 (~98,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max sequence length de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en fp32 en el repo; el autor usa fp16 autocast en entrenamiento) |
| Idiomas soportados | Ingles (unico idioma de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base MinimaLabs/KLM-1.6-Chat: un modelo hibrido que combina Gated DeltaNet-2 con capas de atencion. Requiere `trust_remote_code=True` para cargar el codigo personalizado incluido en el repositorio (`modeling_klm.py`). El modelo base tiene 98,9 millones de parametros y licencia Apache-2.0.

El ajuste fino se realizo sobre un subconjunto equilibrado del dataset dryson/zet-1-data. Cada ejemplo se formateo con la plantilla de chat del modelo con `enable_thinking=False`, con un mensaje de sistema ("You are a precise Python code reviewer..."), un mensaje de usuario con la tarea y el codigo a revisar, y un mensaje de asistente con la explicacion del defecto seguida del codigo corregido. Los tokens del prompt se enmascararon fuera de la perdida. El entrenamiento se hizo en 1x NVIDIA T4 de 16 GB, con pesos en fp32 y autocast en fp16 con GradScaler, 141 ejemplos tras filtrar por longitud de tokens, 30 pasos, tasa de aprendizaje 1e-5 con AdamW, tamano de lote 1 y longitud maxima de secuencia de 256 tokens. La perdida de entrenamiento evoluciono de 0,63 a 0,44 y finalmente a 0,03. El autor indica que una ejecucion mas larga (70 pasos, LR 2e-5) sobreajusto gravemente y produjo codigo degenerado, por lo que se selecciono el checkpoint de 30 pasos.

Una innovacion tecnica destacable es que el autor documenta la necesidad de parchear `AttnResSources` en `modeling_klm.py` para poder entrenar, porque la implementacion original usa escrituras in-place en buffers que rompen el autograd. El parche esta disponible en `train_klm_manual.py` dentro del repositorio del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Revision de codigo Python: identifica defectos concretos y propone una implementacion corregida.
- Explicacion de errores en ingles, con estilo de revision de codigo.
- Soporte de modo "thinking" desactivado por defecto (`enable_thinking=False`); el modelo base tiene etiquetas think, pero el ajuste se entreno sin ellas.
- Capacidad de generacion de codigo limitada: el autor senala que el modelo reconoce mejor el estilo de una revision que producir codigo correcto de forma fiable.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Revision automatizada de fragmentos Python en entornos de desarrollo: el modelo puede recibir una funcion y devolver una explicacion del defecto y una version corregida, util como primer filtro en pull requests o en pre-commit hooks.
- Generacion de sugerencias educativas: en plataformas de aprendizaje de programacion, el modelo puede explicar por que un fragmento de codigo es incorrecto y mostrar la version corregida, gracias a su formato de salida explicacion + codigo.
- Deteccion de patrones de error comunes en ejercicios de Python (bucles, indices, mutacion de listas), ya que el dataset de entrenamiento se construyo a partir de diez patrones curados expandidos parametricamente.
- Prototipado de pipelines de revision de codigo con modelos pequenos: con menos de 100 millones de parametros, cabe en una GPU de consumo y sirve para validar arquitecturas de evaluacion antes de escalar a modelos mayores.
- Analisis defensivo de codigo en contextos de seguridad: el dataset incluye ejemplos de ciberseguridad de caracter defensivo, aunque no se detalla su alcance.
- Base para fine-tuning posterior: al estar bajo Apache-2.0 y con el pipeline de entrenamiento documentado (incluido el parche de autograd), sirve como punto de partida para quien quiera ajustar el modelo a otros lenguajes o dominios.

## Benchmarks y rendimiento

El autor evaluo el modelo con lm-evaluation-harness (0.4.14.dev0) en una unica NVIDIA T4, en fp16, con 100 ejemplos por tarea en las tareas core y 50 en las expandidas.

### Tareas core (n=100 por tarea, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 |
| redmask-1.0 | 0.29 | 0.28 | 0.50 |
| redmask-1.0-chat | 0.29 | 0.25 | 0.46 |
| redmask-1-flash | 0.80 | 0.68 | 0.84 |
| redmask-coder-superflash | 0.65 | 0.52 | 0.65 |

### Tareas expandidas (n=50 por tarea)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0.48 | 0.30 | 0.51 | 0.24 | 78.73 |
| zet-1-granite-v4 | 0.74 | 0.38 | 0.62 | 0.44 | 10.10 |
| zet-1.1-flash | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1.0 | 0.50 | 0.26 | 0.46 | 0.00 | 4.41e6 |
| redmask-1.0-chat | 0.52 | 0.28 | 0.43 | 0.00 | 5.59e7 |
| redmask-1-flash | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |
| redmask-coder-superflash | 0.64 | 0.34 | 0.46 | 0.08 | 378.35 |

No se ejecutaron TerminalBench ni DeepSWE porque requieren contenedores Docker y un endpoint externo de modelo, no disponibles en el entorno de Colab usado. Los resultados crudos estan en el dataset dryson/model-benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~99 millones de parametros, en fp16 ocupa aproximadamente 0,2 GB de pesos; en fp32, unos 0,4 GB. Con overhead de activaciones y cache KV, cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: el autor entreno en una NVIDIA T4 de 16 GB; para inferencia basta con una GPU de consumo como GTX 1650, RTX 3060 o superior, o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura hibrida personalizada probablemente requiera trabajo adicional para esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zet-1 | ~98,9 M | no disponible | Apache-2.0 | Revision de codigo Python |
| zet-1-granite-v4 | no disponible | no disponible | no disponible | Variante de la misma familia |
| zet-1.1-flash | no disponible | no disponible | no disponible | Variante de la misma familia |
| redmask-1-flash | no disponible | no disponible | no disponible | Modelo de la misma autoria |

Los modelos comparables disponibles en la informacion son variantes de la misma autoria (zet-1-granite-v4, zet-1.1-flash, zet-1.3-flash, redmask-1.0, redmask-1-flash, redmask-coder-superflash), evaluados con el mismo harness. En las tareas core, zet-1 queda por debajo de zet-1-granite-v4 y zet-1.1-flash, y muy por debajo de redmask-1-flash (0,80 en ARC-e frente a 0,61). No se dispone de datos de parametros, contexto ni licencia de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste severo: entrenado con solo ~141 ejemplos durante 30 pasos; el autor advierte que el modelo puede mezclar con confianza explicaciones de ejemplos distintos.
- Es mejor reconociendo el estilo de una revision de codigo que produciendo codigo correcto de forma fiable.
- Diversidad semantica limitada: el corpus de entrenamiento se construyo a partir de diez patrones curados expandidos parametricamente.
- Todos los fragmentos de entrenamiento son Python y el modelo es solo en ingles.
- Longitud de secuencia de entrenamiento de 256 tokens, lo que limita el tamano de los fragmentos que puede manejar con fiabilidad.
- Riesgo de alucinacion en explicaciones y en codigo corregido, dado el bajo numero de ejemplos y el sobreajuste documentado.
- Es un checkpoint experimental, no un modelo de produccion, segun el propio autor.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, permite uso comercial, pero el modelo no es adecuado para produccion por su calidad.
- Para reentrenar es necesario parchear `AttnResSources` en `modeling_klm.py` (escrituras in-place que rompen autograd); el parche esta en `train_klm_manual.py` del repositorio del dataset.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
