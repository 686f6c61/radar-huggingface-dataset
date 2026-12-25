# Hooshaai/bert-spectron-sst2

## Resumen

`Hooshaai/bert-spectron-sst2` es un checkpoint de BERT-Base (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de sus 12 capas han sido sustituidos por el mecanismo `spectron`, una atencion subcuadratica de complejidad efectiva O(N) u O(N log N) procedente de la libreria NeuralOps. El modelo esta ajustado y destilado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, sobre textos en ingles.

El autor es Hoosha AI (Mohammad Taha Majlesi) y el modelo se distribuye bajo licencia MIT. Su relevancia practica reside en que demuestra un protocolo de destilacion de representaciones en cache offline (sin reservar VRAM del profesor) que recupera de forma sustancial el rendimiento de la arquitectura cuadratica original: parte de un 72,48 % de precision antes de la destilacion y alcanza un 88,76 % tras ella, frente al 91,63 % del BERT-Base profesor.

El repositorio no contiene los pesos completos del modelo base, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), que se aplican sobre `bert-base-uncased` en tiempo de carga mediante codigo remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion subcuadratica `spectron` en las 12 capas |
| Parametros totales | 110M (modelo base BERT-Base); peso descargado ~55 MB en FP16 (solo atencion y cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentacion proporcionada (BERT-Base estandar: 512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza la atencion multi-cabeza clasica (coste O(N^2)) por el mecanismo `spectron`, con escalado subcuadratico O(N) u O(N log N). El repositorio serializa solo los parametros entrenados de atencion y la cabeza de clasificacion; el resto de los pesos congelados de BERT-Base se inicializan dinamicamente en la carga mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento se realizo con el protocolo de destilacion de representaciones en cache de NeuralOps, en dos fases: alineacion de subespacios ocultos (stage 1) y destilacion por divergencia KL de logits mas entropia cruzada de la tarea (stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 51,6 segundos, con 256 pasos de optimizacion, un throughput efectivo de 40.658,2 tokens/s y un pico de VRAM de 7.673 MB. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset, salvo que se uso GLUE/SST-2.

## Capacidades

- Clasificacion binaria de secuencias (sentimiento positivo/negativo) en ingles, tarea SST-2.
- Razonamiento textual limitado al encoder BERT-Base subyacente; no es un modelo generativo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; solo ingles.
- Capacidad especial: atencion subcuadratica `spectron` con menor coste computacional asintotico que la atencion cuadratica estandar.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria directamente desde `AutoModelForSequenceClassification`, apropiado para pipelines de moderacion o monitorizacion de opinion.
- Clasificacion de tickets de soporte por polaridad: util como primera capa de triaje para detectar clientes insatisfechos antes de enrutar a agentes humanos.
- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para comparar mecanismos de atencion eficiente frente a BERT-Base estandar en GLUE.
- Destilacion de conocimiento: el protocolo de cache offline descrito permite reproducir el entrenamiento en hardware de consumo (RTX 3090) sin VRAM adicional para el profesor.
- Clasificacion de comentarios en redes sociales: la naturaleza binaria y ligera del modelo lo hace adecuado para procesar volumenes moderados en servidores con poca memoria.
- Base para fine-tuning en tareas de clasificacion de texto en ingles: al heredar la arquitectura BERT-Base, puede adaptarse a otros datasets de clasificacion con cabezas nuevas.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`spectron`) | Estudiante post-KD |
|---|---:|---:|---:|
| Precision GLUE SST-2 | 91,63 % | 72,48 % | 88,76 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3225 |
| Delta de precision | — | — | +16,28 % |

La evaluacion se realizo sobre el split de validacion de SST-2 (872 muestras de clasificacion binaria). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso descargado es de ~55 MB en FP16; al cargar el BERT-Base completo subyacente, el uso de memoria ronda los 400-500 MB en FP16, aunque no se documenta una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente para inferencia; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, o la API de carga del hub de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se documentan cifras de inferencia; en entrenamiento se reportan 40.658,2 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-spectron-sst2` | 110M (solo atencion ~55 MB) | no disponible | 88,76 % (post-KD) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` | 110M | 512 tokens | 91,63 % (profesor, segun la model card) | Apache 2.0 | Hugging Face |
| BERT-Base fine-tuned en SST-2 (referencia estandar) | 110M | 512 tokens | ~93 % (referencia habitual de la literatura GLUE) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Precision inferior al profesor: 88,76 % frente a 91,63 %, lo que supone una perdida de 2,87 puntos porcentuales en SST-2.
- Solo ingles; no hay capacidades multilingues.
- Tarea unica: el modelo esta especializado en clasificacion binaria de sentimiento y no es generativo.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que anade dependencias y riesgo de ejecucion de codigo remoto en produccion.
- El repositorio no incluye los pesos completos de BERT-Base; la carga depende de descargar `bert-base-uncased` por separado, lo que puede fallar en entornos sin acceso a Hugging Face.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo/ironia.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; conviene validar en el dominio objetivo antes de desplegar.
- El autor y la organizacion son poco conocidos y el modelo tiene 38 descargas y 0 likes; no hay validacion independiente de los resultados reportados.
- La documentacion menciona dos identificadores de repositorio distintos (`tahamajs/bert-spectron-sst2` y `Hooshaai/bert-spectron-sst2`), lo que puede causar confusion en la carga.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-spectron-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
