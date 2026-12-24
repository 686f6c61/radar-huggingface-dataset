# anatolicvs/florence-2-construction-boxes-lora

## Resumen

Florence-2-construction-boxes-lora es un adaptador LoRA sobre florence-community/Florence-2-large desarrollado por el usuario anatolicvs. El modelo resuelve una tarea de deteccion de objetos por vocabulario abierto en imagenes de obra: recibe un fotograma de camara de sitio y una frase como "loader bucket" y devuelve una unica caja delimitadora. Es el mejor detector de cajas del proyecto intelligentmachinevision, donde la geometria convierte una caja en un punto sobre el suelo y un error de caja se propaga a un objetivo erróneo.

El adaptador se entreno mediante destilacion desde el profesor Qwen3.5-397B-A17B-FP8, que dibujo las cajas sobre fotogramas de dos videos publicos de Physical Intelligence (una cargadora de ruedas y una excavadora), generando 1023 ejemplos de entrenamiento. Con rank 8 sobre las capas de atencion, el adaptador mejora el IoU medio de cajas de 0.60 (Florence-2-large sin entrenar) a 0.78 sobre 114 cajas de referencia en 35 fotogramas.

Es relevante como ejemplo reproducible de destilacion de un modelo visual de 397B parametros a un adaptador de 7.1 MB que se ejecuta sobre Florence-2-large, y porque el entrenamiento demuestra la importancia de usar tokens de localizacion (0-999) como formato de objetivo en lugar de texto libre. Su alcance es experimental y educativo, no de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Florence-2-large (transformer encoder-decoder vision-language) |
| Parametros totales | LoRA: no disponible (adapter_model.safetensors de 7.1 MB); modelo base Florence-2-large: no disponible |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Florence-2-large) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo para los archivos del adaptador; el modelo base Florence-2-large es MIT) |
| Formato de pesos | safetensors (PEFT LoRA adapter), con adapter_config.json y train.json; 3 archivos, 7.1 MB en total |

## Arquitectura y entrenamiento

Florence-2-large es un transformer encoder-decoder vision-language de Microsoft que trata las tareas de vision como generacion de texto con prompts unicos de tarea. Sobre el se aplica un adaptador LoRA de rank 8 en las capas de atencion, entrenado con learning rate 1e-4, batch 64 y 5 epochs. Los objetivos son tokens de localizacion de Florence-2 en el rango 0-999, y la perdida no penaliza el prompt, de modo que el adaptador solo aprende a predecir las cajas.

Los datos provienen de dos videos publicos de Physical Intelligence (una cargadora de ruedas y una excavadora) con 1023 ejemplos etiquetados por un asistente de programacion IA a partir de cajas dibujadas por el profesor Qwen3.5-397B-A17B-FP8. Las frases de entrenamiento son "pile of gravel", "dump truck", "loader bucket" y "wheel loader" para el primer video, y "pile of soil", "second pile of soil", "excavator bucket" y "excavator" para el segundo. La configuracion de entrenamiento se ejecuto en un job de Slurm identificado como 26237187.

## Capacidades

- Deteccion de objetos por vocabulario abierto (tarea `OPEN_VOCABULARY_DETECTION` de Florence-2) a partir de una imagen y una frase de texto.
- Salida de una unica caja delimitadora por consulta, codificada en tokens de localizacion 0-999.
- Reconocimiento de cuatro categorias de objetos de obra por video (dump truck, loader bucket, wheel loader, pile of gravel; excavator, excavator bucket, pile of soil, second pile of soil).
- Generacion de texto y de tokens de tarea heredada del modelo base Florence-2-large.
- Soporte de tool calling y multi-step reasoning: no disponible (el adaptador solo cubre la tarea de deteccion).
- Capacidades multilingues: no disponibles.
- Capacidad especial: destilacion desde un profesor de 397B parametros a un adaptador de 7.1 MB ejecutable sobre una GPU consumer.

## Casos de uso

- Deteccion de maquinaria en obras: el modelo recibe un fotograma de camara de sitio y consultas como "wheel loader" o "excavator" para localizar la maquina en la imagen; es adecuado porque el adaptador se entreno especificamente sobre ese tipo de escena y de maquinaria.
- Localizacion de cucharas y cubos: consultas "loader bucket" o "excavator bucket" devuelven la caja del implemento, util para el paso de geometria del proyecto intelligentmachinevision (conversion de caja a punto sobre el suelo).
- Seguimiento de camiones en obra: la consulta "dump truck" alcanza 0.90 de IoU medio, por lo que sirve para contar o seguir camiones en secuencias de video de sitio.
- Generacion de etiquetas para destilacion: el adaptador produce cajas de referencia que pueden servir como pseudoetiquetas para entrenar un modelo vision-language mas pequeno, como el comparado en el repositorio del autor (qwen3-vl-2b-construction-policy-lora).
- Investigacion y educacion: el adaptador es un ejemplo didactico de LoRA con formato de objetivo en tokens de localizacion, reutilizable en aulas y talleres de ajuste fino de modelos visuales.
- Evaluacion de pipelines de deteccion abierta: sirve como linea base experimental para medir el impacto de la sintesis de datos por profesor IA frente al modelo base sin ajustar (0.78 frente a 0.60 de IoU medio).

## Benchmarks y rendimiento

| Modelo | Mean box IoU |
|---|---|
| Florence-2-large sin entrenar | 0.60 |
| Con adaptador LoRA (anatolicvs) | 0.78 |

Por categoria en el adaptador (9 cajas de referencia para la pila): pila de material 0.07, dump truck 0.90, bucket 0.68, machine 0.94. La evaluacion usa 114 cajas de referencia en 35 fotogramas del final de los mismos dos videos; las etiquetas de referencia las marco un asistente de programacion IA y ninguna persona las reviso.

## Requisitos de hardware

- El adaptador suma 7.1 MB al modelo base; la VRAM la determina Florence-2-large, cuyo requisito exacto no esta documentado en la ficha del modelo.
- El codigo de ejemplo carga Florence-2-large en float16 y lo mueve a CUDA, con `PeftModel.from_pretrained` para cargar el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo usa CUDA con float16.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers con peft (documentado en el codigo del autor); vLLM, llama.cpp, Ollama o TGI no estan documentados.
- Latencia y throughput: no disponibles. El ejemplo genera con `max_new_tokens=64`, `num_beams=3` y `do_sample=False`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Florence-2-large sin entrenar | Base vision-language de Microsoft | No disponible | IoU medio 0.60 en la test del adaptador | MIT | Hugging Face (florence-community/Florence-2-large) |
| Florence-2-construction-boxes-lora | LoRA rank 8 sobre Florence-2-large | No disponible | IoU medio 0.78 | Apache-2.0 (adaptador) | Hugging Face y Kaggle |
| qwen3-vl-2b-construction-policy-lora | LoRA sobre Qwen3-VL-2B para politica de obra | No disponible | No disponible | No disponible | Hugging Face (anatolicvs/qwen3-vl-2b-construction-policy-lora) |

## Limitaciones y advertencias

- No localiza la pila de material: IoU medio de 0.07 sobre 9 cajas de referencia; las demas cajas llegan a 0.90 (dump), 0.68 (bucket) y 0.94 (machine).
- Los datos de entrenamiento son dos videos cortos con una cargadora y una excavadora; otros sitios y maquinas no estan probados.
- Siempre devuelve una caja, incluso cuando el objeto no esta en el fotograma, por lo que no hay mecanismo de rechazo.
- Las etiquetas de referencia de la evaluacion las genero un asistente de programacion IA y no fueron revisadas por una persona; las cifras deben considerarse preliminares.
- Los videos de entrenamiento (Physical Intelligence, 2026-10-13) no tienen licencia declarada; los derechos siguen siendo de su propietario y no se incluye ningun fotograma en el repositorio. Apache-2.0 cubre solo los archivos del adaptador.
- El modelo base Florence-2-large es de Microsoft con licencia MIT; el adaptador declara Apache-2.0.
- Uso previsto por el autor: investigacion y educacion; no hay evidencia de robustez para produccion fuera de sus dos videos.
- No hay datos de idiomas soportados ni de sesgos o riesgo de alucinacion especificos del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anatolicvs/florence-2-construction-boxes-lora
- Modelo base Florence-2-large: https://huggingface.co/florence-community/Florence-2-large
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Codigo y leccion en GitHub: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/policy_api
- Modelo comparable en Hugging Face: https://huggingface.co/anatolicvs/qwen3-vl-2b-construction-policy-lora
- Copia del modelo en Kaggle: https://www.kaggle.com/models/aytacozkan/florence-2-construction-boxes-lora
- Video de cargadora (Physical Intelligence): https://website.pi-asset.com/api/actor-daytime-cropped.mp4
- Video de excavadora (Physical Intelligence): https://website.pi-asset.com/api/actorlabs.mp4
