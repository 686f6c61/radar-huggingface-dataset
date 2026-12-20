# ExclusiveMoviesOfficial/MR-EX-ASI-Finite-BERT-Encoder-arz

## Resumen

MR-EX-ASI-Finite-BERT-Encoder-arz es un encoder BERT de escala minima (3.461 parametros) entrenado desde cero por ExclusiveMoviesOfficial sobre texto en arabe procedente de Tatoeba. Emplea una tokenizacion a nivel de byte con un vocabulario de 259 simbolos (256 valores de byte mas los tokens especiales CLS, SEP y MASK) y se entrena con los objetivos clasicos de BERT: masked language modelling (MLM) y next-sentence prediction (NSP).

El modelo no carga pesos preentrenados ni accede a la red durante su construccion: se inicializa aleatoriamente con semilla 0 en float64 sobre CPU. Su relevancia es fundamentalmente metodologica y experimental: sirve como banco de pruebas reproducible de los objetivos BERT en un regimen extremadamente reducido, con resultados medidos y documentados de forma transparente. La model card reporta explicitamente un resultado nulo en NSP (entropia cruzada de 0,6931, equivalente a ln 2, y precision del 50%), mientras que MLM si aprende parcialmente (entropia cruzada de 5,5698 a 2,9686 y precision top-1 del 23,56% sobre 866 posiciones enmascaradas).

No es un modelo utilizable como modelo de lenguaje: no genera texto, no dispone de tokenizador WordPiece ni de vocabulario a nivel de corpus, y su tamano (hidden size de 8, una sola capa, dos cabezas de atencion) lo situa en el terreno de la demostracion didactica mas que en el de la produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (transformer) con cabezas MLM y NSP, tokenizacion a nivel de byte |
| Parametros totales | 3.461 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40 tokens (max_tokens=40) |
| Tipos de cuantizacion | no disponible (checkpoint en float64, archivo numpy de 37.768 bytes) |
| Idiomas soportados | arabe (ar) |
| Licencia | exclusive-movies-ltd (licencia personalizada, etiquetada como "other") |
| Formato de pesos | archivo numpy `.npz` (row10_bert.npz, 31 arrays, sin objetos pickle) |

## Arquitectura y entrenamiento

El modelo es un `BertConfig` construido por el propio modulo del repositorio con semilla 0, en precision float64, sobre CPU, con dropout 0, atencion eager y `add_pooling_layer=False`. La configuracion es: vocabulario de 259, hidden size de 8, 1 capa, 2 cabezas de atencion, tamano intermedio de 16 y longitud maxima de 40 tokens. La cabeza MLM utiliza una proyeccion GELU, layer norm y un decodificador con pesos atados a la tabla de embeddings del encoder, mas un sesgo de vocabulario aprendido. La cabeza NSP es una proyeccion `tanh` sobre el vector CLS agrupado.

El entrenamiento se realiza con el `fit()` del propio modulo, SGD plano, un paso por llamada, con copia profunda del objetivo en cada llamada y un limite de 50 pasos. Se ejecutaron 1.000 llamadas de un paso sobre lotes de 16 ejemplos empaquetados, con tasa de aprendizaje 0,1 y semilla 0, en 135,4 segundos sobre CPU (torch 2.11.0+cpu, transformers 5.20.2). Los ejemplos son pares empaquetados de fragmentos de 15 bytes de Tatoeba Arabic con formato `CLS a SEP b SEP`, con enmascaramiento Bernoulli independiente al 15% sobre posiciones ordinarias y politica 80% MASK / 10% token aleatorio / 10% sin cambio. La mitad de los pares son fragmentos consecutivos (etiqueta 1) y la otra mitad aleatorios (etiqueta 0). La perdida de entrenamiento cayo de 6,18 a una media de 3,14 en los ultimos 50 pasos.

## Capacidades

- Prediccion de bytes enmascarados (MLM) a nivel de byte, con precision top-1 del 23,56% sobre posiciones enmascaradas en el conjunto de retencion.
- Prediccion de etiqueta next-sentence (NSP), aunque el resultado medido esta en el nivel del azar (50% de precision, entropia cruzada de ln 2).
- Procesamiento de secuencias empaquetadas de hasta 40 tokens con estructura `CLS a SEP b SEP`.
- No genera texto: solo produce predicciones de bytes enmascarados y un logit NSP.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento.
- Cobertura linguistica limitada al arabe (ar) segun la model card.

## Casos de uso

- Banco de pruebas reproducible de objetivos BERT: el modelo permite verificar de extremo a extremo que el pipeline de MLM aprende (reduccion de entropia cruzada de 5,5698 a 2,9686) con un coste de 135,4 segundos en CPU, util para validar implementaciones propias de `BertConfig` y cabezas MLM/NSP.
- Estudio de resultados nulos en NSP: sirve como caso documentado de un regimen donde la cabeza NSP no aprende (entropia cruzada de 0,6931, precision del 50%), util para analizar cuando el presupuesto de entrenamiento o la capacidad del modelo son insuficientes para una tarea.
- Docencia sobre tokenizacion a nivel de byte: el vocabulario de 259 simbolos (256 bytes mas CLS, SEP y MASK) permite ilustrar el funcionamiento de modelos byte-level sin dependencia de WordPiece ni de vocabularios de corpus.
- Verificacion de integridad de checkpoints: el archivo `row10_bert.npz` (37.768 bytes, 31 arrays, sha256 `1e48a5e5...`) y los hashes de los datos de entrenamiento (`d812aa52...`) permiten reproducir y auditar el experimento completo.
- Prototipado de politicas de corrupcion MLM: la politica Bernoulli al 15% con 80/10/10 y el fallback de forzar al menos una mascara pueden probarse y compararse en un entorno de coste minimo.
- Referencia para experimentos de escalado: al ser un modelo de 3.461 parametros con resultados medidos antes y despues, sirve como punto de partida para comparar con configuraciones mayores (mas capas, mayor hidden size) en el mismo corpus de Tatoeba Arabic.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones del propio autor sobre 200 ejemplos empaquetados de retencion que nunca entran en el gradiente, con 866 posiciones enmascaradas:

| Metrica | Antes de entrenar | Despues de entrenar |
|---|---|---|
| Entropia cruzada de token enmascarado | 5,569821687924443 | 2,9685923674456705 |
| Precision top-1 de token enmascarado | 0% | 23,56% (204 de 866) |
| Entropia cruzada de next-sentence | 0,6934653603458782 | 0,6931479851736462 |
| Precision de next-sentence | 50% | 50% |

La model card indica explicitamente que estos numeros no son comparables con otras filas del mismo "estate" (que reportan bits por byte en tareas de modelado de lenguaje, error cuadratico medio sobre ventanas de bytes o entropia cruzada de clasificacion de nodos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el checkpoint completo ocupa 37.768 bytes en float64.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la evaluacion se ejecutaron integramente en CPU (torch 2.11.0+cpu).
- Cabe en cualquier GPU consumer, e incluso en CPU sin aceleracion, dado el tamano de 3.461 parametros.
- Opciones de despliegue: carga directa del archivo numpy `.npz` mediante `numpy.load` y reconstruccion del objetivo con `FiniteBertObjectives(vocab_size=259, hidden_size=8, num_layers=1, num_heads=2, intermediate_size=16, max_tokens=40, seed=0)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento de 1.000 pasos sobre lotes de 16 ejemplos tardo 135,4 segundos en CPU; no se reportan cifras de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La model card indica explicitamente que este modelo no es comparable con otras filas del mismo estate, ya que cada una reporta metricas sobre tareas distintas (bits por byte, MSE sobre ventanas de bytes, entropia cruzada de clasificacion de nodos). Tampoco se dispone de datos de modelos BERT de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es un BERT preentrenado: no carga pesos preentrenados, no usa tokenizador WordPiece ni vocabulario a nivel de corpus; es un modelo byte-level entrenado desde cero durante 1.000 actualizaciones.
- No es un modelo de lenguaje utilizable: produce predicciones de bytes enmascarados y un logit NSP, pero no genera texto.
- La prediccion next-sentence esta en el nivel del azar (entropia cruzada de ln 2, precision del 50%); la propia model card lo declara como resultado nulo y no describe el modelo como habiendo aprendido NSP.
- Capacidad muy limitada: hidden size de 8, una sola capa y dos cabezas de atencion restringen severamente la expresividad del modelo.
- Longitud de contexto maxima de 40 tokens, insuficiente para documentos o conversaciones reales.
- Cobertura linguistica limitada al arabe segun la model card; no se documenta soporte multilingue.
- Licencia personalizada `exclusive-movies-ltd` (etiquetada como "other"): las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el enlace de licencia antes de cualquier uso en produccion.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero las predicciones de bytes enmascarados no deben interpretarse como texto coherente.
- El checkpoint se distribuye como archivo numpy sin objetos pickle, lo que reduce el riesgo de ejecucion de codigo arbitrario al cargarlo, pero requiere reconstruir manualmente la arquitectura con los nombres de parametro documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Finite-BERT-Encoder-arz
- Licencia (enlace referenciado en la model card): https://huggingface.co/ExclusiveMoviesOfficial
- Repositorio del autor en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial
