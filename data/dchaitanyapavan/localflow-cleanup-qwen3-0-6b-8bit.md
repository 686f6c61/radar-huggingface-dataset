# dchaitanyapavan/localflow-cleanup-qwen3-0.6b-8bit

## Resumen

LocalFlow cleanup Qwen3-0.6B 8-bit es un modelo de lenguaje especializado en la limpieza de transcripciones de voz a texto. Lo desarrolla dchaitanyapavan como componente del motor del motor de dictado LocalFlow, una aplicación de dictado totalmente local para Macs con Apple Silicon. El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros, y se afina mediante LoRA para transformar transcripciones crudas (con muletillas, falsos arranques, autocorrecciones habladas y números deletreados) en texto limpio y formateado tal como lo escribiría una persona.

La relevancia del modelo reside en su nicho: no compite como modelo generalista, sino que resuelve una tarea muy concreta con un coste computacional mínimo. Con 596 millones de parámetros y cuantización de 8 bits, ocupa 0,63 GB y procesa una frase típica en torno a 0,2 segundos en el motor Swift de LocalFlow, lo que permite ejecución local en portátiles sin GPU dedicada ni conexión a internet. Frente al modelo base sin afinar, reduce la tasa de error de caracteres (CER) del 48,0 % al 12,6 % en su conjunto de prueba de texto.

El modelo se distribuye en formato MLX, está pensado para usarse con un system prompt fijo y decodificación greedy, y requiere guardarraíles explícitos en producción por su tendencia ocasional a repetir o a perder contenido. La licencia es Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), afinado con LoRA de rango 16 y fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afín (group size 64, 8,5 bits por peso); tambien disponible en 16 bits y 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3 de 28 capas y 0,6 mil millones de parámetros, adaptado mediante LoRA de rango 16 con escala 20 y dropout 0,05 aplicado a todas las proyecciones de atención y MLP de las 28 capas. El adaptador se entrenó en bfloat16 y después se fusionó con los pesos base y se cuantizó a 8 bits en formato afín con group size 64 (8,5 bits por peso). El entrenamiento usó el optimizador Adam con tasa de aprendizaje 5e-5, 100 pasos de calentamiento y decaimiento coseno hasta 5e-6, con lotes de 8 secuencias de hasta 384 tokens, pérdida calculada solo sobre la respuesta y checkpointing de gradientes. Se ejecutó en un MacBook Pro M1 Pro de 16 GB con MLX, con un pico de 4,3 GB y 210 minutos para 3 épocas; el checkpoint elegido es el paso 1.000 (final de la época 1), con pérdida de validación que baja de 1,615 a 0,128, ya que las épocas 2 y 3 sobreajustan.

Los datos de entrenamiento son 10.183 pares sintéticos de transcripción desordenada a texto limpio generados por DeepSeek V4 Pro por 2,22 dólares, que cubren 13 tipos de ruido (muletillas, falsos arranques, autocorrecciones, repeticiones, números y fechas, símbolos y matemáticas, dictado de código, listas, correos y URL, entrada ya limpia, instrucciones habladas que deben escribirse en lugar de ejecutarse, entre otros) en 12 temáticas. Tras filtrado y eliminación de duplicados exactos y casi duplicados quedaron 9.279 ejemplos de entrenamiento, 500 de validación y un conjunto de prueba reservado de 1.000 (800 deliberadamente difíciles y 200 normales). Los conjuntos de datos y el código de generación no se publican; el método y los resultados están en el repositorio de GitHub.

## Capacidades

- Limpieza de transcripciones de voz a texto: elimina muletillas y falsos arranques, aplica autocorrecciones habladas y unifica repeticiones.
- Formateo de números, fechas, porcentajes, símbolos y expresiones matemáticas al estilo mecanografiado (por ejemplo, «x^2 + 2x = 45» o «>= 5%»).
- Formateo de listas, correos electrónicos y URL a partir de dictado hablado.
- Conversión de dictado de código en texto con sintaxis tipeable.
- Distinción entre instrucciones habladas que deben transcribirse literalmente y texto que debe limpiarse.
- Manejo de entrada ya limpia (aunque solo el 31 % de las entradas limpias se devuelven intactas).
- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-0.6B.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma específica; el modo thinking debe desactivarse explícitamente.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado local en macOS: integrado en la aplicación LocalFlow, limpia en unos 0,20 segundos (mediana) las transcripciones de Whisper large-v3 turbo, con un percentil 95 de 0,45 segundos, sin enviar audio ni texto a la nube.
- Notas de reuniones: convierte transcripciones con muletillas y correcciones en actas legibles, aplicando autocorrecciones del tipo «no, espera, era el jueves» y normalizando fechas y horas.
- Apuntes matemáticos y técnicos: transforma dictados como «x al cuadrado más dos x igual a cuarenta y cinco» en expresiones tipografiables, adecuado para estudiantes e investigadores que toman notas por voz.
- Dictado de correos electrónicos: formatea direcciones de correo y URL pronunciadas y convierte listas habladas en elementos estructurados, útil en clientes de correo con entrada por voz.
- Documentación de código por voz: transcribe fragmentos de código dictados con símbolos y operadores, aunque es una de las categorías más débiles del modelo (el CER de matemáticas y símbolos sube de 19,7 a 24,4 con 8 bits frente a 16 bits).
- Preprocesado de pipelines ASR: puede insertarse como etapa de limpieza entre un motor de reconocimiento de voz y un sistema posterior (búsqueda, resumen o indexación), con la ventaja de su tamaño reducido y su licencia Apache 2.0.
- Aplicaciones de accesibilidad: entrada por voz para usuarios con movilidad reducida en equipos Apple Silicon, con latencia inferior al segundo y ejecución completamente offline.

## Benchmarks y rendimiento

Conjunto de prueba de texto reservado (1.000 ejemplos, tasa de error de caracteres frente a la referencia, menor es mejor):

| Modelo | CER % | Correcciones sin aplicar % | Tiempo mediano | Tamano |
|---|---|---|---|---|
| Qwen3-0.6B sin afinar | 48,0 | 51 | 0,46 s | 1,50 GB |
| LoRA 16 bits | 12,2 | 14 | 0,53 s | 1,19 GB |
| LoRA 8 bits (este modelo) | 12,6 | 14 | 0,38 s | 0,63 GB |
| LoRA 4 bits | 14,1 | 17 | 0,32 s | 0,34 GB |
| Claude Opus (referencia) | 9,5 | 7 | 3,5 s | nube |

Los tiempos corresponden a Python MLX sobre un M1 Pro. En el motor Swift de LocalFlow, con caché de prefijo de prompt y decodificación por búsqueda de prompt (prompt-lookup decoding), la mediana en dictados hablados es de 0,20 s y el percentil 95 de 0,45 s. En dictados hablados reales (200 ejemplos leídos por seis voces de macOS, mediana de 15 s, transcritos con Whisper large-v3 turbo), el CER pasa del 34,5 % de la transcripción sola al 14,8 % tras aplicar este modelo. La variante de 4 bits entra en bucles con estos dictados y no se recomienda. En una prueba A/B ciega del autor sobre 30 ejemplos en los que este modelo y Claude Opus difieren, Opus resultó mejor en 19, este modelo en 9 y hubo 2 empates (prueba de signos, p = 0,09).

## Requisitos de hardware

- VRAM estimada: el modelo de 8 bits ocupa 0,63 GB en disco; el pico de memoria durante el entrenamiento fue de 4,3 GB, pero la inferencia en 8 bits requiere bastante menos (no se publica una cifra exacta de memoria en inferencia).
- GPU recomendadas: diseñado para Apple Silicon (M1 Pro y superiores); no se mencionan GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en GPUs de consumo con suficiente memoria si se convierte el formato, aunque no es el escenario previsto.
- Opciones de despliegue: MLX (mlx_lm) en Python y el motor Swift de LocalFlow; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 0,38 s de mediana en Python MLX sobre M1 Pro; 0,20 s de mediana y 0,45 s de percentil 95 en el motor Swift de LocalFlow con caché de prefijo y prompt-lookup decoding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en limpieza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalFlow cleanup Qwen3-0.6B 8-bit | 0,6 B | No disponible | 12,6 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3-0.6B sin afinar | 0,6 B | No disponible | 48,0 % | Apache 2.0 | Hugging Face |
| LocalFlow cleanup Qwen3-0.6B 16-bit | 0,6 B | No disponible | 12,2 % | Apache 2.0 | Hugging Face, formato MLX |
| Claude Opus (referencia cerrada) | No disponible | No disponible | 9,5 % | Propietaria | API en la nube |

No se dispone de datos de otros modelos especializados en limpieza de dictado en la información proporcionada. La comparación con Claude Opus es la única referencia externa publicada por el autor y corresponde a un modelo propietario en la nube, con una latencia de 3,5 s frente a 0,38 s del modelo local.

## Limitaciones y advertencias

- Solo inglés, y el entrenamiento se basó en datos sintéticos; las voces de prueba también son sintéticas.
- Las correcciones que reestructuran la frase («no, espera, fue la parte occidental la que cayó») se dejan sin aplicar aproximadamente 1 de cada 5 veces.
- Puntos más débiles: símbolos y matemáticas, listas, autocorrecciones y dictado de código. La cuantización a 8 bits eleva el CER de matemáticas y símbolos de 19,7 a 24,4 frente a 16 bits, mientras que el resto de categorías no cambia.
- Tiende a editar texto que ya estaba limpio: solo el 31 % de las entradas limpias se devuelven intactas.
- Riesgo de repetición infinita y de pérdida de contenido; el autor recomienda guardarraíles: límite de salida de 1,5 × tokens de entrada + 32, parada por repetición (periodo de hasta 24 tokens repetido 4 veces que cubra al menos 20 tokens), reintento con penalización de repetición de 1,1 y vuelta a la transcripción cruda si la salida es vacía, mucho más larga que la entrada o si más del 40 % de sus palabras no se dijeron.
- Las entradas de más de 100 palabras deben dividirse en límites de frase y limpiarse por partes.
- Requiere un system prompt fijo concreto (cleanup_prompt.v1.txt, incluido en el repositorio) y decodificación greedy; el modo thinking debe desactivarse.
- La variante de 4 bits entra en bucles con dictados hablados y no se recomienda.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no publica los conjuntos de datos ni el código de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-8bit
- Variante de 16 bits: https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-bf16
- Adaptador LoRA: https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio LocalFlow: https://github.com/dchaitanyapavan/localflow
- Motor de limpieza (CleanupEngine.swift): https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCleanup
- Guardarraíles (Guardrails.swift): https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCore
