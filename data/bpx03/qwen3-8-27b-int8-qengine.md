# bpx03/Qwen3.8-27B-INT8-QEngine

## Resumen

Qwen3.8-27B-INT8-QEngine es una cuantizacion en INT8 del modelo Qwen3.8-27B, publicada por el usuario bpx03. No se trata de un modelo entrenado desde cero, sino de un checkpoint de pesos convertidos mediante la herramienta `tools/quant_int8.py` del repositorio QEngine, un motor de inferencia de codigo abierto (licencia MIT) optimizado para ejecutarse en configuraciones de hasta tres tarjetas NVIDIA RTX 3090. El checkpoint conserva la licencia Apache 2.0 del modelo original de Qwen.

La particularidad principal es que el formato de pesos es propietario de QEngine: no carga en llama.cpp, vLLM ni otros motores habituales. El autor lo presenta como una opcion experimental; la ruta por defecto de QEngine para este modelo sigue siendo INT4. El objetivo es ofrecer una fidelidad numerica superior respecto al modelo BF16 original (KL medio de 6,66e-4 frente a 1,47e-2 en INT4, y 99,7 % de coincidencia top-1 frente a 95,3 %) a cambio de un coste de velocidad de aproximadamente el 30 % en decodificacion.

Con 27.356.728.592 parametros y un repositorio de 31,6 GB, el checkpoint esta pensado para despliegues en hardware de consumo de gama alta o estaciones de trabajo con varias GPU. La cuantizacion es simetrica INT8 con grupo de 128 y sin datos de calibracion, y las escalas FP8 para la cache KV provienen del checkpoint INT4 de QEngine, mientras que la cabeza MTP se mantiene en BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; tag `qwen3_5` en el repo), con cabeza MTP (multi-token prediction) |
| Parametros totales | 27.356.728.592 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun los datos de KV pool del autor) |
| Tipos de cuantizacion | INT8 simetrico, grupo 128, sin calibracion; escalas KV en FP8; cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propietario de QEngine (`compressed-tensors`); no compatible con llama.cpp ni vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de la familia Qwen3.8, y este checkpoint no modifica la arquitectura: solo altera la representacion numerica de los pesos. La cuantizacion se realizo con `tools/quant_int8.py` del repositorio QEngine partiendo de los pesos oficiales en BF16, aplicando INT8 simetrico con tamano de grupo 128 y sin conjunto de calibracion. Las escalas de la cache KV en FP8 se heredan del checkpoint INT4 de QEngine, y la cabeza MTP (`model_mtp.safetensors`) se conserva en BF16 original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla y no se ha proporcionado la del modelo base. La innovacion tecnica destacable es la propia cuantizacion INT8 con grupos de 128, que reduce el error respecto a BF16 en un factor de 22 en KL medio frente a INT4, y la integracion con el motor QEngine, que gestiona pools de KV, reutilizacion de cache entre turnos y procesamiento por lotes de hasta 8 peticiones concurrentes.

## Capacidades

- Generacion de texto y decodificacion de narrativa y codigo, con velocidades medidas de 184,6 tok/s en narrativa y 276,7 tok/s en codigo sobre 3× RTX 3090.
- Razonamiento de multiples pasos y modo agente: el autor reporta 810 tok/s de salida con concurrencia c=8.
- Procesamiento de contexto largo: pool de KV de 566.272 tokens con 32 slots a 262K de contexto.
- Reutilizacion de cache KV en turnos de conversacion posteriores (verificado en las pruebas del autor).
- Procesamiento por lotes con salida identica a la de peticion unica bajo presion del pool de KV (verificado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con 3× RTX 3090: el checkpoint esta ajustado explicitamente para esta configuracion, con un rendimiento de 184,6 tok/s en decodificacion de narrativa y 4.816 tok/s de prefill a 10K tokens, lo que lo hace adecuado para entornos de investigacion con hardware de consumo.
- Generacion de codigo en local: con 276,7 tok/s en decodificacion de codigo y soporte de contexto de 262K tokens, puede emplearse en asistentes de programacion que necesiten analizar repositorios completos sin salir del equipo.
- Agentes conversacionales multi-turno: la reutilizacion de cache KV entre turnos y el pool de 566.272 tokens permiten mantener conversaciones largas con historial extenso sin recalcular el prefacio.
- Procesamiento por lotes de documentos largos: los 4.098 tok/s de prefill a 90K tokens y el pool de KV de 32 slots a 262K de contexto lo hacen viable para tareas de resumen o extraccion sobre lotes de documentos extensos.
- Evaluacion de fidelidad de cuantizacion: con 99,7 % de coincidencia top-1 con BF16 y KL de 6,66e-4, sirve como referencia para estudiar el impacto de INT8 frente a INT4 en tareas reales, algo que el autor senala que aun no se ha medido con su suite de calidad.
- Servicio de inferencia con concurrencia moderada: el rendimiento de 810 tok/s de salida con 8 peticiones paralelas permite montar un endpoint interno para equipos pequenos, siempre que se acepte la dependencia del motor QEngine.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 3× RTX 3090. Las cifras de velocidad y pool de KV corresponden al 1 de noviembre de 2026 sobre codigo anterior; las de KL y top-1 son de QEngine 1.3.5.2.

| Metrica | INT8 | INT4 | Ratio INT8/INT4 |
|---|---:|---:|---:|
| KL vs BF16, media (320 posiciones) | 6,66e-4 | 1,47e-2 | 22× mas cercano |
| Coincidencia top-1 con BF16 | 99,7 % | 95,3 % | no aplica |
| Decodificacion narrativa (tok/s) | 184,6 | 266,6 | 0,69 |
| Decodificacion codigo (tok/s) | 276,7 | 387,7 | 0,71 |
| Prefill 10K (tok/s) | 4.816 | 6.077 | 0,79 |
| Prefill 90K (tok/s) | 4.098 | 4.866 | 0,84 |
| Agente c=8, salida (tok/s) | 810 | 1.215 | 0,67 |
| Pool KV, 32 slots, 262K contexto (tokens) | 566.272 | 932.864 | 0,61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,6 GB y el autor indica que una sola tarjeta no puede alojar los pesos; con 2 tarjetas solo funciona con 16 slots o menos.
- Configuracion recomendada: 3× NVIDIA RTX 3090 (24 GB cada una), que es el objetivo de ajuste del motor.
- GPU compatibles: series GeForce RTX 3000, 4000 y 5000.
- Sistemas operativos: Linux mediante Docker e instalador de un clic para Windows.
- Motor de despliegue: exclusivamente QEngine 1.3.5.2 o superior; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: 184,6 tok/s en narrativa, 276,7 tok/s en codigo, 4.816 tok/s de prefill a 10K y 810 tok/s de salida con concurrencia 8 sobre la configuracion de 3 tarjetas.
- Comandos de despliegue: `hf download bpx03/Qwen3.8-27B-INT8-QEngine --local-dir models/Qwen3.8-27B-INT8` y `server/run.sh 8080 --model models/Qwen3.8-27B-INT8` (en Docker, `-e QE_MODEL=/app/models/Qwen3.8-27B-INT8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-INT8-QEngine | 27,36 B | 262.144 | safetensors propietario QEngine | Apache 2.0 | Hugging Face, requiere QEngine |
| Qwen/Qwen3.8-27B (BF16) | 27,36 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, compatible con motores estandar |
| Checkpoint INT4 de QEngine (mismo modelo) | 27,36 B | 262.144 | safetensors propietario QEngine | Apache 2.0 | Hugging Face, requiere QEngine |

El checkpoint INT8 se posiciona frente al INT4 del mismo motor como una opcion de mayor fidelidad (22× mas cercano a BF16 en KL) y menor velocidad (0,67-0,84× segun la metrica). No se dispone de datos de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario de QEngine: no carga en llama.cpp, vLLM ni otros motores, lo que limita la portabilidad y ata el despliegue a un unico proyecto.
- Requiere QEngine 1.3.5.2 o superior y, en la practica, 3 tarjetas RTX 3090; una sola no puede alojar los pesos y con dos solo funciona con 16 slots o menos.
- El autor lo describe como opcion experimental; la ruta por defecto de QEngine para este modelo sigue siendo INT4.
- La suite de calidad de 8 packs nunca se ha ejecutado sobre estos pesos, por lo que no se sabe si el menor KL se traduce en mejores respuestas en tareas reales.
- Las cifras de velocidad y de pool de KV son del 1 de noviembre de 2026 sobre codigo anterior y no se han vuelto a medir.
- El pool de KV se reduce a 0,61× respecto a INT4 (566.272 frente a 932.864 tokens), lo que limita el numero de sesiones concurrentes con contexto largo.
- Cada paso de decodificacion lee el doble de bytes de pesos que INT4, lo que explica la perdida de velocidad de aproximadamente el 30 %.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B antes de desplegarlo en produccion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen3.8-27B-INT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor QEngine: https://github.com/bpx03/QEngine
- Instalador para Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
