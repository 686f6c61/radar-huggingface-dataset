# bhc6/ECT-Qwen3-VL-4B

## Resumen

ECT-Qwen3-VL-4B es un adaptador LoRA sobre Qwen3-VL-4B-Instruct desarrollado por bhc6 para el articulo *Speak When You See It: Proactive Task Assistants Should Wait for Evidence, Not the Clock* (arXiv:2611.30895). El modelo aborda el problema de los asistentes proactivos en tareas de video egocentrico: determinar, a partir de un video en primera persona, si un paso de una tarea se ha completado y si se ha cometido un error, emitiendo la alerta en el momento en que existe evidencia visual y no en funcion de un temporizador fijo.

La innovacion central es el entrenamiento contrastivo de evidencia (Evidence-Contrastive Training, ECT): el adaptador se ajusta sobre las preguntas por paso del propio benchmark (¿esta completo el paso? ¿ha ocurrido un error?) y cada ejemplo negativo se extrae de la misma grabacion y en el mismo instante transcurrido que su positivo, de modo que el tiempo por si solo no puede separar las etiquetas. Esto fuerza al modelo a basar la decision en el contenido visual del video.

El adaptador replica la receta del modelo principal del articulo (Qwen3-VL-2B con cuatro semillas) sobre un backbone mayor, Qwen3-VL-4B-Instruct, con una sola semilla de entrenamiento, para comprobar si ECT depende de la arquitectura base. El repositorio ocupa 0,5 GB y la licencia es exclusivamente de investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-VL-4B-Instruct tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | qicd-research-only (solo investigacion no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0 |
| Modulos adaptados | proyecciones de atencion y MLP del modelo de lenguaje |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repositorio | 0,5 GB |
| Pipeline | video-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128, sin dropout, aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje de Qwen3-VL-4B-Instruct. No se modifica el codificador visual ni el proyector multimodal del modelo base. El backbone Qwen3-VL es un transformer multimodal que procesa video e imagen junto con texto y genera respuestas en lenguaje natural.

El entrenamiento sigue el protocolo ECT: se usan las preguntas por paso del benchmark QICD (si el paso esta completo y si ha habido un error) y se construyen los negativos a partir de la misma grabacion en el mismo tiempo transcurrido que el positivo correspondiente, eliminando la senal temporal como atajo. El conjunto de entrenamiento son 209 videos de QICD Advanced Planning y se emplea una unica semilla. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO. La evaluacion usa el protocolo oficial por turnos: cada 5 segundos el modelo responde si el paso actual esta completo y, en caso negativo, si se ha producido un error.

## Capacidades

- Razonamiento sobre video egocentrico en primera persona para tareas de cocina y planificacion.
- Deteccion proactiva de errores en la ejecucion de una tarea, con emision de alertas.
- Evaluacion del grado de completado de un paso de una tarea a partir de video y texto.
- Respuesta a preguntas binarias de si/no sobre el estado de la tarea (paso completo, error ocurrido).
- Decodificacion con umbrales calibrados sobre probabilidad (tau_done 0.2, tau_mistake 0.35) ademas de decodificacion greedy.
- Transferencia zero-shot a dominios no vistos (Ego-MC-Bench) sin adaptacion adicional.
- Capacidades multimodales heredadas del backbone Qwen3-VL-4B-Instruct (vision y lenguaje), no evaluadas de forma independiente en esta ficha.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia proactiva en cocina: el modelo observa un video en primera persona de la preparacion de una receta y avisa cuando detecta que se ha saltado un paso o cometido un error, sin depender de temporizadores fijos.
- Formacion y aprendizaje de procedimientos: se integra en una aplicacion que guia a un operario novato en tareas de montaje o cocina y le alerta en el momento en que la evidencia visual indica un fallo.
- Evaluacion automatica de demostraciones: analiza grabaciones de sesiones para puntuar el grado de completado de cada paso y contar errores, util en entornos de formacion.
- Investigacion en asistentes proactivos: sirve como punto de comparacion para estudiar si el metodo ECT generaliza a backbones de mayor tamano frente al modelo principal de 2B.
- Deteccion de errores en video egocentrico: base para sistemas de control de calidad en procesos manuales grabados con camara en primera persona.
- Transferencia a nuevos dominios de video: el adaptador se transfiere sin reentrenamiento a benchmarks como Ego-MC-Bench, lo que permite prototipar rapidamente en dominios de cocina distintos.
- Linea base para experimentos de vision-lenguaje: al ser un LoRA sobre Qwen3-VL-4B-Instruct, se puede cargar con PEFT y transformers para reproducir el protocolo de evaluacion por turnos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con el protocolo oficial por turnos. IC-Acc es la precision de completado de instruccion (%); P, R y F1 son de las alarmas de error (ventana de 15 s); delta es el F1 de error menos el mejor F1 de una politica ciega al video con IC-Acc igual o superior.

QICD Advanced Planning, test (36 videos):

| Modelo | Decodificacion | IC-Acc | P | R | F1 | TP/FP/FN | Delta |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 40,3 | 0,176 | 0,319 | 0,227 | 84/393/179 | +0,009 |
| ECT (este adaptador) | umbrales | 44,1 | 0,312 | 0,300 | 0,306 | 79/174/184 | +0,143 |
| ECT Qwen3-VL-2B, semilla 0 | greedy | 41,2 | 0,208 | 0,228 | 0,217 | 60/229/203 | +0,012 |

Ego-MC-Bench (39 sesiones, sin adaptacion):

| Modelo | Decodificacion | IC-Acc | P | R | F1 | TP/FP/FN | Delta |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 61,7 | 0,302 | 0,123 | 0,175 | 49/113/348 | +0,175 |
| ECT (este adaptador) | umbrales | 56,4 | 0,356 | 0,144 | 0,205 | 57/103/340 | +0,205 |
| ECT Qwen3-VL-2B, semilla 0 | greedy | 67,0 | 0,510 | 0,131 | 0,208 | 52/50/345 | +0,208 |

QICD Main, test (109 videos, sin ajuste en este conjunto):

| Modelo | Decodificacion | IC-Acc | P | R | F1 | TP/FP/FN | Delta |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 55,0 | 0,145 | 0,306 | 0,197 | 136/800/309 | +0,120 |
| ECT Qwen3-VL-2B, semilla 0 | greedy | 53,5 | 0,164 | 0,263 | 0,202 | 117/597/328 | +0,104 |

Politicas ciegas al video (referencia):

| Politica | QICD IC-Acc | QICD F1 | Ego-MC IC-Acc | Ego-MC F1 |
|---|---|---|---|---|
| Regla ciega, mejor F1 (alarma a 25 s, confirmacion a 30 s) | 0,0 | 0,316 | 0,0 | 0,373 |
| Regla ciega, mejor IC-Acc | 46,6 | 0 | 56,1 | 0 |

El autor no ejecuto Qwen3-VL-4B en modo zero-shot bajo este protocolo, por lo que no hay comparacion directa con el backbone sin ajustar.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el modelo base Qwen3-VL-4B-Instruct debe cargarse aparte en bfloat16.
- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 4B en bfloat16 requiere del orden de 8-9 GB solo para pesos, mas el coste del procesamiento de video.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo con al menos 12-16 GB (por ejemplo, RTX 4090) y en A100/H100 para mayor throughput.
- Despliegue: el autor documenta carga con transformers (`Qwen3VLForConditionalGeneration`) y PEFT (`PeftModel`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IC-Acc QICD Adv. | F1 error QICD Adv. | Licencia |
|---|---|---|---|---|---|
| ECT-Qwen3-VL-4B (este) | 4B (base) + LoRA r64 | no disponible | 40,3 (greedy) / 44,1 (umbrales) | 0,227 / 0,306 | solo investigacion |
| ECT-Qwen3-VL-2B (modelo principal del articulo) | 2B (base) + LoRA | no disponible | 41,2 (greedy) | 0,217 | solo investigacion |
| Qwen3-VL-4B-Instruct sin ajustar | 4B | no disponible | no evaluado bajo este protocolo | no evaluado | segun licencia del base |

La comparacion con el backbone sin ajustar no esta disponible porque el autor no ejecuto el protocolo zero-shot sobre Qwen3-VL-4B. Frente al modelo principal de 2B, el adaptador de 4B obtiene resultados comparables en QICD Advanced Planning y ligeramente superiores en QICD Main, lo que sugiere que ECT no depende criticamente del tamano del backbone.

## Limitaciones y advertencias

- Licencia qicd-research-only: uso exclusivamente para investigacion no comercial; los modelos entrenados sobre QICD son "Results" bajo el acuerdo de licencia de datos de QICD, que excluye cualquier uso comercial.
- Entrenado con una unica semilla sobre 209 videos, por lo que la variabilidad entre semillas no esta caracterizada para este backbone.
- Precision de las alarmas de error baja: P de 0,176 en QICD Advanced Planning con decodificacion greedy implica muchos falsos positivos (393 FP frente a 84 TP).
- Rendimiento en transferencia zero-shot (Ego-MC-Bench) inferior al del modelo de 2B en IC-Acc (61,7 frente a 67,0) y en F1 (0,175 frente a 0,208).
- Resultados declarados por el autor y marcados como no verificados en el model-index.
- Dominio limitado a video egocentrico de cocina y planificacion; no hay datos sobre otros dominios ni sobre capacidades generales del backbone tras el ajuste.
- Idiomas soportados no documentados; el protocolo de evaluacion es de respuesta binaria si/no.
- Riesgo de alucinacion en la deteccion de errores no cuantificado mas alla de las metricas de precision y recall.
- No se documento el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhc6/ECT-Qwen3-VL-4B
- Modelo principal del articulo (Qwen3-VL-2B): https://huggingface.co/bhc6/ECT-Qwen3-VL-2B
- Articulo: https://arxiv.org/abs/2611.30895
- Codigo: https://github.com/bhc6/speak-when-you-see-it
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset QICD: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset
- Dataset Ego-MC-Bench: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset-ego-mistake-corrections
- Licencia QICD (PDF): https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset/blob/main/LICENSE.pdf
