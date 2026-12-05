# minseo25/2dsd-dory1.0-4b-dflash-drafter

## Resumen

2DSD DFlash drafter para Dory1.0-4B es un modelo auxiliar de decodificacion especulativa (drafter) disenado para acelerar la inferencia del modelo objetivo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un modelo de lenguaje con arquitectura de bucles (looped language model) que reutiliza sus capas internas varias veces. Lo desarrolla minseo25, en el contexto del trabajo de investigacion 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models) del SqueezeAILab, y se publica bajo la licencia OpenMDW 1.1, la misma del modelo base.

El modelo no genera texto de forma autonoma: es un componente de aceleracion que propone bloques de tokens candidatos (block size k = 16) que el modelo objetivo verifica despues. Su innovacion es que es sensible a la profundidad del bucle (depth-conditioned): un unico drafter sirve para todos los niveles de iteracion r = 1, ..., R (con R = 4), combinando caracteristicas del ultimo bucle de los tokens ya confirmados con caracteristicas del bucle en curso de los tokens en vuelo.

Con 774.668.800 parametros reales (frente a los 4B del modelo objetivo) y un repositorio de 1,5 GB, el drafter es lo bastante ligero como para ejecutarse junto al modelo base sin un coste de memoria significativo. Su relevancia practica es directa: segun la model card, multiplica por 4,5 de media el throughput de decodificacion en tareas de razonamiento y codigo sobre una H100 NVL, manteniendo las salidas greedy y la distribucion de muestreo del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (drafter de decodificacion especulativa DFlash, condicionado por profundidad de bucle); ancho oculto 2560, block size k = 16 |
| Parametros totales | 774.668.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Dory1.0-4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (model.safetensors) mas target_head_scale.pt |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con el ancho oculto del modelo objetivo (2560) y un tamano de bloque de 16 tokens. Se alimenta de contextos de bucle procedentes de cinco subcapas del objetivo (indices fisicos 0-based 3, 19, 35, 51 y 67 de 72, pudiendo ser de atencion o MLP). Al generar propuestas en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings congelados y la cabeza LM del objetivo, incluida su escala de logits por entrada de vocabulario; solo el embedding de mascara es aprendido. Un unico drafter sirve tanto al objetivo con KV compartida del ultimo bucle (W = 64, sin adaptacion) como al objetivo con KV por bucle.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con block size 16, muestreando profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion del dataset mas alla de los prompts de rollout. La verificacion se hace con el ultimo bucle, de modo que 2DSD conserva las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Generacion de propuestas de tokens (drafting) para decodificacion especulativa sobre Dory1.0-4B, con bloques de 16 tokens.
- Condicionamiento por profundidad de bucle: cubre todos los niveles r = 1, ..., R (R = 4) con un solo modelo.
- Compatibilidad con dos configuraciones del objetivo: KV compartida del ultimo bucle (W = 64) y KV por bucle.
- Preservacion de la distribucion del objetivo: la verificacion con el ultimo bucle mantiene salidas greedy y muestreo (temperatura y top-p configurables).
- No realiza tool calling, function calling, razonamiento multi-paso ni vision por si mismo; esas capacidades residen en el modelo objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del objetivo, no documentadas).

## Casos de uso

- Aceleracion de inferencia en produccion de Dory1.0-4B: desplegar el drafter junto al objetivo en el repositorio 2DSD permite pasar de 86,9 a 396,3 tok/s de media en decodificacion sobre H100 NVL, reduciendo coste por token en servicios de generacion.
- Razonamiento matematico interactivo: en tareas tipo GSM8K o MATH-500 el drafter alcanza 442,8 y 432,8 tok/s respectivamente (aceleraciones de 5,07x y 4,96x), adecuado para asistentes de resolucion de problemas con respuestas largas.
- Generacion de codigo en pipelines de CI/CD: con 512,5 tok/s en HumanEval+ (5,79x) y 390,8 tok/s en MBPP+, sirve para tareas de autocompletado y generacion de tests donde la latencia por token es critica.
- Evaluacion de modelos con bucles: investigadores que estudian modelos con reutilizacion de capas pueden usar este drafter como referencia para medir el impacto de la decodificacion especulativa bidimensional sin modificar el objetivo.
- Servicio de chat de baja latencia: al conservar la distribucion de muestreo del objetivo (temperatura 0,6, top-p 0,95), puede integrarse en APIs conversacionales sin alterar la calidad estadistica de las respuestas.
- Despliegue en hardware de gama alta con concurrencia 1: escenarios de inferencia por lotes pequenos o agentes individuales donde el cuello de botella es la velocidad de decodificacion y no el throughput agregado.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (aceleracion frente a autorregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4, sobre H100 NVL:

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 87,4 | 442,8 | 5,07x |
| MATH-500 | 87,2 | 432,8 | 4,96x |
| HumanEval+ | 88,5 | 512,5 | 5,79x |
| MBPP+ | 88,7 | 390,8 | 4,41x |
| AIME24/25 | 85,2 | 343,9 | 4,04x |
| GPQA-Diamond | 85,5 | 314,1 | 3,67x |
| OlympiadBench | 85,5 | 337,0 | 3,94x |
| Media | 86,9 | 396,3 | 4,50x |

El autorreporta una media de 370,8 tok/s (4,22x) con KV por bucle (`--target original`). No se publican en la informacion disponible resultados de calidad (MMLU, HumanEval, GSM8K como exactitud) para el drafter, ya que su funcion es preservar las salidas del objetivo, no mejorarlas.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 1,5 GB en BF16 segun el tamano del repositorio; se suma a la memoria del modelo objetivo Dory1.0-4B (no disponible el detalle de su huella).
- GPU de referencia en las mediciones: H100 NVL (concurrencia 1, greedy, R = 4).
- No hay datos publicados sobre ejecucion en GPU de consumo (RTX 4090, etc.); el drafter por si solo es pequeno, pero el objetivo de 4B con bucles y KV por bucle o compartida condiciona el requisito total.
- Opciones de despliegue: el repositorio SqueezeAILab/2DSD, con el script `scripts/generate.py` y la opcion `--model dory1.0-4b`; el autorreferencia vLLM para la linea base autorregresiva con KV por bucle. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (media de 396,3 tok/s con KV compartida y 370,8 tok/s con KV por bucle en H100 NVL).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros drafters de decodificacion especulativa (por ejemplo, drafters EAGLE o Medusa) ni con variantes del propio 2DSD. La unica comparacion documentada es contra la decodificacion autorregresiva del modelo objetivo, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Throughput (media) | Licencia |
|---|---|---|---|---|
| 2DSD DFlash drafter Dory1.0-4B | 774,7 M | no disponible | 396,3 tok/s (KV compartida) | OpenMDW 1.1 |
| Dory1.0-4B autorregresivo (referencia) | 4B (objetivo) | no disponible | 86,9 tok/s | OpenMDW 1.1 |
| Otros drafters especulativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de proposito general: solo funciona como drafter acoplado a Dory1.0-4B y al codigo de 2DSD; no puede usarse de forma autonoma para generar texto.
- Dependencia estricta del objetivo: requiere los embeddings congelados, la cabeza LM y la escala de logits del checkpoint nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16; cualquier cambio en el objetivo invalida el drafter.
- Las aceleraciones reportadas se midieron con concurrencia 1, decodificacion greedy y R = 4 en H100 NVL; el rendimiento con lotes grandes, otras GPU o muestreo no esta documentado.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no evaluados de forma independiente en la model card.
- Idiomas soportados no documentados; la cobertura linguistica depende del objetivo y no se especifica.
- Licencia OpenMDW 1.1: incluye copias sin modificar de `lm_head.weight` y de la escala de logits de Dory1.0-4B (NVIDIA); es necesario revisar los terminos de OpenMDW 1.1 para uso comercial y respetar el aviso de origen.
- El repositorio tiene pocas descargas (162) y un unico like en el momento de la consulta; no hay evidencia de validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash-drafter
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Modelo objetivo: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
