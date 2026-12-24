# lemoncmd/duo-scaling-tinystories-tiny

## Resumen

`lemoncmd/duo-scaling-tinystories-tiny` es un conjunto de estudio de leyes de escalado (scaling laws) publicado por el usuario `lemoncmd`, compuesto por cinco modelos de difusion discreta de lenguaje (familia Duo, variante `duo_base`) entrenados sobre TinyStories. Los cinco modelos son identicos en arquitectura y configuracion y solo difieren en la fraccion del conjunto de datos usada: 0,01 %, 1 %, 5 %, 10 % y 100 % de los bloques de entrenamiento de TinyStories, definidos como subconjuntos anidados de una permutacion fija.

La arquitectura es un backbone DiT (Diffusion Transformer) de configuracion `tiny`: 8 bloques, dimension oculta 256, 8 cabezas, 33.789.010 parametros en el backbone, contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258 entradas con embeddings no atados). El algoritmo es `duo_base`, difusion discreta de estado uniforme entrenada sobre el NELBO exacto con un calendario de ruido log-lineal, sin curriculo ni destilacion.

El interes de esta publicacion no es la capacidad del modelo en si, sino que expone la trayectoria completa de entrenamiento (40 checkpoints por fraccion, metricas de entrenamiento y validacion, normas de pesos, evaluacion post-hoc de NELBO y recuperacion de tokens corrompidos) para analizar el regimen limitado por datos en subconjuntos pequenos. Cada modelo se entreno durante 1.000.000 de pasos, acumulando entre 135 y 151 horas de entrenamiento por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), difusion discreta de estado uniforme (`duo_base`) |
| Parametros totales | 33.789.010 parametros en el backbone (config `tiny`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precision completa/bf16, sin versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponibles (entrenado solo con TinyStories en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch Lightning checkpoints (`.ckpt`), con pesos crudos, pesos EMA, estado del optimizador y estado del sampler |
| Dimension oculta / bloques / cabezas | 256 / 8 / 8 |
| Tokenizador | GPT-2, vocabulario de 50.258, embeddings no atados |
| Dropout | 0.1 |
| Entrenamiento | AdamW, lr 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, grad clipping 1.0, EMA 0.9999, bf16, batch global de 512 secuencias de 1.024 tokens |
| Pasos totales | 1.000.000 para cada una de las cinco fracciones |
| Semilla | 1 (entrenamiento); 20250927 (permutacion de bloques) |
| Tamano del repositorio | 111,1 GB |

## Arquitectura y entrenamiento

Cada modelo es un Diffusion Transformer de configuracion `tiny` con 8 bloques, dimension oculta 256 y 8 cabezas de atencion (33.789.010 parametros en el backbone), una longitud de contexto de 1.024 tokens y tokenizador GPT-2 de vocabulario 50.258 con embeddings no atados y dropout de 0.1. El objetivo de entrenamiento es el NELBO exacto de difusion discreta de estado uniforme (`duo_base`) con calendario de ruido log-lineal, sin curriculo ni destilacion de profesor. El codigo procede de una version modificada de `s-sahoo/duo` (rama de estudio de escalado), con commits especificos por ejecucion (`8e5752d13235` para f = 0.1 y 1.0; `e4d7e7264dd9` para f = 0.0001, que anade una ruta de ordenacion de datos para subconjuntos menores que un batch global; `2097b1aeddc3` para f = 0.01 y 0.05, identico en codigo de entrenamiento al anterior salvo cambios en el lanzador).

Los datos son TinyStories (`roneneldan/TinyStories`, revision `f54c09fd`), tokenizados con GPT-2, con historias separadas por `<|endoftext|>` y empaquetadas en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (unos 474 millones de tokens) y 4.647 bloques de validacion. Cada fraccion f usa los primeros `floor(f * N + 0.5)` bloques de una permutacion fija (semilla 20250927, sha256 en `run_info.json`), de modo que los subconjuntos son estrictamente anidados. Las cinco ejecuciones usan optimizacion AdamW con lr 3e-4 (constante tras 2.500 pasos de warm-up), weight decay 0, gradient clipping 1.0, EMA con decaimiento 0.9999, precision mixta bf16, batch global de 512 secuencias de 1.024 tokens (2 GPU, micro-batch 64, acumulacion 4) y 1.000.000 de pasos objetivo. En el caso extremo f = 0.0001 (46 bloques, menos que un batch global) se encadenan pasadas completas sobre el subconjunto, de modo que cada paso contiene cada bloque aproximadamente 10-13 veces.

La evaluacion de validacion se hace con pesos EMA sobre los primeros 4.608 de los 4.647 bloques de validacion (36 batches de 64 por GPU en 2 GPU), con ruido fijo, cada 500 pasos (`val/nll` en los ficheros de metricas). El NELBO final a 1.000.000 de pasos empeora de forma monotona al reducir la fraccion: 1,7003 nats/token con el 100 % de los datos (1.107 epocas), 1,7396 con el 10 % (11.065 epocas), 1,7744 con el 5 % (22.131 epocas), 2,3637 con el 1 % (110.655 epocas) y 14,8687 con el 0,01 % (11.130.435 epocas). Es un regimen claramente limitado por datos en las fracciones pequenas.

## Capacidades

- Generacion de texto no autoregresiva mediante muestreo ancestral de difusion discreta sobre contextos de 1.024 tokens.
- Modelado de lenguaje con NELBO exacto, util para analisis de verosimilitud y de curvas de escalado.
- Recuperacion de tokens corrompidos (corrupt-token recovery) evaluada a tiempos t = 0,25, 0,5 y 0,75 con el sampler ancestral, sobre 512 bloques de test y 512 de la sonda de entrenamiento.
- Capacidad de reanudar entrenamiento exactamente: los checkpoints incluyen pesos crudos, pesos EMA, estado del optimizador y estado del bucle/sampler.
- No hay soporte documentado de tool calling, function calling, modo de razonamiento explicito (etiquetas think), vision, audio ni agentes.
- Capacidades multilingues: no disponibles; el entrenamiento se hizo exclusivamente con TinyStories en ingles y con vocabulario GPT-2.
- No se documenta ninguna capacidad de instrucciones o alineacion (no hay SFT, RLHF ni DPO en la configuracion descrita).

## Casos de uso

- Estudio de leyes de escalado limitadas por datos: los cinco modelos con subconjuntos anidados (0,01 % a 100 %) permiten medir el NELBO en funcion de tokens vistos y de epocas con una variable unica controlada, usando los 40 checkpoints publicados por fraccion.
- Analisis de recuperacion de tokens corrompidos: los datos `eval/recovery_t*` (512 bloques de test y 512 de sonda a t = 0,25, 0,5 y 0,75) sirven para comparar la dinamica del sampler ancestral entre regimenes de datos.
- Investigacion sobre normas de pesos y estabilidad de entrenamiento: `norms/*.jsonl` registra normas agregadas cada 500 pasos, en pesos crudos y EMA, para estudiar el efecto del weight decay 0 y del EMA 0.9999.
- Referencia para implementaciones de difusion discreta: el codigo derivado de `s-sahoo/duo` y los `config_resolved.yaml`, `code_sha` y `segments.jsonl` permiten reproducir la configuracion exacta de cada ejecucion.
- Generacion de historias infantiles cortas en ingles con modelos de 33,8 M de parametros: el modelo con f = 1.0 (NELBO 1,7003) es el unico con calidad razonable para texto de TinyStories, aunque no esta alineado ni documentado para uso de produccion.
- Educacion y docencia sobre modelos de difusion para lenguaje: los checkpoints intermedios (pasos 0 a 1M, 40 publicados) permiten mostrar la evolucion cualitativa de las muestras durante el entrenamiento.
- Analisis de coste computacional: los datos de `checkpoints/index.csv` (pasos, horas de reloj, tokens y epocas por checkpoint) y los 135-151 horas por ejecucion permiten calibrar presupuestos de entrenamiento para modelos DiT pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion publicados son el NELBO de validacion con pesos EMA (nats/token):

| Fraccion de datos | Bloques de entrenamiento (1.024 tokens) | Paso | Epocas | NELBO de validacion (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,0001 | 46 | 1.000.000 | 11.130.435 | 14,8687 | 148 |
| 0,01 | 4.627 | 1.000.000 | 110.655 | 2,3637 | 144 |
| 0,05 | 23.135 | 1.000.000 | 22.131 | 1,7744 | 151 |
| 0,1 | 46.271 | 1.000.000 | 11.065 | 1,7396 | 135 |
| 1,0 | 462.709 | 1.000.000 | 1.107 | 1,7003 | 145 |

## Requisitos de hardware

- Inferencia: no se publican cifras de VRAM. Con 33,8 M de parametros en el backbone, en bf16 los pesos ocupan aproximadamente 68 MB (unos 135 MB en fp32); sumando el tokenizador y el estado del sampler, la huella es muy reducida.
- Entrenamiento: el setup documentado usa 2 GPU con micro-batch 64, acumulacion de gradiente 4 y batch global de 512 secuencias de 1.024 tokens. El modelo de GPU no se especifica; el coste observado es de 135 a 151 horas por ejecucion de 1.000.000 de pasos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU consumer con al menos 8-16 GB de VRAM deberia poder ejecutar inferencia con holgura, y una RTX 4090 o similar puede entrenar el modelo, aunque no hay validacion documentada.
- Despliegue: los checkpoints son PyTorch Lightning (`.ckpt`) y el ejemplo de carga usa `torch.load` con `weights_only=False` y `map_location="cpu"`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; la generacion requiere el codigo del repositorio `s-sahoo/duo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, el modelo solo es directamente comparable con las otras cuatro fracciones del mismo estudio (0,01 %, 1 %, 5 % y 10 %), que comparten arquitectura, hiperparametros y presupuesto de pasos. Frente a modelos autorregresivos de tamano similar (por ejemplo, GPT-2 small de 124 M de parametros, tambien entrenado con tokenizador GPT-2), no hay datos de comparacion en la informacion proporcionada.

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duo-scaling-tinystories-tiny (f = 1.0) | 33,8 M (backbone) | 1.024 | Difusion discreta (Duo) | Apache-2.0 | Hugging Face, checkpoints PyTorch |
| duo-scaling-tinystories-tiny (f = 0.1) | 33,8 M (backbone) | 1.024 | Difusion discreta (Duo) | Apache-2.0 | Hugging Face, checkpoints PyTorch |
| duo-scaling-tinystories-tiny (f = 0.01) | 33,8 M (backbone) | 1.024 | Difusion discreta (Duo) | Apache-2.0 | Hugging Face, checkpoints PyTorch |
| Modelos autorregresivos de tamano similar | no disponible | no disponible | Autorregresivo | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con TinyStories (ingles, dominio de historias infantiles muy restringido); no hay capacidad general documentada ni soporte multilingue.
- El NELBO empeora drasticamente en regimen limitado por datos: 14,8687 nats/token con el 0,01 % de los datos frente a 1,7003 con el 100 %, por lo que las fracciones pequenas no son utilizables para generacion de texto.
- No hay alineacion (sin SFT, RLHF ni DPO), ni filtros de seguridad, ni modo de instrucciones: no es apto para uso en produccion orientado a usuarios.
- Riesgo de alucinacion no evaluado; no hay benchmarks de calidad de generacion mas alla del NELBO y de la recuperacion de tokens.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de documentacion sobre capacidades y calidad hace desaconsejable su despliegue productivo.
- El repositorio ocupa 111,1 GB con checkpoints completos (incluye estado del optimizador y sampler); la descarga completa es pesada y el ejemplo de carga requiere `weights_only=False`, con la precaucion de seguridad que ello implica.
- El modelo `tiny` (33,8 M de parametros en el backbone) solo se ha entrenado a un contexto de 1.024 tokens; no hay datos de extrapolacion a contextos mayores.
- Los tags indican `pytorch` y no hay pipeline declarado en Hugging Face, por lo que no existe integracion automatica con librerias de alto nivel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-tiny
- Repositorio de codigo base: https://github.com/s-sahoo/duo
- Conjunto de datos: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
