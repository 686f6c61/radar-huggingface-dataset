# Hooshaai/bert-padre-attention-sst2

## Resumen

`Hooshaai/bert-padre-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `padre_attention` de la libreria NeuralOps. El modelo esta especializado en analisis de sentimiento binario sobre la tarea SST-2 del benchmark GLUE y ha sido destilado mediante el protocolo de destilacion de representaciones en cache de NeuralOps, sin asignacion de VRAM para el profesor.

La relevancia practica del checkpoint es doble. Por un lado, demuestra que un mecanismo de atencion subcuadratico (complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la atencion multi-cabeza estandar) puede igualar casi exactamente al profesor BERT-Base en SST-2: 91,51 % de precision frente al 91,63 % del baseline, una diferencia de -0,23 puntos porcentuales. Por otro lado, el repositorio aplica una serializacion modular de solo atencion: en lugar de redistribuir los 450 MB del BERT base congelado, publica unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), que el codigo remoto recompone sobre `bert-base-uncased` al cargar.

El modelo lo desarrolla Hoosha AI (Mohammad Taha Majlesi) y se distribuye bajo licencia MIT. Es un modelo solo para ingles, con 110 millones de parametros efectivos heredados de BERT-Base, y su uso previsto es la inferencia de clasificacion de texto, no la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `padre_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (heredados de `bert-base-uncased`); el repo publica solo ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estandar admite hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo atencion + cabeza, FP16); requiere `trust_remote_code=True` y reconstruye el base desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, 110 M de parametros) y reemplaza la atencion softmax cuadratica por `padre_attention`, un mecanismo de atencion subcuadratico con escalado efectivo O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion.

El entrenamiento sigue el Protocolo de Destilacion de Representaciones en Cache de NeuralOps, ejecutado en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif). El proceso consta de dos etapas: alineacion de subespacio oculto en la etapa 1 y KL sobre logits mas entropia cruzada de la tarea en la etapa 2. Se completaron 210 pasos de optimizacion en 49,4 segundos, con un rendimiento efectivo de 34.854,9 tokens por segundo y un pico de VRAM de 8.615 MB. El profesor se evalua de forma offline mediante representaciones en cache, de modo que no consume VRAM durante la destilacion. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, tarea SST-2.
- Clasificacion de secuencias cortas y medias con la cabeza `AutoModelForSequenceClassification`.
- Atencion subcuadratica que reduce el coste computacional frente a la atencion cuadratica estandar en secuencias largas dentro del limite de contexto de BERT.
- Carga modular: el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica los parametros de atencion destilados.
- Integracion con la API de NeuralOps Hub (`load_pretrained_bert`, `load_surgeried_model`) y con `transformers` mediante `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas en ingles en positivo o negativo con una precision de 91,51 % en SST-2, adecuado para pipelines de moderacion y analitica de opinion a escala.
- Monitorizacion de redes sociales: clasificacion de tuits y comentarios en tiempo casi real; el checkpoint de ~55 MB mas el base congelado cabe en GPU consumer y permite alto throughput por lote.
- Enrutamiento de tickets de soporte: uso de la salida binaria para priorizar quejas frente a comentarios neutros o positivos antes de pasarlos a un clasificador multiclase o a un LLM.
- Filtrado de datos para entrenamiento: preetiquetado de corpus en ingles para separar sentimiento positivo y negativo antes de un etiquetado fino posterior.
- Investigacion en atencion subcuadratica: referencia reproducible para comparar `padre_attention` frente a atencion cuadratica estandar en una tarea GLUE concreta, con telemetria de destilacion publicada.
- Evaluacion comparativa de destilacion: linea base para medir la perdida de precision al sustituir la atencion de un transformer preentrenado por un mecanismo eficiente, util en estudios de eficiencia.
- Servicio de inferencia ligero en CPU o GPU de gama baja: al publicar solo los pesos de atencion y la cabeza, la huella de descarga es minima y el despliegue en entornos con almacenamiento limitado es viable.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`padre_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 91,74 % | 91,51 % | -0,23 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2791 | Convergida |

Telemetria de entrenamiento: 49,4 s, 210 pasos, 34.854,9 tokens/s, pico de VRAM de 8.615 MB en una RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero al cargarse se reconstruye el BERT base completo de 110 M de parametros (~440 MB en FP16), por lo que la huella real en memoria ronda los 500 MB en FP16 y menos de 300 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor reporta entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB con pico de 8.615 MB, pero la inferencia es mucho mas ligera.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps Hub (`load_pretrained_bert`, `load_surgeried_model`) y, al ser un BERT estandar en su base, exportacion a ONNX o TorchScript es viable; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; el autor solo publica throughput de entrenamiento (34.854,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (precision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-padre-attention-sst2` | 110 M (base) + atencion modular | No disponible (BERT estandar: 512) | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % en literatura | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % en literatura | Apache 2.0 | Hugging Face, `transformers` estandar |

La ventaja diferencial del modelo de Hoosha AI es el mecanismo de atencion subcuadratico y la serializacion modular de pesos; en precision SST-2 se situa en linea con los BERT-Base fine-tuned publicados, con una diferencia de -0,23 pp respecto a su profesor.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue ni evaluacion en otros idiomas.
- Especializado exclusivamente en clasificacion binaria de sentimiento SST-2; no es un modelo generativo ni un modelo de proposito general.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de resenas de cine (SST-2 procede de criticas cinematograficas).
- La carga requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica una revision de seguridad antes de usarlo en produccion.
- El repositorio depende de `bert-base-uncased` para reconstruir los pesos base; si ese modelo no esta disponible o cambia, la carga puede fallar.
- La longitud de contexto no esta documentada de forma explicita; se asume el limite estandar de BERT (512 tokens).
- La licencia MIT permite uso comercial, pero el codigo remoto y la libreria NeuralOps deben auditarse por separado.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad sobre los resultados reportados.
- Los resultados de SST-2 provienen de la model card del autor y no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-padre-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
