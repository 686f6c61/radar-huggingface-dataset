# Hooshaai/bert-simple-ssm-sst2

## Resumen

`bert-simple-ssm-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `simple_ssm` de la libreria NeuralOps. El modelo se ha ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, con un vocabulario y tokenizador heredados de BERT-base en ingles. Lo publica la organizacion Hoosha AI (Mohammad Taha Majlesi) bajo licencia MIT.

Su relevancia es experimental mas que de produccion: explora si un mecanismo de atencion subcuadratico ($O(N)$ o $O(N \log N)$) puede sustituir a la atencion cuadratica $O(N^2)$ en un transformer preentrenado mediante destilacion de representaciones en cache, sin asignar VRAM al modelo profesor. El repositorio solo almacena los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y el codigo remoto reconstruye los pesos congelados de BERT-base al cargar.

El resultado empirico es modesto: 61,58 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor BERT-base y al 50,00 % del estudiante antes de destilacion. El entrenamiento completo se ejecuto en 48,9 segundos y 393 pasos sobre una RTX 3090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion sustituida por `simple_ssm` (subcuadratica) en las 12 capas |
| Parametros totales | 110 millones (base BERT-base); pesos serializados en el repo: solo atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` y la libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza softmax de las 12 capas por el mecanismo `simple_ssm`, que segun la model card ofrece complejidad efectiva $O(N)$ o $O(N \log N)$ frente a $O(N^2)$. La serializacion es modular: el repositorio no reenvia los 450 MB de pesos base de BERT, sino solo los parametros de atencion y la cabeza de clasificacion (55 MB en FP16); un shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados de `bert-base-uncased` y aplica encima los parametros destilados.

El entrenamiento sigue el protocolo de destilacion con representaciones en cache de NeuralOps, en dos etapas: alineamiento de subespacio oculto y despues KL sobre logits mas entropia cruzada de la tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 393 pasos, 48,9 segundos de duracion, 65.805,6 tokens por segundo de throughput efectivo y un pico de VRAM de 5.432 MB, sin asignar VRAM al profesor gracias a la cache offline de representaciones.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia via `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles, por herencia del tokenizador de `bert-base-uncased`.
- No soporta vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de resenas y comentarios en ingles: el modelo devuelve una etiqueta binaria de sentimiento por secuencia; es adecuado para experimentos de bajo coste en los que se prioriza el consumo de memoria (55 MB de pesos descargados) sobre la precision.
- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para comparar mecanismos `simple_ssm` frente a atencion softmax en tareas GLUE, con un protocolo de destilacion documentado y tiempos de entrenamiento inferiores a un minuto en una RTX 3090.
- Docencia y prototipado de destilacion: el flujo de dos etapas (alineamiento de subespacio y KL sobre logits) y la serializacion modular de pesos permiten ilustrar tecnicas de destilacion sin necesidad de un cluster.
- Filtrado preliminar de textos en pipelines de datos: puede usarse como clasificador rapido de polaridad en conjuntos en ingles cuando el umbral de calidad admite una precision moderada.
- Evaluacion de integracion con la libreria NeuralOps: el modelo valida la carga modular de pesos de atencion sobre un BERT congelado y el uso de `trust_remote_code` en el Hub.
- Banco de pruebas de cuantizacion y despliegue ligero: al ocupar solo 55 MB en FP16, es un candidato comodo para probar formatos de serializacion y flujos de carga personalizados en entornos con poca memoria.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante antes de destilacion (`simple_ssm`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 50,00 % | 61,58 % | +11,58 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,7462 | No disponible |

Telemetria de entrenamiento (RTX 3090, 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 48,9 s |
| Pasos de optimizacion | 393 |
| Throughput efectivo | 65.805,6 tokens/s |
| Pico de VRAM | 5.432 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico durante el entrenamiento fue de 5.432 MB en una RTX 3090, y la inferencia de un BERT-base de 110 millones de parametros en FP16 suele situarse en torno a 1-2 GB, aunque este dato no figura en la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el entrenamiento se valido en una NVIDIA GeForce RTX 3090 (Ampere, Tensor Cores activos).
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores, aunque no se documentan pruebas en modelos concretos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y, en principio, cualquier runtime que soporte el codigo remoto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento de 65.805,6 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Hooshaai/bert-simple-ssm-sst2` | 110 M (base BERT) | No disponible | 61,58 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (en esta evaluacion) | Apache 2.0 | Hugging Face, Transformers estandar |
| BERT-base ajustado en SST-2 (referencia habitual de la tarea) | 110 M | 512 tokens | En torno a 92-93 % segun literatura | Apache 2.0 | Amplia disponibilidad |

La comparativa se limita al profesor y a variantes de BERT-base ajustadas en SST-2, ya que en la informacion proporcionada no se describen otros modelos de atencion subcuadratica comparables.

## Limitaciones y advertencias

- Precision muy inferior a la del profesor: 61,58 % frente a 91,63 % en SST-2, solo 11,58 puntos por encima del azar. No es adecuado para produccion sin un ajuste adicional.
- Entropia cruzada de validacion de 0,7462, mas de tres veces la del profesor (0,2428), lo que indica una calibracion pobre de las probabilidades.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas GLUE ni a generacion.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo remoto y anade una dependencia externa al despliegue.
- El repositorio no contiene los pesos completos: la carga depende de descargar `bert-base-uncased` y de que el shim remoto reconstruya correctamente el modelo.
- La model card mezcla referencias a `tahamajs/bert-simple-ssm-sst2` y a `Hooshaai/bert-simple-ssm-sst2`; conviene verificar el identificador correcto antes de integrarlo.
- El modelo se publica bajo licencia MIT, permisiva para uso comercial, pero los pesos base de BERT-base tienen su propia licencia (Apache 2.0) que debe respetarse.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si el riesgo de clasificaciones erroneas en dominios distintos de SST-2.
- No hay datos publicados sobre sesgos, robustez adversarial ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-simple-ssm-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
