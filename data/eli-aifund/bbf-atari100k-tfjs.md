# eli-aifund/bbf-atari100k-tfjs

## Resumen

BBF-atari100k-tfjs es una coleccion de checkpoints del agente de aprendizaje por refuerzo BBF ("Bigger, Better, Faster", Schwarzer et al. 2023) entrenado sobre el benchmark Atari 100k y convertido al formato de TensorFlow.js. El modelo original es una contribucion de investigacion en RL sample-efficient; esta publicacion concreta, del autor eli-aifund, no entrena un modelo nuevo, sino que exporta snapshots intermedios del entrenamiento para su uso en el navegador a traves de la pagina "Two Hours of Atari".

El repositorio contiene, por cada juego de Atari, un directorio por cada 10.000 movimientos con la red objetivo (target network) serializada en `policy.bin` y descrita en `policy.json`, ademas de un `test.json` con valores Q de referencia calculados en JAX sobre estados reales del juego. Los kernels de las capas convolucionales se guardan en float16 y los de las capas densas en int8 con una escala por columna de salida, lo que reduce el tamano del artefacto a 3,0 GB.

La relevancia es acotada pero clara: permite reproducir y visualizar el comportamiento de un agente RL de referencia en tiempo real dentro de un navegador, sin backend Python ni JAX, algo util para docencia, demos interactivas y validacion de portabilidad de pesos entre frameworks. No es un modelo de lenguaje ni un modelo generativo: es una politica de control para 57 juegos de Atari.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional + capas densas (agente BBF, basado en SPR con componentes de scaling) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: frames de Atari, pila de observaciones) |
| Tipos de cuantizacion | float16 en kernels convolucionales, int8 con escala por columna en capas densas |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `policy.bin` + `policy.json` (descriptor de tensores), consumible por TensorFlow.js |

## Arquitectura y entrenamiento

El agente subyacente es BBF, una variante de SPR (Self-Predictive Representations) que combina representaciones auto-supervisadas con ajustes de escala: mayores tasas de actualizacion, mayor capacidad de red y un esquema de exploracion mas agresivo. El entrenamiento sigue la configuracion publicada `BBF.gin` con un replay ratio de 64 y 2 actualizaciones por movimiento, sobre el protocolo Atari 100k (100.000 interacciones por juego, equivalentes a unas dos horas de juego humano). Se entreno una semilla por juego.

Los snapshots se guardan cada 10.000 movimientos, de modo que el repositorio contiene la evolucion completa del entrenamiento por juego. La exportacion a TensorFlow.js convierte los pesos de la red objetivo: los kernels convolucionales pasan a float16 y los densos a int8 con cuantizacion por columna, una decision que prioriza el tamano del artefacto y la velocidad de carga en el navegador frente a la fidelidad numerica exacta. Los `test.json` permiten verificar que la inferencia en JavaScript reproduce los valores Q de JAX dentro de la tolerancia esperada.

## Capacidades

- Control de politica en 57 juegos de Atari a partir de observaciones de pixeles, con el mismo preprocesamiento que el benchmark Atari 100k.
- Inferencia en el navegador mediante TensorFlow.js, sin dependencia de Python, JAX ni GPU dedicada.
- Snapshots intermedios cada 10.000 movimientos, utiles para estudiar curvas de aprendizaje y comparar politicas tempranas frente a finales.
- Valores Q de referencia en `test.json` para tests de regresion de la portabilidad de pesos.
- No soporta tool calling, function calling, agentes multi-paso, texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Demos interactivas en el navegador: cargar el `policy.bin` de un juego y ejecutar la politica sobre el canvas de un emulador JS para mostrar como aprende un agente RL en dos horas de experiencia.
- Docencia de aprendizaje por refuerzo: comparar snapshots a 10k, 50k y 100k movimientos para ilustrar la evolucion de la politica y el efecto del replay ratio.
- Validacion de portabilidad de pesos: usar los `test.json` como suite de regresion al portar un agente JAX a TensorFlow.js u otro runtime JS.
- Investigacion en RL sample-efficient: reutilizar los checkpoints como linea base o punto de partida para experimentos de destilacion o fine-tuning con menos datos.
- Analisis de cuantizacion: medir la perdida de rendimiento al pasar de float32 en JAX a float16/int8 en TFJS comparando recompensas por episodio.
- Visualizacion educativa de representaciones: extraer las activaciones de las capas convolucionales en el navegador para inspeccionar que rasgos del juego aprende el agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de human-normalized score ni medias por juego; solo indica que los `test.json` contienen valores Q de referencia, no metricas agregadas de rendimiento.

## Requisitos de hardware

- Inferencia en navegador: cualquier equipo con WebGL o WebGPU; el modelo esta pensado para ejecutarse en cliente, no en servidor.
- VRAM estimada: no disponible; al ser una red convolucional pequena para Atari, el consumo es del orden de decenas o pocos cientos de MB en memoria de GPU del navegador, pero no se documenta una cifra exacta.
- GPU recomendadas: no aplica en el sentido habitual; se beneficia de WebGPU en GPUs integradas modernas o dedicadas (por ejemplo, Apple Silicon, Intel Iris Xe, NVIDIA GTX/RTX con soporte WebGPU).
- Cabe en GPU consumer: si, al ejecutarse en el navegador sobre la GPU del sistema.
- Opciones de despliegue: TensorFlow.js (unico runtime documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| BBF-atari100k-tfjs | Agente RL Atari 100k (BBF) | TensorFlow.js en navegador | Apache 2.0 | Hugging Face |
| BBF original (Schwarzer et al. 2023) | Agente RL Atari 100k (BBF) | JAX | no disponible en la informacion | Codigo de investigacion |
| SPR (Schwarzer et al. 2021) | Agente RL Atari 100k (predecesor) | PyTorch/JAX | no disponible en la informacion | Codigo de investigacion |

No se dispone de datos de rendimiento comparado en la informacion proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso fuera del control en Atari carece de sentido.
- Entrenado con una sola semilla por juego, por lo que la varianza entre semillas no esta caracterizada en esta publicacion.
- La cuantizacion a int8 en capas densas y float16 en convolucionales puede introducir desviaciones respecto a los valores Q de JAX; conviene validar con los `test.json` antes de usar los resultados en analisis fino.
- Solo cubre los 57 juegos del benchmark Atari 100k; no generaliza a otros entornos sin reentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo original BBF y el benchmark Atari pueden tener sus propias condiciones que el usuario debe verificar.
- El repositorio ocupa 3,0 GB; cargar snapshots completos en el navegador requiere gestionar la descarga por juego y por paso, no el conjunto entero.
- Sin datos publicados de sesgos, alucinacion o limitaciones de contexto porque no aplican a un agente de control.

## Enlaces

- Hugging Face: https://huggingface.co/eli-aifund/bbf-atari100k-tfjs
- Demo "Two Hours of Atari": https://elichen.github.io/atari/
- Paper BBF (Schwarzer et al. 2023): no disponible en la informacion proporcionada
- Repositorio original de BBF: no disponible en la informacion proporcionada
