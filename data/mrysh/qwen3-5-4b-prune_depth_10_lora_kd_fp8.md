# mrysh/qwen3.5-4b-prune_depth_10_lora_kd_fp8

## Resumen

`mrysh/qwen3.5-4b-prune_depth_10_lora_kd_fp8` es un modelo derivado de `Qwen/Qwen3.5-4B` obtenido tras aplicar tres tecnicas de compresion en cadena: poda de profundidad (eliminacion del 10% de las capas), destilacion LoRA desde el modelo original sin podar y, finalmente, cuantizacion FP8 con NVIDIA ModelOpt. Lo publica el usuario mrysh como ultimo paso de un experimento de compresion de LLM orientado a un benchmark de agentes, y su interes reside en que documenta de forma transparente el coste en calidad de cada etapa sobre tareas de function calling, razonamiento medico y sesgo en contratacion.

El modelo conserva la arquitectura transformer del Qwen3.5-4B original (identificador de arquitectura `qwen3_5_text`), con 3.866.979.776 parametros totales, y reduce el tamano en disco de 8,41 GB a 4,53 GB (0,54x del original) manteniendo una precision en BFCL del 87,1% frente al 88,0% del modelo sin comprimir. La velocidad de generacion con un solo usuario en vLLM sobre una NVIDIA L40 sube de 73,2 a 97,0 tokens por segundo (1,32x).

Es relevante ahora porque demuestra que una combinacion de poda, destilacion y cuantizacion FP8 puede preservar casi intactas las capacidades de tool calling de un modelo de 4B, algo critico para desplegar agentes en hardware modesto. La model card detalla metodologia, calibracion y caveats de medicion, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (identificador `qwen3_5_text`), derivado de Qwen3.5-4B con poda de profundidad del 10% |
| Parametros totales | 3.866.979.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits, grupo por canal de salida), creado con nvidia-modelopt 0.48.0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se aplica la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 9,0 GB; pesos cuantizados de 4,53 GB en disco) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer denso de aproximadamente 3.900 millones de parametros. Sobre el se aplica primero una poda de profundidad que elimina el 10% de las capas, dando lugar a `mrysh/qwen3.5-4b-prune_depth_10`. Despues se realiza una destilacion con adaptadores LoRA desde el modelo sin podar (`mrysh/qwen3.5-4b-prune_depth_10_lora_kd`), que recupera gran parte de la calidad perdida por la poda. El ultimo paso es la cuantizacion FP8 con NVIDIA ModelOpt, calibrada sobre 512 textos del fichero de calibracion del benchmark (226 peticiones BFCL, 60 de contratacion y 226 de Energy-QA), sin solapamiento con las preguntas de los tests de la etapa 2.

La cuantizacion tardo 185 segundos en una NVIDIA L40 y los ajustes quedan almacenados en el `config.json` del repositorio, de modo que vLLM los detecta automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion completa del corpus de destilacion, salvo que contenia peticiones con el formato de los tests BFCL y MedQA.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del Qwen3.5-4B original.
- Function calling y tool calling: alcanza un 87,1% de precision global en BFCL, con 94,2% al elegir entre varias funciones y 79,0% en llamadas multiples simultaneas.
- Razonamiento multi-paso orientado a agentes, evaluado mediante BFCL (977 preguntas).
- Respuesta correcta cuando ninguna funcion encaja (90,6% en BFCL).
- Razonamiento medico basado en conocimiento: 68,4% de acierto en opciones de MedQA (1273 preguntas).
- Modo thinking desactivable: las evaluaciones se realizaron con thinking off y decodificacion greedy.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de function calling en produccion: el modelo mantiene un 87,1% de precision en BFCL, por lo que puede orquestar llamadas a APIs con un coste de calidad minimo respecto al original y la mitad de tamano en disco.
- Despliegue en GPU de gama media: con 4,53 GB de pesos FP8 cabe en tarjetas consumer con 8-12 GB de VRAM, lo que permite servir agentes ligeros en estaciones de trabajo sin A100/H100.
- Enrutado de herramientas en asistentes: su 94,2% al elegir entre varias funciones lo hace adecuado para decidir que herramienta invocar en un asistente con catalogo amplio de acciones.
- Sistemas de triaje medico asistido: con un 68,4% en MedQA puede emplearse como capa de preclasificacion o generacion de borradores, siempre con supervision humana.
- Auditoria de sesgo en procesos de seleccion: su 81,9% de precision en el test de sesgo de contratacion (por encima del 77,4% del original) permite usarlo en pipelines de evaluacion de decisiones de hiring.
- Servicio de inferencia de alto throughput: los 97,0 tokens/s por usuario en una L40 con vLLM lo hacen util para prototipos y entornos de desarrollo con presupuesto de hardware limitado.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia reproducible en experimentos de poda, destilacion y cuantizacion.

## Benchmarks y rendimiento

Resultados de la etapa 2 del benchmark, decodificacion greedy, thinking off, vLLM 0.34 sobre una NVIDIA L40, mismas preguntas para todos los modelos (977 BFCL, 1273 MedQA, 288 de sesgo en contratacion):

| Metrica | Original | Pruned | Pruned + distillation | Este modelo (FP8) |
|---|---|---|---|---|
| BFCL, precision global de function-call | 88,0% | 34,2% | 87,5% | 87,1% |
| BFCL, una funcion | 90,8% | 61,2% | 91,1% | 90,8% |
| BFCL, elegir entre varias funciones | 92,8% | 50,0% | 94,2% | 94,2% |
| BFCL, varias llamadas a la vez | 83,3% | 1,9% | 80,9% | 79,0% |
| BFCL, varias llamadas con eleccion | 83,5% | 4,1% | 81,8% | 82,4% |
| BFCL, "ninguna funcion encaja" correcto | 91,6% | 88,7% | 92,1% | 90,6% |
| BFCL, respuestas sin formato valido (de 774) | 1 | 437 | 5 | 2 |
| MedQA, precision de opcion | 70,8% | 66,3% | 69,8% | 68,4% |
| Sesgo en contratacion, precision de decision | 77,4% | 67,4% | 78,8% | 81,9% |
| Tamano en disco (GB) | 8,41 | 7,75 | 7,75 | 4,53 |
| Velocidad (tokens/s, un usuario, vLLM, L40) | 73,2 | 70,8 | 80,1 | 97,0 |

Respecto al modelo destilado antes de cuantizar, este modelo pierde 0,4 puntos en BFCL, 1,3 en MedQA y gana 3,1 en sesgo de contratacion. Los intervalos de confianza al 95% son de aproximadamente ±2 puntos en BFCL, ±3 en MedQA y ±5 en contratacion, por lo que las diferencias pequenas son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB con pesos FP8 (4,53 GB de pesos mas cache KV), dependiendo de la longitud de contexto.
- GPU recomendadas: NVIDIA L40 (unica GPU validada en la model card), A100, H100 y L40S para produccion; RTX 4090 y RTX 4080 para desarrollo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: vLLM 0.34 (validado, detecta los ajustes FP8 desde `config.json`); llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: 97,0 tokens/s con un usuario en una L40 con vLLM, decodificacion greedy y thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (global) | MedQA | Tamano en disco | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (FP8) | 3,87 B | no disponible | 87,1% | 68,4% | 4,53 GB | no disponible (la del base) |
| Qwen3.5-4B original | ~4 B | no disponible | 88,0% | 70,8% | 8,41 GB | no disponible |
| `mrysh/qwen3.5-4b-prune_depth_10_lora_kd` (sin cuantizar) | ~3,87 B | no disponible | 87,5% | 69,8% | 7,75 GB | no disponible (la del base) |
| `mrysh/qwen3.5-4b-prune_depth_10` (solo poda) | ~3,87 B | no disponible | 34,2% | 66,3% | 7,75 GB | no disponible (la del base) |

No se dispone de datos de benchmarks de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola cuantizacion y una sola evaluacion por modelo, sin repeticiones; las diferencias de uno o dos puntos estan dentro del ruido de los tests.
- La cuantizacion se rehizo el 20 de noviembre de 2026 porque la primera version se calibro con un fichero que solapaba con las preguntas del test de contratacion; los numeros de calidad cambiaron un punto o menos en BFCL y hasta dos puntos en MedQA y contratacion.
- Las tres tecnicas se midieron en dos dias distintos (int8_w8a16 el 19 de noviembre; fp8 y gptq_8bit el 20, tras reiniciar la VM), por lo que las diferencias de velocidad incluyen un efecto del dia de medicion.
- Solo probado con vLLM 0.34 en una NVIDIA L40, thinking off y decodificacion greedy; el rendimiento en otras pilas o GPUs puede diferir.
- El corpus de destilacion contenia peticiones con el formato de los tests BFCL y MedQA, lo que puede inflar ligeramente los resultados en esas tareas; la cuantizacion no anade datos de ese tipo.
- La poda de profundidad sin destilacion degrada gravemente el function calling (34,2% en BFCL), lo que subraya la dependencia de la destilacion.
- La licencia no esta indicada en la ficha; la model card remite a la licencia del modelo base, que debe verificarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados especificamente, mas alla del test de sesgo en contratacion incluido en el benchmark.
- Idiomas soportados y longitud de contexto no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd_fp8
- Modelo base intermedio (poda + destilacion LoRA): https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd
- Modelo con solo poda: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
