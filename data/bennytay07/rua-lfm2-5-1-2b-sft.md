# bennytay07/rua-lfm2.5-1.2b-sft

## Resumen

rua-lfm2.5-1.2b-sft es un ajuste fino supervisado (SFT) de LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario bennytay07, orientado al control de un brazo robotico SO-101 mediante llamadas a herramientas (tool calling). El modelo recibe la escena como texto (posiciones de objetos en centimetros) y emite llamadas a tres funciones: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`. No procesa imagenes, por lo que requiere un modulo de percepcion externo que traduzca la escena a coordenadas.

Con 1.170.340.608 parametros, el modelo esta pensado para ejecutarse en local, incluso en GPU de consumo. La relevancia radica en demostrar que un modelo de 1.2B puede resolver tareas de manipulacion robotica en simulacion con un porcentaje alto de exito (100/100 en alcance SO-101, 98.6% en LIBERO-Object) tras una unica epoca de SFT sobre demostraciones generadas por script, sin refuerzo por aprendizaje (RL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2 de LiquidAI, modelo base LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (segun el comando de despliegue `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de LiquidAI a traves de su base LFM2.5-1.2B-Instruct, un transformer de 1.2B parametros. Sobre esa base se aplico una epoca de SFT (103 pasos, batch size 32, learning rate 1e-5) con demostraciones expertas generadas por script: 1.600 episodios de SO-101 y 2.000 episodios de LIBERO-Spatial y LIBERO-Object. El entrenamiento se realizo con la libreria verl sobre una unica GPU A100. No se empleo RL, solo supervisado.

La innovacion principal es el enfoque de control robotico puramente textual: el modelo no ve imagenes ni recibe observaciones multimodales, sino que trabaja con posiciones de objetos en centimetros proporcionadas como texto y responde con llamadas a herramientas. La configuracion completa de entrenamiento esta en `run_meta.json` del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: emite llamadas a `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`.
- Razonamiento multi-paso para secuenciar acciones de manipulacion robotica (alcanzar, levantar, colocar).
- Control de brazo robotico SO-101 en simulacion a partir de posiciones textuales.
- Resolucion de tareas de los benchmarks LIBERO-Spatial, LIBERO-Object y LIBERO-PRO Position.
- No dispone de vision: no procesa imagenes ni video.
- No dispone de modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Control de brazo robotico SO-101 en simulacion: el modelo genera secuencias de llamadas a herramientas para alcanzar, levantar y colocar objetos, con un 100% de exito en alcance y 97% en levantamiento y colocacion sobre 100 episodios.
- Automatizacion de pick-and-place en laboratorio: integrado con un modulo de percepcion que traduzca la escena a coordenadas, el modelo decide la secuencia de movimientos y apertura/cierre de pinza.
- Evaluacion de politicas de manipulacion en LIBERO: sirve como politica de referencia en tareas LIBERO-Spatial (74.6%) y LIBERO-Object (98.6%) para comparar metodos de control.
- Despliegue local en GPU de consumo: con 1.2B parametros y 0.20 s medianos por turno en una RTX 5070 laptop, es viable para prototipos de robotica en equipos modestos.
- Investigacion en SFT para robotica: el repositorio y los logs de evaluacion permiten reproducir el pipeline de entrenamiento y evaluacion como linea base.
- Integracion en pipelines de agentes con tool calling: el modelo puede usarse como componente de un agente que orqueste herramientas roboticas mediante el parser `lfm2` de vLLM.

## Benchmarks y rendimiento

Todos los resultados son en simulacion, con decodificacion greedy y posiciones exactas de objetos dadas como texto.

| Tarea | Exito |
|---|---|
| SO-101 reach | 100/100 |
| SO-101 lift | 97/100 |
| SO-101 place | 97/100 |
| SO-101 place con bloques distractores | 48/50 |
| LIBERO-Spatial | 373/500 (74.6%) |
| LIBERO-Object | 493/500 (98.6%) |
| LIBERO-PRO Position, Spatial | 143/500 (28.6%) |
| LIBERO-PRO Position, Object | 494/500 (98.8%) |

- Antes del ajuste fino, el modelo base resolvio 1 de 90 episodios de reach, lift y place.
- Tiempo por turno: 0.20 s de mediana en una RTX 5070 laptop, una peticion a la vez, en tareas SO-101 con vLLM.
- Las tareas SO-101 y LIBERO-Spatial/Object son las usadas en entrenamiento, con disposiciones iniciales distintas. LIBERO-PRO Position intercambia posiciones de objetos y no estaba en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.17B parametros en safetensors el peso completo ronda los 2.3-2.4 GB en fp16, por lo que cabe en GPU de consumo de 8 GB o mas en precision completa.
- GPU recomendadas: RTX 5070 laptop (medicion reportada de 0.20 s por turno), A100 (usada para entrenamiento). No se reportan mediciones en otras GPU.
- Cabe en GPU de consumo: si, segun la medicion en RTX 5070 laptop.
- Opciones de despliegue: vLLM (`vllm serve bennytay07/rua-lfm2.5-1.2b-sft --max-model-len 8192 --enable-auto-tool-choice --tool-call-parser lfm2`), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0.20 s de mediana por turno en RTX 5070 laptop con vLLM, una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rua-lfm2.5-1.2b-sft | 1.17B | 8192 | Control robotico via tool calling | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1.2B | no disponible | Generacion de texto / instruct | LFM Open License v1.0 | Hugging Face |
| Otros modelos de control robotico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El unico punto de comparacion directo es el modelo base, que resolvio 1 de 90 episodios de reach, lift y place frente a los resultados del ajuste fino.

## Limitaciones y advertencias

- Menor fiabilidad cuando los objetos no estan donde aparecian en entrenamiento: LIBERO-PRO Position, Spatial cae al 28.6% frente al 74.6% de LIBERO-Spatial.
- No tiene capa de seguridad: en hardware real deben aplicarse limites de espacio de trabajo y velocidad, y mantener una persona junto al boton de parada.
- No procesa imagenes: requiere un paso de percepcion externo que suministre las posiciones.
- Solo soporta ingles.
- Riesgo de alucinacion en las coordenadas o secuencias de acciones no evaluado en la informacion disponible.
- Restriccion de licencia: LFM Open License v1.0 limita el uso comercial por parte de empresas con ingresos anuales de 10 millones de dolares o mas.
- Entrenado solo con SFT, sin RL, lo que puede limitar la generalizacion fuera de la distribucion de las demostraciones.
- Solo evaluado en simulacion; no hay evidencia de transferencia a hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennytay07/rua-lfm2.5-1.2b-sft
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Coleccion rua_local_llms: https://huggingface.co/collections/bennytay07/rua-local-llms-6b23e0dbb0b5b510fa301d52
- Repositorio de codigo: https://github.com/bennytay/rua_local_llms
- Logs de evaluacion (rama evals/sft-5070): https://github.com/bennytay/rua_local_llms/tree/evals/sft-5070/results
- Prompts y definiciones de herramientas: https://github.com/bennytay/rua_local_llms/blob/main/code/rl_training_so101/src/so101_rl/prompts.py
- Arnés de evaluacion: https://github.com/bennytay/rua_local_llms/tree/main/rua
