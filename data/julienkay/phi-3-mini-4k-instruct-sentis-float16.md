# julienkay/Phi-3-mini-4k-instruct-sentis-float16

## Resumen

Phi-3-mini-4k-instruct-sentis-float16 es una conversión no oficial del modelo Phi-3-mini-4k-instruct de Microsoft, publicada por el desarrollador independiente julienkay. El objetivo no es entrenar un modelo nuevo, sino adaptar los pesos originales al formato propietario `.sentis` que consume Unity Inference Engine (anteriormente Sentis), el motor de inferencia de Unity para ejecutar redes neuronales dentro de aplicaciones y videojuegos. Se trata, por tanto, de un artefacto de despliegue, no de un modelo con entrenamiento propio.

El modelo subyacente, Phi-3-mini-4k-instruct, es un transformer decoder-only de aproximadamente 3.800 millones de parámetros con una ventana de contexto de 4.096 tokens, entrenado por Microsoft Research para instrucciones y conversación. Esta conversión conserva la arquitectura y los pesos, pero los almacena en float16 dentro de un único fichero `model.sentis` de 7,12 GiB, lo que lo hace consumible desde C# mediante el paquete `tools.doji.transformers`.

Su relevancia es acotada pero concreta: permite a desarrolladores de Unity integrar un LLM de gama media con licencia MIT sin depender de servicios en la nube ni de runtimes externos a Unity. Es la variante float16; el mismo autor publica una versión uint8 más ligera y una exportación ONNX intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Phi-3-mini) |
| Parametros totales | Aproximadamente 3.800 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | float16 (esta variante); existe variante uint8 del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base esta orientado principalmente a ingles) |
| Licencia | MIT |
| Formato de pesos | `.sentis` (Unity Inference Engine); config y tokenizer en formato original |
| Tamano del fichero de pesos | 7,12 GiB (`model.sentis`) |
| Version de Inference Engine | 2.6.1 |
| Modelo base | microsoft/Phi-3-mini-4k-instruct |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Phi-3-mini de Microsoft: un transformer decoder-only denso con atención multi-cabeza estándar, aproximadamente 3.800 millones de parámetros y 4.096 tokens de contexto. Esta conversión no introduce cambios arquitectónicos ni reentrenamiento; el autor parte de su propia exportación ONNX (cuyos pesos ya estaban en float16) y la transforma al formato `.sentis` mediante `tools.doji.onnx-model-loader` con `QuantizationType.Float16`.

El detalle técnico relevante de la conversión es la política de cuantización: los pesos de rango 2 o superior que actúan como entrada de pesos en capas MatMul, Gemm, Conv, ConvTranspose y Gather se almacenan en float16, mientras que el resto permanece en float32. En dispositivo, los pesos se mantienen en float16 y se convierten a float32 justo antes de la capa que los lee, de modo que solo existen copias float32 de las capas en ejecución. Los datos de entrenamiento, el volumen de tokens y las fases de RLHF/DPO son los del modelo original de Microsoft y no se documentan en esta ficha de conversión.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`ApplyChatTemplate` con roles de usuario).
- Generación por streaming token a token mediante `TextStreamer`.
- Razonamiento de complejidad media y respuesta a instrucciones, heredado de Phi-3-mini-instruct.
- Generación de código y resolución de problemas matemáticos básicos e intermedios (capacidad del modelo base).
- Ejecución local dentro de Unity sin conexión a servicios externos.
- Integración nativa en C# a través de `Doji.AI.Transformers` (`AutoTokenizer`, `AutoModelForCausalLM`).
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Diálogos con NPC en videojuegos Unity: el modelo puede generar respuestas contextuales en tiempo de ejecución dentro del propio motor, con una ventana de 4.096 tokens suficiente para el historial reciente de una conversación.
- Asistentes embebidos en aplicaciones de escritorio o móviles Unity: al ejecutarse en local, evita latencia de red y dependencia de APIs externas, adecuado para entornos sin conectividad.
- Prototipado rápido de interfaces conversacionales: la API en C# y el flujo con `AutoTokenizer`/`AutoModelForCausalLM` permiten montar una demo funcional en pocas líneas.
- Generación de texto auxiliar en herramientas de autoría (descripciones, diálogos de relleno, variaciones de texto) dentro del editor de Unity.
- Educación y experimentación: permite estudiar el comportamiento de un LLM de 3.800 millones de parámetros en un runtime de inferencia orientado a gráficos, sin infraestructura de servidor.
- Sistemas de ayuda contextual en aplicaciones interactivas: respuestas a preguntas del usuario sobre el contenido de la aplicación, con el modelo cargado en memoria local.
- Comparación de rendimiento entre backends: útil para medir el coste de float16 frente a la variante uint8 del mismo autor en hardware gráfico de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de calidad, latencia ni throughput; solo documenta el tamaño del fichero (7,12 GiB) y el proceso de conversión.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 7,12 GiB en float16; a ello hay que sumar las copias float32 temporales de las capas activas y el espacio del contexto (4.096 tokens), por lo que conviene reservar entre 9 y 12 GiB de memoria gráfica para un funcionamiento holgado.
- GPU recomendadas: tarjetas con 12 GiB o más de VRAM, como RTX 3060 de 12 GiB, RTX 4070 Ti, RTX 4080, RTX 4090, A100 o H100.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y RTX 3060 de 12 GiB; en tarjetas de 8 GiB no es viable en float16 sin recurrir a la variante uint8.
- Opciones de despliegue: exclusivamente Unity Inference Engine 2.6.1 o posterior mediante el paquete `tools.doji.transformers`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.sentis`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Phi-3-mini-4k-instruct-sentis-float16 (esta ficha) | ~3.800 M | 4.096 | `.sentis` float16 | MIT | Unity Inference Engine |
| julienkay/Phi-3-mini-4k-instruct-sentis-uint8 | ~3.800 M | 4.096 | `.sentis` uint8 | MIT | Unity Inference Engine |
| julienkay/Phi-3-mini-4k-instruct-onnx | ~3.800 M | 4.096 | ONNX float16 | MIT | ONNX Runtime |
| microsoft/Phi-3-mini-4k-instruct | ~3.800 M | 4.096 | safetensors | MIT | vLLM, TGI, transformers, llama.cpp (via GGUF) |

Las tres variantes comparten pesos y calidad; la diferencia es el formato y el runtime de destino. Frente al modelo original en safetensors, esta conversión sacrifica portabilidad (solo Unity) a cambio de integración nativa en C#.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por Microsoft ni por Unity; el mantenimiento depende de un único autor.
- Dependencia de versión: el fichero se guardó con Inference Engine 2.6.1 y una versión posterior puede requerir reconversión desde el ONNX.
- Solo Unity: no se puede usar con vLLM, llama.cpp, Ollama, TGI ni otros runtimes habituales.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o historiales extensos.
- Idiomas: no se documenta el conjunto de idiomas soportados; el modelo base está optimizado para inglés, por lo que el rendimiento en castellano puede ser inferior.
- Riesgo de alucinación inherente a un modelo de 3.800 millones de parámetros; no debe usarse como fuente de verdad sin verificación.
- Sesgos heredados del dataset de entrenamiento original de Microsoft, no evaluados en esta conversión.
- Licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base y de las dependencias (`tools.doji.transformers`, `tools.doji.onnx-model-loader`).
- Sin métricas publicadas de latencia, throughput ni calidad para esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-sentis-float16
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Variante ONNX del mismo autor: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-onnx
- Variante uint8: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-sentis-uint8
- Paquete Unity `tools.doji.transformers`: https://github.com/julienkay/tools.doji.transformers
- Herramienta de conversión `tools.doji.onnx-model-loader`: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
