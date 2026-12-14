# Chewon/qwen3-4b-toolcheck-lora

## Resumen

qwen3-4b-toolcheck-lora es un adaptador LoRA desarrollado por Chewon sobre el modelo Qwen/Qwen3-4B-Instruct-2507. Su funcion no es generar llamadas a herramientas, sino evaluarlas: recibe una peticion del usuario, una llamada a funcion propuesta y una pregunta de verificacion, y responde con una unica letra que clasifica la llamada en cuatro categorias (correcta, funcion equivocada, argumento equivocado o llamada innecesaria). El adaptador convierte la probabilidad de la letra A en una puntuacion de confianza que permite decidir si ejecutar la llamada o pedir aclaracion al usuario.

El modelo se creo para la competicion White Circle Halo (pista ft-hf) y se entreno con Halo 1.3.1. Este repositorio contiene el primero de dos adaptadores; el enviado a la competicion es Chewon/qwen3-4b-toolcheck-robot-lora, que anade filas de robotica. El interes tecnico reside en que la verificacion cuesta una sola pasada sobre el prompt sin generar tokens, lo que lo hace adecuado como filtro de seguridad de bajo coste en pipelines de function calling.

El adaptador mantiene el rendimiento general del modelo base (MMLU 72,4% frente a 71,4%) mientras mejora de forma sustancial la calibracion de la confianza en llamadas a herramientas (AUROC de 0,713 a 0,904). El repositorio ocupa 0,1 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles (evaluado principalmente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La innovacion no esta en la arquitectura del modelo base sino en la tarea: el adaptador aprende a emitir una letra de veredicto (A, B, C o D) y la probabilidad de A normalizada sobre las cuatro letras se usa como confianza. La lectura requiere una unica pasada sobre el prompt y ningun token generado, lo que reduce la latencia frente a esquemas de verificacion generativa.

Los datos de entrenamiento provienen de Chewon/toolcheck-train, con 8.000 filas (2% reservado para comprobacion de perdida) extraidas de ToolACE, Hermes function calling v1 y Glaive function calling v2, todos Apache-2.0. De ellas, 6.000 son filas de veredicto (peticion, llamada propuesta, pregunta de verificacion y una letra) y 2.000 son filas de llamada simple. La receta consistio en una epoca, 490 pasos, semilla 42 y perdida calculada solo en el ultimo turno del asistente, ejecutada en una NVIDIA A40 de 48 GB durante 63 minutos. El adaptador espera herramientas y llamadas escritas como texto con el formato `[function(argument=value)]`, no en el formato nativo de herramientas del modelo.

## Capacidades

- Clasificacion de llamadas a herramientas en cuatro clases: A (correcta), B (funcion equivocada), C (argumento equivocado), D (no deberia llamarse ninguna funcion).
- Estimacion de confianza calibrada mediante la probabilidad normalizada de la letra A, util para decidir entre ejecutar o pedir aclaracion.
- Verificacion de bajo coste: una pasada sobre el prompt y cero tokens generados.
- Soporte de function calling heredado del modelo base Qwen3-4B-Instruct-2507.
- Capacidades generales de texto y razonamiento del modelo base, preservadas segun los resultados de MMLU.
- Capacidades multilingues: no disponibles de forma especifica; la evaluacion se realizo mayoritariamente en ingles.

## Casos de uso

- Filtro de seguridad en pipelines de function calling: antes de ejecutar una llamada generada por un LLM, el adaptador la puntua y el sistema solo la ejecuta si la confianza supera un umbral, reduciendo llamadas erroneas en produccion.
- Enrutamiento con escalado a humano: cuando la confianza es baja, el sistema pide aclaracion al usuario en lugar de invocar una herramienta, lo que encaja en asistentes conversacionales con acciones irreversibles.
- Agentes con multiples herramientas: dado un conjunto de funciones disponibles, el adaptador detecta si se ha seleccionado la funcion equivocada (clase B) antes de que el agente ejecute la accion.
- Validacion de argumentos en integraciones de API: la clase C permite detectar que la funcion es correcta pero un argumento es incorrecto, habilitando reintentos dirigidos solo al campo afectado.
- Deteccion de llamadas innecesarias: la clase D identifica peticiones que deberian resolverse con texto sin invocar ninguna herramienta, evitando costes y efectos secundarios.
- Monitorizacion y telemetria de calidad: registrar la distribucion de veredictos y confianzas permite auditar la fiabilidad de un sistema de agentes a lo largo del tiempo.
- Evaluacion offline de modelos de function calling: el adaptador sirve como juez automatico de las llamadas propuestas por otros modelos durante pruebas de regresion.

## Benchmarks y rendimiento

Resultados sobre el split fijo de BFCL v4 (categorias de llamada unica), con 1.118 llamadas puntuadas, comparando el modelo base con el adaptador:

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| AUROC de la confianza (correctas frente a incorrectas) | 0,713 | 0,904 |
| Error de calibracion esperado (15 bins) | 0,236 | 0,138 |
| Llamadas erroneas entre el 80% mas confiable | 19,7% | 13,3% |
| Comportamiento correcto con llamadas propias, 1.542 items | 77,6% | 84,8% |
| MMLU, 500 preguntas | 71,4% | 72,4% |

La diferencia pareada de AUROC es +0,19 con intervalo bootstrap del 95% de [0,16, 0,22]. En tres conjuntos generados de material BFCL reservado (semillas 0, 1 y 2) el AUROC pasa de 0,74-0,77 a 0,91-0,93. Controles: un adaptador entrenado con un cuarto de las filas alcanza AUROC 0,866, y el mismo cuarto con las letras de veredicto barajadas alcanza 0,478.

## Requisitos de hardware

- VRAM estimada: el adaptador anade una carga minima (0,1 GB); el requisito real lo marca el modelo base Qwen3-4B-Instruct-2507.
- El modelo base de 4.000 millones de parametros cabe en GPU de consumo: en fp16 requiere aproximadamente 8 GB y en cuantizacion de 4 bits alrededor de 3-4 GB, por lo que es viable en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares.
- GPU profesionales: A40, A100 y H100 soportan el modelo con holgura; el entrenamiento del adaptador se realizo en una A40 de 48 GB durante 63 minutos.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con la libreria peft; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, aunque la fusion del adaptador en el modelo base es necesaria para algunos backends.
- Latencia y throughput: no disponibles de forma numerica; la verificacion consume una pasada sobre el prompt y ningun token generado, lo que la hace mas barata que esquemas de verificacion generativa.

## Comparativa con modelos similares

No se dispone de comparaciones directas con alternativas en la informacion proporcionada. El trabajo previo mas cercano citado por el autor es Vijayvargiya y Lokesh, arXiv 2608.10430, que entrena un LoRA para etiquetar su propia llamada a herramienta, pero no se ejecuto una comparacion directa con el.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-toolcheck-lora | Adaptador sobre 4B | no disponible | Verificacion de llamadas con confianza calibrada | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Generacion y function calling | Apache-2.0 | Hugging Face |
| Vijayvargiya y Lokesh (arXiv 2608.10430) | no disponible | no disponible | Etiquetado de la propia llamada | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son automaticas: una llamada se considera correcta si coincide con la llamada de referencia del benchmark, lo que puede introducir ruido en casos ambiguos.
- Con el 80% de llamadas mas confiables ejecutadas, un 13,3% siguen siendo erroneas; es un filtro, no una garantia.
- Evaluado en un unico modelo, con peticiones mayoritariamente en ingles y de llamada unica; las llamadas multi-turno y paralelas no se probaron.
- La mejora no se transfirio a instrucciones de robotica de otro dominio (IntroPlan): dos hipotesis preregistradas no se confirmaron.
- El adaptador espera un formato de texto especifico (`[function(argument=value)]`) y no el formato nativo de herramientas del modelo, lo que exige adaptar el pipeline.
- Riesgo de alucinacion y sesgos del modelo base no cuantificados en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no documenta restricciones adicionales ni garantias para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chewon/qwen3-4b-toolcheck-lora
- Adaptador enviado a la competicion: https://huggingface.co/Chewon/qwen3-4b-toolcheck-robot-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Chewon/toolcheck-train
- Dataset de evaluacion: https://huggingface.co/datasets/Chewon/toolcheck-bfcl-eval
- Trabajo previo citado: Vijayvargiya y Lokesh, arXiv 2608.10430 (https://arxiv.org/abs/2608.10430)
