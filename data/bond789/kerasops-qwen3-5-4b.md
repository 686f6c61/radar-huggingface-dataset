# Bond789/kerasops-qwen3.5-4b

## Resumen

kerasops-qwen3.5-4b es un modelo de generacion de codigo especializado, desarrollado por Bond789, que consiste en un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B fusionado en los pesos base. Su proposito concreto es escribir el helper privado de respaldo (`def _<op>(...)`) para operaciones de Keras 3 que un backend nuevo no implementa de forma nativa, construido unicamente a partir de otras operaciones de Keras. Resuelve un problema muy especifico del ecosistema Keras: la issue keras-team/keras#24167 sobre fallbacks agnosticos de backend.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y un tamano de repositorio de 8,4 GB. Se distribuye en formato safetensors con pesos fusionados, por lo que se carga sin necesidad de PEFT. La licencia es Apache 2.0 y el unico idioma declarado es ingles. El entrenamiento se realizo con Adaption AutoScientist sobre el dataset Bond789/kerasops-backend-agnostic-ops.

Su relevancia radica en que aborda una tarea de ingenieria muy concreta (escritura de operaciones de bajo nivel para backends de Keras) con una evaluacion inusualmente rigurosa: las respuestas se insertan en el codigo de Keras y se validan con la propia suite de tests de Keras sobre cuatro backends (numpy, jax, mlx y openvino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en bfloat16, fusionados en float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros con arquitectura qwen3_5_text. Sobre esa base se entreno un adaptador LoRA (run 3) mediante Adaption AutoScientist, que posteriormente se fusiono en los pesos base en precision float32 y se guardo en bfloat16. El adaptador original esta disponible por separado en Bond789/kerasops-qwen3.5-4b-lora.

El dataset de entrenamiento es Bond789/kerasops-backend-agnostic-ops, orientado a la generacion de fallbacks de operaciones de Keras 3 agnosticos de backend. El autor documenta que la fusion de pesos se verifico comparando las predicciones del modelo fusionado con las del adaptador sobre 284 tareas y 74.794 tokens de respuesta: la prediccion top coincide en el 99,96% de las posiciones y en 260 de las 284 respuestas completas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python especializado en operaciones de Keras 3 agnosticas de backend.
- Escritura de helpers privados de respaldo (`def _<op>(...)`) construidos solo con otras operaciones de Keras.
- Razonamiento sobre contratos de operaciones: tipos de datos, formas (shapes), valores y comportamiento en distintos backends.
- Soporte de conversacion mediante plantilla de chat (chat template).
- Modo de razonamiento controlable: el autor recomienda `enable_thinking=False` para la tarea objetivo (etiquetas think de Qwen).
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso

- Implementacion de fallbacks para backends nuevos de Keras: un desarrollador que este construyendo un backend (por ejemplo, para un acelerador propio) puede pedir al modelo el helper `def _<op>(...)` de una operacion no implementada nativamente, y el resultado se puede insertar directamente en el codigo de Keras y validar con su suite de tests.
- Contribucion upstream a Keras: el modelo puede generar candidatos de fallback para las operaciones que Keras aun no cubre (el autor menciona 32 operaciones sin fallback en el momento del entrenamiento), que luego se revisan y se envian como pull requests.
- Automatizacion de pruebas de compatibilidad entre backends: generar implementaciones de referencia y ejecutarlas contra numpy, jax, mlx y openvino para detectar discrepancias de contrato, dtypes o gradientes.
- Generacion de codigo de bajo nivel para operaciones matematicas: el modelo produce implementaciones de funciones como `arccosh` o `sinc` a partir de operaciones primitivas, util en entornos donde no se puede depender de una implementacion nativa.
- Docencia y formacion en desarrollo de backends: usar el modelo como asistente para explicar y generar el patron de fallback agnostico de backend en Keras 3.
- Integracion en pipelines de CI: ejecutar el modelo sobre una lista de operaciones pendientes y verificar automaticamente con la suite de Keras que los candidatos generados pasan todos los tests en los cuatro backends.
- Evaluacion de modelos de codigo en tareas verificables: el modelo y su metodologia de grading (tests propios de Keras, sin juez ni clave de respuestas) sirven como referencia para disenar benchmarks de generacion de codigo con verificacion ejecutable.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo (no verificados de forma independiente). Todas las metricas se midieron con el adaptador LoRA, no con los pesos fusionados.

| Tarea / dataset | Metrica | Valor | Base Qwen3.5-4B |
|---|---|---|---|
| Keras 3 backend-agnostic op fallbacks (held-out synthetic ops), split heldout_v2, 103 ops, 5 checks en numpy, jax, mlx y openvino | pass@1 greedy (%) | 88,3 | 7,8 |
| Keras 3 backend-agnostic op fallbacks (real Keras ops), split eval_v2, 53 ops evaluadas con los tests propios de Keras en numpy, jax, mlx y openvino | pass@1 estricto greedy (%) | 18,9 | 1,9 |
| Keras 3 backend-agnostic op fallbacks (real Keras ops), split eval_v2 | verified@8 (%) | 24,5 | no disponible |

El autor reporta ademas, en la model card, que sobre las 53 operaciones reales de Keras el modelo base pasa 1 y el ajustado pasa 10 (p = 0,004); sobre las 32 operaciones para las que Keras aun no tiene fallback, el base pasa 0 y el ajustado 5 (p = 0,06). De las 10 operaciones superadas, 8 son genuinas y 6 pasan tambien el verificador propio del autor. En una prueba fresca pre-registrada con 9 operaciones que Keras incorporo despues del congelado, tanto el modelo ajustado como su base pasan 1, ambos solo llamando a la operacion existente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 4,2 mil millones de parametros en bfloat16, los pesos ocupan aproximadamente 8,4 GB; en cuantizacion de 8 bits rondarian los 4,2 GB y en 4 bits unos 2,1 GB, pero el autor no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"`, lo que permite repartir el modelo entre GPU y CPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas en bfloat16, y en tarjetas de 8 GB con cuantizacion, aunque no hay datos oficiales del autor.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`). No se documentan vLLM, llama.cpp, Ollama ni TGI. El modelo esta marcado como compatible con endpoints.
- Latencia y throughput: no disponible.
- Configuracion de inferencia recomendada por el autor: plantilla de chat, `enable_thinking=False`, decodificacion greedy y `max_new_tokens=1536`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasops-qwen3.5-4b | 4,2 B | no disponible | 18,9% pass@1 estricto en 53 ops reales; 88,3% en 103 ops sinteticas | Apache 2.0 | Hugging Face y Kaggle |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 1,9% pass@1 estricto en 53 ops reales; 7,8% en 103 ops sinteticas | no disponible | Hugging Face |
| Tier 27B del mismo autor (mencionado en la model card) | no disponible | no disponible | 18 de 53 ops reales; 98 en ops sinteticas | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de proposito general en esta tarea especifica de generacion de fallbacks de Keras.

## Limitaciones y advertencias

- El rendimiento en operaciones reales de Keras es bajo en terminos absolutos: 18,9% de pass@1 estricto y 24,5% de verified@8 sobre 53 operaciones.
- El autor reconoce que, en operaciones reales, buena parte de la mejora se explica por el arreglo de rutas de funcion: los modelos base con las rutas corregidas a mano se acercan mucho (27B: 17 frente a 18; 4B: 5 frente a 10, p = 0,18). El ajuste ensena sobre todo el formato y el contrato de Keras.
- En la prueba fresca pre-registrada con 9 operaciones nuevas no se observo mejora para el modelo de 4B.
- Los resultados estan declarados por el autor y marcados como no verificados; todas las metricas se midieron con el adaptador LoRA, no con los pesos fusionados.
- El verificador del autor detecta errores que los tests de Keras no capturan (por ejemplo, un `arccosh` que usa log2 y aun asi pasa los 14 tests de Keras), lo que indica que la suite de tests de Keras no es suficiente como unica garantia de correccion.
- El modelo esta orientado a una unica tarea muy especializada; no se documentan capacidades generales de conversacion, razonamiento o tool calling.
- Idioma limitado a ingles.
- Riesgo de alucinacion de APIs o contratos de operaciones de Keras no presentes en los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que no se detallan en la informacion disponible.
- El modelo no esta pensado para produccion general; su uso natural es la generacion de candidatos que deben validarse con la suite de tests de Keras antes de integrarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bond789/kerasops-qwen3.5-4b
- Adaptador LoRA: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Dataset: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version en Kaggle: https://www.kaggle.com/models/dhirajmatam/kerasops-qwen3.5-4b
- Documentacion de Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/running-autoscientist/
- Issue de Keras sobre fallbacks agnosticos de backend: https://github.com/keras-team/keras/issues/24167
- Pull request de Keras relacionado: https://github.com/keras-team/keras/pull/24655
