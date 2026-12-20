# mlboydaisuke/theta-3B-LiteRT

## Resumen

Theta-3B LiteRT es una conversión al formato LiteRT (`.tflite`) del modelo `weightspacelabs/theta-3B`, realizada por el usuario `mlboydaisuke`. A diferencia de un modelo de lenguaje convencional, Theta es un autoencoder cuyo dominio de entrada son redes neuronales: codifica los pesos de un modelo de PyTorch en latentes de forma `(ventanas, 2048, 128)` y los decodifica de vuelta a pesos. El repositorio publica dos ficheros: uno completo (codificador y decodificador, 5,46 GB) y otro solo con el decodificador (2,17 GB), ambos con pesos mixtos int8/float16/float32.

La relevancia de esta ficha es acotada: se trata de una conversión de inferencia para ejecución en CPU x86-64 y GPU de Apple Silicon (M4 Max), no de un modelo de chat ni de generación de texto. El repositorio tiene 11 descargas y 0 likes, y la model card advierte de que los teléfonos no se han probado. El interés técnico está en el pipeline de reconstrucción de pesos y en las cifras de fidelidad numérica frente a la implementación original en PyTorch.

El aviso más importante de la model card es que en GPU con precisión float16 (valor por defecto de LiteRT si no se configura) los resultados son incorrectos: la similitud coseno cae a 0,24, -0,16 y -0,01 en las tres redes de prueba. Es obligatorio forzar float32 con `GpuOptions(enforce_f32=True)` y permitir CPU junto a GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder de espacio de pesos (weight-space autoencoder) con ventanas de 2048 tokens y latentes de dimensión 128; arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible (el nombre del modelo base indica 3B; el repo pesa 7,7 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de proceso de 2048 tokens sobre pesos |
| Tipos de cuantización | Mixta: 44 capas del decodificador en int8 con cuantización de activaciones en tiempo de ejecución, 93 capas lineales en float16 calculadas en float32 en CPU, proyección de posición del codificador en float32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`), dos ficheros: `theta-2048-mixed.tflite` (5,46 GB) y `theta-2048-decoder-mixed.tflite` (2,17 GB) |

## Arquitectura y entrenamiento

Theta es un autoencoder entrenado sobre el espacio de pesos de otras redes neuronales: recibe los tensores de un modelo de PyTorch, los proyecta a latentes y los reconstruye. El proceso se aplica por ventanas de 2048 tokens, de modo que una red grande se trocea en múltiples ventanas que se procesan secuencialmente; la salida de latentes tiene forma `(ventanas, 2048, 128)`. El decodificador necesita además las posiciones y los tensores de condicionamiento de la red de origen, que se ilustran en las funciones `data` y `measure` de `theta_gpu.py`.

Esta conversión se generó con LiteRT Torch a partir de la revisión `c77103e` del repositorio original `weightspacelabs/theta-3B`. La cuantización es mixta y se eligió capa a capa: 44 capas del decodificador usan int8 con cuantización de activaciones en tiempo de ejecución, 93 capas lineales se almacenan en float16 y se calculan en float32 en CPU, y la proyección de posición del codificador permanece en float32. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque el objeto de entrenamiento son pesos de redes, no texto.

## Capacidades

- Codificación de pesos: convierte el `state_dict` de una red PyTorch en latentes de forma `(ventanas, 2048, 128)`.
- Decodificación de pesos: reconstruye tensores de pesos a partir de latentes, con las posiciones y condicionamientos de la red original.
- Reconstrucción de redes completas mediante `reconstruct.py`, que prepara la red con el paquete `wsl-theta` y los datos de preprocesado de los autores.
- Ejecución en LiteRT sobre CPU x86-64 (Linux) y sobre CPU y GPU de Apple M4 Max.
- Fidelidad numérica verificada: diferencia absoluta máxima de 0,0303 y coseno mínimo de 0,99991 en CPU Linux; 0,0032 y 0,99997 en GPU+CPU con float32 en M4 Max.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints: codificar los pesos de una red en latentes de 128 dimensiones por ventana para almacenar o transmitir representaciones más compactas que el `state_dict` original.
- Reconstrucción de pesos en entornos sin PyTorch: usar los `.tflite` para recuperar pesos en dispositivos donde solo está disponible el runtime de LiteRT.
- Investigación en weight-space learning: estudiar qué información del espacio de pesos conserva el autoencoder y comparar latentes entre arquitecturas.
- Auditoría de fidelidad de cuantización: emplear `theta_gpu.py` para medir el impacto de int8/float16 frente a la referencia en PyTorch antes de desplegar una conversión propia.
- Prototipado de técnicas de compresión neuronal: usar la reconstrucción como línea base frente a poda, cuantización o destilación de pesos.
- Validación en Apple Silicon: ejecutar la ruta GPU+CPU con float32 en M4 Max para comprobar la corrección de la conversión en hardware Apple antes de portarla a otros entornos.
- Pruebas de integración de LiteRT Torch: servir como caso de referencia de conversión de un modelo no textual a TFLite con cuantización mixta.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas de NLP, sino métricas de fidelidad de reconstrucción de pesos frente a la salida de Theta en PyTorch CPU. El criterio de aprobado es diferencia absoluta máxima ≤ 0,05 y similitud coseno ≥ 0,9999.

| Entorno | Diferencia absoluta máxima | Similitud coseno mínima |
|---|---:|---:|
| Linux x86-64, CPU | 0,0303 | 0,99991 |
| Apple M4 Max, CPU | 0,0284 | 0,99991 |
| Apple M4 Max, GPU y CPU, float32 | 0,0032 | 0,99997 |

Prueba adicional con `mobilenetv3_small_050` preentrenado de `timm` (1,6 millones de valores, 6 ventanas) en CPU Linux con el fichero completo: similitud coseno de 0,99993 frente a PyTorch y diferencia máxima de 11,0. En esa misma red, los valores que decodifica PyTorch difieren hasta 1.440 de los pesos propios de la red, por lo que la métrica mide fidelidad frente a Theta, no frente al modelo original.

Resultados de la prueba de demostración con una CNN sin entrenar de 14.666 pesos en CPU Linux: latentes `(1, 2048, 128)` y similitud coseno de 0,9553 respecto a los pesos originales de la CNN.

## Requisitos de hardware

- VRAM/RAM en Apple M4 Max, pico de `theta_gpu.py`: fichero completo 10,9 GiB en CPU y 28,3 GiB en GPU+CPU con float32; decodificador 4,3 GiB en CPU y 15,0 GiB en GPU+CPU con float32.
- Memoria residente pico de `reconstruct.py` en CPU Linux: 17,0 GB.
- Descarga del repositorio: 7,7 GB; la primera ejecución descarga además 1,75 GB.
- GPU recomendadas: Apple M4 Max (único hardware GPU verificado). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo solo en el caso del decodificador en CPU (4,3 GiB); la ruta GPU+CPU exige aproximadamente 15 GiB para el decodificador y 28,3 GiB para el fichero completo.
- Opciones de despliegue: runtime `ai-edge-litert==2.4.1` con Python 3.12 y los scripts `reconstruct.py` y `theta_gpu.py` del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `reconstruct` tardó 16 minutos en CPU Linux con `mobilenetv3_small_050`; `theta_gpu.py --accel cpu mixed decoder-mixed` tardó unos 15 minutos en CPU Linux. No se publican cifras de throughput.
- Teléfonos: no probados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Theta-3B LiteRT (este) | Autoencoder de pesos en TFLite | Repo 7,7 GB; ficheros de 5,46 GB y 2,17 GB | MIT | Hugging Face, 11 descargas | Conversión de `weightspacelabs/theta-3B`; requiere float32 en GPU |
| weightspacelabs/theta-3B | Autoencoder de pesos en PyTorch | 3B (según nombre) | MIT | Hugging Face | Implementación original; sirve de referencia de fidelidad |
| Otros autoencoders de espacio de pesos | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- En GPU con float16 (valor por defecto de LiteRT si no se configura) las salidas son incorrectas: coseno de 0,24, -0,16 y -0,01 en las tres redes de prueba. Es obligatorio usar `GpuOptions(enforce_f32=True)` y habilitar CPU junto a GPU.
- La GPU solo se ha verificado en Apple M4 Max; no hay validación en otras GPU ni en teléfonos.
- La elección de capas en int8 se hizo con tres redes pequeñas (34, 6 y 14.666 pesos), por lo que las diferencias pueden ser mayores en otras redes.
- En `mobilenetv3_small_050` la diferencia absoluta máxima fue de 11,0, aunque la similitud coseno se mantuvo en 0,99993.
- El decodificador exige las posiciones y los tensores de condicionamiento de la red de origen; no funciona de forma autónoma solo con latentes.
- La reconstrucción es aproximada: incluso Theta en PyTorch difiere hasta 1.440 de los pesos originales en la red de prueba, y la CNN sin entrenar se reconstruye con coseno 0,9553.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni multilingüismo, y no debe evaluarse con benchmarks de NLP.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre la fidelidad de la conversión recae en quien la despliega.
- Repositorio con muy poca tracción (11 descargas, 0 likes) y sin mantenimiento documentado más allá de la fecha de actualización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/theta-3B-LiteRT
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Resultados del modelo original: https://huggingface.co/weightspacelabs/theta-3B#results
- Revisión usada para la conversión: https://huggingface.co/weightspacelabs/theta-3B/tree/c77103ee498173e4edc96278fc4fcf2957be4cb4
- Fichero completo: https://huggingface.co/mlboydaisuke/theta-3B-LiteRT/blob/main/exports/theta-2048-mixed.tflite
- Fichero decodificador: https://huggingface.co/mlboydaisuke/theta-3B-LiteRT/blob/main/exports/theta-2048-decoder-mixed.tflite
- LiteRT: https://github.com/google-ai-edge/LiteRT
- LiteRT Torch: https://github.com/google-ai-edge/litert-torch
- Repositorio del modelo original: https://github.com/weightspacelabs/theta
- Licencia del original: https://github.com/weightspacelabs/theta/blob/main/LICENSE
