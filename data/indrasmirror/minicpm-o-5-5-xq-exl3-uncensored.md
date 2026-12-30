# IndrasMirror/MiniCPM-o-5.5-XQ-EXL3-Uncensored

## Resumen

MiniCPM-o 5.5 - XQ-EXL3 - Uncensored es una cuantizacion en formato EXL3 de MiniCPM-o 5.5, un modelo multimodal any-to-any de OpenBMB con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos. El modelo original es capaz de oir, ver y hablar simultaneamente, manteniendo la escucha activa mientras genera voz (operacion full-duplex). Esta variante, publicada por IndrasMirror, aplica cuantizacion de precision mixta (XQ-EXL3) por experto para reducir el peso a un rango estimado de 15-19 GB y anade un modulo opcional de des-censura aplicado en tiempo de ejecucion.

La relevancia actual del proyecto reside en el objetivo de ejecutar un modelo multimodal full-duplex de 35B en GPUs de consumo (RTX 40), con una segunda tarjeta auxiliar opcional. En el momento de redactar esta ficha (29 de diciembre de 2026) la pagina es un trabajo en progreso: no contiene archivos de pesos definitivos, solo una version de prueba de 21,2 GB con expertos en NVFP4 sobre la que se han medido algunos resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (any-to-any: texto, audio/voz, vision), base MiniCPM-o 5.5 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 con precision mixta por experto (XQ-EXL3); version de prueba con expertos NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | EXL3 (exllamav3); no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 de OpenBMB es un transformer multimodal con mezcla de expertos (MoE), con 35B parametros totales y 3B activos por token. Su rasgo diferencial es la operacion full-duplex: procesa audio de entrada mientras genera voz, es decir, escucha y habla al mismo tiempo. El pipeline es any-to-any, con capacidades de entrada de texto, imagen y audio y salida de texto y voz.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card disponible (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. La variante XQ-EXL3 es una cuantizacion post-entrenamiento realizada con exllamav3 (turboderp), asignando un bitrate distinto a cada experto segun su importancia, y anade un archivo separado de des-censura que el motor Xolotl-Ada aplica durante la inferencia; si se omite, se obtiene el modelo sin modificar.

## Capacidades

- Generacion de texto y conversacion multimodal any-to-any (texto, imagen, audio).
- Entrada y salida de voz simultaneas (full-duplex), escuchando mientras habla.
- Reconocimiento de voz en condiciones de ruido y con interrupciones (test propio del autor: 52 de 52 preguntas respondidas correctamente en la version de prueba NVFP4).
- Vision: compresion de imagen y respuesta a preguntas sobre imagenes.
- Capacidad de procesar texto y voz en ingles y chino.
- Modulo opcional de des-censura aplicado en tiempo de ejecucion mediante Xolotl-Ada.
- Tool calling mientras habla: indicado como trabajo pendiente, no disponible todavia.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de voz en tiempo real en local: el modelo escucha y responde sin bloquear la captura de audio (full-duplex), lo que permite interrupciones naturales. Adecuado en GPUs RTX 40 con 15-19 GB de VRAM y una segunda tarjeta auxiliar opcional.
- Atencion al cliente con voz y pantalla compartida: combina entrada de audio y vision para atender consultas con imagenes o capturas, con respuestas habladas en ingles o chino.
- Agente de escritorio con control por voz: integrado en Xolotl-Ada, mantiene conversacion continua y puede interrumpirse a mitad de respuesta; requiere el motor propio, no funciona en llama.cpp ni Ollama.
- Traduccion hablada ingles-chino en local: el modelo recibe voz en un idioma y responde en el otro, sin salir del equipo.
- Analisis de imagenes con narracion: describe imagenes en voz alta mientras acepta nuevas preguntas por audio, util para accesibilidad.
- Evaluacion de investigacion en modelos full-duplex: el proyecto mide porcentaje de tiempo hablando/escuchando (99,3 % sobre 5 conversaciones frente al modelo de precision completa) y latencia de primera palabra (0,9 s de mediana).

## Benchmarks y rendimiento

Solo hay resultados propios del autor sobre una version de prueba NVFP4 de 21,2 GB, no sobre el archivo final. No hay benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado | Entorno |
|---|---|---|
| Texto | ~190 tok/s | RTX 4090 + RTX 3060 |
| Preguntas habladas con ruido/imagenes/interrupciones | 52/52 correctas | Test propio |
| Primera palabra tras fin de pregunta | 0,9 s (mediana) | Test propio |
| Tiempo hablando/escuchando frente al modelo full-precision | 99,3 % de los segundos | 5 conversaciones |
| Escucha y vision frente al codigo de OpenBMB | dentro del 0,1 % | RTX 3060 |
| Voz | mismos codigos de sonido que el modelo base | RTX 3060 |

## Requisitos de hardware

- VRAM estimada: 15-19 GB para el archivo final EXL3; la version de prueba NVFP4 ocupa 21,2 GB.
- GPU recomendadas: RTX 4090 como tarjeta principal; RTX 3060 (u otra inferior) como tarjeta auxiliar para las partes de escucha, vision y voz.
- Cabe en GPU de consumo: si, en RTX 4090 (y previsiblemente en tarjetas RTX 40 de 16 GB o mas cuando el archivo final se acerque a 15-19 GB), con segunda tarjeta recomendada.
- Opciones de despliegue: exclusivamente Xolotl-Ada (motor propio del autor, codigo aun no publico). No carga en llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: ~190 tok/s de texto en RTX 4090; 0,9 s de mediana hasta la primera palabra; primera palabra tras el fin de la pregunta.

## Comparativa con modelos similares

No disponible. No se han facilitado datos de comparativas con otros modelos cuantizados; el unico punto de referencia en la model card es el modelo base openbmb/MiniCPM-o-5_5 de precision completa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IndrasMirror/MiniCPM-o-5.5-XQ-EXL3-Uncensored | 35B MoE (3B activos) | No disponible | Apache 2.0 | Sin pesos definitivos aun |
| openbmb/MiniCPM-o-5_5 (base) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Publicado en Hugging Face |
| Otros cuantizados EXL3 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay archivos de modelo: la pagina indica que faltan los pesos definitivos (estado a 30 de diciembre de 2026).
- Dependencia exclusiva de Xolotl-Ada, cuyo codigo no esta todavia en el repositorio publico; no hay soporte en ecosistemas estandar.
- El modelo tiende a hablar en silencio antes de que el usuario diga algo (comportamiento del modelo base); el autor esta trabajando en una regla correctiva.
- Tool calling mientras habla: pendiente de implementacion.
- Idiomas limitados a ingles y chino.
- Lenguaje sin filtrar: la variante incorpora des-censura opcional, lo que implica riesgo de generar contenido sensible; se recomienda evaluar su idoneidad en produccion.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas.
- Enlaces y latencia de despliegue dependen de un motor no publicado, por lo que los resultados de rendimiento son preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/MiniCPM-o-5.5-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
- Motor Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Formato EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
