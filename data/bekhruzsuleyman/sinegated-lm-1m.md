# bekhruzsuleyman/sinegated-lm-1m

## Resumen

SinGatedLM es una arquitectura de lenguaje experimental desarrollada por el usuario bekhruzsuleyman (repositorio `bekhruzsuleyman/sinegated-lm-1m`) que propone una modificacion concreta del bloque de atencion: en lugar de usar la salida de la atencion solo como transformacion residual aditiva, la utiliza como senal de control multiplicativa y sinusoidal para otra transformacion aprendida, segun la operacion `f(x, y) = (Wx + b) ⊙ (α · sin(y))`. El modelo es un transformer estandar (atencion multi-cabeza, embedding de tokens y posicional, cabeza de vocabulario) en el que se sustituye el segundo bloque `MHA + residual + Linear` por un bloque `SinGatedAttention` sin residual alrededor de la puerta.

El repositorio documenta experimentos a nivel de caracter (texto de Shakespeare con 83 caracteres distintos) en presupuestos de parametros muy pequenos: ~64K y ~1M de parametros, con `block_size = 128`, 4 cabezas y `d_model = 292` en la configuracion de 1M. La relevancia es limitada y estrictamente investigadora: el propio autor aclara que no pretende demostrar superioridad universal, sino explorar si la modulacion sinusoidal condicionada por atencion aporta algo con presupuestos pequenos. El repo figura con 0.0 GB, 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, y sin pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloque propietario SinGatedAttention (gating sinusoidal condicionado por la salida de la atencion) |
| Parametros totales | Aproximadamente 1,027,048 (variante de ~1M); tambien se reportan ~64,660 parametros en el experimento inicial |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`block_size = 128`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenamiento a nivel de caracter sobre texto en ingles de Shakespeare, 83 caracteres) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 0.0 GB; no se publican checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue una pila minima: embedding de tokens mas embedding posicional, proyeccion lineal, atencion multi-cabeza con conexion residual, proyeccion lineal, bloque `SinGatedAttention` y cabeza de vocabulario. La innovacion se situa despues de la atencion: con `A = Attention(x)`, la puerta se calcula como `g = α · sin(A)` y la salida como `h ⊙ g`, donde `h = Wx + b`. El bloque de gating no lleva residual, de modo que la puerta debe actuar necesariamente sobre la representacion. No se emplean mecanismos de decodificacion especulativa, atencion lineal ni componentes de estado espacio-temporal.

El entrenamiento es un preentrenamiento de modelado de lenguaje a nivel de caracter sobre `input.txt` (texto de Shakespeare, 83 caracteres) con 3,000 pasos en la mayoria de las variantes reportadas. No se documenta RLHF, DPO, SFT ni composicion de dataset mas alla del corpus citado. El autor marca explicitamente el estado de reproducibilidad de cada resultado: la corrida de ~1M con 8,000 pasos es una ejecucion interna cuyos logs y configuracion no se conservaron y se describe como no verificada; la comparacion de ~1M frente a ~1.5M con 3,000 pasos es no pareada (dimensiones no coincidentes).

## Capacidades

- Generacion de texto a nivel de caracter en el dominio del corpus de entrenamiento (texto de estilo Shakespeare en ingles).
- Modelado de lenguaje autorregresivo con ventana de 128 caracteres.
- Capacidad de razonamiento, codigo o matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; vocabulario limitado a 83 caracteres.
- Capacidades especiales: el mecanismo de gating sinusoidal condicionado por atencion, como aportacion de investigacion arquitectonica.
- No se reportan modos de pensamiento ni etiquetas think, ni capacidades de vision o audio.

## Casos de uso

- Investigacion en arquitecturas alternativas de atencion: usar el modelo para reproducir el experimento de ~1M parametros ajustando `d_model_plain = 292` y comparar curvas de perdida frente al baseline PlainLM con recuento de parametros identico.
- Estudio de tecnica de gating: analizar el efecto de la modulacion `α · sin(A)` sin residual sobre la optimizacion, dado que la ventaja se observa a lo largo del entrenamiento (por ejemplo, perdida de validacion 2.5603 frente a 2.6931 en la variante de ~64K, con un parametro extra).
- Docencia y prototipado sobre transformers: el codigo es compacto (embedding, atencion multi-cabeza, `SinGatedLinear`, cabeza de vocabulario) y resulta util para explicar el papel del residual y del control multiplicativo en un bloque de atencion.
- Pruebas de convergencia en presupuestos de computo muy bajos: el entrenamiento de ~64K parametros por 3,000 pasos se ejecuta en torno a 21-22 segundos, lo que permite iterar rapido sobre variantes del bloque.
- Generacion de texto de dominio cerrado y estilizado: con el modelo entrenado, producir continuaciones de texto de 128 caracteres de estilo shakespiriano en ingles, adecuado para demostraciones sobre modelado a nivel de caracter.
- Base para experimentos de ablacion: sustituir el bloque `SinGatedAttention` por el bloque estandar `MHA + residual + Linear` manteniendo la semilla y comparar perdidas en hitos intermedios (800, 1300, 1600, 2000, 2400, 2999 iteraciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son perdidas de validacion del entrenamiento a nivel de caracter:

| Experimento | Modelo | Parametros | Pasos | Perdida de validacion final | Tiempo |
|---|---|---:|---:|---:|---:|
| Semilla 42, ~64K (pareado) | PlainLM | 64,659 | 3,000 | 2.6931 | 22.0 s |
| Semilla 42, ~64K (pareado) | SinGatedLM | 64,660 | 3,000 | 2.5603 | 21.7 s |
| ~1M (pareado, `d_model = 292`) | SinGatedLM | 1,027,048 | 3,000 | no disponible (tabla truncada en la model card) | no disponible |
| ~1M (pareado, `d_model = 292`) | PlainLM | 1,027,047 | 3,000 | no disponible (tabla truncada en la model card) | no disponible |
| ~1M | SinGatedLM | ~1M | 8,000 | no disponible; corrida interna no verificada | no disponible |
| ~1M vs ~1.5M (no pareado) | SinGatedLM / PlainLM | ~1M / ~1.5M | 3,000 | no disponible | no disponible |

Curva de convergencia reportada (semilla 42, ~64K):

| Iteracion | SinGatedLM | PlainLM |
|---:|---:|---:|
| 800 | 2.7418 | 2.8728 |
| 1300 | 2.6677 | 2.7664 |
| 1600 | 2.6673 | 2.7819 |
| 2000 | 2.6180 | 2.7158 |
| 2400 | 2.6016 | 2.7247 |
| 2999 | 2.5603 | 2.6931 |

## Requisitos de hardware

- VRAM para inferencia: del orden de decenas de megabytes para ~1M de parametros en fp32 (unos 4 MB de pesos) mas las activaciones de una ventana de 128 tokens; no disponible una cifra medida.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento de referencia de 3,000 pasos corre en ~22 s en hardware modesto (GPU concreta no especificada).
- Cabe en GPU de consumo (si, sin datos concretos de cual), en CPU y en portatiles actuales.
- Opciones de despliegue: no se documentan integraciones; al ser un modelo PyTorch propio con bloques personalizados (`SinGatedLinear`, `SinGatedAttention`), no hay conversiones a GGUF, vLLM, TGI ni Ollama en la informacion disponible. Seria necesario exportar los pesos y registrar el modulo custom para usar esos runtimes.
- Latencia y throughput: no disponibles; el unico tiempo reportado es de entrenamiento (~21.7-22.0 s para 3,000 pasos a ~64K parametros).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SinGatedLM | ~64,660 / 1,027,048 | 128 tokens | Perdida de validacion 2.5603 a ~64K, 3,000 pasos, nivel de caracter | no disponible | Repo sin pesos (0.0 GB) |
| PlainLM (baseline del propio repo) | 64,659 / 1,027,047 | 128 tokens | Perdida de validacion 2.6931 a ~64K, 3,000 pasos | no disponible | Codigo en el repo |
| MiniLM / DistilBERT y similares | decenas de millones | 512 tokens | no disponible (no comparables: encoder, tarea distinta) | MIT / Apache-2.0 en sus repos | Publicados en HF |
| TinyStories-style LMs | 1M-10M | 256-1024 tokens | no disponible | variables | Publicados en HF |

No hay comparativas directas publicadas frente a modelos de la misma categoria a nivel de caracter; la unica referencia pareada es el baseline PlainLM del propio repositorio.

## Limitaciones y advertencias

- Presupuesto de parametros minimo (~64K-1M) y contexto de 128 tokens: el modelo no es utilizable para generacion de texto realista ni para tareas fuera del dominio del corpus de Shakespeare a nivel de caracter.
- Tokenizacion por caracter con vocabulario de 83 simbolos: no soporta texto general ni otros idiomas.
- Evidencia limitada: se reporta una unica semilla (42) en la comparacion pareada de ~64K; no hay intervalos de confianza ni repeticiones.
- El experimento de ~1M con 8,000 pasos es una corrida interna sin configuracion ni logs conservados; debe tratarse como no verificado.
- La comparacion de ~1M frente a ~1.5M no esta pareada, por lo que no es valida para concluir superioridad.
- La model card original aparece truncada en la tabla de resultados del experimento de ~1M, de modo que las perdidas de esa variante no estan disponibles.
- Sin licencia declarada: no puede asumirse uso comercial ni redistribucion de pesos hasta que el autor la especifique.
- No se publican pesos: el repositorio ocupa 0.0 GB, por lo que hoy solo es reproducible entrenando desde el codigo.
- Riesgo de alucinacion: aplicable en un modelo de 1M parametros entrenado a nivel de caracter; las continuaciones seran incoherentes fuera del estilo del corpus.
- El gating `sin(A)` introduce periodicidad y puede producir saturacion o gradientes atipicos segun la escala de la atencion; el autor no documenta analisis numerico de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bekhruzsuleyman/sinegated-lm-1m
- Repositorio, paper, blog o demo adicionales: no disponible
