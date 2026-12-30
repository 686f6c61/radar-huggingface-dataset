# flintglass/Gemma-4-E4B-PrismAsync-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismAsync-GGUF` es la version cuantizada en GGUF (Q4_K_M, 4,94 GB) de un ajuste fino con LoRA PEFT sobre el modelo base `google/gemma-4-e4b-it`. El adaptador original, `flintglass/Gemma-4-E4B-PrismAsync` (Wave 62), esta especializado en programacion concurrente con `asyncio` en Python: generacion de codigo, gestion de cancelacion, timeouts, backpressure y control de tareas en segundo plano.

El modelo se entrena sobre el corpus sintetico `flintglass/PrismAsync-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` y verificado mediante ejecucion real sobre arneses de Python 3.10. El autor reporta una mejora de Pass@1 en pruebas de concurrencia de 8,20% a 37,40% respecto al modelo base identico, con una reduccion del 40,3% en tokens de salida medios. La relevancia practica es que un modelo de tamano efectivo 4B, ejecutable en hardware de consumo, alcanza resultados competitivos con modelos mucho mayores en una tarea de nicho verificada por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B, con adaptacion LoRA PEFT sobre el modelo base) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el autor describe el modelo como "4B Effective (Gemma 4 E4B)" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del adaptador LoRA en el repo hermano `flintglass/Gemma-4-E4B-PrismAsync`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante un adaptador LoRA PEFT (repo `flintglass/Gemma-4-E4B-PrismAsync`, Wave 62) entrenado exclusivamente sobre `flintglass/PrismAsync-Hard-Corpus`. Este corpus es sintetico, generado con `google/gemma-4-26b-a4b-it` (licencia Apache-2.0) y verificado dos veces mediante ejecucion real sobre arneses de `asyncio` en Python 3.10. La seleccion del checkpoint se realizo unicamente sobre validacion, con `best_epoch=2`.

El proceso de verificacion por ejecucion comprueba limites reales de concurrencia, propagacion de cancelacion, gestion de timeouts, backpressure y ausencia de tareas en segundo plano filtradas. Los benchmarks declarados por el autor son autocontenidos, en memoria, sin sockets externos, E/S de disco ni hilos del sistema operativo. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python especializado en `asyncio`: corrutinas, `gather`, cancelacion, timeouts y control de concurrencia.
- Razonamiento sobre problemas de concurrencia con verificacion por ejecucion.
- Capacidades conversacionales heredadas del modelo base `gemma-4-e4b-it`.
- Compatible con endpoints de la API de Hugging Face (`endpoints_compatible` en los tags).
- Ejecucion mediante `llama.cpp` y Ollama (formatos GGUF).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Generacion de codigo `asyncio` en produccion: el modelo produce implementaciones de corrutinas, semaforos y grupos de tareas verificadas contra pruebas de concurrencia, lo que reduce iteraciones de depuracion en servicios Python.
- Revision de codigo concurrente: puede analizar funciones `async` existentes para detectar tareas filtradas, cancelacion no propagada o timeouts ausentes, tarea en la que el autor reporta 37,4% de Pass@1 en pruebas ocultas frente al 8,2% del modelo base.
- Formacion y documentacion tecnica: genera ejemplos de backpressure y limitacion de concurrencia con codigo ejecutable y verificable.
- Integracion en pipelines de CI/CD: al ejecutarse con `llama.cpp` u Ollama en hardware modesto, puede desplegarse como servicio local de generacion de codigo para revisiones automatizadas de pull requests con codigo `async`.
- Prototipado rapido de servicios de red: util para generar esqueletos de servidores y clientes asincronos con manejo de timeouts y cancelacion.
- Asistente de desarrollo en entornos con recursos limitados: el archivo Q4_K_M de 4,94 GB cabe en GPUs de consumo, lo que permite ejecucion local sin depender de servicios en la nube.
- Generacion de pruebas unitarias para codigo concurrente: el modelo puede producir arneses de prueba que ejercitan cancelacion y limites de concurrencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en `hard_test` (`n=500`, base identico frente a modelo entrenado):

| Modelo | All-Async Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 51,20% | 98,0% | 70,6% | 51,2% | 898,2 |
| Qwen3.8-27B | 39,20% | 94,6% | 58,6% | 39,2% | 963,9 |
| `flintglass/Gemma-4-E4B-PrismAsync` (4B Effective) | 37,40% | 86,0% | 55,4% | 37,4% | 1014,7 |
| GPT-OSS-120B | 31,80% | 90,0% | 51,2% | 31,8% | 1414,3 |
| DeepSeek-V3.2 | 25,20% | 84,0% | 44,4% | 25,2% | 1370,7 |
| Qwen3.6-35B-A3B | 19,80% | 80,2% | 35,8% | 19,8% | 1312,2 |
| Identical Base (`google/gemma-4-e4b-it`) | 8,20% | 35,2% | 16,2% | 8,2% | 1700,3 |

Mejoras declaradas respecto al modelo base identico: All-Async Pass@1 de 8,20% a 37,40% (+29,20 puntos), Visible/Hidden de 16,2%/8,2% a 55,4%/37,4%, y reduccion del 40,3% en tokens de salida medios (de 1700,3 a 1014,7).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantizacion Q4_K_M (archivo de 4,94 GB) mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; el modelo es ejecutable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en tarjetas de 8 GB o superiores.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismAsync-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Async Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismAsync` | 7,46B totales (4B efectivos) | no disponible | 37,40% | Apache-2.0 | GGUF en Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 51,20% | no disponible | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 39,20% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 31,80% | no disponible | Hugging Face |

El modelo ajustado supera en la tarea especifica a GPT-OSS-120B y DeepSeek-V3.2 pese a su menor tamano, y queda por debajo de Gemma-4-31B-IT y Qwen3.8-27B. No se dispone de datos de contexto ni de otros benchmarks para una comparativa mas completa.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado exclusivamente a `asyncio` en Python; el rendimiento en otras tareas puede degradarse respecto al modelo base.
- Benchmarks sinteticos y autocontenidos: las pruebas se ejecutan en memoria, sin sockets externos, E/S de disco ni hilos del sistema operativo, por lo que pueden no reflejar escenarios de produccion reales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base `gemma-4-e4b-it`.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la verificacion por ejecucion reduce pero no elimina este riesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el corpus de entrenamiento es sintetico y generado con un modelo Apache-2.0.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el Hub, y fue creado y actualizado el mismo dia (30 de diciembre de 2026), por lo que carece de validacion independiente de la comunidad.
- Idiomas: no se documenta soporte multilingue especifico; el foco es codigo Python.
- Contexto: no se especifica la longitud de contexto en la informacion disponible; el ejemplo de arranque sugiere 8192 tokens.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismAsync-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAsync
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Modelo generador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
