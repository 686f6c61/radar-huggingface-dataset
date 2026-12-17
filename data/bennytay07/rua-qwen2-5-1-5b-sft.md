# bennytay07/rua-qwen2.5-1.5b-sft

## Resumen

rua-qwen2.5-1.5b-sft es un ajuste fino supervisado (SFT) de Qwen/Qwen2.5-1.5B-Instruct desarrollado por bennytay07, orientado a controlar un brazo robotico SO-101 mediante llamadas a herramientas (tool calling). El modelo recibe la escena como texto (posiciones de objetos en centimetros) y emite llamadas a tres herramientas: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`. No procesa imagenes, por lo que requiere un paso de percepcion externo que traduzca la escena a coordenadas.

Con 1.543.714.304 parametros, el modelo esta pensado para ejecutarse en local en hardware de consumo, lo que lo hace relevante para experimentacion en robotica sin depender de APIs en la nube. El ajuste se realizo unicamente con SFT (sin RL) sobre 1.600 episodios de SO-101 y 2.000 episodios de LIBERO-Spatial y LIBERO-Object, partiendo de un modelo base que resolvia 4 de 90 episodios de alcanzar, levantar y colocar antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion via vLLM/transformers) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only del modelo base Qwen/Qwen2.5-1.5B-Instruct. El ajuste consistio en una epoca de SFT (103 pasos, tamano de lote 32, tasa de aprendizaje 1e-5) sobre demostraciones expertas generadas por script: 1.600 episodios de SO-101 y 2.000 episodios de LIBERO-Spatial y LIBERO-Object. El entrenamiento se realizo con verl sobre una unica A100. La configuracion completa esta en `run_meta.json` del repositorio.

No se aplico RL ni RLHF/DPO: el autor indica explicitamente que es SFT puro. El modelo fue entrenado con un system prompt y definiciones de herramientas concretas (disponibles en `prompts.py` del repositorio de codigo), por lo que el uso correcto exige replicar ese formato de prompt y las definiciones de herramientas para obtener el comportamiento esperado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling restringido a tres herramientas de robotica: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`.
- Razonamiento multi-paso para planificar secuencias de movimiento a partir de posiciones de objetos dadas en texto.
- Control de brazo robotico SO-101 en simulacion (alcanzar, levantar, colocar) y en tareas LIBERO-Spatial y LIBERO-Object.
- No tiene capacidad de vision: la percepcion debe suministrarse externamente como texto con coordenadas en centimetros.
- No se documentan capacidades de codigo general, matematicas avanzadas ni audio en la model card.

## Casos de uso

- Control de brazo robotico SO-101 en simulacion: el modelo recibe las posiciones de los objetos en centimetros y emite llamadas `move_to`, `open_gripper` y `close_gripper` para ejecutar tareas de alcanzar, levantar y colocar. Es adecuado porque fue entrenado especificamente sobre 1.600 episodios de estas tareas.
- Evaluacion de politicas en benchmarks LIBERO: se puede usar como politica de alto nivel en LIBERO-Spatial y LIBERO-Object, donde obtiene 81,4% y 98,6% de exito respectivamente, con decodificacion greedy y posiciones exactas.
- Prototipado local de agentes roboticos en hardware de consumo: con 1,5B de parametros cabe en una GPU de portatil (0,47 s por turno medidos en una RTX 5070 con vLLM), lo que permite iterar sin coste de API.
- Integracion en pipelines de percepcion + planificacion: el modelo actua como capa de planificacion que consume la salida de un modulo de vision (deteccion y estimacion de pose) y produce comandos de movimiento.
- Investigacion sobre SFT para tool calling en robotica: el repositorio incluye el arnes de evaluacion (`rua/`) y la configuracion de entrenamiento, lo que facilita reproducir o extender el ajuste con nuevos datos.
- Educacion y demos de agentes con function calling: el modelo sirve para ilustrar el ciclo percepcion-texto-herramienta-accion en entornos simulados sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

Todos los resultados son en simulacion, con decodificacion greedy y posiciones exactas de objetos dadas como texto.

| Tarea | Exito |
|---|---|
| SO-101 reach | 100/100 |
| SO-101 lift | 97/100 |
| SO-101 place | 97/100 |
| SO-101 place con bloques distractores | 48/50 |
| LIBERO-Spatial | 407/500 (81,4%) |
| LIBERO-Object | 493/500 (98,6%) |
| LIBERO-PRO Position, Spatial | 127/500 (25,4%) |
| LIBERO-PRO Position, Object | 443/500 (88,6%) |

- Antes del ajuste, el modelo base resolvio 4 de 90 episodios de reach, lift y place.
- Tiempo por turno: 0,47 s de mediana en una GPU de portatil RTX 5070, una peticion a la vez, en las tareas SO-101 con vLLM.
- Las tareas SO-101 y LIBERO-Spatial/Object son las usadas en entrenamiento (con layouts iniciales distintos); LIBERO-PRO Position intercambia posiciones de objetos y no estaba en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,5B de parametros en fp16 rondaria los 3-4 GB de pesos, y menos con cuantizacion de 8 o 4 bits.
- GPU recomendadas: el autor reporta mediciones en una RTX 5070 de portatil (0,47 s por turno con vLLM). El entrenamiento se hizo en una A100.
- Cabe en GPU de consumo: si, por el tamano de 1,5B parametros; el propio autor lo ejecuta en una GPU de portatil.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve bennytay07/rua-qwen2.5-1.5b-sft --max-model-len 8192 --enable-auto-tool-choice --tool-call-parser hermes`), transformers y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: 0,47 s de mediana por turno en RTX 5070 con vLLM, una peticion concurrente. No se reportan datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rua-qwen2.5-1.5b-sft | 1,5B | No disponible (ejemplo con 8192) | SFT para tool calling robotico (SO-101, LIBERO) | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Instrucciones generales, tool calling generico | Apache 2.0 | Hugging Face |
| Modelos LIBERO especificos | No disponible | No disponible | Politicas de robotica en benchmarks LIBERO | No disponible | No disponible |

El modelo base Qwen2.5-1.5B-Instruct resolvio 4 de 90 episodios de reach, lift y place frente a los resultados del ajuste (100/100, 97/100 y 97/100), lo que cuantifica la ganancia del SFT en las tareas objetivo. No se dispone de datos comparativos con otros modelos de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Menor fiabilidad cuando los objetos no estan donde aparecian en entrenamiento: LIBERO-PRO Position, Spatial cae al 25,4% frente al 81,4% de LIBERO-Spatial.
- No tiene capa de seguridad: en hardware real deben aplicarse limites de espacio de trabajo y velocidad, y mantener una persona junto al boton de parada.
- No procesa imagenes; depende de un paso de percepcion externo que entregue posiciones exactas en centimetros.
- Entrenado solo con SFT, sin RL; no se reportan mecanismos de alineacion adicionales.
- Idioma limitado a ingles segun la etiqueta `language: en`.
- Requiere usar el system prompt y las definiciones de herramientas exactas del entrenamiento (`prompts.py`); desviarse de ese formato puede degradar el comportamiento.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial con las obligaciones de la licencia.
- Modelo con muy pocas descargas (2) y sin likes; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bennytay07/rua-qwen2.5-1.5b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Coleccion rua_local_llms: https://huggingface.co/collections/bennytay07/rua-local-llms-6b23e0dbb0b5b510fa301d52
- Repositorio de codigo: https://github.com/bennytay/rua_local_llms
- Prompts y definiciones de herramientas: https://github.com/bennytay/rua_local_llms/blob/main/code/rl_training_so101/src/so101_rl/prompts.py
- Arnes de evaluacion: https://github.com/bennytay/rua_local_llms/tree/main/rua
- Logs de evaluacion (rama sft-5070): https://github.com/bennytay/rua_local_llms/tree/evals/sft-5070/results
