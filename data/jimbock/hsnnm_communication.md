# Jimbock/HSNNM_COMMUNICATION

## Resumen

HSNNM_COMMUNICATION es el repositorio de checkpoints asociado al articulo "Is Communication All You Need? Quality and Wall-Clock Costs of Sparse Lobe Routing", obra de Kastiel Tjuandra (publicado bajo el usuario Jimbock). No es un modelo de proposito general, sino un conjunto de pesos de investigacion en PyTorch que compara tres variantes de una capa feed-forward de transformer: una linea base densa, HSNNM (enrutamiento top-1 por lobulos con k-winners-take-all y fuerzas hebbianas) y HSNNM con una puerta de fiabilidad denominada TALK.

El modelo opera a nivel de caracter, con una dimension oculta de 384, cuatro capas y seis cabezas de atencion, entrenado sobre dos corpus: un subconjunto de TinyStories (10 % del split de entrenamiento) y Wikipedia en ingles. Su relevancia es experimental: cuantifica el compromiso entre eficiencia computacional (reduccion de FLOPs del 49,6 % en TinyStories y del 36,3 % en Wikipedia) y calidad (perplejidad de validacion un 20,8 % y un 11,7 % superior a la linea base densa, respectivamente), ademas de medir el coste en tiempo real, donde resulto mas lento que el baseline denso en el hardware probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa feed-forward de lobulos dispersos (HSNNM) y variante con puerta TALK; linea base densa incluida |
| Parametros totales | No disponible (dimension oculta 384, 4 capas, 6 cabezas de atencion en los checkpoints de TinyStories) |
| Parametros activos | No disponible |
| Longitud de contexto | 256 tokens (secuencia de entrenamiento en los checkpoints de TinyStories) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (checkpoints y codigo); articulo bajo CC BY 4.0 |
| Formato de pesos | Checkpoints PyTorch `.pt` (no safetensors, no GGUF); incluyen estado del modelo, optimizador, scheduler y metadatos |

## Arquitectura y entrenamiento

La arquitectura es un transformer a nivel de caracter. Los checkpoints de TinyStories usan dimension oculta de 384, cuatro capas, seis cabezas de atencion, longitud de secuencia 256, tamano de lote 64, optimizador AdamW y autocast bf16 con pesos maestros en fp32. Las variantes HSNNM sustituyen la capa feed-forward densa por un mecanismo de enrutamiento top-1 por lobulos con dispersion k-winners-take-all intra-lobulo y fuerzas hebbianas. Los checkpoints TALK anaden un mecanismo de residual con puerta separado.

El entrenamiento se realizo sobre dos corpus: un subconjunto de TinyStories (10 % del split de entrenamiento) y Wikipedia. Los experimentos se ejecutaron en una AMD RX 9060 XT bajo Windows con PyTorch 2.9.1+rocm7.2.1 en modo eager. Los checkpoints de TinyStories llegan al paso 6100 (variantes dense, hsnnm y talkv2) o al paso 2500 (talk_s0, talk_s1, talk_s2); los de Wikipedia llegan al paso 58342.

## Capacidades

- Generacion de texto a nivel de caracter en ingles.
- Modelado de lenguaje autoregresivo con contexto de 256 tokens.
- Razonamiento, codigo, matematicas y vision: no disponibles en esta configuracion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: comparacion experimental entre capa densa, HSNNM y TALK para medir eficiencia (FLOPs) y calidad (perplejidad).

## Casos de uso

- Investigacion academica sobre eficiencia en transformers: los checkpoints permiten reproducir la comparativa entre capa densa, HSNNM y TALK y validar las cifras de FLOPs y perplejidad del articulo.
- Estudio de mecanismos de enrutamiento disperso: util para analizar como el enrutamiento top-1 por lobulos y la dispersion k-winners-take-all afectan a la calidad del modelo en corpus pequenos.
- Experimentos de aprendizaje hebbiano: los pesos permiten inspeccionar el comportamiento de las fuerzas hebbianas en una capa feed-forward de transformer.
- Reproduccion de resultados: los directorios incluyen `config.yaml`, `vocab.json` y checkpoints finales, lo que facilita repetir las ejecuciones descritas en el articulo.
- Analisis de coste en tiempo real: sirve para contrastar las metricas de FLOPs frente al tiempo de reloj medido en hardware AMD con ROCm.
- Docencia y formacion: ejemplo practico de comparativa controlada entre arquitecturas de transformer a nivel de caracter en corpus pequenos.
- Evaluacion de puertas de fiabilidad: la variante TALK permite estudiar el efecto de un mecanismo de gating residual sobre la perplejidad.

## Benchmarks y rendimiento

Perplejidad de validacion a nivel de caracter (datos del articulo y la model card):

| Corpus | Dense | HSNNM | TALK |
|---|---:|---:|---:|
| TinyStories (10 % train split) | 2,1900 | 2,6463 | 2,6418 (media de 3 semillas, rango 0,0751) |
| Wikipedia | 3,1087 | 3,4731 | 3,4554 |

Reduccion de FLOPs: 49,6 % en TinyStories y 36,3 % en Wikipedia. Incremento de perplejidad frente a la linea base densa: 20,8 % en TinyStories y 11,7 % en Wikipedia. En tiempo de reloj, HSNNM resulto mas lento que el baseline denso en el hardware probado (AMD RX 9060 XT, PyTorch eager). Los baselines densos son ejecuciones unicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,1 GB e incluye checkpoints con estado de optimizador y scheduler, por lo que el peso en memoria de inferencia es menor que el tamano del repositorio.
- GPU recomendadas: los experimentos se ejecutaron en una AMD RX 9060 XT con ROCm 7.2.1; no se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el hardware utilizado en el articulo (AMD RX 9060 XT).
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI; los checkpoints son PyTorch personalizados y requieren el codigo HSNNM del repositorio de GitHub.
- Latencia y throughput estimados: no disponibles; el articulo indica que HSNNM fue mas lento en tiempo de reloj que el baseline denso en modo eager.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers a nivel de caracter con enrutamiento disperso por lobulos). La comparativa interna del propio articulo (dense vs HSNNM vs TALK) se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Los checkpoints son pesos de investigacion, no un modelo listo para produccion; requieren el codigo HSNNM del repositorio de GitHub para cargarse.
- No son compatibles con Hugging Face Transformers: son checkpoints PyTorch completos con estado de optimizador, scheduler y metadatos.
- Cargar checkpoints `.pt` con `weights_only=False` implica riesgo de ejecucion de codigo arbitrario; solo deben cargarse desde una fuente de confianza.
- El modelo es a nivel de caracter y solo soporta ingles; no es adecuado para tareas multilingues ni para generacion de texto de alta calidad.
- La perplejidad de HSNNM y TALK es entre un 11,7 % y un 20,8 % superior a la linea base densa, por lo que la eficiencia en FLOPs no se traduce en mejor calidad.
- El rendimiento en tiempo de reloj fue peor que el baseline denso en el hardware probado, por lo que la reduccion de FLOPs no implica mayor velocidad real.
- Los baselines densos son ejecuciones unicas, lo que limita la significancia estadistica de la comparacion.
- La licencia MIT cubre los checkpoints y el codigo; los datasets de terceros (TinyStories, Wikipedia) mantienen sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/Jimbock/HSNNM_COMMUNICATION
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.24557618
- Articulo original HSNNM (Zenodo): https://doi.org/10.5281/zenodo.21358950
- Codigo (GitHub): https://github.com/jimbock1/hsnnm-communication
