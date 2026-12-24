# bennytay07/rua-qwen3.5-2b-semi-opd

## Resumen
`rua-qwen3.5-2b-semi-opd` es un ajuste fino de 2,21 mil millones de parametros derivado de `rua-qwen3.5-2b-sft`, construido sobre la base Qwen3.5-2B y orientado a agentes roboticos de tipo *robot-use-agent*. El modelo recibe una instruccion en lenguaje natural y una imagen de camara, y responde con un script corto de Python que invoca herramientas de robot; a continuacion recibe la salida del script y continua el bucle hasta completar la tarea o agotar los turnos.

Lo desarrolla el usuario `bennytay07` y su foco es el benchmark LIBERO-Spatial en simulacion. Tras el ajuste supervisado se aplico una ronda pequena de *on-policy distillation* (Semi-OPD) en la que un profesor de 27B (`Fast-RUA-27B-RL`) puntua los intentos generados por el modelo de 2B. El resultado es mixto: puntua 83/100 en la tarea del bol negro frente a 85/100 del modelo SFT, pero cae a 12/20 en la tarea del bol verde frente al 17/20 del SFT, por lo que el propio autor desaconseja su uso y lo publica unicamente como ablation reproducible.

El modelo no funciona de forma autonoma: depende del arnes Fast-RUA (que construye el prompt y ejecuta los scripts) y de SAM 3 (segmentacion de objetos), ambos externos al repositorio. Su relevancia actual es como evidencia negativa o control comparativo en investigacion sobre destilacion on-policy aplicada a agentes roboticos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` (image-text-to-text); tipo exacto no disponible |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (secuencia maxima durante entrenamiento); contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica safetensors en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); no se publican GGUF |
| Modelo base | `bennytay07/rua-qwen3.5-2b-sft`, ajustado desde Qwen3.5-2B |
| Tamano del repositorio | 4.4 GB |
| Requiere harness externo | Fast-RUA + SAM 3 + camaras de profundidad en simulacion |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del checkpoint `rua-qwen3.5-2b-sft`, a su vez derivado de Qwen3.5-2B con capacidades de vision y lenguaje. Los pesos de prediccion multi-token (MTP) del modelo base no se incluyen en la publicacion. Se recomienda su uso con `enable_thinking=False`, es decir, con las etiquetas think desactivadas, tal y como se hace en entrenamiento. La unica modificacion respecto a los pesos probados es `generation_config.json`, al que se anaden tokens de parada que incluyen `<|im_end|>`.

El entrenamiento adicional consiste en una ronda de Semi-OPD: el modelo SFT ejecuta 99 layouts nuevos (11 por cada una de nueve tareas) y el profesor `Fast-RUA-27B-RL` puntua los 661 turnos utiles, devolviendo sus 32 tokens mas probables en cada posicion. La perdida es una KL directa sobre esos 32 tokens, recortada en 10, con una variante de la perdida respecto al metodo original de Semi-OPD (arXiv:2610.11291). Hiperparametros: 3 epocas (153 pasos), tasa de aprendizaje 5e-6 con 5 % de calentamiento y decaimiento coseno, lote de 2 ejecuciones completas, secuencia maxima de 32.768 tokens y una sola A100 de 80 GB. No se informa de RLHF ni DPO.

## Capacidades
- Generacion de scripts cortos en Python que invocan herramientas de robot a partir de una instruccion y una imagen de camara.
- Bucle conversacional de varios turnos evaluacion-accion: devuelve el script, recibe su salida y continua hasta terminar o agotar turnos.
- Razonamiento multimodal imagen-texto procedente de la base Qwen3.5-2B.
- Uso de herramientas externas de segmentacion (SAM 3) y conversion a posiciones 3D mediante camaras de profundidad en simulacion.
- Lenguaje de la tarea: solo ingles; el modelo no esta entrenado ni evaluado en castellano.
- Capacidades especiales: modo thinking desactivado en produccion (`enable_thinking=False`).

## Casos de uso
- Evaluacion comparativa de semi-on-policy distillation: un investigador puede reproducir el par SFT frente a SFT+Semi-OPD usando el mismo arnes y los mismos layouts del benchmark LIBERO-Spatial, para medir si la ronda extra aporta o degrada comportamiento.
- Pipeline de manipulacion en simulacion: servir como politico de bajo coste (2B parametros) que traduce instrucciones como "pon el bol en el plato" en llamadas a herramientas, con SAM 3 aportando la localizacion del objeto.
- Control negativo en paper o informes tecnicos: documentar un caso donde una ronda adicional de destilacion no mejora el resultado y la consigna del objeto se contamina (por ejemplo, "akita green bowl").
- Investigacion sobre robustez a instrucciones de texto: replicar la diferencia entre "green bowl" (17/20 del SFT) y "akita green bowl" (12/20 de este modelo) para disenar prompts mas robustos en el arnes.
- Banco de pruebas de infraestructura de agentes roboticos: validar que el harness, SAM 3 y la camara de profundidad funcionan, dado que es un checkpoint pequeno que cabe en 24 GB de VRAM.
- Punto de partida para destilaciones propias: reutilizar su configuracion (KL sobre 32 tokens del profesor, 3 epocas, 5e-6) como plantilla para destilar modelos de 2B en tareas roboticas nuevas.
- Prueba de conceptos en robot fisico con un brazo real solo como fase de prototipado, con limites de velocidad, espacio de trabajo y persona responsable de detencion, ante la ausencia de capa de seguridad.

## Benchmarks y rendimiento

Exito en LIBERO-Spatial en simulacion, con los mismos layouts iniciales para todos los modelos y ninguno usado en entrenamiento. Muestreo: temperatura 1.0, top-p 0.95.

| Modelo | Black bowl | Green bowl (no vista en entrenamiento) |
|---|---|---|
| Fast-RUA-27B-RL (profesor) | 90/100 | 18/20 |
| rua-qwen3.5-2b-sft | 85/100 | 17/20 |
| rua-qwen3.5-2b-semi-opd (este modelo) | 83/100 | 12/20 |
| Qwen3.5-2B sin entrenar | 0/30 | No probado |

Detalles proporcionados: en "black bowl" no hay diferencia medible con el SFT; el modelo resolvio 4 inicios que el SFT fallo y fallo 6 que el SFT resolvio. En "green bowl", en 6 de 20 ejecuciones pidio a SAM 3 el objeto con la cadena "akita green bowl" copiada de la instruccion, SAM 3 no encontro nada y 5 de esas 6 ejecuciones fallaron; el SFT siempre pidio "green bowl". No se informan MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware
- VRAM: con bfloat16, 2,21 mil millones de parametros ocupan unos 4,4 GB de pesos, mas margen de activaciones y contexto. El autor indica que 24 GB son suficientes para un 2B en el arnes completo con SAM 3 y simulacion.
- GPU recomendadas: A100 de 80 GB fue usada para el entrenamiento; para inferencia basta una GPU NVIDIA de 24 GB (RTX 3090, RTX 4090, A10G, L4 con margen).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con holgura; en 16 GB es probable con cuantizacion externa no publicada, pero no hay datos del autor.
- Despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; no hay checkpoints GGUF ni integracion documentada con vLLM, Ollama o TGI. El arnes Fast-RUA y `rua_local_vlms` requieren Linux, GPU NVIDIA y un token de Hugging Face con acceso a SAM 3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado LIBERO-Spatial (bol negro / verde) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rua-qwen3.5-2b-semi-opd | 2,21 B | 32.768 en entrenamiento | 83/100 y 12/20 | Apache 2.0 | Hugging Face, requiere harness Fast-RUA y SAM 3 |
| rua-qwen3.5-2b-sft | No disponible (misma base de 2B) | No disponible | 85/100 y 17/20 | Apache 2.0 | Hugging Face; recomendado por el autor |
| Fast-RUA-27B-RL (profesor) | No disponible (nombre indica 27B) | No disponible | 90/100 y 18/20 | No disponible | Hugging Face |
| Qwen3.5-2B sin entrenar | No disponible | No disponible | 0/30 y no probado | No disponible | Hugging Face |

## Limitaciones y advertencias
- Una sola tarea general: recoger un bol y ponerlo en un plato; no hay evidencia de generalizacion a otras tareas.
- La tarea del cajon (bol dentro de un cajon) falla 10 de 10 intentos, igual que el profesor, y se excluyo del entrenamiento.
- Una sola semilla de entrenamiento: con 100 intentos por modelo, las diferencias pequenas pueden ser ruido.
- El propio autor declara que este modelo no es util por si solo y recomienda el SFT: la ronda de Semi-OPD empeora el resultado en la tarea no vista.
- Contaminacion de instrucciones: el modelo puede pedir a SAM 3 cadenas copiadas literalmente de la instruccion ("akita green bowl"), lo que provoca fallos de segmentacion.
- Riesgo de alucinacion no cuantificado; la salida es codigo ejecutable, por lo que un script erroneo puede tener consecuencias fisicas en un brazo real.
- Sin capa de seguridad: en robot fisico se exigen limites de velocidad, espacio de trabajo y una persona lista para detener el sistema.
- Idioma: entrenado y etiquetado solo en ingles; no se han publicado resultados en castellano ni en multilingue.
- Dependencias externas: Fast-RUA y SAM 3 no estan incluidos y SAM 3 tiene su propia licencia, distinta de Apache 2.0.
- Licencia del profesor (`Fast-RUA-27B-RL`) no disponible en la informacion proporcionada; conviene verificarla si se redistribuye contenido derivado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bennytay07/rua-qwen3.5-2b-semi-opd
- Modelo SFT recomendado: https://huggingface.co/bennytay07/rua-qwen3.5-2b-sft
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor Fast-RUA-27B-RL: https://huggingface.co/Haodong082399/Fast-RUA-27B-RL
- Arnes Fast-RUA: https://github.com/roboterax/Fast-RUA
- Entorno de evaluacion local: https://github.com/bennytay/rua_local_vlms
- Configuracion del estudio: https://github.com/bennytay/rua_local_vlms/blob/main/configs/study.yaml
- SAM 3 (segmentacion de objetos): https://huggingface.co/facebook/sam3
- Paper Semi-OPD: https://arxiv.org/abs/2610.11291
- Paper del profesor: https://arxiv.org/abs/2612.06021
