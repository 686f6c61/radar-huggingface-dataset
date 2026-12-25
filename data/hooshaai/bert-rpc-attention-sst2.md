# Hooshaai/bert-rpc-attention-sst2

## Resumen

`Hooshaai/bert-rpc-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `rpc_attention` de la libreria NeuralOps. El modelo esta ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, en ingles. Lo publica la organizacion Hooshaai (Mohammad Taha Majlesi) bajo licencia MIT y libreria `neuralops`.

Su interes tecnico es doble. Por un lado, explora atencion subcuadratica de complejidad efectiva O(N) u O(N log N) frente a la O(N^2) de la atencion multi-cabeza estandar, lo que abre la puerta a contextos mas largos con menor coste. Por otro lado, emplea un protocolo de destilacion por representaciones en cache (sin asignar VRAM al modelo profesor) y serializa unicamente los pesos de atencion y la cabeza de clasificacion en FP16, con un peso de descarga de unos 55 MB, reconstruyendo los pesos congelados de BERT-Base en tiempo de carga.

El resultado declarado es una precision del 81,88 % en la particion de validacion de SST-2, frente al 51,26 % del estudiante sin destilar y el 91,63 % del profesor BERT-Base. Es, por tanto, un checkpoint experimental de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `rpc_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (arquitectura base BERT-Base); el repo solo almacena pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no especifica longitud maxima; el modelo base BERT-Base soporta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16), con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion cuadratica de las 12 capas por `rpc_attention`, un mecanismo de la Attention Zoo de NeuralOps cuya complejidad operativa efectiva es O(N) u O(N log N). La serializacion es modular: el repositorio no reempaqueta los 450 MB del BERT base congelado, sino solo los parametros de atencion y la cabeza de clasificacion (unos 55 MB en FP16); el codigo remoto inicializa los pesos base desde `bert-base-uncased` y aplica encima los parametros destilados.

El entrenamiento se realizo con el protocolo NeuralOps Cached Representation Distillation, que alinea representaciones del profesor de forma offline para evitar reservar VRAM del profesor durante el ajuste. Segun la model card, se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB (clusters Sharif HPC), con una duracion de 51,9 s, 230 pasos de optimizacion en dos etapas (alineamiento de subespacio oculto y luego KL de logits mas entropia cruzada de tarea), un throughput efectivo de 36.338,1 tokens/s y un pico de VRAM de 7.726 MB. La evaluacion se hizo sobre la particion de validacion de SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre frases y resenas cortas.
- Extraccion de representaciones de texto mediante el encoder BERT subyacente.
- Atencion subcuadratica con coste teorico lineal o casi lineal en la longitud de secuencia.
- Carga modular via `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en un pipeline de clasificacion por lotes con `AutoModelForSequenceClassification`.
- Filtrado de retroalimentacion en soporte tecnico: clasificar tickets o mensajes como positivos o negativos para priorizar escalados, aprovechando el bajo peso de descarga (~55 MB) para despliegues ligeros.
- Monitorizacion de marca en redes sociales: puntuar menciones en ingles a gran volumen; la atencion subcuadratica reduce el coste frente a BERT estandar en secuencias largas.
- Investigacion en atencion eficiente: servir como punto de partida reproducible para comparar `rpc_attention` con MHA en tareas GLUE y medir la brecha de precision frente al profesor.
- Destilacion y ajuste fino adicional: al cargar los pesos base congelados de `bert-base-uncased` y solo los adaptadores de atencion, es util como banco de pruebas para experimentos de distillation con poco presupuesto de VRAM.
- Clasificacion de encuestas o formularios abiertos en ingles: extraer polaridad de respuestas cortas en pipelines de analitica interna.

## Benchmarks y rendimiento

Evaluacion declarada en la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`rpc_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precision SST-2 | 91,63 % | 51,26 % | 81,88 % | +30,62 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,5112 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110 M de parametros; en FP16 son aproximadamente 220 MB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se hizo en una RTX 3090 de 24 GB con un pico de 7.726 MB.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registro un throughput efectivo de 36.338,1 tokens/s en RTX 3090; no hay datos de latencia de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-rpc-attention-sst2` | 110 M | No disponible | 81,88 % | MIT | Hugging Face (42 descargas) |
| `google-bert/bert-base-uncased` (profesor, ajustado a SST-2) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia comun) | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados por la model card; no se dispone de cifras verificadas de los modelos alternativos en esta busqueda.

## Limitaciones y advertencias

- Brecha de precision de casi 10 puntos frente al profesor BERT-Base en SST-2 (81,88 % frente a 91,63 %), lo que limita su uso en produccion con requisitos estrictos.
- Entropia cruzada de validacion elevada (0,5112 frente a 0,2428 del profesor), indicativa de menor calibracion de las probabilidades.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generalista.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), con el riesgo de seguridad que ello implica en entornos de produccion.
- Depende de descargar los pesos base de `bert-base-uncased` en tiempo de carga; el repositorio por si solo no contiene el modelo completo.
- La model card mezcla identificadores (`tahamajs/...` en los ejemplos frente a `Hooshaai/...` en el ID del repositorio), lo que puede provocar errores al copiar los snippets.
- Modelo con muy baja adopcion (42 descargas, 0 likes) y sin validacion independiente; los resultados son autoconsignados por el autor.
- No se documenta longitud de contexto efectiva del mecanismo `rpc_attention` ni comportamiento con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-rpc-attention-sst2
- Organizacion Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- GitHub de Hooshaai: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
