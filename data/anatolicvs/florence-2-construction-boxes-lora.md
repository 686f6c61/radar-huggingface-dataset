# anatolicvs/florence-2-construction-boxes-lora

## Resumen

Florence-2 construction boxes LoRA es un adaptador LoRA de rango bajo desarrollado por el usuario anatolicvs sobre el modelo base Florence-2-large de Microsoft (a traves del port comunitario florence-community). Resuelve una tarea muy concreta: deteccion open-vocabulary de maquinaria y materiales de construccion en fotogramas de camaras de obra, recibiendo una frase como "loader bucket" y devolviendo una unica caja delimitadora.

El adaptador se entreno mediante destilacion desde el modelo profesor Qwen3.5-397B-A17B-FP8, que genero las anotaciones sobre 1023 ejemplos extraidos de dos videos publicos. Con solo 7,1 MB de pesos, mejora el rendimiento del Florence-2-large sin ajuste en la tarea: el IoU medio de caja pasa de 0,60 a 0,78 en un conjunto de prueba de 114 cajas de referencia en 35 fotogramas.

Es relevante como ejemplo de destilacion practica de un VLM grande hacia un adaptador ligero sobre un modelo compacto de vision-lenguaje, y por su licencia Apache-2.0 en los ficheros del adaptador. El autor lo declara explicitamente como material de investigacion y educacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre capas de atencion de Florence-2-large (transformer vision-lenguaje encoder-decoder) |
| Parametros totales | No disponible para el adaptador; 7,1 MB en `adapter_model.safetensors` (modelo base Florence-2-large, tamano no especificado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado por el autor; el ejemplo de uso carga el base en float16. Compatible con las cuantizaciones que soporte Florence-2-large via transformers |
| Idiomas soportados | No disponible (las frases de entrenamiento estan en ingles: `pile of gravel`, `dump truck`, `loader bucket`, `wheel loader`, `pile of soil`, `second pile of soil`, `excavator bucket`, `excavator`) |
| Licencia | Apache-2.0 (solo para los ficheros del adaptador; los videos de entrenamiento no tienen licencia declarada) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado a las capas de atencion de Florence-2-large, un modelo multimodal encoder-decoder especializado en tareas de vision (deteccion, grounding, captioning) mediante tokens de localizacion. La tarea objetivo es `<OPEN_VOCABULARY_DETECTION>`: el modelo recibe una imagen y una frase, y genera tokens de localizacion de Florence-2 en el rango 0-999 que se decodifican en una caja delimitadora. La perdida ignora los tokens del prompt, entrenando solo las respuestas.

El entrenamiento se hizo por destilacion: el profesor Qwen3.5-397B-A17B-FP8 dibujo las cajas sobre fotogramas de dos videos publicos de Physical Intelligence (un cargador de ruedas y una excavadora), generando 1023 ejemplos. Hiperparametros: learning rate 1e-4, batch 64, 5 epocas, job de Slurm 26237187. El codigo de entrenamiento esta en el repositorio `integrations/policy_api` de github.com/anatolicvs/intelligentmachinevision y la configuracion en `slurms/policy_api_pipeline.sh`.

## Capacidades

- Deteccion open-vocabulary de objetos con prompt textual: devuelve una caja delimitadora para una frase dada (`pile of gravel`, `dump truck`, `loader bucket`, `wheel loader`, `pile of soil`, `second pile of soil`, `excavator bucket`, `excavator`).
- Localizacion sobre fotogramas de video estaticos (una imagen por inferencia).
- Decodificacion en tokens de localizacion 0-999 propios de Florence-2, con post-procesado integrado en el processor.
- Hereda del base Florence-2-large las capacidades generales de vision-lenguaje, aunque el adaptador solo ha sido entrenado para la tarea de deteccion open-vocabulary descrita.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa en el adaptador.
- No tiene capacidades de audio ni de thinking mode.

## Casos de uso

- Monitorizacion de obra con camaras fijas: el adaptador detecta cargadores, excavadoras, camiones y cucharas en fotogramas capturados periodicamente, permitiendo registrar presencia de maquinaria por franja horaria. Adecuado porque reduce el coste de un VLM grande a un adaptador de 7 MB sobre un modelo desplegable en GPU consumer.
- Conteo de vehiculos y maquinaria en entrada/salida de obra: consultas como `dump truck` o `wheel loader` sobre frames de camara de acceso dan cajas localizables para generar eventos de paso.
- Estimacion de ocupacion de zonas de acopio: las frases `pile of gravel` y `pile of soil` permiten localizar acopios, aunque el rendimiento en pilas es bajo (ver limitaciones), por lo que el uso realista es asistido por revision humana.
- Etiquetado asistido de datasets de vision para obra: el modelo precajona objetos sobre nuevos fotogramas para acelerar la anotacion manual en pipelines de reentrenamiento.
- Prototipado de pipelines de vision para robotica de obra: integracion con el repositorio `integrations/policy_api` para experimentar con politicas basadas en deteccion sobre imagenes de camara.
- Docencia e investigacion en destilacion de VLMs: sirve como caso reproducible de destilacion desde un modelo de 397B con etiquetado automatico por un profesor y adaptacion LoRA sobre Florence-2.
- Auditoria ligera de presencia de maquinaria en archivos de video historicos: procesando fotogramas con `num_beams=3` y `max_new_tokens=64` se obtiene una caja por consulta y frame, util para inventarios aproximados.

## Benchmarks y rendimiento

| Modelo | Mean box IoU |
|---|---|
| Florence-2-large sin entrenamiento | 0,60 |
| Florence-2-large con este adaptador LoRA | 0,78 |

Detalle por categoria del adaptador (sobre 9 cajas de referencia para pilas y el resto para las otras clases):

| Clase | Mean IoU |
|---|---|
| Pila de material (pile) | 0,07 |
| Camion de vertido (dump) | 0,90 |
| Cuchara (bucket) | 0,68 |
| Maquina (machine) | 0,94 |

El conjunto de prueba contiene 114 cajas de referencia en 35 fotogramas del final de los mismos dos videos de entrenamiento. Las etiquetas de referencia fueron generadas por un VLM general y no fueron verificadas por una persona, por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- El adaptador ocupa 7,1 MB; el requisito real lo marca Florence-2-large, cuyos pesos en float16 ocupan varias GB (tamano exacto no disponible en la informacion).
- GPU recomendadas: cualquier GPU con VRAM suficiente para Florence-2-large en float16; el ejemplo del autor usa CUDA con `dtype=torch.float16`. No se especifican modelos concretos de GPU.
- Cabe en GPU consumer si Florence-2-large en float16 o cuantizado cabe en la VRAM disponible; no hay medidas aportadas.
- Opciones de despliegue: transformers + peft (unico flujo documentado por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `num_beams=3`, `do_sample=False` y `max_new_tokens=64`, lo que implica decodificacion determinista con beam search.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Florence-2-large sin adaptador | Base VLM | No disponible | No disponible | IoU 0,60 en la prueba del autor | MIT | Hugging Face |
| Este adaptador LoRA | Adaptador PEFT | 7,1 MB de pesos | No disponible | IoU 0,78 en la prueba del autor | Apache-2.0 (solo adaptador) | Hugging Face |
| Qwen3.5-397B-A17B-FP8 | VLM profesor | 397B totales / 17B activos | No disponible | Usado como anotador, sin metrica publicada aqui | Apache-2.0 | Hugging Face |

No se han identificado otros adaptadores comparables de deteccion open-vocabulary para construccion en la informacion disponible.

## Limitaciones y advertencias

- No detecta pilas de material con fiabilidad: IoU medio 0,07 sobre 9 cajas de referencia. El resto de clases alcanza 0,90 (dump), 0,68 (bucket) y 0,94 (machine).
- Los datos de entrenamiento son dos videos cortos con un cargador de ruedas y una excavadora; otras obras, maquinas y condiciones de iluminacion no estan probadas.
- El modelo devuelve siempre una caja, incluso cuando el objeto no esta en el fotograma; no hay mecanismo de absteccion.
- Las etiquetas de prueba fueron generadas por un VLM general sin revision humana, por lo que la metrica reportada puede estar sesgada hacia los errores del anotador.
- Los videos de entrenamiento de Physical Intelligence no tienen licencia declarada; la Apache-2.0 del repositorio cubre solo los ficheros del adaptador. Cualquier uso industrial debe revisar los derechos sobre los datos de origen.
- El autor lo declara como material de investigacion y educacion, no para produccion.
- No hay datos sobre idiomas soportados ni sobre comportamiento con prompts fuera de las ocho frases de entrenamiento.
- Riesgo de alucinacion de cajas: al no incluir una clase "nada" en el entrenamiento, el modelo localizara objetos inexistentes en escenas no vistas.
- No se documenta el contexto maximo ni el comportamiento con imagenes de alta resolucion distintas de las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/florence-2-construction-boxes-lora
- Modelo base: https://huggingface.co/florence-community/Florence-2-large
- Profesor de anotacion: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Codigo de entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/policy_api
- Video de cargador de ruedas (Physical Intelligence, sin licencia declarada): https://website.pi-asset.com/api/actor-daytime-cropped.mp4
- Video de excavadora (Physical Intelligence, sin licencia declarada): https://website.pi-asset.com/api/actorlabs.mp4
