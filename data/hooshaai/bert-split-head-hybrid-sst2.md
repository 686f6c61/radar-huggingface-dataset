# Hooshaai/bert-split-head-hybrid-sst2

## Resumen

`bert-split-head-hybrid-sst2` es un checkpoint de `bert-base-uncased` (110 millones de parámetros) en el que el autor ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `split_head_hybrid` de la librería NeuralOps, de complejidad subcuadrática efectiva O(N) u O(N log N). El modelo está afinado y destilado para la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento en inglés) y se distribuye únicamente con los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos base congelados de BERT en tiempo de carga mediante código remoto.

El interés práctico reside en dos aspectos: por un lado, sirve como referencia reproducible de una arquitectura de atención subcuadrática aplicada a un transformer estándar sin cambiar el resto del modelo; por otro, documenta un protocolo de destilación offline con caché de representaciones (cero VRAM de profesor) ejecutado en una única RTX 3090 en 58,2 segundos y 194 pasos de optimización. El resultado publicado es una precisión del 80,50 % en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased` y el 54,59 % del estudiante antes de la destilación.

Es relevante ahora como ejemplo de serialización modular de pesos (solo atención + adaptador de tarea) y como banco de pruebas de mecanismos de atención eficiente en tareas de clasificación, aunque su rendimiento queda casi 11 puntos por debajo del profesor y su alcance se limita a una única tarea en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `split_head_hybrid` subcuadrática en lugar de softmax cuadrática |
| Parametros totales | 110 millones (base BERT-Base); pesos publicados: solo atención + cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-Base admite 512 tokens; la model card no especifica la longitud efectiva tras el cambio de atención) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza los bloques de Multi-Head Attention cuadrática O(N²) de las 12 capas por el mecanismo `split_head_hybrid`, que según la model card ofrece una complejidad operativa efectiva de O(N) u O(N log N). Los pesos base de BERT permanecen congelados y no se redistribuyen: el repositorio almacena únicamente los parámetros de atención entrenados y la cabeza de clasificación, y el shim de código remoto inicializa los pesos base desde `bert-base-uncased` y aplica encima los parámetros destilados.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, que evita asignar VRAM al profesor mediante alineación offline de representaciones en dos etapas: primero alineación de subespacio oculto y después una combinación de divergencia KL sobre logits y entropía cruzada de la tarea. La ejecución física se llevó a cabo en una NVIDIA GeForce RTX 3090 (24 GB) durante 58,2 segundos, con 194 pasos de optimización, un rendimiento efectivo de 27 318 tokens/s y un pico de VRAM de 9199 MB. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Generación de texto: no disponible; es un modelo de clasificación de secuencias, no un modelo causal.
- Razonamiento, matemáticas y código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés, heredadas de `bert-base-uncased`.
- Capacidad especial: atención subcuadrática `split_head_hybrid` con escalado O(N) u O(N log N), pensada para reducir el coste computacional frente a la atención cuadrática estándar.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia; su precisión del 80,50 % en SST-2 lo hace adecuado para triaje automático o etiquetado previo con revisión humana en la cola de casos dudosos.
- Filtrado de opiniones en pipelines de monitorización de marca: al ser un modelo de 110 M de parámetros con pesos de atención de ~55 MB, puede desplegarse en infraestructura modesta para clasificar grandes volúmenes de menciones en inglés.
- Componente de un sistema de moderación o priorización de tickets: la clasificación de polaridad permite enrutar quejas frente a comentarios positivos antes de un modelo generativo más costoso.
- Banco de pruebas para investigación en atención eficiente: permite comparar el comportamiento de `split_head_hybrid` frente a atención cuadrática en una tarea estándar de GLUE con métricas publicadas y reproducibles.
- Evaluación de protocolos de destilación sin VRAM de profesor: el checkpoint documenta el resultado del protocolo Cached Representation Distillation, útil como línea base para experimentos de destilación offline.
- Integración en entornos con memoria limitada: la serialización modular (solo atención + cabeza) reduce el artefacto descargado a ~55 MB, lo que facilita el versionado y la distribución en repositorios y registros internos.
- Estudio de la degradación por sustitución de atención: con una caída de 11,13 puntos frente al profesor, el modelo sirve para analizar el coste de precisión de reemplazar la atención softmax por un mecanismo subcuadrático.

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`split_head_hybrid`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 54,59 % | 80,50 % | +25,92 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4556 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con los 110 M de parámetros de BERT-Base en FP16 el modelo completo ronda los 220 MB de pesos, más activaciones y el overhead del código remoto. El pico de VRAM documentado corresponde al entrenamiento (9199 MB en una RTX 3090), no a inferencia.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB). No se publican requisitos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con varios GB de VRAM, aunque no se documentan pruebas específicas en RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia. Durante el entrenamiento se registraron 27 318 tokens/s y 58,2 segundos para 194 pasos en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-split-head-hybrid-sst2` | 110 M (base) | No disponible | 80,50 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se han verificado cifras de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- Precisión inferior al profesor: 80,50 % frente a 91,63 % en SST-2, una caída de 11,13 puntos que puede ser inaceptable en producción sin revisión humana.
- Ámbito muy restringido: solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multitarea.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de producto, redes sociales, texto técnico), donde no se ha evaluado.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código de terceros y una dependencia adicional fuera del ecosistema estándar de `transformers`.
- Repositorio de 0,0 GB en el momento de la consulta y solo 62 descargas y 2 likes: el artefacto puede no estar completo o accesible de forma fiable; conviene verificar la integridad de `attention_weights.safetensors` antes de usarlo.
- Inconsistencia de autoría: el ID del repositorio es `Hooshaai/...`, mientras que los ejemplos de la model card apuntan a `tahamajs/...`; hay que confirmar qué ruta resuelve correctamente.
- Longitud de contexto efectiva no documentada tras el cambio de mecanismo de atención: no se garantiza el comportamiento nativo de 512 tokens de BERT-Base.
- Sin datos de cuantización ni de despliegue en motores de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita su uso en pilas de producción estandarizadas.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-split-head-hybrid-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
