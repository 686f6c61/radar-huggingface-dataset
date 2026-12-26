# awpbash/Inkling-2-Mini-OpenFrontier-qlora

## Resumen

Inkling-2-Mini-OpenFrontier-qlora es un adaptador LoRA/QLoRA de rango 8 publicado por el usuario awpbash sobre el checkpoint base `unsloth/Inkling-2-Mini`. El adaptador se entrena con supervisión (SFT) sobre una selección de 472 ejemplos de codigo verificados y 16 de desarrollo extraidos del dataset `aimar00/OpenFrontier-10K`, con el objetivo de mejorar la capacidad del modelo base para resolver tareas de reparacion de repositorios en un entorno de agente.

El autor lo presenta como una alternativa mas economica en memoria que un LoRA nativo: entrenando con el backbone cuantizado a 4 bits mediante bitsandbytes y autocast BF16, el pico de asignacion de GPU baja a 24,90 GiB frente a los 28,64 GiB del LoRA nativo, con un entrenamiento completo de 118 actualizaciones en 17 minutos y 16 segundos sobre una RTX 5090 de 32 GB. El adaptador se exporta ademas en el esquema de nombres nativo de vLLM para servirlo junto al checkpoint congelado.

La relevancia practica esta en el resultado medido por el propio autor: en un subconjunto local de 50 incidencias de SWE-bench Verified, el adaptador resuelve 12 frente a las 6 del modelo base, aunque empeora en el subconjunto de 20 tareas de Terminal-Bench 2.0 (1 frente a 5). El repositorio no tiene descargas ni likes y no publica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA de rango 8) sobre backbone MoE cuantizado de Inkling-2-Mini; se aplica a las proyecciones query, key, value y output de 24 capas |
| Parametros totales | 3.342.336 parametros entrenables en el adaptador (el backbone base no se especifica en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits con bitsandbytes; exportacion del adaptador en BF16 para vLLM; cuantizacion del backbone base no detallada |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`); exportacion nativa BF16 para vLLM con 192 tensores renombrados |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Inkling-2-Mini`, un modelo base con expertos ya cuantizados. Durante el entrenamiento, el loader desquantiza los expertos y los recuantiza a 4 bits con bitsandbytes, manteniendo el backbone congelado y entrenando unicamente 3.342.336 parametros LoRA de rango 8 repartidos en las proyecciones query, key, value y output de 24 capas. El regimen de entrenamiento fue idéntico al del LoRA nativo en orden de entradas, tokens supervisados y tasas de aprendizaje, con 118 actualizaciones en total y un pico de 24,90 GiB de asignacion de GPU.

Los datos provienen de `aimar00/OpenFrontier-10K`: se seleccionaron 472 ejemplos de codigo verificados y 16 de desarrollo, conservando el razonamiento completo del profesor y las respuestas finales, enmascarando los prompts y verificando los ficheros de tokens reconstruidos con SHA-256. La perdida media de desarrollo baja de 0,82446 a 0,73525 nats por token supervisado, si bien el autor advierte de que la mayor parte de la brecha entre curvas ya existia antes de la primera actualizacion. La exportacion a vLLM convierte los 192 tensores PEFT a la nomenclatura nativa de Inkling y valida cada conversion a BF16; la comparativa se ejecuta contra el mismo checkpoint congelado con un adaptador cero para que el modelo base use la misma ruta de inferencia.

## Capacidades

- Generacion de codigo y edicion de codigo orientada a reparacion de repositorios (inspect, editar ficheros y ejecutar tests).
- Razonamiento en multiples pasos dentro de un flujo de agente con una unica tentativa por tarea en la evaluacion reportada.
- Produccion de parches de codigo: el agente genero un parche no vacio en 16 de las 50 incidencias frente a 10 del modelo base.
- Ajuste con datos de maestro que incluyen razonamiento completo y respuesta final, lo que favorece respuestas con traza razonada.
- Integracion con vLLM 0.36.0 mediante exportacion nativa BF16 y con Unsloth/PEFT para carga y reentrenamiento.
- Capacidad multilingue: solo ingles declarado.
- Tool calling y function calling: no se documenta de forma explicita, aunque el entorno de evaluacion ejecuta herramientas de inspeccion, edicion y test.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Reparacion automatica de incidencias en repositorios Python: el adaptador se evalua sobre Django y SymPy resolviendo issues a partir de un prompt de problema; es adecuado como punto de partida para pipelines de auto-reparacion con un agente que inspecciona ficheros y ejecuta tests.
- Agente de codigo con presupuesto de memoria reducido: al poder entrenarse con un pico de 24,90 GiB, permite iterar adaptadores en una GPU de 32 GB y desplegar despues el adaptador sobre el checkpoint base sin duplicar el backbone.
- Servicio de inferencia con vLLM: la exportacion BF16 con nomenclatura nativa y el adaptador cero para el modelo base facilitan comparar base y adaptador en la misma ruta de inferencia, util para despliegues con control de versiones de adaptadores.
- Generacion asistida de parches en CI: con un adaptador de rango 8 y 3,34 millones de parametros, es viable mantener varias versiones especializadas por tarea y servirlas bajo demanda desde el mismo checkpoint.
- Investigacion en tecnicas QLoRA sobre backbones MoE ya cuantizados: el repo documenta receta, log de entrenamiento, comprobaciones de adaptador y script de replay sin cargar pesos, lo que sirve como referencia reproducible.
- Evaluacion y regresion de agentes: el script `evaluation/replay.py` verifica los resultados guardados usando solo la libreria estandar de Python, util para auditoria de resultados en entornos sin GPU.
- Prototipado de herramientas de desarrollo en Python: el ejemplo de generacion ejecuta el modelo y devuelve una respuesta sin ejecutar codigo generado, adecuado para pruebas de integracion previas a produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor en subconjuntos locales de SWE-bench Verified (50 incidencias) y Terminal-Bench 2.0 (20 tareas), con una tentativa por tarea y el mismo checkpoint de inferencia e interfaz de herramientas:

| Modelo | Incidencias de repositorio resueltas | Tareas de terminal resueltas | Pico de asignacion en entrenamiento |
|---|---:|---:|---:|
| Base Inkling | 6/50 (12 %) | 5/20 (25 %) | — |
| QLoRA (este adaptador) | 12/50 (24 %) | 1/20 (5 %) | 24,90 GiB |
| LoRA nativo | 13/50 (26 %) | 3/20 (15 %) | 28,64 GiB |

Detalles adicionales: el agente produjo parche no vacio en 16 incidencias frente a 10 del base (cuatro parches fallaron el grader en ambos runs); QLoRA resolvio siete incidencias antes falladas y perdio una que el base resolvia; 34 intentos no modificaron el repositorio. Entre QLoRA y LoRA nativo solo difieren tres veredictos. La perdida media de desarrollo paso de 0,82446 a 0,73525 nats por token supervisado. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Entrenamiento: 24,90 GiB de pico de asignacion de GPU con QLoRA (4 bits en bitsandbytes y autocast BF16), sobre una unica RTX 5090 de 32 GB; 28,64 GiB para LoRA nativo.
- Inferencia: se sirve con vLLM 0.36.0 sobre el checkpoint base `unsloth/Inkling-2-Mini`; la VRAM de inferencia no esta cuantificada en la informacion disponible.
- GPU de consumo: la unica medicion aportada es la RTX 5090 de 32 GB durante el entrenamiento; no hay datos de inferencia en GPUs de consumo.
- Opciones de despliegue: vLLM (exportacion nativa BF16), Unsloth y PEFT para carga del adaptador, y script de generacion con dependencia de vLLM y soporte GPU nativo de Inkling. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponible. El entrenamiento completo (carga, validacion y guardado incluidos) tardo 17 minutos 16 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Incidencias SWE-bench (subset local) | Tareas Terminal-Bench (subset local) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base Inkling (`unsloth/Inkling-2-Mini`) | No disponible | No disponible | 6/50 | 5/20 | No disponible | Checkpoint publico en HF |
| QLoRA OpenFrontier (este adaptador) | 3,34 M entrenables | No disponible | 12/50 | 1/20 | No disponible | Repo HF sin descargas |
| LoRA nativo OpenFrontier (`awpbash/Inkling-2-Mini-OpenFrontier-native-lora`) | No disponible | No disponible | 13/50 | 3/20 | No disponible | Repo HF del mismo autor |

## Limitaciones y advertencias

- Muestra muy pequena y sesgada: 472 ejemplos de entrenamiento y evaluacion sobre solo Django y SymPy; el autor recomienda probar en repositorios nuevos antes de usar en produccion.
- Regresion severa en tareas de terminal: 1/20 frente a 5/20 del base; no conviene sustituir el base en flujos de linea de comandos sin medir.
- El adaptador se entrena con backbone cuantizado a 4 bits pero se sirve sobre el checkpoint original, lo que cambia la representacion congelada que percibe el adaptador; el rendimiento en produccion puede diferir del esperado.
- Solo ingles declarado; no hay evaluacion multilingue.
- Sin licencia publicada: riesgo legal para uso comercial o redistribucion. Debe verificarse la licencia del modelo base y del dataset antes de desplegar.
- Riesgo de alucinacion y de codigo incorrecto propio de modelos de codigo; el script de ejemplo no ejecuta codigo generado y recomienda revisar la salida y aislar el entorno de ejecucion.
- No se documentan longitudes de contexto ni limites de ventana; puede afectar al analisis de repositorios grandes.
- El repositorio tiene 0 descargas y 0 likes, con un unico autor sin validacion externa; los resultados no son reproducidos por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini/tree/78ac8edb76a2b7379a97067be7f1c4ac86d11c99
- Receta de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/recipe/README.md
- Evaluacion y resultados: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/evaluation/README.md
- LoRA nativo de comparacion: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Exportacion vLLM: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/tree/main/vllm
- Script de generacion: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/examples/generate.py
- Log de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/recipe/training.json
- Comprobacion del adaptador: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/recipe/check_adapter.py
