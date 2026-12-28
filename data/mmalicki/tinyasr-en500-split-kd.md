# mmalicki/tinyasr-en500-split-kd

## Resumen

TinyASR EN500 · split-loss encoder distillation es un conjunto de checkpoints experimentales de un encoder de voz en ingles desarrollado por el usuario mmalicki, derivado del proyecto TinyASR. Se trata de un estudiante de 2.109.504 parametros obtenido mediante destilacion de conocimiento a partir del maestro TinyASR en-es-it-pt (rama inglesa), con un predictor y un joiner RNN-T sin estado. El modelo esta disenado para procesar caracteristicas FARGAN nativas a 100 Hz y producir representaciones de encoder a 25 Hz.

El problema que aborda es la compresion drastica de un sistema de reconocimiento automatico del habla (ASR) manteniendo la fidelidad de las representaciones internas del maestro, mediante una perdida dividida (split-loss) que combina MSE normalizado, entropia cruzada binaria sobre la emision de tokens y una KL condicional sobre tokens no vacios. Es relevante ahora porque publica snapshots intermedios de entrenamiento con reanudacion calida, lo que permite a investigadores inspeccionar la evolucion del proceso de destilacion.

El repositorio tiene un tamano de 0.0 GB segun los metadatos, con 0 descargas y 0 likes en el momento de la consulta, y la licencia no esta disponible. Es un artefacto de investigacion en fase temprana: los checkpoints `warm01.pt` (paso 205) y `warm03.pt` (paso 979) son instantaneas intermedias y la disponibilidad de snapshot no implica que el entrenamiento o la evaluacion hayan finalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder offline con 2 capas Conv1d de stride 2, 3 capas BiGRU de 192 unidades por direccion y proyeccion lineal de 384 a 512 |
| Parametros totales | 2.109.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder offline sobre segmentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch `.pt` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un encoder offline de tipo hibrido convolucional-recurrente. Recibe 20 caracteristicas FARGAN nativas (18 BFCC, pitch y correlacion) a 100 Hz, con buffers de normalizacion almacenados en el propio checkpoint. La pila consiste en dos capas Conv1d con stride 2 que reducen la frecuencia de muestreo, seguidas de tres capas BiGRU con 192 unidades por direccion y una proyeccion lineal final de 384 a 512 dimensiones que produce salida a 25 Hz. El checkpoint contiene pesos, buffers de normalizacion y metadatos de entrenamiento, y admite reanudacion calida con un optimizador nuevo; no incluye estado del optimizador, grabaciones fuente ni los pesos del maestro.

El estudiante parte de un checkpoint previo de 2.109.504 parametros destilado sobre el subconjunto limpio, y todos sus pesos son entrenables. El maestro congelado es la rama inglesa de TinyASR en-es-it-pt, con predictor y joiner RNN-T sin estado. El conjunto de entrenamiento objetivo es EN500, con 203.263 segmentos de entrenamiento (aproximadamente 480 horas) procedentes de LibriSpeech clean y other, AMI y VoxPopuli; los maestros se evaluan sobre audio original alineado por ID de grabacion y desplazamiento de muestra. La funcion de perdida combina MSE normalizado sobre las representaciones del encoder, entropia cruzada binaria sobre la emision de tokens frente a blank, y una KL condicional separada sobre tokens no vacios a temperatura 1,5, ponderada por la probabilidad de emision del maestro con un suelo minimo.

## Capacidades

- Extraccion de representaciones de voz en ingles a partir de caracteristicas FARGAN nativas a 100 Hz.
- Produccion de salidas de encoder a 25 Hz para alimentar un decodificador RNN-T externo.
- Destilacion orientada a conservar la fidelidad de representaciones del maestro mediante loss dividida.
- Checkpoints intermedios con soporte de reanudacion calida (warm restart) con optimizador nuevo.
- No incluye decodificador propio: se requiere el decodificador TinyASR correspondiente para transcribir.
- No se mencionan tool calling, capacidades de agentes, vision ni audio a traves de salida de texto generativa.
- Idioma unico declarado: ingles.

## Casos de uso

- Investigacion en destilacion de ASR: analizar la evolucion de la fidelidad del encoder frente al maestro comparando `warm01.pt` y `warm03.pt` a lo largo de los pasos 205 y 979.
- Experimentos de ASR en ingles de bajos recursos computacionales: el encoder de 2,1 millones de parametros reducen el coste frente al maestro completo para entornos con VRAM limitada.
- Evaluacion de la funcion de perdida split-loss: reproducir el entrenamiento con MSE normalizado, BCE sobre blank y KL condicional para medir el impacto de cada termino.
- Integracion en pipelines de investigacion sobre caracteristicas FARGAN: validar el flujo de 20 caracteristicas a 100 Hz hasta representaciones de 25 Hz con reanudacion calida.
- Estudio de la alineacion maestro-estudiante: emplear los metadatos de grabacion y desplazamiento para analizar diferencias de emision de tokens.
- Base para modelos de reconocimiento de voz embebidos en ingles: al ser un encoder pequeno con salida a 25 Hz, sirve como componente para prototipos de transcripcion en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 2.109.504 parametros el peso en fp32 ronda los 8,4 MB, aunque no se documenta huella de activaciones ni requisitos de decodificador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: los checkpoints se cargan con `torch.load(path, map_location="cpu", weights_only=True)` y se lee la clave `["model"]`; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmalicki/tinyasr-en500-split-kd | 2.109.504 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| TinyASR en-es-it-pt (maestro, rama inglesa) | no disponible | no disponible | no disponible | no disponible | Hugging Face (TelegramMessenger/TinyASR) |
| StableToken students | no disponible | no disponible | no disponible | no disponible | Hugging Face (mmalicki/stabletoken-students) |

## Limitaciones y advertencias

- Es un artefacto experimental en fase temprana: los snapshots `warm01.pt` y `warm03.pt` son intermedios y su presencia no implica que el entrenamiento o la evaluacion esten completos.
- Licencia no disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Solo soporta ingles y depende de caracteristicas FARGAN nativas a 100 Hz; no se documenta soporte multilingue.
- Requiere el decodificador TinyASR correspondiente para transcribir; el indice de salida del encoder para el frame `t` del decodificador es `max(0, t - 7)`.
- No incluye estado del optimizador, grabaciones fuente ni pesos del maestro, lo que limita la reproduccion exacta del entrenamiento.
- No hay benchmarks publicados, por lo que no es posible estimar calidad de transcripcion ni comparar de forma cuantitativa con alternativas.
- Riesgo de alucinacion, sesgos y limitaciones de contexto: no documentados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes y tamano de 0.0 GB en metadatos, lo que sugiere un estado muy incipiente de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/tinyasr-en500-split-kd
- Checkpoints: https://huggingface.co/mmalicki/tinyasr-en500-split-kd/tree/main/checkpoints
- Dataset EN500: https://huggingface.co/datasets/mmalicki/stabletoken-fargan-en500
- StableToken students: https://huggingface.co/mmalicki/stabletoken-students
- Runtime TinyASR: https://github.com/dkaraush/tinyasr
- Maestro TinyASR en-es-it-pt: https://huggingface.co/TelegramMessenger/TinyASR
