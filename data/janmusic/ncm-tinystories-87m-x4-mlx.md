# janmusic/ncm-tinystories-87m-x4-mlx

## Resumen

NCM-TinyStories-87M-MLX es un generador de texto de 87,4 millones de parámetros entrenado desde cero con Next-Concept Modeling (NCM), una arquitectura no autorregresiva que escribe un nivel completo de códigos latentes discretos por llamada al modelo en lugar de un único token. Lo desarrolla el autor independiente janmusic como implementación propia en MLX del método descrito por Kumbong et al. (arXiv:2610.14162), sin afiliación con HazyResearch ni Stanford. El modelo va acompañado de un códec congelado de 15,5 millones de valores en el que genera.

El problema que aborda es el coste de decodificación de los modelos autorregresivos: una historia de 128 tokens requiere 128 llamadas al modelo en un transformer convencional, mientras que este NCM la completa en 11 llamadas al generador (más un nivel 0 muestreado de un unigram almacenado), refinando de grueso a fino en 12 niveles jerárquicos. Es relevante como artefacto de investigación sobre decodificación paralela y modelado de conceptos, no como generador de texto de producción.

El propio autor lo califica explícitamente como "un artefacto de investigación, no un buen generador de texto": su perplejidad generativa con GPT-2-large es aproximadamente 2,13 veces la del baseline autorregresivo AR-TinyStories-91M-MLX entrenado con los mismos bloques y ventanas. Está entrenado solo con TinyStories, en inglés, sin condicionamiento, y se distribuye en safetensors float32 para la librería `ncm_mlx` en Apple Silicon (Metal) o NVIDIA (CUDA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling (NCM), no autorregresiva, decodificacion coarse-to-fine con cuantizacion vectorial residual; 12 bloques, anchura 768, 12 cabezas, atencion block-diagonal, cabezas de salida atadas al codebook |
| Parametros totales | 87.426.059 (generador); codec congelado de 15.508.096 valores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 128 tokens (tokenizer BPE de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors; entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | ingles (dataset TinyStories) |
| Licencia | MIT |
| Formato de pesos | safetensors float32, cargado por `ncm_mlx`; no es un checkpoint de Transformers ni de `mlx_lm` |

## Arquitectura y entrenamiento

El generador es un transformer de 12 bloques con anchura 768 y 12 cabezas de atencion, con atencion block-diagonal y cabezas de salida atadas al codebook del codec. La generacion es jerarquica en 12 niveles con tamanos `1, 8, 16, 24, 32, 40, 52, 64, 76, 92, 108, 128`: el nivel 0 se muestrea de un unigram almacenado y los 11 niveles restantes los produce el generador en 11 llamadas, escribiendo todas las posiciones de cada nivel a la vez y refinando progresivamente. El modelo genera en el espacio de codigos latentes discretos del codec congelado (entrenado en los experimentos de 12M, E21) y la salida se decodifica a texto mediante ese codec. No hay condicionamiento: la generacion es incondicional a partir de un prefijo de inicio de un token.

El entrenamiento se realizo desde cero sobre TinyStories (roneneldan/TinyStories) durante 60.000 actualizaciones con batch 64, lo que equivale a 3.840.000 ventanas, cuatro veces las 960.000 originales, en bf16 con pesos maestros fp32 y semilla 0. No se menciona RLHF ni DPO en la informacion disponible. La innovacion principal es la decodificacion paralela por niveles: 11 llamadas al modelo por muestra de 128 tokens frente a 128 del baseline autorregresivo, aunque el autor advierte que menos llamadas no implica menor latencia, porque cada llamada NCM es mayor y se anade la decodificacion del codec.

## Capacidades

- Generacion de texto incondicional en ingles a partir de un prefijo de un token, orientada a historias cortas estilo TinyStories.
- Decodificacion paralela coarse-to-fine: escribe un nivel completo de codigos por llamada y lo refina en niveles sucesivos.
- Salida intermedia por nivel (`--levels`), util para inspeccionar el refinamiento; el autor advierte que las decodificaciones intermedias pueden ser incoherentes y no son un rastro de razonamiento del modelo.
- Ejecucion en Apple Silicon sobre Metal (con opcion `--cpu`) y en Linux con GPU NVIDIA mediante `ncm-mlx[cuda]`.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso segun la informacion disponible.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre decodificacion no autorregresiva: reproducir el metodo NCM y medir la relacion entre llamadas al modelo y calidad frente a un baseline autorregresivo con los mismos bloques y datos.
- Estudio de la escalabilidad de NCM: el modelo sirve como punto de 87M en la escalera de tamanos (12M, 50M, 87M) documentada por el autor para analizar como cambia la brecha de perplejidad con tamano y datos.
- Analisis del refinamiento coarse-to-fine: la salida por niveles permite estudiar como se estabiliza una muestra a lo largo de los 12 niveles, util para entender el comportamiento del codec y de la jerarquia.
- Prototipado de pipelines de generacion en Apple Silicon: con `ncm-mlx` y Metal se puede experimentar con generacion incondicional en un Mac sin GPU dedicada, integrando el modelo en scripts de evaluacion propios.
- Docencia y divulgacion: comparar en directo, con el mismo contador de llamadas, una generacion NCM de 11 llamadas frente a una autorregresiva de 128 tokens, como hace el banner del repositorio.
- Validacion de implementaciones MLX: servir como referencia para verificar portes o reimplementaciones del metodo NCM y del codec congelado en otros frameworks.

## Benchmarks y rendimiento

| Metrica | NCM-TinyStories-87M-MLX | AR-TinyStories-91M-MLX |
|---|---:|---:|
| Parametros | 87.426.059 (generador) | 91.348.992 |
| Perplejidad generativa GPT-2-large, media (SD) sobre 5 semillas, menor es mejor | 24,404 (0,848) | 11,484 (0,341) |
| Ratio NCM / AR | 2,13 | - |
| Perdida teacher-forced limpia | 1,51620 nats por codigo | 1,01081 nats por token BPE |
| Llamadas al modelo por muestra de 128 tokens | 11 (mas el unigram de nivel 0 almacenado) | 128 |

Como referencia con el mismo scorer: texto real reservado 8,529 y el checkpoint TinyStories publicado por Kumbong et al. 16,259 (con un presupuesto de entrenamiento mucho mayor). La perplejidad generativa usa 1.280 muestras incondicionales por modelo (5 semillas x 256), temperatura 1, sin top-k ni top-p, puntuadas por GPT-2-large sin token BOS y hasta 1.024 tokens. La perdida por codigo y la perdida por token BPE son objetivos distintos y no se comparan entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB y los pesos son safetensors float32, por lo que la huella de pesos ronda unos 0,35 GB para el generador, mas el codec congelado de 15,5 millones de valores.
- GPU recomendadas: Apple Silicon con Metal (via `ncm-mlx`) o GPU NVIDIA en Linux (via `ncm-mlx[cuda]`); tambien hay modo `--cpu`.
- Cabe en GPU de consumo: si, dado el tamano del modelo; el autor no publica requisitos minimos concretos.
- Opciones de despliegue: paquete `ncm-mlx==0.4.0` con Python 3.12; no es compatible con vLLM, llama.cpp, Ollama, TGI ni `mlx_lm`, al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles; el autor solo senala que menos llamadas al modelo no implica generacion mas rapida, porque cada llamada NCM es mayor y se anade la decodificacion del codec.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad generativa (GPT-2-large) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NCM-TinyStories-87M-MLX (este) | 87,4M | 128 tokens | 24,404 | MIT | Hugging Face, MLX |
| AR-TinyStories-91M-MLX | 91,3M | 128 tokens | 11,484 | no disponible en la informacion | Hugging Face, MLX |
| NCM-TinyStories-89M-Upstream-MLX | no disponible | no disponible | 16,259 | no disponible en la informacion | Hugging Face, MLX |

## Limitaciones y advertencias

- Calidad limitada por diseno: el autor lo describe como artefacto de investigacion y su perplejidad generativa es 2,13 veces la del baseline autorregresivo equivalente.
- Solo genera texto incondicional en ingles y sobre el dominio de TinyStories; no hay condicionamiento por prompt en el sentido habitual.
- La brecha frente a AR se reduce con tamano y datos, pero sigue por encima de 2; el salto de 50M a 87M no es distinguible de la variacion entre semillas de entrenamiento.
- Las decodificaciones intermedias por nivel pueden ser incoherentes y no deben interpretarse como razonamiento del modelo.
- Menos llamadas al modelo no equivalen a menor latencia: cada llamada NCM es mayor y hay que sumar la decodificacion del codec.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; al entrenarse solo con TinyStories, el vocabulario y los temas estan muy acotados.
- Licencia MIT, que permite uso comercial, pero el modelo no esta pensado para produccion y su ecosistema de inferencia es limitado (`ncm_mlx`, sin soporte en vLLM, llama.cpp ni Ollama).
- No es un checkpoint de Transformers ni de `mlx_lm`; requiere el paquete `ncm-mlx` y Python 3.12.
- El modelo se publico antes como `janmusic/ncm-tinystories-87m-x4-mlx`; el nombre antiguo redirige al actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janmusic/NCM-TinyStories-87M-MLX
- Repositorio GitHub: https://github.com/janmus1c/ncm-mlx
- Documentacion: https://janmus1c.github.io/ncm-mlx/
- Plataformas soportadas: https://janmus1c.github.io/ncm-mlx/platforms/
- Working paper (Zenodo): https://doi.org/10.5281/zenodo.23953213
- Paper NCM (arXiv): https://arxiv.org/abs/2610.14162
- Demo de replay: https://huggingface.co/spaces/janmusic/NCM-Refinement-Replay
- Baseline autorregresivo: https://huggingface.co/janmusic/AR-TinyStories-91M-MLX
- Checkpoint upstream de Kumbong et al.: https://huggingface.co/janmusic/NCM-TinyStories-89M-Upstream-MLX
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
