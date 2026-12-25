# ExemplumLab/granite-4.1-3b-http-api-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-http-api-lora-v1` es un adaptador LoRA de ajuste supervisado (SFT) para la tarea concreta de construir y gestionar peticiones HTTP sobre el modelo base `ibm-granite/granite-4.1-3b`. Lo publica el usuario de Hugging Face ExemplumLab el 22 de diciembre de 2026, con licencia Apache-2.0, mediante PEFT y pesos en safetensors. El adaptador no es un modelo generalista: cubre un dominio acotado, la generacion de peticiones HTTP, la eleccion de autenticacion, el manejo de paginacion y redirecciones y la seleccion de acciones de recuperacion ante respuestas 4xx/5xx (por ejemplo, `fix_and_retry` tras un error de validacion 422).

El problema que resuelve es acotar el comportamiento del modelo base en un flujo tecnico de API, de modo que el prompt incluya el endpoint, el esquema y las reglas de recuperacion y el adaptador emita la accion esperada. Segun la model card, la evaluacion en el paquete de desarrollo `http-api` version `2027-01` pasa de 21/30 con el modelo base a 30/30 con el adaptador, con una latencia mediana (p50) que baja de 1068 ms a 781 ms. Es relevante ahora porque demuestra un patron de publicacion muy reproducible: adaptador pequeno (repositorio de 0,1 GB), receta y hashes de datos declarados, evidencias de evaluacion incluidas y perfil de servicio verificado con vLLM.

La arquitectura del adaptador es LoRA sobre un transformer de 3B parametros (base Granite 4.1), con un perfil de servicio bf16, 4096 tokens de contexto y una memoria medida de 8,17 GiB (10 GB recomendados). El repo no contiene pesos fusionados, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3B (modelo base; no se detalla el numero de parametros entrenables del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (perfil de servicio bf16-vllm) |
| Tipos de cuantizacion | bf16 (no se incluyen GGUF ni MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter/adapter_model.safetensors`) con PEFT; incluye `chat_template.jinja`, `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA SFT de alcance de tarea denominado `granite-4.1-3b-http-api-lora`, variante de `granite-4.1-3b`. Se entrega como archivos de adaptador PEFT (no fusionados), con la configuracion en `adapter/adapter_config.json` y los pesos en safetensors. La arquitectura subyacente es la del transformer Granite 4.1 de 3B, y el adaptador se aplica sobre el modelo base fijado a la revision `c0650403e44e78ec0262dab1c90914c65b196c4e`.

El entrenamiento sigue la receta `http-api-sft-lora-v2` (`tuning/optimization/http-api-sft-lora-v2/recipe.yaml`) con el paquete de datos `http-api-basics`: 450 ejemplos de entrenamiento y 150 de validacion, 60 pasos y tasa de aprendizaje 0,0001. La model card declara los SHA-256 de los conjuntos de entrenamiento y validacion. No se informa de RLHF, DPO ni de composicion detallada del dataset. Como innovacion practica destacable, la release incluye evidencias de evaluacion, un `manifest.json` con registro de revisión, base y checksums, y un archivo `SHA256SUMS` para verificar la integridad antes de cargar el adaptador. El perfil de servicio verificado usa vLLM 0.10.2 con parser de herramientas `hermes`.

## Capacidades

- Construccion de peticiones HTTP a partir de un endpoint y un esquema proporcionados en el prompt.
- Seleccion del esquema de autenticacion adecuado.
- Gestion de paginacion y de redirecciones.
- Seleccion de acciones de recuperacion ante respuestas 4xx/5xx, por ejemplo `fix_and_retry` tras un error de validacion 422.
- Generacion de texto orientada a tarea mediante el formato de chat y el tokenizador incluidos en `adapter/`.
- Interoperabilidad con el parser de herramientas `hermes` en el perfil de servicio con vLLM.
- Capacidades multilingues: no disponibles.
- Razonamiento multi-paso general, vision, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Cliente HTTP automatizado para integracion con APIs REST: el adaptador recibe el endpoint, el esquema y las reglas de recuperacion en el prompt y devuelve la peticion con cabeceras de autenticacion, metodo y cuerpo correctos. Es adecuado porque el entrenamiento se ha acotado precisamente a esa tarea.
- Bucle de recuperacion ante errores 4xx/5xx en pipelines de integracion: el modelo decide entre `fix_and_retry` y otras acciones segun el codigo de respuesta (por ejemplo, 422), lo que reduce la logica de reintento escrita a mano.
- Orquestacion de paginacion y redirecciones en tareas de ingestion de datos: con 4096 tokens de contexto, el modelo puede seguir las instrucciones de paginacion y redireccion del esquema dado.
- Asistente interno de documentacion de API: generando ejemplos de peticiones coherentes con un esquema fornecido, util para equipos que mantienen clientes SDK.
- Evaluacion de agentes de tool calling con parser `hermes`: el perfil verificado con vLLM 0.10.2 permite desplegar el adaptador como herramienta en un agente y medir latencia y tasa de acierto sobre tus propios esquemas.
- Pruebas de regresion de prompts en CI: la latencia mediana de 781 ms frente a 1068 ms del modelo base en el paquete de desarrollo permite ejecutar suites de validacion de generacion de peticiones con un presupuesto de tiempo acotado.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el paquete de desarrollo publico `http-api` version `2027-01`. Segun el autor, miden esta tarea concreta y no la calidad general del modelo. La evidencia sellada (sealed) es solo de recuento y no se incluye en la release.

| Paquete | Version | Base | Adaptador | p50 base | p50 adaptador | Plataforma |
|---|---|---|---|---|---|---|
| `http-api` | `2027-01` | 21/30 | 30/30 | 1068 ms | 781 ms | verified |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM medida para el perfil `bf16-vllm`: 8,17 GiB; el autor recomienda 10 GB.
- Entorno de servicio verificado: vLLM 0.10.2 con cuantizacion bf16 y contexto de 4096 tokens.
- Cabe en GPU de consumo con al menos 10 GB de memoria en bf16 (por ejemplo, tarjetas de la clase RTX 3080/4070 o superiores en memoria); no se especifican modelos concretos de GPU en la informacion disponible.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base) y vLLM 0.10.2 con parser `hermes`. No se incluyen pesos fusionados, GGUF ni MLX, por lo que el despliegue con llama.cpp u Ollama requeriria fusionar el adaptador y convertir los pesos por cuenta del usuario.
- Latencia observada en el paquete `http-api`: p50 de 781 ms con el adaptador frente a 1068 ms con el modelo base. No se informa del throughput.
- Verificar la integridad con `sha256sum -c SHA256SUMS` en la raiz de la release antes de cargar el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en tarea HTTP API |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-http-api-lora-v1` | 3B (adaptador LoRA) | 4096 tokens | Apache-2.0 | Hugging Face, solo adaptador PEFT | 30/30 en `http-api` `2027-01` (p50 781 ms) |
| `ibm-granite/granite-4.1-3b` (base) | 3B | 4096 tokens en el perfil de servicio | Apache-2.0 | Hugging Face | 21/30 en el mismo paquete (p50 1068 ms) |
| Otros adaptadores LoRA de tarea sobre Granite 4.1 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre adaptadores comparables de la misma categoria en la busqueda realizada.

## Limitaciones y advertencias

- Adaptador de alcance de tarea: no es un modelo de chat general y su comportamiento fuera de la generacion de peticiones HTTP, eleccion de autenticacion, paginacion, redirecciones y recuperacion de errores no esta evaluado.
- La evaluacion se limita a un paquete de desarrollo publico (`http-api` `2027-01`); la evidencia sellada no se publica y solo se informa del recuento. Las puntuaciones no respaldan afirmaciones de capacidad general.
- Requiere el prompt con el endpoint, el esquema y las reglas de recuperacion; sin esa informacion el resultado puede degradarse.
- Solo se incluyen archivos de adaptador PEFT: no hay pesos fusionados, GGUF ni MLX, lo que limita el despliegue directo en runtimes basados en GGUF.
- No se informan sesgos conocidos, idiomas soportados ni riesgos de alucinacion de forma especifica; como cualquier modelo de 3B, debe validarse en produccion con los esquemas y el runtime propios.
- La licencia Apache-2.0 del adaptador no sustituye a la del modelo base, cuyas condiciones deben revisarse por separado.
- Es necesario verificar los checksums (`SHA256SUMS` y `manifest.json`) antes de cargar el adaptador, e impreciso: mantener fijada la revision del modelo base (`c0650403e44e78ec0262dab1c90914c65b196c4e`) para reproducir la evaluacion.
- Repositorio de reciente creacion (22 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-http-api-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio o demo) en la busqueda web disponible; los resultados devueltos tratan sobre aplicaciones de escaneo de documentos y no guardan relacion con el modelo.
