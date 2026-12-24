# anatolicvs/qwen3-vl-2b-construction-policy-lora

## Resumen
Se trata de un conjunto de tres adaptadores LoRA (uno por semilla) sobre el modelo base Qwen3-VL-2B-Instruct, publicado por el usuario anatolicvs. El modelo recibe dos fotogramas de una camara de obra separados por un segundo y devuelve un unico objeto JSON con la fase de trabajo de la maquina y las cajas delimitadoras de la pila, el vertido, el cazo y la propia maquina. El objetivo es investigacion y educacion dentro de un proyecto de vision para maquinaria de construccion, con foco en modelos pequenos que puedan ejecutarse en un flujo de camara en vivo.

La propuesta resuelve el problema de llevar a un flujo en tiempo real el etiquetado de un "profesor" mucho mayor: Qwen3.5-397B-A17B-FP8, demasiado grande para una camara en directo, etiqueta los clips y un estudiante de 2B aprende de esas etiquetas mediante destilacion y LoRA. El adaptador ocupa unos 69,8 MB por semilla (209,4 MB en total) y se distribuye bajo licencia Apache-2.0. Las maquinas entrenadas son `wheel_loader` (cargadora de ruedas) y `excavator` (excavadora).

Es relevante ahora porque demuestra una receta reproducible (rank 16, dos videos publicos, 238 clips por estudiante, tres semillas) que acerca la calidad de cajas del profesor (IoU medio 0,67) a un modelo 2B (IoU medio 0,64-0,65) con latencia compatible con un flujo de video, aunque con una fiabilidad de fase muy limitada (0,38-0,42 frente a 0,52 del profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language multimodal Qwen3-VL-2B-Instruct |
| Parametros totales | Modelo base de 2B (2 mil millones); adaptador LoRA: no disponible el detalle exacto, fichero de 69,8 MB por semilla |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador son safetensors en precision de entrenamiento; el uso mostrado emplea bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo cubre los ficheros del adaptador; los videos de entrenamiento no tienen licencia declarada) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) con `adapter_config.json` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 acoplado a Qwen3-VL-2B-Instruct, que es un modelo de lenguaje multimodal con vision (vision-language) que procesa imagen y texto para generar texto. El adaptador se entrena sobre prompt con schema predefinido: dos imagenes (un segundo de separacion, redimensionadas a 640x360) y un prompt de chat construido por `schema.messages`, con el nombre de la maquina (`wheel_loader` o `excavator`). La salida es un unico objeto JSON con la fase de trabajo y las cuatro cajas `[x1, y1, x2, y2]` normalizadas en rango 0-1000 respecto al ancho y alto del fotograma.

El entrenamiento consistio en destilar etiquetas de un profesor Qwen3.5-397B-A17B-FP8 que etiqueto los clips de dos videos publicos de Physical Intelligence. Cada estudiante aprendio de 238 clips con LoRA rank 16, learning rate 2e-4 y batch 32. Se retuvieron dos planos completos de camara (59 clips) como validacion y se tomo el checkpoint de la epoca con menor perdida sobre ellos. Se entrenaron tres semillas (`seed0`, `seed1`, `seed2`) usando los trabajos de Slurm 26245055 (semillas 0 y 1) y 26239142 (semilla 2), con el codigo en `integrations/policy_api` del repositorio `intelligentmachinevision`. Las tareas de generacion se evaluaron con vLLM y decodificacion guiada.

## Capacidades
- Entrada multimodal imagen-texto: dos fotogramas de una camara (separados por un segundo) y texto de prompt.
- Generacion de un objeto JSON estructurado con la fase de trabajo de la maquina y cajas delimitadoras de pila, vertido, cazo y maquina.
- Deteccion de objetos especifica de maquinaria de construccion (cargadora de ruedas y excavadora).
- Regresion de cajas normalizadas en escala 0-1000.
- Salida generada con decodificacion guiada (evaluacion con vLLM) para respetar el formato JSON.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.
- No se declara modo de razonamiento extendido ni etiquetas think en la informacion proporcionada.

## Casos de uso
- Monitorizacion de fase de trabajo en obra: el adaptador clasifica la fase de una cargadora o excavadora a partir de dos fotogramas consecutivos, permitiendo un registro automatizado de actividad sin etiquetado manual. Es adecuado porque consume un JSON directamente tipado, aunque la fiabilidad de fase es baja (0,38-0,42 en test).
- Deteccion y seguimiento aproximado de la maquina y su entorno: las cajas de maquina, pila, vertido y cazo permiten un recuento basico de objetos en el encuadre y un analisis de ocupacion. El IoU medio de 0,64-0,65 lo hace util para analisis de investigacion, no para control preciso.
- Investigacion academica en destilacion de modelos vision-language: sirve de referencia reproducible para comparar destilacion profesor 397B a estudiante 2B, con tres semillas y logs de entrenamiento incluidos.
- Educacion y practica con PEFT: el ejemplo de carga con `PeftModel.from_pretrained` y `AutoModelForImageTextToText` sirve para ensenar a cargar adaptadores LoRA sobre modelos multimodales.
- Prototipado de pipelines de vision en obra en borde: el estudiante 2B esta pensado para responder lo bastante rapido para un flujo de camara, segun el propio autor, sirviendo para validar arquitecturas antes de escalar a modelos mayores.
- Punto de partida para nuevos dominios: el schema y el pipeline de etiquetado por profesor pueden reutilizarse con otros videos para generar adaptadores especificos de maquina o de tarea.
- Evaluacion comparativa con otros adaptadores de la familia: permite comparar contra `florence-2-construction-boxes-lora` y `nemotron-vla-so101-metaworld` en deteccion y accion en construccion.

## Benchmarks y rendimiento
Resultados publicados en la model card (test: 108 clips con fase de referencia y 35 clips con 114 cajas de referencia; etiquetas de referencia generadas por un asistente de programacion con IA y no revisadas por personas; medidos con vLLM y decodificacion guiada):

| Modelo | Fase correcta | IoU medio de cajas |
|---|---|---|
| Sin entrenamiento | 0,09 | 0,00 |
| `seed0` | 0,39 | 0,64 |
| `seed1` | 0,42 | 0,65 |
| `seed2` | 0,38 | 0,64 |
| Profesor (397B) | 0,52 | 0,67 |

No se publican otros resultados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica ademas que el cazo es la caja mas debil, con un IoU medio de 0,43 en cada semilla.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base es de 2B parametros; el uso mostrado en la model card carga el base en bfloat16 y encima un LoRA de 69,8 MB. El ejemplo usa `torch.cuda` sin indicar VRAM medida; no se dispone de cifras de consumo publicadas.
- GPU recomendadas: no se indican modelos concretos en la informacion. El ejemplo de uso apunta a una GPU CUDA con bfloat16.
- Ejecucion en GPU de consumo: no confirmada; la model card no publica resultados en tarjetas consumer (RTX 4090 u otras).
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial) y vLLM con decodificacion guiada (usado en la evaluacion). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras. La model card afirma que el estudiante 2B "responde lo bastante rapido para un flujo de camara", sin datos numericos.
- Tamano del conjunto: 9 ficheros, 209,4 MB en total; 3 `adapter_model.safetensors` de 69,8 MB, 3 `adapter_config.json` de 1,2 KB y 3 `train.json` de unos 26 KB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la fila de prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct + este LoRA (seed0-2) | 2B | no disponible | Fase 0,38-0,42; IoU 0,64-0,65 | Apache-2.0 (adaptador) | Hugging Face, Kaggle |
| Qwen3.5-397B-A17B-FP8 (profesor) | 397B (MoE, A17B activos) | no disponible | Fase 0,52; IoU 0,67 | Apache-2.0 | Hugging Face |
| Florence-2 construction boxes LoRA | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron VLA SO101 metaworld | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos detallados de los modelos comparables en la informacion proporcionada; los dos ultimos se mencionan en la model card como referencias de la misma linea de trabajo.

## Limitaciones y advertencias
- Sesgo y dominio muy restringido: los datos de entrenamiento son dos videos cortos con una cargadora y una excavadora; otras obras y otras maquinas no estan probadas con estos ficheros.
- La fase de trabajo es incorrecta en mas de la mitad de los clips de prueba (mejor semilla: 0,42 correcta).
- El cazo es la caja mas debil, con IoU medio de 0,43 por semilla.
- Las etiquetas de referencia del conjunto de test fueron generadas por un asistente de programacion con IA y no fueron revisadas por personas, lo que introduce incertidumbre en todas las metricas publicadas.
- Los videos de entrada (Physical Intelligence) no tienen licencia declarada; la Apache-2.0 solo cubre los ficheros del adaptador. Los derechos de las imagenes siguen siendo de su propietario.
- Restriccion de seguridad explicita del autor: no usar las respuestas para controlar una maquina; ningun robot real se ha probado con este modelo.
- No se declaran idiomas soportados ni capacidades de tool calling o agentes; no asumir su disponibilidad.
- El contexto maximo, el comportamiento cuantizado y los datos de latencia en produccion no estan publicados.

## Enlaces
- Hugging Face: <https://huggingface.co/anatolicvs/qwen3-vl-2b-construction-policy-lora>
- Kaggle: <https://www.kaggle.com/models/aytacozkan/qwen3-vl-2b-construction-policy-lora>
- Codigo y leccion: <https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/policy_api>
- Repositorio principal: <https://github.com/anatolicvs/intelligentmachinevision>
- Modelo base: <https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct>
- Profesor: <https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8>
- Video cargadora: <https://website.pi-asset.com/api/actor-daytime-cropped.mp4>
- Video excavadora: <https://website.pi-asset.com/api/actorlabs.mp4>
- Adaptador comparable (Florence-2): <https://huggingface.co/anatolicvs/florence-2-construction-boxes-lora>
- VLA comparable: <https://huggingface.co/anatolicvs/nemotron-vla-so101-metaworld>
