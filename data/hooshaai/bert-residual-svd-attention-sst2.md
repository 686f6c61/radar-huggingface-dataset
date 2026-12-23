# Hooshaai/bert-residual-svd-attention-sst2

## Resumen

`Hooshaai/bert-residual-svd-attention-sst2` es un checkpoint de clasificación de sentimiento (SST-2) derivado de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `residual_svd_attention` de la librería NeuralOps. Lo desarrolla Mohammad Taha Majlesi bajo la organización Hoosha AI, y se publica como parte de un "attention zoo" de atención subcuadrática orientado a evaluar mecanismos de atención alternativos sobre el benchmark GLUE.

El modelo no se distribuye como pesos completos de BERT (unos 450 MB), sino como un serializado modular "attention-only" en FP16 de aproximadamente 55 MB (`attention_weights.safetensors`) más la cabeza de clasificación; el código remoto reconstruye los pesos base congelados de `bert-base-uncased` y aplica encima los parámetros de atención destilados. La destilación se hizo con el protocolo NeuralOps de caché offline de representaciones (sin asignar VRAM al modelo profesor) sobre una RTX 3090 de 24 GB.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de cuánto rendimiento se pierde al cambiar atención cuadrática por una aproximación subcuadrática ($O(N)$ o $O(N \log N)$) y cuánto se recupera mediante destilación de conocimiento. El resultado publicado es 78,67 % de accuracy en la validación de SST-2, frente al 91,63 % del BERT base profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `residual_svd_attention` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (arquitectura BERT-Base); el repo solo almacena ~55 MB de pesos de atención y cabeza en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en el serializado publicado (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), carga con `trust_remote_code=True` o vía API de NeuralOps |
| Librería | `neuralops` (código remoto `modeling_neuralops_bert.py`) |
| Pipeline | `text-classification` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE / SST-2 |
| Métrica declarada | Accuracy |

## Arquitectura y entrenamiento

La arquitectura es un BERT-Base estándar (encoder transformer de 12 capas, ~110 M de parámetros) en el que se reemplaza la atención multi-cabeza softmax de complejidad $O(N^2)$ por `residual_svd_attention`, un mecanismo basado en descomposición SVD residual con complejidad operativa efectiva $O(N)$ o $O(N \log N)$ según la model card. Los pesos base de BERT permanecen congelados y solo se entrenan los parámetros de atención y la cabeza de clasificación, que se serializan de forma modular.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation": alineación de subespacios ocultos en una primera etapa y, en una segunda, KL sobre logits más entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif) durante 76,0 s, con 164 pasos de optimización, un throughput efectivo de 17.675,9 tokens/s y un pico de VRAM de 6.972 MB. El modelo profesor (`bert-base-uncased` afinado) no consume VRAM durante el proceso porque sus representaciones se cachean offline.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2: 0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Extracción de representaciones con atención subcuadrática, pensada para secuencias largas donde la atención cuadrática es prohibitiva.
- Carga modular: reconstruye BERT-Base congelado y superpone los pesos de atención destilados, reduciendo el tamaño de descarga a ~55 MB.
- Integración con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe limitada al inglés, al heredar el vocabulario y los pesos de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede desplegarse como microservicio de clasificación con una huella de descarga de ~55 MB.
- Filtrado de retroalimentación en pipelines de datos: clasificar automáticamente quejas frente a comentarios positivos en grandes volúmenes de texto antes de enrutarlos a soporte humano.
- Monitorización de reputación en redes sociales: puntuar menciones de marca en inglés en tiempo casi real, aprovechando que el modelo cabe en GPU de consumo.
- Componente de evaluación en investigación sobre atención eficiente: banco de pruebas reproducible para comparar `residual_svd_attention` con atención softmax estándar en SST-2 con las mismas condiciones de destilación.
- Clasificación de documentos largos: la complejidad subcuadrática reduce el coste de atención cuando se procesan secuencias que se acercan al límite de contexto de BERT, aunque la ventana efectiva no está confirmada en la documentación.
- Baseline de destilación de conocimiento: referencia para medir cuánta accuracy se recupera al destilar un profesor BERT-Base sobre un estudiante con atención aproximada (en este caso, de 54,59 % a 78,67 %).
- Preprocesado para sistemas de moderación o triaje de tickets: separar mensajes negativos de neutros/positivos como primera etapa antes de un modelo generativo más costoso.

## Benchmarks y rendimiento

Evaluación publicada en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`residual_svd_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 54,59 % | 78,67 % | +24,08 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5393 | Convergida |

Telemetría de entrenamiento: 76,0 s en RTX 3090, 164 pasos, 17.675,9 tokens/s, pico de 6.972 MB de VRAM. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el serializado de atención ocupa ~55 MB en FP16, pero al cargar hay que instanciar la base BERT-Base (~110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16); el pico de entrenamiento documentado fue de 6.972 MB en una RTX 3090.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM libre para inferencia; el autor usó una RTX 3090 de 24 GB para el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al tratarse de un clasificador con código remoto personalizado la integración con esos servidores no está garantizada.
- Latencia y throughput: no se publican cifras de inferencia; el único dato de throughput es de entrenamiento (17.675,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-residual-svd-attention-sst2` | ~110 M (base BERT-Base) | No disponible (heredado de BERT-Base) | 78,67 % | MIT | Hugging Face, código remoto NeuralOps |
| `google-bert/bert-base-uncased` (profesor afinado) | ~110 M | 512 tokens | 91,63 % (según la model card) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que solo se contrasta el resultado declarado por el autor.

## Limitaciones y advertencias

- Pérdida notable de rendimiento frente al profesor: 78,67 % frente a 91,63 % en SST-2, una caída de unos 13 puntos porcentuales pese a la destilación.
- El estudiante sin destilar obtiene 54,59 %, cerca del azar en una tarea binaria, lo que indica que el mecanismo de atención por sí solo no aprende bien la tarea sin alineación adicional.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que introduce riesgo de seguridad y dependencia de una librería (`neuralops`) con poca tracción (48 descargas, 0 likes en el momento de la consulta).
- El repositorio no contiene los pesos completos de BERT: la carga depende de descargar `bert-base-uncased` por separado, y la ruta de ejemplo de la model card apunta a `tahamajs/bert-residual-svd-attention-sst2`, no al ID `Hooshaai/...`, lo que puede provocar errores de resolución.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo generativo ni apto para otras tareas sin reentrenamiento de la cabeza.
- La ventana de contexto efectiva con `residual_svd_attention` no está documentada; no se debe asumir que herede exactamente los 512 tokens de BERT-Base.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas), especialmente con texto sarcástico, negaciones complejas o jerga.
- Los sesgos heredados de `bert-base-uncased` y del corpus SST-2 (reseñas de cine en inglés) no se han auditado en la documentación disponible.
- Licencia MIT permite uso comercial, pero la licencia del modelo base (Apache 2.0) y las condiciones de la librería NeuralOps deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-residual-svd-attention-sst2
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- GitHub de Hoosha AI: https://github.com/Hooshaai
