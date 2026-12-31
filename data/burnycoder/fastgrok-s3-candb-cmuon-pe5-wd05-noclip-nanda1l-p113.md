# BurnyCoder/fastgrok-s3-candB-cmuon-pe5-wd05-noclip-nanda1l-p113

## Resumen

`BurnyCoder/fastgrok-s3-candB-cmuon-pe5-wd05-noclip-nanda1l-p113` es un checkpoint de entrenamiento experimental publicado por Libor "Burny" Burian (Hypercurious Lab) dentro del proyecto *Faster Grokking of Modular Addition in Toy Transformers*. No es un modelo de lenguaje de uso general: es un transformer de juguete de una sola capa entrenado para resolver la tarea aritmetica de suma modular con modulo 113 a partir de un subconjunto de solo el 30 % de los pares de entrada.

El interes del artefacto es de investigacion en interpretabilidad mecanistica y en el fenomeno del *grokking*. El checkpoint documenta una configuracion concreta de optimizador y regularizacion (denominada CandB-Pool: C-Muon sin escalado, con PE5, lr=0.06, weight decay 0.50 y sin gradient clipping, mas una perdida `log1p_ce`) que alcanza el 95 % de acierto sostenido en test en 520 pasos (15,77 s) y el 99 % en 600 pasos (18,07 s), con exactitud final de 100,00 % en entrenamiento y 99,84 % en test.

Su relevancia ahora es metodologica: permite reproducir y comparar curvas de generalizacion tardia en una tarea controlada, con metricas verificadas (T_train99, T_first95/99, T_sustained95/99) y sin colapsos posteriores al cruce de umbral. El repo tiene 0 descargas y 0 likes, y ocupa 0.0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de una capa (`nanda_1l`: `layers=1`, `d_model=128`, `heads=4`) |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico; tarea de suma modular) |
| Licencia | MIT |
| Formato de pesos | no disponible (proyecto basado en PyTorch; el tamano del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, con 226.048 parametros en total, del estilo de los modelos de juguete empleados habitualmente en estudios de interpretabilidad mecanistica (la nomenclatura `nanda_1l` remite a la configuracion clasica de Neel Nanda para suma modular). La tarea es `mod_add_nanda` con `modulus=113` y `train_fraction=0.3`, es decir, se entrena con el 30 % de los pares posibles y se evalua en el 70 % restante para medir generalizacion. La semilla es 101 y `batch_size=None` en la configuracion registrada.

El metodo de entrenamiento del run `S3-01_candB_cmuon_pe5_lr0.06_wd0.50_noclip_s101` (Stage `stage3`, Track `1A`) es `CandB-Pool: Unscaled C-Muon (PE5, lr=0.06, wd=0.50, no-clip) + log1p-CE`, descrito como la comprobacion superior con weight decay 0.50 para C-Muon sin clipping. La perdida es `log1p_ce`. Las metricas declaradas son: `T_train99=100`, `T_first95=520`, `T_first99=600`, `T_sustained95=520`, `T_sustained99=600`, tiempo total hasta 95 % sostenido de 15,77 s y hasta 99 % de 18,07 s, con 28,962 ms por paso. No se registraron colapsos posteriores al cruce por debajo del 95 % (exactitud minima en test tras el cruce: 99,02 %). La exactitud final es de 100,00 % en entrenamiento y 99,84 % en test.

## Capacidades

- Resolucion de sumas modulares con modulo 113, incluyendo pares no vistos durante el entrenamiento (exactitud final en test del 99,84 %).
- Generalizacion tardia (*grokking*) reproducible bajo una configuracion concreta de optimizador, regularizacion y funcion de perdida.
- Salida con distribucion de probabilidad sobre la respuesta: la model card reporta probabilidades top-1 entre 0,9971 y 1,0000 en los ejemplos mostrados.
- Trazabilidad experimental: identificador de run, semilla, etapa y track, lo que facilita la comparacion entre configuraciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, ni capacidades multilingues, de vision o de audio.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Reproduccion de experimentos de grokking: el checkpoint sirve como referencia fija de una configuracion CandB-Pool concreta (lr=0.06, wd=0.50, sin clipping) para contrastar tiempos de cruce (T_first95=520, T_sustained99=600) frente a otras variantes del mismo banco de pruebas.
- Investigacion en interpretabilidad mecanistica: con 226.048 parametros y una sola capa, es viable aplicar analisis de circuitos, ablaciones de cabezas y estudio de representaciones trigonometricas de la suma modular con coste computacional minimo.
- Docencia y divulgacion: la tarea y el tamano permiten explicar en un seminario el fenomeno de la generalizacion tardia en 18,07 s de entrenamiento, con metricas observables y ejemplos verificables.
- Validacion de optimizadores: dado que el run documenta C-Muon sin escalado y `log1p_ce`, puede usarse como control en estudios comparativos de optimizadores alternativos o de esquemas de weight decay.
- Analisis de estabilidad post-cruce: el registro de cero colapsos por debajo del 95 % y una exactitud minima post-cruce de 99,02 % lo convierten en una referencia util para medir la robustez del conocimiento memorizado tras la generalizacion.
- Pruebas de infraestructura de entrenamiento: las metricas de tiempo (28,962 ms por paso, 15,77 s hasta 95 %) sirven para calibrar bancos de pruebas ligeros en PyTorch y detectar regresiones de rendimiento.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles proceden de la propia model card y corresponden a las metricas de entrenamiento y evaluacion del run, sin comparaciones contra otros modelos.

| Metrica | Valor |
|---|---|
| Exactitud final en entrenamiento | 100,00 % |
| Exactitud final en test | 99,84 % |
| T_train99 (pasos hasta 99 % en entrenamiento) | 100 |
| T_first95 / T_first99 | 520 / 600 |
| T_sustained95 / T_sustained99 | 520 / 600 |
| Tiempo hasta 95 % sostenido | 15,77 s |
| Tiempo hasta 99 % sostenido | 18,07 s |
| Tiempo por paso | 28,962 ms |
| Colapsos post-cruce (<95 %) | 0 |
| Exactitud minima post-cruce en test | 99,02 % |

Ejemplos de predicciones en datos reservados:

| Entrada | Prediccion | Verdad | Probabilidad top-1 | Acierto |
|---|---|---|---|---|
| `41 + 81 (mod 113) = 9` | 9 | 9 | 0,9997 | Si |
| `16 + 33 (mod 113) = 49` | 49 | 49 | 0,9999 | Si |
| `94 + 13 (mod 113) = 107` | 107 | 107 | 0,9971 | Si |
| `39 + 21 (mod 113) = 60` | 60 | 60 | 0,9978 | Si |
| `45 + 18 (mod 113) = 63` | 63 | 63 | 1,0000 | Si |
| `29 + 41 (mod 113) = 70` | 70 | 70 | 0,9993 | Si |
| `37 + 53 (mod 113) = 90` | 90 | 90 | 1,0000 | Si |
| `109 + 26 (mod 113) = 22` | 22 | 22 | 0,9999 | Si |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la suma modular con modulo 113.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 226.048 parametros totales, el peso en precision completa ocupa menos de 1 MB, por lo que el coste de memoria en inferencia es despreciable y no se publica una cifra de VRAM.
- GPU recomendadas: no disponible. El tamano del modelo permite inferencia y entrenamiento rapido en CPU; la model card no especifica GPU utilizada.
- Encaje en GPU de consumo: si, en cualquier GPU moderna y tambien en CPU, dado el numero de parametros y las metricas de tiempo declaradas (28,962 ms por paso).
- Opciones de despliegue: el proyecto emplea PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no se publican tasas de inferencia por token ni de peticiones por segundo; el unico dato temporal es el coste de entrenamiento por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/fastgrok-s3-candB-cmuon-pe5-wd05-noclip-nanda1l-p113` | 226.048 | no disponible | Suma modular, modulo 113, 30 % de entrenamiento | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros runs del mismo proyecto Faster Grokking | no disponible | no disponible | Suma modular (`mod_add_nanda`) | no disponible en la informacion proporcionada | Repositorio GitHub y Hugging Face del autor |
| Baseline `nanda_1l` con optimizador estandar | 226.048 (misma arquitectura declarada `nanda_1l`) | no disponible | Suma modular | no disponible | No disponible en la informacion proporcionada |
| Modelos de lenguaje de proposito general de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay disponibles datos comparativos de rendimiento frente a terceros; las unicas cifras publicadas son las del propio run.

## Limitaciones y advertencias

- Alcance funcional muy restringido: el modelo solo realiza sumas modulares con modulo 113; no genera texto libre ni admite instrucciones arbitrarias.
- Sesgos: no hay informacion proporcionada sobre sesgos de datos; la tarea es aritmetica y no textual, por lo que los sesgos tipicos de modelos de lenguaje no se han evaluado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir una clase incorrecta del rango 0-112; en test la exactitud final es del 99,84 %, es decir, existe un 0,16 % de error.
- Limitaciones de contexto: el contexto maximo no esta documentado; el formato de entrada y salida esperado debe inferirse del codigo del repositorio asociado.
- Idiomas: no se documentan idiomas; el modelo no procesa texto natural.
- Licencia: MIT, permisiva y compatible con uso comercial; conserve el aviso de copyright y la licencia.
- Caveats para produccion: el repositorio aparece con 0 descargas y 0 likes y un tamano declarado de 0.0 GB, por lo que conviene verificar la integridad y el contenido real de los archivos antes de usarlo. La ficha registra una fecha de creacion en 2026-12-31, dato a tener en cuenta al citarlo.
- Los resultados corresponden a una unica semilla (101); no hay informacion sobre varianza entre semillas ni sobre replicaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s3-candB-cmuon-pe5-wd05-noclip-nanda1l-p113
- Codigo del proyecto: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog u otros enlaces: no disponibles en la informacion proporcionada.
