# Hooshaai/bert-cross-attention-sst2

## Resumen

`bert-cross-attention-sst2` es un checkpoint de clasificacion de secuencias publicado por Hoosha AI (Mohammad Taha Majlesi) que parte de `google-bert/bert-base-uncased` y sustituye los bloques de atencion softmax cuadratica de sus 12 capas por el mecanismo `cross_attention` de la libreria NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante un protocolo de destilacion de representaciones en cache, sin asignar VRAM al modelo profesor.

El interes practico esta en la serializacion modular: el repositorio no reempaqueta los ~450 MB de pesos base de BERT, sino que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB) y reconstruye el modelo base en tiempo de carga mediante codigo remoto. El autor reporta un 91,86 % de accuracy en la particion de validacion de SST-2, frente al 91,63 % del baseline `bert-base-uncased`, con una complejidad operativa subcuadratica O(N) u O(N log N) declarada.

Es una pieza de investigacion mas que un modelo listo para produccion: el pipeline es de clasificacion de texto, la licencia es MIT y el idioma soportado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `cross_attention` (subcuadratica) en las 12 capas, mas cabeza de clasificacion de secuencias |
| Parametros totales | ~110 M (base `bert-base-uncased`); los pesos serializados en el repo son solo de atencion y cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-base, sin confirmar por el autor) |
| Tipos de cuantizacion | FP16 (formato de serializacion `attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) con codigo remoto (`modeling_neuralops_bert.py`); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-base (12 capas, ~110 M de parametros) de Google y reemplaza la atencion multi-cabeza softmax estandar, de coste O(N^2), por el mecanismo `cross_attention` de NeuralOps, con una complejidad efectiva declarada de O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan automaticamente desde `bert-base-uncased` al cargar el modelo; el repositorio solo distribuye los parametros de atencion destilados y la cabeza de clasificacion.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineamiento de representaciones offline para evitar reservar VRAM al profesor. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif) durante 47,2 s, con 265 pasos de optimizacion en dos fases: alineamiento de subespacio oculto (etapa 1) y KL sobre logits mas entropia cruzada de la tarea (etapa 2). El rendimiento efectivo reportado es de 45 991,4 tokens/s y el pico de VRAM de 13 512 MB.

## Capacidades

- Clasificacion de texto binaria (analisis de sentimiento) en ingles, tarea SST-2 de GLUE.
- Atencion subcuadratica `cross_attention` con escalado O(N) u O(N log N) declarado frente a O(N^2) de MHA.
- Carga modular: reconstruccion del modelo a partir de pesos de atencion de ~55 MB mas el base congelado.
- Integracion con la API de Hugging Face `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Integracion con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo devuelve una etiqueta binaria (0 negativo, 1 positivo) sobre una unica frase o documento corto, adecuado para pipelines de monitorizacion de opinion a escala.
- Filtrado de toxicidad o moderacion preliminar en foros en ingles: como clasificador binario de polaridad permite priorizar colas de revision humana antes de pasar a modelos mayores.
- Enrutamiento de tickets de soporte: clasificar el tono del mensaje entrante para derivar a equipos de escalado cuando el sentimiento es negativo.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `cross_attention` frente a MHA estandar en una tarea GLUE concreta con el mismo backbone.
- Destilacion y ajuste eficiente en memoria: el formato de pesos de ~55 MB permite distribuir y versionar checkpoints de atencion sin duplicar el backbone de 450 MB en cada experimento.
- Prototipado docente o de laboratorio: ejemplo minimo de sustitucion de bloques de atencion en BERT con carga via codigo remoto y evaluacion en SST-2.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`cross_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2626 | Convergido |

Telemetria de entrenamiento declarada: RTX 3090 de 24 GB, 47,2 s, 265 pasos, 45 991,4 tokens/s, pico de 13 512 MB de VRAM. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-base en FP32 ocupa ~440 MB y en FP16 ~220 MB; los pesos de atencion serializados suman ~55 MB. En la practica, el modelo completo cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor valido el entrenamiento en una RTX 3090 de 24 GB, pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con codigo remoto personalizado complica su uso en servidores de inferencia estandar.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (45 991,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-cross-attention-sst2` | ~110 M (base) / ~55 MB serializados | No disponible | 91,86 % (reportado por el autor) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | ~110 M | 512 tokens | 91,63 % (baseline citado) | Apache 2.0 (modelo base) | Hugging Face, Transformers estandar |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos verificados de benchmarks para las alternativas en la informacion proporcionada, por lo que las cifras de SST-2 de terceros no se incluyen.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- Entrenado exclusivamente para clasificacion binaria de sentimiento en SST-2; no es un modelo generativo ni sirve para tareas fuera de ese dominio sin reentrenamiento.
- El codigo remoto (`trust_remote_code=True`) se ejecuta al cargar el modelo: implica un riesgo de seguridad y de reproducibilidad en entornos de produccion.
- La carga requiere descargar por separado el backbone `bert-base-uncased`; el repositorio de 0,5 GB no contiene todos los pesos necesarios de forma autocontenida.
- El autor reporta una mejora de +0,23 % sobre el baseline en 872 muestras de validacion, diferencia dentro del ruido estadistico habitual de SST-2; no debe interpretarse como una ventaja solida de rendimiento.
- La complejidad subcuadratica declarada (O(N) u O(N log N)) no viene acompanada de mediciones publicadas de latencia o memoria en secuencias largas.
- No se documentan sesgos conocidos, tasas de alucinacion (no aplica a un clasificador) ni evaluaciones fuera de SST-2.
- El modelo tiene 41 descargas y 0 likes en Hugging Face, sin revision por pares ni validacion independiente.
- La model card mezcla referencias a dos organizaciones (`Hooshaai` y `tahamajs`) y a dos identificadores de modelo distintos en los ejemplos de codigo, lo que puede causar errores al copiar y pegar.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del backbone base (`bert-base-uncased`, Apache 2.0) y del codigo de NeuralOps.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-cross-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
