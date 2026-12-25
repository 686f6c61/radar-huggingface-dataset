# Hooshaai/bert-optimized-hybrid-attention-sst2

## Resumen

`bert-optimized-hybrid-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `optimized_hybrid_attention` de la libreria NeuralOps. El modelo esta ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como pesos modulares de solo atencion mas cabeza de clasificacion, en lugar de un checkpoint completo.

Lo desarrolla el autor Hooshaai (Mohammad Taha Majlesi) y se publica bajo licencia MIT. Su relevancia practica reside en dos puntos: propone una serializacion de pesos de ~55 MB en FP16 que se reconstruye sobre los pesos congelados de BERT-Base, y reporta una precision de 91,63 % en la particion de validacion de SST-2 (872 muestras) tras un proceso de destilacion por alineamiento de representaciones en cache.

El modelo es de proposito especifico: no es un modelo generativo ni multilingue, sino un clasificador de sentimiento en ingles con arquitectura de atencion subcuadratica experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder de 12 capas) con atencion `optimized_hybrid_attention` subcuadratica |
| Parametros totales | ~110 M (base BERT-Base); el repo almacena solo pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar de complejidad O(N^2) por `optimized_hybrid_attention`, que segun la model card ofrece una complejidad operativa efectiva de O(N) o O(N log N). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el checkpoint original; el repositorio solo contiene los parametros de atencion destilados y el adaptador de tarea.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineamiento offline de representaciones del profesor (sin asignar VRAM al profesor durante el entrenamiento) en dos etapas: alineamiento de subespacio oculto y posteriormente KL de logits mas entropia cruzada de la tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 59,4 s, con 185 pasos de optimizacion, un throughput efectivo de 25.534,7 tokens/s y un pico de VRAM de 9.664 MB. El conjunto de evaluacion es la particion de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de dos clases.
- Inferencia sobre secuencias de texto mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular mediante la API `load_pretrained_bert` de NeuralOps, especificando `attention_type="optimized_hybrid_attention"`.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio ni tool calling.
- No soporta modo de razonamiento ni etiquetas think.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Analisis de sentimiento de resenas de producto: el modelo clasifica resenas cortas en positivo o negativo con una precision reportada del 91,63 % en SST-2, adecuado para pipelines de moderacion o agregacion de opiniones en ingles.
- Monitorizacion de redes sociales: clasificacion por lotes de menciones y comentarios en ingles para detectar polaridad antes de escalar a analisis mas profundo.
- Enrutamiento de tickets de soporte: uso de la salida binaria para priorizar quejas o feedback negativo hacia colas de atencion humana.
- Filtrado previo en pipelines de datos: descarte o etiquetado rapido de textos con polaridad clara antes de alimentar un modelo generativo mayor.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `optimized_hybrid_attention` frente a atencion cuadratica estandar en una tarea GLUE concreta.
- Prototipado de destilacion eficiente en memoria: el protocolo de cache offline de representaciones permite reproducir el ajuste en GPUs de consumo (RTX 3090) con un pico de 9,7 GB.
- Integracion ligera en entornos con almacenamiento limitado: al descargar solo ~55 MB de pesos de atencion, el despliegue es viable en contenedores pequenos que reconstruyen BERT-Base desde cache local.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 91,63 % | 91,63 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3081 | convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card no incluye comparaciones con otros modelos de atencion subcuadratica.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de 9.664 MB en FP16 con el protocolo de destilacion; la inferencia de un BERT-Base de ~110 M en FP16 requiere del orden de 1-2 GB, aunque la model card no publica cifras de inferencia.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la GPU usada para el entrenamiento; cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente para inferencia en FP16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores; no hay mediciones publicadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la API `neuralops.hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos modular (solo atencion) no es compatible directamente con esos motores sin reconstruir el modelo completo.
- Latencia y throughput: durante el entrenamiento se registro un throughput efectivo de 25.534,7 tokens/s en RTX 3090; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-optimized-hybrid-attention-sst2` | ~110 M (base) | no disponible | 91,63 % | MIT | Hugging Face, pesos modulares ~55 MB |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| Modelos de atencion subcuadratica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoria (atencion subcuadratica aplicada a BERT) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no es un modelo de proposito general.
- La precision reportada (91,63 %) coincide exactamente con la del profesor, lo que sugiere que la ganancia de eficiencia no viene acompanada de mejora de calidad; conviene validar de forma independiente en datos propios.
- La entropia cruzada del estudiante destilado (0,3081) es peor que la del profesor (0,2428), lo que indica una calibracion de probabilidades menos fiable.
- La evaluacion se limita a 872 muestras de validacion de SST-2; no hay evaluacion en otros dominios ni en otros idiomas.
- El modelo requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica revisar el codigo antes de usarlo en produccion.
- Los pesos son modulares: sin los pesos congelados de `bert-base-uncased` el checkpoint no es funcional por si solo.
- La libreria `neuralops` y el repositorio GitHub asociado son proyectos de autor unico con pocas descargas (37) y sin validacion externa conocida; el soporte y mantenimiento a largo plazo no estan garantizados.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de clasificaciones erroneas en textos con sarcasmo, negaciones complejas o dominios alejados de resenas.
- No hay informacion sobre sesgos demograficos o de dominio del modelo.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-optimized-hybrid-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base BERT-Base uncased: https://huggingface.co/bert-base-uncased
