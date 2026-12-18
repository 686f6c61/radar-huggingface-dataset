# Lucasgitguy-co/LvW-Tape

## Resumen

LvW-Tape es un modelo de audio-a-audio muy compacto (3.681 parametros) basado en una red GRU que emula la etapa no lineal de una grabadora de cinta de bobina abierta Akai: saturacion, ecualizacion de cinta y head bump. El modelo se entrena sobre el Magnetic Tape Recorder Dataset publico (Mikkonen, Wright, Moliner y Valimaki, Zenodo 2023, CC BY 4.0) y cubre dos cintas concretas: MAXELL a 7,5 ips y SCOTCH a 3,75 ips.

La propuesta es poco convencional: la red solo modela la parte no lineal, mientras que el wow, el flutter y el ruido de fondo (hiss) se reproducen mediante una curva de retardo medida (16.384 valores a 10 ms) y un filtro FIR de 511 taps que acompanan al modelo. Funciona a 48 kHz en tiempo real dentro de un AudioWorklet de navegador en JavaScript puro, con un coste medio de 0,63 ms por bloque estereo de 128 muestras en Chromium 160.

Es relevante como ejemplo de modelado de circuitos analogicos con redes neuronales minimas y de despliegue multiplataforma (ONNX, OpenVINO, MLX, GGUF, safetensors), aunque el propio autor declara que el modelo no supero su puerta de calidad en la cinta Scotch a niveles medios y altos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red recurrente) con estado oculto de 32 unidades |
| Parametros totales | 3.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa audio por bloques con 8 muestras de lookahead |
| Tipos de cuantizacion | fp32, fp16, int8 (ONNX); fp32 y fp16 (OpenVINO, GGUF); pesos PyTorch en safetensors |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | safetensors, ONNX, OpenVINO IR, MLX, GGUF, JSON + JavaScript (tape-gru.js) |
| Frecuencia de muestreo | 48 kHz, entrada mono float32 |
| Entradas / salidas | feats (1, T, 4) y h0 (1, 1, 32) -> y (1, T, 1) y hn |

## Arquitectura y entrenamiento

El nucleo es una GRU de 32 unidades ocultas que recibe cuatro caracteristicas por muestra: la muestra actual, la muestra retrasada 8 posiciones y un vector one-hot de dos dimensiones que identifica la cinta (MAXELL 7,5 ips o SCOTCH 3,75 ips). La red se encarga unicamente de la respuesta no lineal (saturacion, ecualizacion y head bump); el wow y el flutter se aplican con una linea de retardo fraccional controlada por una curva medida de 16.384 valores (uno cada 10 ms), y el hiss se genera filtrando ruido blanco unitario con un FIR de 511 taps, con ruido independiente por canal.

El entrenamiento se realizo durante dos horas en la CPU de un MacBook Air M4 mediante el script `run.sh all` del repositorio Gitguy268/lvw-tape, que descarga el dataset, alinea cada grabacion con su fuente muestra a muestra, entrena, evalua y exporta. Los ultimos 15 minutos de cada cinta se reservaron como conjunto de test. La validacion dejo de mejorar unos 6 minutos despues de iniciar la segunda hora, lo que sugiere que ampliar el entrenamiento con este tamano no resolvera el error residual en Scotch.

## Capacidades

- Emulacion de la etapa no lineal de una grabadora Akai de bobina abierta a 48 kHz.
- Modelado de dos cintas: MAXELL a 7,5 ips y SCOTCH a 3,75 ips, seleccionables mediante un vector one-hot.
- Reproduccion de wow y flutter mediante curva de retardo medida (misma curva en ambos canales).
- Generacion de hiss mediante filtrado FIR de ruido blanco, independiente por canal.
- Inferencia en tiempo real en navegador con AudioWorklet en JavaScript puro (sin dependencias de ONNX Runtime).
- Exportacion a multiples formatos: ONNX (fp32, fp16, int8), OpenVINO IR, MLX, GGUF y safetensors.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de procesamiento de senal de audio.

## Casos de uso

- Emulacion de cinta en un plugin de audio en el navegador: el modelo y su GRU en JavaScript caben en el presupuesto de tiempo real de un AudioWorklet (0,63 ms de media frente a 1,33 ms disponibles por bloque de 128 muestras), lo que permite ofrecer un efecto de cinta sin servidor ni WebAssembly.
- Procesado offline de pistas musicales: aplicando la GRU sobre un fichero completo en ONNX Runtime o MLX se obtiene una saturacion y ecualizacion de cinta coherente con la maquina medida, util para mastering o para dar caracter a stems.
- Prototipado de plugins de escritorio: la disponibilidad de pesos en ONNX, OpenVINO y MLX permite integrar el modelo en C++, Python o Swift sin reentrenar, y los ficheros de `ref/` sirven para validar cada port.
- Investigacion en modelado de circuitos analogicos: el modelo sirve como caso de estudio de una red de 3.681 parametros que combina una parte aprendida (no lineal) con una parte fisica medida (wow, flutter, hiss), reproducible con un script.
- Educacion y demostraciones de audio en web: al ejecutarse integramente en el navegador con JavaScript plano, es adecuado para demos interactivas de procesado de audio sin infraestructura.
- Generacion de datos sinteticos con caracter de cinta: para aumentar datasets de audio con saturacion y ruido realistas de una maquina concreta, siempre que el usuario acepte las limitaciones de Scotch a niveles medios y altos.
- Comparacion de formatos de despliegue: los ficheros `checks.json` y `js-check.json` permiten medir diferencias numericas frente a PyTorch (ONNX 3e-7, fp16 2e-4, int8 2,7e-3, OpenVINO 3e-4, MLX 2e-7, GGUF f32 2e-7, JavaScript 2e-7) como referencia de portabilidad.

## Benchmarks y rendimiento

Resultados de error-to-signal ratio (ESR) sobre 15 minutos de musica no vista por cinta y nivel de grabacion (limite de la puerta de calidad: 0,05):

| | Maxell quiet | medium | loud | Scotch quiet | medium | loud |
|---|---|---|---|---|---|---|
| Sin modelo (entrada = salida) | 0,585 | 0,760 | 0,926 | 0,659 | 0,791 | 0,925 |
| Tras 1 hora de entrenamiento | 0,015 | 0,054 | 0,062 | 0,024 | 0,107 | 0,102 |
| Tras 2 horas (este modelo) | 0,017 | 0,045 | 0,042 | 0,022 | 0,077 | 0,069 |

| Comprobacion | Resultado | Limite | Estado |
|---|---|---|---|
| ESR Maxell | 0,017 / 0,045 / 0,042 | 0,05 | pasa |
| ESR Scotch | 0,022 / 0,077 / 0,069 | 0,05 | falla en medium y loud |
| Wow y flutter, modelo / real | 0,970 Maxell, 0,922 Scotch | 0,8 a 1,2 | pasa |
| Espectro de hiss, distancia al hiss no visto | 0,77 dB, 0,82 dB | no disponible | no disponible |
| Tiempo real, bloque estereo de 128 muestras | 0,63 ms de media en AudioWorklet de Chromium 160 | 1,33 ms de media, 2,67 ms p99 | pasa |
| ABX a ciegas | no realizado | 7/10 | pendiente |

El autor senala que la mayor parte del error restante esta en agudos: por encima de 5 kHz se concentra el 58 % del error en Maxell y el 64 % en Scotch (medido sobre el modelo de 1 hora).

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 3.681 parametros el modelo ocupa unos pocos kilobytes en cualquiera de sus formatos.
- GPU recomendadas: no requiere GPU; el autor indica que una GRU tan pequena es mas rapida en la CPU de un MacBook Air M4 que en su GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (Python), OpenVINO IR (fp32/fp16), MLX con `mlx_run.py`, GGUF leido con el paquete `gguf` (no hay runtime de llama.cpp para GRU), y JavaScript puro en AudioWorklet mediante `tape-gru.js`.
- Latencia y throughput: 0,63 ms de media por bloque estereo de 128 muestras en Chromium 160 en reposo; 2,65 ms medido con los nucleos ocupados por otro entrenamiento. El modelo mira 8 muestras hacia delante, de modo que la salida queda alineada con la entrada retrasada 8 muestras.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible. El propio autor indica que este modelo no es un cassette deck ni un modelo de otra maquina, por lo que no se dispone de una comparativa directa con otras emulaciones neuronales de cinta.

## Limitaciones y advertencias

- Una sola maquina y dos cintas: no cubre otras grabadoras, tipos de cinta, velocidades ni niveles de grabacion.
- Scotch incumple el limite de error en niveles medio y alto, y el fallo se concentra en agudos (por encima de 5 kHz).
- No se ha realizado la prueba ABX a ciegas; el autor reconoce que es la que determina si el resultado suena correcto.
- El segundo resultado sobre el test set no es una primera mirada: los cambios entre ambas evaluaciones se eligieron sobre validacion.
- La salida de la red no incluye hiss ni wow por si misma; hay que aplicar la curva de retardo y el filtro FIR por separado.
- Licencia de pesos CC BY 4.0 con obligacion de atribuir al Magnetic Tape Recorder Dataset (Mikkonen, Wright, Moliner y Valimaki, Zenodo 2023); el codigo es MIT.
- El proyecto no esta afiliado a los autores del dataset ni a Akai.
- Los ficheros GGUF no tienen runtime en llama.cpp; deben leerse con el paquete `gguf`.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Tape
- Repositorio de entrenamiento: https://github.com/Gitguy268/lvw-tape
- Dataset Magnetic Tape Recorder Dataset: https://doi.org/10.5281/zenodo.8085482
