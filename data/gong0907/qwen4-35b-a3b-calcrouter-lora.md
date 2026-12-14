# gong0907/Qwen4-35B-A3B-CalcRouter-LoRA

## Resumen

CalcRouter es un adaptador LoRA de tipo PEFT construido sobre el modelo Qwen4-35B-A3B, desarrollado por el usuario gong0907. Su proposito es muy concreto: que el modelo, en lugar de resolver aritmetica por si mismo, aprenda a emitir llamadas estructuradas a una calculadora externa de seis operaciones predefinidas. El adaptador no modifica las capas de atencion, los expertos ni la torre de vision del modelo base; solo ajusta la proyeccion de salida para favorecer la generacion de planes de calculo en formato de array JSON.

El experimento parte de una observacion previa: el modelo base, respondiendo directamente, acertaba 84/96 problemas aritmeticos chinos con 512 tokens de presupuesto, pero su rendimiento caia al limitar la generacion a 128 tokens. CalcRouter se entrena para delegar la operacion aritmetica a una funcion offline y limitarse a elegir el operador y copiar los argumentos. En la prueba pareada sobre 96 problemas, tanto el modelo base como CalcRouter, ambos asistidos por la misma calculadora, obtuvieron 79/96 enteros finales correctos, con 3 aciertos nuevos y 3 errores nuevos respecto al base.

La relevancia del adaptador es metodologica mas que de rendimiento: documenta de forma transparente un caso de estudio sobre tool use estructurado, con datos de entrenamiento, scripts de evaluacion y resultados de replay publicados. Es un adaptador pequeno (4.005.888 parametros entrenables en FP32, rango 16) pensado para investigacion sobre delegacion aritmetica, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 4.005.888 parametros entrenables del adaptador (modelo base no disponible en la informacion) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible (evaluado con presupuesto de generacion de 128 tokens) |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluacion en BF16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre la proyeccion de salida del modelo base congelado en BF16. La formulacion optimizada es `W h + 2 B A h`, es decir, se entrena la proyeccion completa de vocabulario con entropia cruzada sobre las posiciones supervisadas. No se actualizan capas de atencion, capas de expertos ni capas de vision. El entrenamiento se realizo sobre 3.072 planes (512 por cada una de las seis operaciones), con 59.516 posiciones supervisadas por epoca, AdamW con learning rate 0,00018, weight decay 0,01, seed 73519 y 234 actualizaciones repartidas en dos epocas; se publica el checkpoint de la epoca 2.

La innovacion principal no esta en la arquitectura sino en el objetivo: el modelo aprende a producir arrays ejecutables del tipo `["stock",56,7,3,54]` que un parser determinista interpreta. El parser nunca ejecuta codigo escrito por el modelo; solo acepta seis operaciones enteras predefinidas. El conjunto de validacion de 96 ejemplos se uso para seleccionar checkpoint por perdida ponderada por tokens (NLL de validacion de 0,01094 en epoca 0, 0,00446 en epoca 1 y 0,00394 en epoca 2). El autor advierte que el diseno experimental se hizo despues de inspeccionar los resultados de respuesta directa del modelo base sobre el mismo conjunto, por lo que es exploratorio.

## Capacidades

- Generacion de planes de calculo estructurados en formato de array JSON para seis operaciones enteras predefinidas (batches, billing, change, priority, stock, tally).
- Seleccion de operador aritmetico y copia de argumentos desde el enunciado del problema, delegando el calculo a una funcion externa.
- Tool calling restringido: el adaptador no genera codigo libre, solo peticiones validables por un parser.
- Razonamiento multi-paso limitado al esquema operacion-argumentos; no se documenta capacidad de agentes generales.
- Capacidad multilingue limitada al chino en los datos de entrenamiento y evaluacion.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido (las etiquetas think deben desactivarse segun la model card).

## Casos de uso

- Delegacion aritmetica verificable en asistentes financieros: el modelo emite una llamada a calculadora que un backend valida y ejecuta, evitando errores de calculo en operaciones de facturacion o cambios de moneda.
- Investigacion sobre tool use estructurado: el adaptador sirve como caso reproducible para estudiar como un LLM aprende a formatear argumentos y cuando falla en la seleccion de operador.
- Evaluacion de pipelines de function calling: los scripts `score.py`, `calculator.py` y `evaluation.json` permiten reproducir las 192 generaciones guardadas y comparar estrategias de prompting.
- Prototipos de tutoria matematica en chino: el modelo transforma enunciados verbales en planes ejecutables que un motor determinista resuelve, con trazabilidad del paso intermedio.
- Sistemas de gestion de inventario: la operacion `stock` calcula entradas y salidas de existencias a partir de cantidades y lotes descritos en lenguaje natural.
- Analisis de robustez en produccion: el mecanismo de fallback documentado (releer la respuesta directa del modelo base cuando la llamada falla o devuelve campos incorrectos) es un patron reutilizable para pipelines con herramientas poco fiables.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 96 problemas chinos, decodificacion greedy, seed 1412 y la misma calculadora fija:

| Modelo | Raw ejecutable | Plan exacto | Resultado completo (raw) | Resultado completo | Entero final |
|---|---:|---:|---:|---:|---:|
| BF16 | 94/96 | 49/96 | 79/96 | 79/96 | 79/96 |
| BF16 + CalcRouter | 96/96 | 51/96 | 79/96 | 79/96 | 79/96 |

Desglose por tipo de problema (enteros finales correctos):

| Tipo | Base + herramienta | CalcRouter + herramienta |
|---|---:|---:|
| batches | 16/16 | 14/16 |
| billing | 15/16 | 16/16 |
| change | 16/16 | 16/16 |
| priority | 15/16 | 16/16 |
| stock | 1/16 | 2/16 |
| tally | 16/16 | 15/16 |

Replay post-hoc con fallback al modelo base (mismos 96 problemas):

| Pipeline | Solo calculadora | Fallback usado | Con fallback |
|---|---:|---:|---:|
| Planes base | 79 | 16 | 86 |
| Planes CalcRouter | 79 | 16 | 87 |

Perdida de entrenamiento:

| Epoca | NLL entrenamiento | NLL validacion |
|---|---:|---:|
| 0 | 0,00917 | 0,01094 |
| 1 | 0,00349 | 0,00446 |
| 2 | 0,00310 | 0,00394 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; el modelo base Qwen4-35B-A3B en BF16 requiere hardware de clase servidor.
- GPU recomendadas: el autor entreno y evaluo en una MetaX C550 de 64 GB con offload a CPU (256 GiB de RAM de host). Para el modelo base en BF16 se necesitan aceleradores de gama alta tipo A100/H100 o equivalentes con suficiente memoria.
- Cabe en GPU consumer: no de forma completa en BF16; el adaptador en si ocupa unos pocos megabytes (4.005.888 parametros FP32).
- Opciones de despliegue: PEFT sobre Transformers (`PeftModel.from_pretrained`), con extraccion de estados mediante vLLM-MetaX segun la model card. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa presupuesto de 128 tokens de generacion; el modelo base alcanzo el limite en 1 ejemplo y CalcRouter en 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CalcRouter (este) | LoRA de 4.005.888 parametros sobre Qwen4-35B-A3B | no disponible | Delegacion aritmetica a calculadora | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | Modelo generalista MoE | no disponible | Hugging Face |
| Qwen4-35B-A3B-CalcTrace-LoRA | LoRA sobre el mismo base | no disponible | Traza de calculo (experimento previo del mismo autor) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora el acierto final frente al modelo base asistido por la misma calculadora: ambos obtienen 79/96. La diferencia de 3 aciertos y 3 errores nuevos no es estadisticamente concluyente.
- El diseno experimental se realizo despues de observar los resultados de respuesta directa del modelo base sobre el mismo conjunto, lo que introduce sesgo de seleccion.
- Solo cubre seis tipos de operaciones enteras predefinidas y 96 ejemplos de validacion; no mide generalizacion a otros tipos de aritmetica.
- La evaluacion exacta penaliza llamadas equivalentes con argumentos permutados (por ejemplo, intercambiar cantidad y precio unitario), lo que puede infravalorar planes correctos.
- El fallback documentado se diseno tras observar los errores y su mejora de un ejemplo no demuestra una ventaja general del adaptador.
- El modelo solo esta entrenado y evaluado en chino.
- Riesgo de alucinacion en la seleccion de operador o en la copia de argumentos; el parser valida el formato pero no la semantica del enunciado.
- No se han probado generacion completa con Transformers, ajuste de atencion, transferencia a contexto largo ni cobertura amplia de regresion, segun el propio autor.
- Es una publicacion de comunidad sin proceso de revision; la licencia Apache 2.0 permite uso comercial, pero la calidad no esta garantizada para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-CalcRouter-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/gong0907/StructTrace-CalcPlan
- Adaptador previo CalcTrace: https://huggingface.co/gong0907/Qwen4-35B-A3B-CalcTrace-LoRA
- Coleccion del proyecto: https://huggingface.co/collections/gong0907/structtrace-qwen4-structured-output-6b1fd27671bfb89b0621f480
