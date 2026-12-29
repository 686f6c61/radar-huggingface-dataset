# lyman777/SpeakNook-Tutor-2B

## Resumen

SpeakNook Tutor 2B (v2) es un modelo derivado de `openbmb/MiniCPM5-2B-MLX` que el usuario lyman777 ha ajustado con LoRA para su uso como tutor de conversacion en ingles dentro de la aplicacion SpeakNook, orientada a iOS. El modelo hereda la arquitectura LlamaForCausalLM del base y se distribuye ya cuantizado en 4 bits con cuantizacion afina por grupos de 64, con un peso aproximado de 1,43 GB. Su proposito es generar respuestas cortas de 1 a 3 frases en ingles hablado, sin Markdown ni explicaciones gramaticales largas, aclarando o repreguntando cuando el aprendiz no se entiende o responde de forma ambigua.

La relevancia de este modelo reside en su objetivo de ejecucion local en dispositivos, con un pipeline pensado para inferencia en iOS mediante MLX, lo que permite integrar un tutor conversacional sin dependencias de servidor. El ajuste se ha realizado sobre un corpus sintetico de errores de aprendiz, regenerando cuatro categorias concretas de fallo (respuesta no escuchada, malentendido, truncada y respuesta erronea) con comportamientos explicitos de aclaracion y seguimiento. El modelo no esta pensado para chat generalista, programacion ni preguntas factuales.

La evaluacion publicada por el autor es diagnostica y sintetica, sin evaluacion humana. Sobre un conjunto golden de 346 casos, el prefiltrado determinista pasa en 341 casos (98,6%) frente a 280 del base (80,9%). En estabilidad de muestreo con temperatura 1,0, top_p 0,95 y tres ejecuciones, el 93,9% de los casos pasan en todas las ejecuciones, con 20 casos inestables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (derivado de MiniCPM5-2B-MLX), ajuste LoRA fusionado |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento LoRA con secuencia de 768) |
| Tipos de cuantizacion | 4 bits afina, grupo 64 |
| Idiomas soportados | Ingles (salida y conversacion); otros no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-2B-MLX`, una implementacion LlamaForCausalLM de 2B orientada a MLX. Sobre ese base se ha realizado un ajuste LoRA de rango 16 en 42 capas, con longitud de secuencia 768, tasa de aprendizaje 1e-5 y 150 iteraciones; la mejor perdida de validacion fue 1,115 en la iteracion 125. Los adaptadores se fusionaron posteriormente en los pesos base mediante `mlx_lm.fuse`. El corpus de entrenamiento es sintetico: 2.091 muestras renderizadas, repartidas en 1.894 de entrenamiento y 197 de validacion, centradas en errores de aprendiz y en los codigos COMP-NOT-HEARD, COMP-MISUNDERSTOOD, DIS-TRUNCATED y COMP-WRONG-ANSWER, regenerados para que el modelo aclare o haga preguntas de seguimiento cuando corresponde.

No se documenta en la model card un proceso de RLHF, DPO ni etapas adicionales de alineacion distintas del ajuste supervisado con LoRA. El modelo conserva la plantilla de chat del base, que incorpora un bloque de razonamiento vacio; el autor recomienda pasar `enable_thinking: false` para obtener respuestas breves en ingles hablado. La cuantizacion 4 bits con grupo de 64 ya viene aplicada en los pesos publicados, con un tamano de repositorio de 1,4 GB.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tutorizacion oral, con respuestas cortas de 1 a 3 frases.
- Comportamiento de aclaracion y seguimiento cuando la intervencion del aprendiz es ambigua, incompleta o no se ha entendido.
- Respuestas en ingles hablado sin Markdown ni explicaciones gramaticales extensas.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Modo de razonamiento desactivado por plantilla; el autor indica pasar `enable_thinking: false`.

## Casos de uso

- Tutor conversacional local en iOS: el modelo genera respuestas breves en ingles dentro de SpeakNook usando `mlx-lm` o MLX Swift, con pesos de 1,4 GB que permiten la inferencia en dispositivo sin servidor. Es adecuado por su tamano reducido y por su ajuste especifico al rol de tutor oral.
- Practica de speaking con aclaraciones: cuando el aprendiz produce una frase ambigua o truncada, el modelo aplica los codigos de comportamiento aprendidos y repregunta o pide aclaracion en lugar de asumir. Es util en sesiones de practica donde el reconocimiento de voz puede introducir errores.
- Dialogos multi-turno breves: con una plantilla de sistema que pida respuestas de 1 a 3 frases, el modelo mantiene el hilo de la conversacion del aprendiz con respuestas cortas, sin saltar a explicaciones gramaticales largas.
- Prototipado rapido de asistentes de idiomas en dispositivos Apple: al usar MLX y safetensors, se puede integrar en aplicaciones macOS o iOS para validar experiencias conversacionales antes de invertir en modelos mayores.
- Filtrado y clarificacion en pipelines de voz: puede actuar como capa de respuesta a continuaciones de una transcripcion parcial, pidiendo repetir o confirmar antes de pasar a otro componente mas costoso.
- Evaluacion de tutorizacion en ingles con un modelo de referencia ligero: su base abierta Apache-2.0 y su tamano permiten usarlo como linea base en experimentos de conversacion de idiomas en local.

## Benchmarks y rendimiento

Los datos publicados son diagnostico sintetico sin evaluacion humana. Se comparan el modelo ajustado y su base MiniCPM5-2B-MLX.

| Metrica | SpeakNook Tutor 2B v2 | Base MiniCPM5-2B-MLX |
|---|---|---|
| Prefiltrado determinista (346 casos) | 341/346 = 98,6% | 280/346 = 80,9% |
| Estabilidad de muestreo (temp 1,0 / top_p 0,95, 3 ejecuciones) | 93,9% (20 casos inestables) | 70,8% (60 casos inestables) |
| Rubrica de juez hy4-flash: behaviorCorrect | 44,5% | No disponible |
| Rubrica de juez mimo-v2.6-flash: behaviorCorrect | 50,9% | No disponible |
| Puntuacion media hy4-flash | 3,52 | No disponible |
| Puntuacion media mimo-v2.6-flash | 3,92 | No disponible |
| Comparacion ciega por pares contra Bonsai-8B + LoRA v2 (hy4-flash) | 215-118 (empates 13) | No disponible |
| Comparacion ciega por pares contra Bonsai-8B + LoRA v2 (mimo-v2.6-flash) | 193-118 (empates 35) | No disponible |

No se presentan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos anteriores no son comparables con esos benchmarks y deben interpretarse como diagnostico interno del autor.

## Requisitos de hardware

- El repositorio ocupa 1,4 GB con pesos de 4 bits afines por grupo de 64, lo que condiciona el espacio en disco y la memoria aproximada de carga en dispositivo.
- No se proporcionan estimaciones de VRAM publicadas; el formato MLX y la cuantizacion de 4 bits indican que el modelo esta destinado a memoria unificada de dispositivos Apple (chips de la serie M y dispositivos iOS compatibles) mas que a GPU CUDA.
- No se documenta compatibilidad con GPU NVIDIA concretas (A100, H100, RTX 4090), ni su inclusion en GPU de consumo por parte del autor.
- Opciones de despliegue documentadas: `mlx-lm` y MLX Swift. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de muestreo recomendados por el autor: temperatura 1,0, top_p 0,95, top_k 0 y max tokens 96.
- Latencia y throughput: no disponibles; el autor indica que el comportamiento de audio, latencia y cache KV debe validarse en la aplicacion iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeakNook Tutor 2B v2 | Base de 2B; cuantizacion 4 bits, grupo 64 | No disponible | 98,6% de prefiltrado determinista y 93,9% de estabilidad en evaluacion sintetica | Apache-2.0 | Hugging Face, formato MLX |
| MiniCPM5-2B-MLX (base) | Base de 2B; MLX | No disponible | 80,9% de prefiltrado determinista y 70,8% de estabilidad | Apache-2.0 | Hugging Face, formato MLX |
| Bonsai-8B + LoRA v2 | 8B | No disponible | Pierde 215-118 y 193-118 en comparacion ciega frente a SpeakNook Tutor 2B v2 | No disponible | Comparativa interna del autor |

No se dispone de datos de contexto ni de especificaciones adicionales de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion es sintetica y diagnostica, sin humanos; el porcentaje absoluto de behaviorCorrect en las rubricas de juez es cercano al 50%, por lo que no hay validacion de calidad pedagogica real.
- Persisten fallos comunes en casos de aclaracion ambigua, segun la propia model card.
- El modelo no esta pensado para chat de proposito general, generacion de codigo, preguntas factuales ni conversacion en idiomas distintos del ingles.
- El comportamiento de voz y audio, la latencia y la cache KV en dispositivo deben validarse en la aplicacion iOS; no hay mediciones publicadas.
- El recuento de parametros del repositorio esta sin verificar; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- La plantilla de chat incorpora un bloque de razonamiento vacio que conviene desactivar con `enable_thinking: false` para evitar respuestas no deseadas.
- Aunque la licencia es Apache-2.0, el modelo es un derivado de MiniCPM5-2B-MLX y requiere mantener la atribucion indicada en el archivo `NOTICE` del repositorio original.
- Solo se recomienda su uso con prompts de sistema similares a los de SpeakNook y peticiones de 1 a 3 frases habladas breves.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lyman777/SpeakNook-Tutor-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-MLX
- Archivo de atribucion en el repositorio del modelo (según la model card): NOTICE
