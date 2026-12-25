# lsy2021/Paidex

## Resumen
Paidex es una familia de modelos vision-language-action (VLA) para manipulacion diestra, desarrollada por Primotion Team y publicada en el repositorio lsy2021/Paidex. Aprende a partir de videos en primera persona de demostraciones humanas emparejados con trayectorias de mano, y utiliza "dense interaction captions" que describen la escena, lo que hace cada mano y el objetivo de cada accion para alinear lenguaje, vision y movimiento.

La familia incluye tres modelos base de 2B, 4B y 9B parametros, un tokenizador RVQ para acciones discretas y checkpoints especificos para tres benchmarks de manipulacion diestra: HandsOn, DexJoCo-X y Bench2Dex. El entrenamiento combina prediccion discreta de acciones con flow matching continuo.

Su relevancia radica en que demuestra que las descripciones densas de interaccion son suficientes para distinguir acciones en una misma escena y reconocer habilidades similares entre escenas distintas, lo que permite generalizar a diferentes disenos de mano (DexJoCo-X evalua siete disenos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con prediccion discreta de acciones y flow matching continuo |
| Parametros totales | 2B, 4B y 9B (tres modelos base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite a THIRD_PARTY.md para componentes incluidos) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
Paidex es un modelo vision-language-action que procesa videos en primera persona junto con trayectorias de mano y descripciones densas de interaccion. La arquitectura combina un componente de prediccion discreta de acciones (mediante un tokenizador RVQ entrenado o cargado) y un componente de flow matching continuo para generar trayectorias. El entrenamiento se organiza en tres etapas: pre-entrenamiento de los modelos de 2B, 4B y 9B; entrenamiento del codebook RVQ para acciones discretas; y post-entrenamiento especifico por benchmark.

Los datos de entrenamiento provienen de demostraciones humanas en video, filtradas y empaquetadas en ventanas de 32 fotogramas de accion. El reetiquetado de video se realiza con Qwen3.8-27B para describir la escena y cada mano, y despues se alinean las descripciones con las acciones. El numero total de tokens de entrenamiento, la composicion exacta del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de acciones de manipulacion diestra a partir de observaciones visuales y lenguaje.
- Comprension de escenas y descripciones densas de interaccion (escena, accion de cada mano, objetivo).
- Prediccion discreta de acciones mediante tokenizador RVQ.
- Generacion continua de trayectorias mediante flow matching.
- Generalizacion entre distintos disenos de mano (evaluado en siete disenos en DexJoCo-X).
- Reconocimiento de habilidades similares entre escenas distintas.
- No se menciona soporte de tool calling, agentes multi-paso, modo thinking, audio ni capacidades multilingues.

## Casos de uso
- Manipulacion robotica diestra en laboratorio: el modelo genera trayectorias de mano a partir de video en primera persona y una descripcion de la tarea, adecuado para tareas que requieren dedos articulados.
- Generalizacion a nuevas manos roboticas: al evaluarse en siete disenos de mano distintos (DexJoCo-X), puede desplegarse en plataformas con morfologias diferentes sin reentrenar desde cero.
- Aprendizaje a partir de demostraciones humanas: permite entrenar politicas usando videos de humanos y trayectorias de mano, reduciendo la necesidad de teleoperacion costosa.
- Evaluacion comparativa de politicas: los checkpoints de HandsOn, DexJoCo-X y Bench2Dex permiten reproducir resultados en benchmarks estandar con una interfaz de inferencia comun.
- Reetiquetado y aumento de datos: el pipeline con Qwen3.8-27B para generar descripciones densas puede reutilizarse para anotar nuevos videos de demostracion.
- Investigacion en alineacion vision-lenguaje-accion: la propuesta de "dense interaction captions" sirve como base para estudiar como el lenguaje denso mejora la discriminacion de acciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Paidex |
|---|---|---|
| HandsOn Core-50 | Success rate | 50.3% |
| DexJoCo-X Training v1 | Mean success rate across seven hands | 70.67% |
| Bench2Dex | Composite score | 72.32 |
| Bench2Dex (Full) | Success rate | 61.62% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 2B en fp16 requiere aproximadamente 4-5 GB, 4B unos 8-10 GB y 9B unos 18-20 GB, sin contar el codificador visual ni el tokenizador RVQ.
- GPU recomendadas: no disponible. El entrenamiento se configura con variables `PAIDEX_NODES`, `PAIDEX_GPUS_PER_NODE` y `PAIDEX_BATCH_SIZE`, lo que indica soporte multi-nodo y multi-GPU, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado; los modelos de 2B y 4B podrian caber en GPUs consumer de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio proporciona scripts de Python (Linux, Python 3.11, CUDA Toolkit y compilador C++). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Paidex pertenece a la categoria de modelos vision-language-action para manipulacion diestra, donde alternativas habituales serian modelos como OpenVLA o RT-2, pero no se dispone de datos de comparacion en la informacion suministrada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de accion, el riesgo se manifiesta como trayectorias incorrectas o inseguras.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia no esta indicada; el autor remite a THIRD_PARTY.md para los componentes incluidos, por lo que el uso comercial debe verificarse antes de produccion.
- El repositorio ocupa 117.7 GB, lo que implica requisitos significativos de almacenamiento para descargar todos los checkpoints.
- Los resultados de benchmarks corresponden a checkpoints especificos por benchmark, no a un unico modelo generalista.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/lsy2021/Paidex
- Project Page: https://primotion-ai.github.io/Paidex/
- Checkpoints 2B: https://huggingface.co/lsy2021/Paidex/tree/main/weights/2b
- Checkpoints 4B: https://huggingface.co/lsy2021/Paidex/tree/main/weights/4b
- Checkpoints 9B: https://huggingface.co/lsy2021/Paidex/tree/main/weights/9b
- Tokenizador RVQ: https://huggingface.co/lsy2021/Paidex/tree/main/weights/rvq
- Checkpoint HandsOn: https://huggingface.co/lsy2021/Paidex/tree/main/weights/handson
- Checkpoint DexJoCo-X: https://huggingface.co/lsy2021/Paidex/tree/main/weights/dexjoco-x
- Checkpoint Bench2Dex: https://huggingface.co/lsy2021/Paidex/tree/main/weights/bench2dex
