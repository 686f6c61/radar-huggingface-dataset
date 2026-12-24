# mohamedkhaledmk7/Flotilla-Qwen3.8-27B-W4A16

## Resumen

Flotilla-Qwen3.8-27B-W4A16 es una cuantizacion INT4 weight-only (W4A16, GPTQ con group size 128) del modelo Qwen/Qwen3.8-27B, publicada por el usuario mohamedkhaledmk7. No es un modelo nuevo ni un fine-tuning: los pesos originales de Qwen solo se han cuantizado, manteniendo la torre de vision y la cabeza `lm_head` en BF16. El repositorio incluye ademas un router de aproximadamente 33 millones de parametros (un encoder de texto congelado `BAAI/bge-small-en-v1.5` mas unos 29.000 pesos entrenados con reinforcement learning) que decide, para cada pregunta, como debe responder el modelo cuantizado.

La propuesta tecnica es relevante porque combina una reduccion de peso de aproximadamente el 65% respecto a BF16 (de unos 56 GB a 19 GB) con una capa de orquestacion que encadena rutas de razonamiento (respuesta directa, thinking completo, uso de herramientas, votacion, codigo forzado, comprobacion de reglas o autoverificacion) para mejorar la precision en tareas de matematicas y codigo sin reentrenar el modelo base. Segun la model card, el sistema completo alcanza un 97,5% en AIME 2026 frente al 79,2% del modelo INT4 sin router.

El modelo esta pensado para servirse con vLLM en una sola GPU (L40S de 48 GB o H100 de 80 GB) con una ventana de contexto de 131.072 tokens, lo que lo situa en el segmento de modelos de razonamiento de gran tamano desplegables en infraestructura de una unica tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con cuantizacion GPTQ W4A16; incluye torre de vision y cabeza de prediccion multi-token |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; el modelo base se denomina 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 weight-only (W4A16, GPTQ, group size 128); capas lineales en INT4, torre de vision y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos; el router tiene licencia no comercial |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |
| Tamano del repositorio | 19,4 GB (incluye torre de vision de 0,92 GB y cabeza de prediccion multi-token de 0,85 GB) |
| Libreria de inferencia | vLLM (imagen `vllm/vllm-openai:v0.32.0`) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de la familia Qwen3 con soporte multimodal (torre de vision) y una cabeza de prediccion multi-token. Sobre el se aplica una cuantizacion GPTQ weight-only de 4 bits con group size 128 (esquema W4A16), generada con `llm-compressor` y empaquetada en formato `compressed-tensors` para vLLM. Las capas lineales del modelo de lenguaje se almacenan en INT4, mientras que la torre de vision y la cabeza `lm_head` permanecen en BF16. No se ha realizado ningun fine-tuning sobre los pesos de Qwen.

El componente adicional es un router entrenado con reinforcement learning que opera en dos pasos: primero clasifica la pregunta y elige una de siete rutas (`fast`, `deep`, `tools`, `vote`, `forced_code`, `forced_rules`, `self_check`); despues observa el resultado de la ejecucion (veredicto del verificador, reintentos, tokens consumidos, si se corto por limite) y decide si conserva la respuesta o encadena una segunda ruta. Como maximo se ejecutan dos rutas por pregunta. El router se entreno con 1.450 preguntas offline y 2.500 preguntas en vivo procedentes de DeepScaleR (matematicas), APPS (codigo), ARC-Challenge y SciQ (ciencia) y RLVR-IFeval (instrucciones), con control de contaminacion mediante eliminacion de copias exactas y casi exactas (MinHash) de las preguntas de benchmark. El router se distribuye en `router/router.npz` y `router/router.json`, con menos de 1 MB, y su carga no ejecuta codigo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de thinking activable o desactivable segun la ruta elegida.
- Razonamiento matematico avanzado: la model card reporta 0,984 en MATH-500 y 97,5% en AIME 2026 con el sistema completo.
- Generacion de codigo: HumanEval 98,2% y HumanEval+ 94,5% con router; 95,7% y 93,3% sin router.
- Soporte de tool calling y function calling mediante los parsers `qwen3` y `qwen3_coder` de vLLM; la ruta `tools` permite invocar sympy, Python y comprobadores de restricciones.
- Capacidades de agente y razonamiento multi-paso: la ruta `forced_code` obliga a resolver escribiendo y ejecutando codigo, y `self_check` permite revisar y corregir la propia respuesta.
- Votacion por mayoria (ruta `vote`, cinco respuestas) y verificacion con comprobador de reglas (ruta `forced_rules`).
- Capacidades multimodales: la torre de vision se mantiene en BF16 y el modelo acepta entrada de imagen y video, aunque en L40S se recomienda desactivarlas para ahorrar memoria.
- Capacidad de prediccion multi-token (cabeza incluida en el repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos de cliente y documentacion de producto en una sola ventana; la ruta `fast` reduce latencia en consultas sencillas.
- Generacion de codigo en produccion: con tool calling nativo (parsers `qwen3_coder`) y la ruta `forced_code`, el modelo puede escribir, ejecutar y validar codigo dentro de pipelines de CI/CD o asistentes de IDE, con HumanEval de 98,2% en el sistema completo.
- Tutoria y resolucion de problemas matematicos: la combinacion de thinking completo, verificacion con reglas y votacion por mayoria ofrece precision cercana al 98% en MATH-500, adecuada para plataformas educativas que necesitan respuestas verificadas.
- Analisis de documentos cientificos con imagenes: la torre de vision en BF16 permite procesar figuras, tablas y graficos junto a texto largo, util en revision de literatura o extraccion de datos de articulos.
- Agentes autonomos con acceso a herramientas: la ruta `tools` habilita invocacion de Python y sympy, lo que permite construir agentes que resuelven tareas de calculo, validacion de restricciones o analisis de datos en varios pasos.
- Despliegue en infraestructura de una sola GPU: al ocupar 19 GB en INT4, el modelo cabe en una L40S de 48 GB o una H100 de 80 GB, lo que facilita servir un modelo de razonamiento de 27B en entornos con presupuesto de memoria limitado.
- Evaluacion y benchmarking interno: el router y las rutas configurables permiten comparar estrategias de inferencia (thinking, votacion, codigo forzado) sobre el mismo modelo base sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | W4A16 con router | W4A16 sin router | FP8 | BF16 |
|---|---|---|---|---|
| MATH-500 (n=500) | 0,984 | No disponible | 0,984 | 0,978 |
| AIME 2026 (n=120) | 97,5% | 79,2% | No disponible | No disponible |
| GPQA-Diamond (n=198) | 77,8% | 80,8% | No disponible | No disponible |
| HumanEval | 98,2% | 95,7% | No disponible | No disponible |
| HumanEval+ | 94,5% | 93,3% | No disponible | No disponible |

Rendimiento de inferencia: 593 tokens/s agregados en L40S con 32 usuarios concurrentes a traves del sistema completo. La decodificacion especulativa estaba desactivada en todas las mediciones. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB de pesos en INT4; con cache KV para 131.072 tokens se recomienda L40S de 48 GB (con 24 GB reservados para cache KV) o H100 de 80 GB.
- GPU recomendadas: NVIDIA L40S (48 GB) y H100 (80 GB) segun la model card. En L40S se recomienda desactivar imagen y video para ahorrar memoria.
- Cabe en GPU de consumo: no disponible; el modelo no esta pensado para tarjetas consumer de 24 GB por el contexto de 131.072 tokens, aunque los pesos en si ocupan 19 GB.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:v0.32.0`) con los parsers `qwen3` y `qwen3_coder`; el router se sirve como servicio FastAPI/uvicorn en el puerto 8000 delante del servidor vLLM en el puerto 8001. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 593 tokens/s agregados en L40S con 32 usuarios a traves del sistema completo; no se proporcionan datos de latencia por peticion.
- Reconstruccion de pesos: 30 minutos y 57 GB de VRAM en una H100 mediante `python -m flotilla.core.quantize --model Qwen/Qwen3.8-27B --scheme w4a16_gptq`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flotilla-Qwen3.8-27B-W4A16 | 27B (no verificado) | 131.072 | INT4 W4A16 + router | Apache 2.0 (router no comercial) | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 27B | 131.072 | BF16 (56 GB) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B FP8 | 27B | 131.072 | FP8 | Apache 2.0 | No disponible en la informacion |

La comparativa se limita al propio modelo base en BF16 y FP8, ya que la informacion proporcionada no incluye otros modelos de la misma categoria. Frente a BF16, la version W4A16 reduce el tamano de 56 GB a 19 GB (aproximadamente un 65%) con una precision en MATH-500 de 0,984 frente a 0,978. Frente a FP8, la precision en MATH-500 es identica (0,984), aunque no se dispone de datos de tamano ni de rendimiento de la variante FP8.

## Limitaciones y advertencias

- El router tiene licencia no comercial, a diferencia de los pesos, que son Apache 2.0; cualquier uso comercial del sistema completo debe revisar esta restriccion.
- Algunas rutas ejecutan codigo escrito por el modelo (`forced_code`, `tools`); la model card advierte de ejecutar el servicio del router en un contenedor aislado sin secretos.
- Riesgo de alucinacion: no se proporcionan datos especificos, pero al ser un modelo de razonamiento sin fine-tuning adicional, persiste el riesgo habitual en tareas abiertas.
- La cuantizacion INT4 puede degradar tareas distintas de las evaluadas (matematicas y codigo); no se reportan resultados en otros dominios.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- El control de contaminacion del router no incluyo AIME 2026, aunque la fuente de matematicas (DeepScaleR) es anterior a esa competicion.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo a partir de el.
- En L40S es necesario desactivar las entradas de imagen y video para ajustar la memoria, lo que limita las capacidades multimodales en esa GPU.
- El modelo requiere vLLM con soporte de `compressed-tensors` y de los parsers `qwen3`/`qwen3_coder`; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohamedkhaledmk7/Flotilla-Qwen3.8-27B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del router y servicio: https://github.com/MohamedKhalidmk/Flotilla
- Documentacion de la API del servicio: https://github.com/MohamedKhalidmk/Flotilla/tree/main/service
- Encoder de texto del router: https://huggingface.co/BAAI/bge-small-en-v1.5
