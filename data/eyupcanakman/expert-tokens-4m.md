# eyupcanakman/expert-tokens-4m

## Resumen

`eyupcanakman/expert-tokens-4m` es un experimento de investigación, no un modelo listo para producción, publicado por Eyüp Can Akman el 27 de diciembre de 2026. Su tesis es separar el modelo que corre en el dispositivo (una red de 4 capas, ancho 64 y vocabulario de 16.384 piezas, unos 1,2 millones de pesos) de un banco de 4.194.304 expertos de 384 números cada uno que se recuperan mediante claves de producto (*product keys*). La última capa ejecuta un bucle de 12 a 32 pasadas y, en cada pasada, recupera cuatro expertos del banco, encadenándolos sobre la misma representación.

El problema que aborda es el coste de escala de los modelos densos: en lugar de expandir el MLP de forma fija, delega la capacidad en una memoria de expertos externa de gran tamaño y activa un subconjunto mínimo por token. El resultado reportado por el autor es 1,403 bits por byte en FineWeb-Edu tras 7.200 pasos (unos 3,8B tokens), frente a 1,471–1,493 de modelos densos locales de tamaño por token comparable. La relevancia actual es metodológica: mide si la memoria masiva de expertos supera a la densidad local cuando se iguala el coste por token.

El repo pesa 3,2 GB y contiene 1.611.872.968 pesos en bfloat16, de los cuales la inmensa mayoría corresponden al banco de expertos. Se distribuye bajo licencia MIT, con datos de FineWeb-Edu y en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (ancho 64) con última capa en bucle de 12 a 32 pasadas y banco de expertos recuperados por *product keys* |
| Parámetros totales | 1.611.872.968 (bfloat16) |
| Parámetros activos | 4 expertos de 384 números por pasada; 4.194.304 expertos en el banco (2 expertos de 2 unidades ocultas cada uno por recuperación, según la model card) |
| Longitud de contexto | No disponible (evaluación con ventanas de 1.024 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; se describe una evaluación in fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (bfloat16), más `config.json`, `tokenizer.json` (BPE byte-level, 16.384 piezas) y `tokens_meta.json` |

## Arquitectura y entrenamiento

El modelo se compone de una red pequeña en el dispositivo y una memoria de expertos en servidor. El banco `xb` es una matriz de 4.194.304 × 384; `ka` y `kb` son dos tablas de *product keys* que determinan qué expertos se recuperan en cada consulta. La capa final se ejecuta como un bucle de 12 a 32 pasadas; cada pasada consulta cuatro expertos y los encadena en la representación, de modo que la profundidad efectiva crece sin añadir capas paramétricas. Los expertos son diminutos (dos unidades ocultas), de forma análoga a los expertos de una neurona del trabajo PEER de Xu Owen He.

El entrenamiento usó un subconjunto de FineWeb-Edu (`HuggingFaceFW/fineweb-edu`), concretamente el muestreo `sample-350BT` según la model card, con 7.200 pasos y unos 3,8B tokens vistos. El autor reconoce que esos tokens se extrajeron de un conjunto de 3B, de modo que al menos 0,8B fueron repeticiones. La evaluación se realizó en fp32 al final del entrenamiento; la model card advierte de que los pesos bfloat16 publicados pueden alterar elecciones de expertos en casos límite y de que la evaluación final usó 228.918 de los 4.194.304 expertos del banco. No se documentan fases de RLHF, DPO ni instrucción.

## Capacidades

- Modelado de lenguaje en inglés a nivel de byte: genera texto continuable a partir de un prefijo.
- Capacidad de ranking gramatical limitada: obtiene 0,633 en BLiMP, por encima de los modelos densos de control.
- No tiene chat, instrucción ni ajuste por preferencias: no es un asistente conversacional.
- Sin *tool calling*, sin modo de razonamiento (*thinking*) y sin control de agentes documentados.
- Sin visión, audio ni multimodalidad.
- El bucle de 12–32 pasadas permite cambiar la profundidad efectiva en inferencia, pero no se han publicado curvas de calidad por número de pasadas más allá de los tres puntos de la tabla de bits por byte.

## Casos de uso

- Investigación en arquitecturas de memoria: el modelo sirve como referencia reproducible para estudiar la relación entre tamaño del banco de expertos, número de pasadas y bits por byte en un dataset controlado.
- Experimento de ablación de *product keys*: permite variar el número de pasadas y el de expertos recuperados por pasada para aislar su efecto sobre la perplejidad de FineWeb-Edu.
- Estudio de inferencia particionada dispositivo/servidor: el banco de expertos es separable y es el componente que el proyecto contempla mover a otra máquina; sirve para diseñar y evaluar protocolos de recuperación de expertos remotos.
- Benchmark de base para comparaciones de densidad: un investigador puede medir modelos densos de tamaño por token equivalente contra este modelo en el mismo shard de validación y con la misma métrica.
- Prototipado de tokenizadores muestra: incluye un `tokenizer.json` BPE byte-level de 16.384 piezas entrenado sobre FineWeb-Edu, utilizable para experimentos de representación de tokens.
- Docencia universitaria: una base real, pequeña en parámetros activos y con un write-up y un repo públicos, para ilustrar MoE con expertos diminutos y memoria por claves de producto.

## Benchmarks y rendimiento

FineWeb-Edu (muestra 350BT), 2.048 ventanas de validación de 1.024 tokens de un shard reservado, tras 7.200 pasos (unos 3,8B tokens). Métrica: bits por byte (menor es mejor) y BLiMP (mayor es mejor).

| Modelo | Tamaño por token | Tokens vistos | Bits por byte | BLiMP |
|---|---:|---:|---:|---:|
| Este modelo, 16 pasadas | 1.252.040 | 3,8B | 1,403 | 0,633 |
| Denso, MLP de 191 unidades ocultas | 1.243.520 | 2,0B | 1,493 | 0,624 |
| Denso, MLP de 321 unidades ocultas | 1.268.480 | 2,0B | 1,493 | 0,621 |
| Denso, MLP de 224 unidades ocultas | 1.249.856 | 20B | 1,471 | 0,628 |

Desglose por número de pasadas del propio modelo:

| Pasadas | Bits por byte |
|---:|---:|
| 12 | 1,408 |
| 16 | 1,403 |
| 32 | 1,403 |

El autor advierte de dos artefactos de esta tabla: el modelo entrenó con casi el doble de tokens que dos de los densos, por lo que la comparación no es justa en coste; y el denso de 20B tokens proviene de una versión anterior del código, por lo que no lo compara directamente. No se publican MMLU, HumanEval, GSM8K ni otras pruebas estándar.

## Requisitos de hardware

- Pesos totales: 3,2 GB del repositorio y 1.611.872.968 parámetros en bfloat16, lo que supone unos 3,2 GB de VRAM solo para cargar el banco de expertos.
- El componente de dispositivo (unos 1,2M de pesos) cabe en cualquier GPU doméstica, incluso en CPU; el cuello de botella es la memoria del banco.
- GPU recomendadas según el análisis del propio autor y el reparto indicado: la carga completa cabe en una RTX 4090 (24 GB), RTX A6000 (48 GB), A100 (40/80 GB) o H100 (80 GB). En consumer GPU de 8 GB o 12 GB no cabe el banco completo; habría que particionar el banco o mantener parte en RAM.
- No se publican cifras de latencia ni de rendimiento (*throughput*). El autor indica explícitamente que nunca ejecutó el modelo con el banco en una máquina separada, por lo que no hay medición del coste de recuperación remota.
- Opciones de despliegue: no disponible. No hay soporte confirmado en vLLM, TGI, llama.cpp ni Ollama; la model card indica que los scripts existentes (`te_chain_eval.py`, `te_generate.py`) cargan checkpoints `.pt` y que un cargador de `safetensors` estaba pendiente de publicar. El fragmento de carga documentado solo lee los pesos y el `config.json` en la forma que espera `te_chain.py`.
- El número de pasadas de inferencia (12 a 32) y los cuatro expertos recuperados por pasada determinan el coste dinámico: 16 pasadas equivalen a 64 accesos al banco por token.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`expert-tokens-4m`, 16 pasadas) | 1,61B totales; 4 expertos de 384 números por pasada | No disponible (eval. a 1.024 tokens) | 1,403 bits por byte en FineWeb-Edu; BLiMP 0,633 | MIT | Pesos en Hugging Face, cargador pendiente |
| Denso de control: MLP de 321 unidades ocultas | 1.268.480 por token | No disponible (eval. a 1.024 tokens) | 1,493 bits por byte; BLiMP 0,621 | No disponible | Generado a partir del código del proyecto |
| Denso de control: MLP de 224 unidades ocultas | 1.249.856 por token | No disponible (eval. a 1.024 tokens) | 1,471 bits por byte; BLiMP 0,628 | No disponible | Generado a partir del código del proyecto |
| PEER (Xu Owen He, 2024, "Mixture of A Million Experts") | Referencia metodológica de expertos de una neurona | No disponible | No disponible | No disponible | Paper |
| Convolutional Neural Network: Product-key memory (Lample et al., 2019) | Referencia metodológica de memoria por claves de producto | No disponible | No disponible | No disponible | Paper |

Los densos de control son parte del propio proyecto y no modelos externos comparables publicados. No hay otras alternativas del mismo tamaño en la información disponible.

## Limitaciones y advertencias

- El proyecto está sin terminar y el autor avisa de que los pesos corresponden al último entrenamiento completado, del 15 de diciembre de 2026.
- Datos de entrenamiento solapados: 3,8B tokens extraídos de un conjunto de 3B, es decir, al menos 0,8B fueron repeticiones. La comparación con los densos de 2,0B tokens no es homogénea en coste.
- Un solo entrenamiento; los modelos densos de control no tuvieron barrido de *learning rate*.
- La evaluación final solo usó 228.918 de los 4.194.304 expertos del banco: muchos expertos no recibieron atención durante los 7.200 pasos.
- La model card afirma que el modelo escribe inglés fluido pero vacío, es decir, no útil generacionalmente fuera de investigación.
- No hay medición de latencia con el banco en una máquina distinta, que es precisamente el caso de uso principal de la arquitectura.
- Los pesos publicados en bfloat16 pueden alterar alguna elección de expertos en casos límite respecto a los pesos fp32 evaluados.
- Licencia MIT: uso comercial permitido sin restricciones adicionales, pero el modelo está entrenado con FineWeb-Edu (ODC-By 1.0), por lo que conviene conservar la atribución al dataset.
- El contexto de entrenamiento y de inferencia documentado es de 1.024 tokens; no se ha publicado soporte para secuencias más largas.
- Herramienta de carga incompleta: no hay cargador `safetensors` publicado, por lo que reproducir la inferencia requiere montar el código del repositorio de GitHub.
- Solo inglés; no hay cobertura multilingüe documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyupcanakman/expert-tokens-4m
- Write-up del proyecto: https://lab.eyupcanakman.com/experts/
- Código y registros de entrenamiento: https://github.com/eyupcanakman/ai-ml-lab/tree/main/expert-tokens
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de referencia de memoria por *product keys*: Lample et al., 2019, "Large Memory Layers with Product Keys" (no se adjunta URL en la model card)
- Paper de referencia de expertos masivos: Xu Owen He, 2024, "Mixture of A Million Experts" (no se adjunta URL en la model card)
