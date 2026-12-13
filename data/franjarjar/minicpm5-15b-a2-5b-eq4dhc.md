# Franjarjar/MiniCPM5-15B-A2.5B-EQ4DHC

## Resumen

MiniCPM5-15B-A2.5B-EQ4DHC es una cuantizacion del modelo Mixture-of-Experts openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario Franjarjar. El checkpoint original lo desarrolla OpenBMB (OpenBMB/MiniCPM), y esta version lo empaqueta en el formato EQ (LaneQuant), el formato de cuantizacion nativo de Espetero, un motor de inferencia Metal para Apple silicon desarrollado por el mismo autor. El objetivo es claro: hacer que un MoE de 15B parametros (2.5B activos) quepa y funcione con velocidad razonable en un Mac con GPU Apple, algo que el checkpoint BF16 original (30 GB en disco) no permite de forma comoda.

El modelo base es un transformer MoE de tipo MiniCPM5, con expertos enrutados y un experto compartido, orientado a generacion de texto, razonamiento con modo thinking y tool calling. Esta cuantizacion concreta ocupa 9.8 GB en disco y 9.83 GB de pesos en memoria de GPU, con una media de 5.24 bits por peso, manteniendo una divergencia KL media de 0.0108 frente al BF16 y un 96.1 % de acuerdo en el token top-1.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion especifica (GPTQ por experto con codebooks ajustados y escalas por lane) pensada para los kernels matriciales del GPU de Apple; por otro, advierte de una restriccion practica importante: los ficheros EQ solo los carga Espetero, no llama.cpp, MLX ni transformers. Es, por tanto, un artefacto de despliegue cerrado a un motor concreto, no un checkpoint universal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MiniCPM5 MoE), con expertos enrutados y experto compartido |
| Parametros totales | 15B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 2.5B (segun el nombre del modelo base) |
| Longitud de contexto | No disponible (la model card menciona pruebas a 8K, pero no declara la ventana maxima) |
| Tipos de cuantizacion | EQ (LaneQuant) mixta: 4 bits en gate/up de expertos enrutados con codebook de 16 entradas, 5 bits en down de expertos, 8 bits en atencion, experto compartido y MLP denso de la capa 0, 8 bits affine MLX en embedding y LM head, BF16 en routers y normas |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base; Espetero es MIT) |
| Formato de pesos | safetensors con codificacion EQ propia de Espetero (no compatible con llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con expertos enrutados y un experto compartido, mas un MLP denso en la capa 0. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento. El proceso parte del checkpoint BF16 openbmb/MiniCPM5-15B-A2.5B en la revision 7fb38b9e y aplica GPTQ por experto con estadisticas de calibracion propias.

La calibracion se hizo con el forward de Espetero sobre los pesos BF16 (expertos enrutados como copias de 8 bits) y el fichero calibration_v5.txt de mlx-lm, con 116.736 tokens. Se recogen E[x x^T] de cada entrada, E[x x^T] de cada experto enrutado para su proyeccion down y el numero de filas que el router envio a cada experto. Las proyecciones down usan la matriz de covarianza del propio experto (encogida hacia su diagonal para expertos con pocas filas); gate/up usan la del router escalada por experto. Segun el autor, este esquema reduce la KLD del layout 4/5 bits un 16 % frente a expertos imatrix (intervalo del 95 %: 14-18 %) y el codebook ajustado aporta otro 13 % adicional.

La innovacion tecnica clave es el formato EQ: codigos de 3 a 8 bits (los de 3 y 4 bits con codebook ajustado opcional por experto), una escala con signo de 8 bits por cada 16 entradas y una escala fp16 por cada 256, con los 16 inputs de cada escala elegidos para que cada lane de los kernels matriciales del GPU de Apple necesite una sola escala por paso.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat propia que activa el modo thinking por defecto.
- Razonamiento con modo thinking (etiquetas think), desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Tool calling / function calling, con el mismo comportamiento que la release BF16.
- Capacidades multilingues: no declaradas en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles (el modelo es solo texto segun la model card).
- Servicio compatible con clientes OpenAI, Anthropic y Ollama a traves del servidor de Espetero.

## Casos de uso

- Asistente local en Mac: desplegar el modelo con `espetero serve` en un Apple silicon para tener un asistente conversacional privado, sin enviar datos a la nube, aprovechando los 9.83 GB de pesos en memoria de GPU.
- Razonamiento con thinking en estaciones de trabajo Apple: usar el modo thinking por defecto para tareas de analisis paso a paso (descomposicion de problemas, planificacion) en local, con la opcion de desactivarlo para respuestas rapidas.
- Automatizacion con tool calling: integrar el endpoint compatible con OpenAI en scripts o agentes que necesiten invocar funciones externas, ya que el tool calling funciona igual que en la release BF16.
- Prototipado de agentes multi-paso: usar el servidor local como backend de un agente que encadene razonamiento y llamadas a herramientas, con la ventaja de no depender de APIs externas.
- Procesamiento por lotes en local: con 16 respuestas simultaneas a 889 tokens/s en total en un M4 Max, es viable generar lotes de respuestas para tareas de clasificacion, resumen o extraccion sobre conjuntos moderados de texto.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KLD y top-1 frente al BF16, lo que lo convierte en un caso de estudio util para investigadores que comparen formatos de cuantizacion para Metal.
- Desarrollo y pruebas en CI sobre hardware Apple: al ser un artefacto pequeno (9.8 GB) y cargable por Espetero, sirve para validar pipelines de inferencia en runners con Apple silicon.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad frente al BF16 y de velocidad.

| Metrica | EQ4DHC (este fichero) | EQ6H | BF16 (servido por Espetero) |
|---|---:|---:|---:|
| Tamano en disco | 9.83 GB | 12.66 GB | 30.0 GB |
| Bits por peso | 5.24 | 6.75 | 16 |
| KLD media | 0.0108 | 0.0031 | 0.0014 |
| KLD mediana | 0.0032 | 0.0009 | 0.0003 |
| KLD p99 | 0.115 | 0.030 | 0.015 |
| Top-1 | 96.1 % | 97.9 % | 98.7 % |

Las metricas de KLD se calcularon sobre 258.048 tokens (64 ventanas de 4096 tokens: 16 de WikiText-2 test, 16 de prosa en ingles y 32 de dos conjuntos de codigo), sin puntuar los primeros 64 tokens de cada ventana, contra el BF16 con activaciones fp32.

Velocidad en un M4 Max con Espetero, greedy y sin drafts:

| Escenario | Rendimiento |
|---|---:|
| Prefill (prompt de 1K tokens) | 2.368 tokens/s |
| Una respuesta (contexto corto) | 115 tokens/s |
| Una respuesta (contexto de 8K) | 101 tokens/s |
| 16 respuestas simultaneas | 889 tokens/s en total |

## Requisitos de hardware

- VRAM/memoria unificada: 9.83 GB de pesos en memoria de GPU; hay que sumar el espacio para cache KV y activaciones, por lo que se recomienda un Mac con al menos 16 GB de memoria unificada.
- Hardware soportado: Apple silicon con Metal (el motor Espetero es nativo para Metal). Los numeros publicados corresponden a un M4 Max.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este formato; los ficheros EQ no se cargan en llama.cpp, MLX ni transformers.
- Despliegue: exclusivamente mediante Espetero 0.3.2 o superior (`brew install JarJarFran/espetero/espetero` y `espetero serve --model Franjarjar/MiniCPM5-15B-A2.5B-EQ4DHC`). Servidor compatible con clientes OpenAI, Anthropic y Ollama.
- Latencia y throughput: ver tabla de la seccion anterior (2.368 tokens/s de prefill, 115 tokens/s por respuesta, 889 tokens/s agregados con 16 respuestas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-EQ4DHC (este) | 15B totales / 2.5B activos | No disponible | EQ (solo Espetero) | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-EQ6H | 15B totales / 2.5B activos | No disponible | EQ (solo Espetero) | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2.5B activos | No disponible | safetensors BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otras familias de modelos; la comparacion disponible se limita a fidelidad (KLD, top-1) y tamano entre las variantes del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros EQ solo los carga Espetero 0.3.2 o superior. No funcionan en llama.cpp, MLX ni transformers, lo que limita su uso a Apple silicon.
- Perdida de calidad respecto al BF16: la KLD media es 0.0108 y el top-1 baja al 96.1 %, con una cola p99 de KLD de 0.115; en tareas sensibles a la fidelidad exacta conviene valorar EQ6H o el BF16.
- Idiomas no declarados: la model card no especifica la lista de idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Ventana de contexto no declarada: solo hay evidencia de pruebas a 8K tokens; no se debe asumir un contexto mayor sin verificarlo.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos del modelo base en esta ficha; al ser un modelo generativo, mantiene el riesgo habitual de alucinacion, especialmente con el modo thinking activado por defecto.
- Licencia: Apache-2.0 heredada del modelo base, lo que permite uso comercial; Espetero es MIT. Verificar los terminos del modelo base para usos concretos.
- Artefacto de comunidad: publicado por un usuario individual (Franjarjar) con 0 descargas y 0 likes en el momento de la consulta; no es una release oficial de OpenBMB.
- Parametros no verificados: el recuento de 15B/2.5B procede del nombre del modelo base y no ha sido verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Franjarjar/MiniCPM5-15B-A2.5B-EQ4DHC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante EQ6H: https://huggingface.co/Franjarjar/MiniCPM5-15B-A2.5B-EQ6H
- Espetero (motor de inferencia): https://github.com/JarJarFran/espetero
- Documentacion del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Documentacion de MiniCPM5 en Espetero (incluye velocidades): https://github.com/JarJarFran/espetero/blob/main/docs/minicpm5.md#6-speed
- Licencia del modelo base: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
