# julienkay/Phi-3-mini-4k-instruct-sentis-uint8

## Resumen

Esta ficha describe `julienkay/Phi-3-mini-4k-instruct-sentis-uint8`, una conversión no oficial del modelo `microsoft/Phi-3-mini-4k-instruct` al formato propietario `.sentis` del Unity Inference Engine (anteriormente conocido como Sentis), con los pesos cuantizados a uint8. No se trata de un modelo nuevo ni de un fine-tuning: los pesos subyacentes, el tokenizador y la configuración corresponden íntegramente al Phi-3 Mini de Microsoft, un transformer decoder-only de aproximadamente 3.800 millones de parámetros con ventana de contexto de 4.096 tokens. El autor de la conversión es julienkay, que la publica junto con su paquete de código abierto `tools.doji.transformers`.

La relevancia de esta variante es puramente de despliegue: permite ejecutar Phi-3 Mini dentro del motor de inferencia de Unity, lo que habilita la integración de generación de texto en aplicaciones y juegos construidos con ese motor sin depender de servicios en la nube. El archivo `model.sentis` ocupa 3,56 GiB, un tamaño que lo hace viable en hardware de consumo con suficiente memoria, aunque no en todos los dispositivos.

Conviene subrayar que la model card no aporta información sobre composición del dataset, proceso de alineación ni resultados de benchmarks, más allá de la referencia al modelo original de Microsoft. Toda la información técnica sustantiva sobre arquitectura y entrenamiento procede del Phi-3 Mini original, no de esta conversión, que se limita a transformar formato y precisión de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3 Mini), con conversión a formato `.sentis` |
| Parametros totales | Aproximadamente 3.800 millones (modelo base Phi-3 Mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (variante 4k del modelo base) |
| Tipos de cuantizacion | uint8 para pesos de rango 2 o superior en capas MatMul, Gemm, Conv, ConvTranspose y Gather; float32 para el resto |
| Idiomas soportados | No disponible en la model card de esta conversión |
| Licencia | MIT (se aplican los términos de la licencia original) |
| Formato de pesos | `.sentis` (Unity Inference Engine); existen variantes ONNX y `.sentis` float16 del mismo autor |
| Tamano del archivo de pesos | 3,56 GiB (`model.sentis`) |
| Version de Inference Engine | 2.6.1 |
| Repositorio | 3,8 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al Phi-3 Mini de Microsoft, un transformer decoder-only de aproximadamente 3.800 millones de parámetros con contexto de 4.096 tokens. Microsoft entrenó la familia Phi-3 sobre datasets filtrados de contenido educativo y de calidad, con fases posteriores de ajuste supervisado y optimización por preferencias, pero la model card de esta conversión no reproduce esos detalles ni cifras de tokens. Cualquier afirmación sobre el proceso de entrenamiento debe consultarse en la documentación del modelo original.

La innovación específica de esta publicación es el proceso de conversión. El autor parte de una exportación ONNX previa (`julienkay/Phi-3-mini-4k-instruct-onnx`) y la transforma con su herramienta `tools.doji.onnx-model-loader`, invocando `OnnxModelLoader.Save(onnxPath, sentisPath, QuantizationType.Uint8)`. La cuantización aplica un escalar y un punto cero por tensor a los pesos de rango 2 o superior que alimentan capas MatMul, Gemm, Conv, ConvTranspose y Gather; el resto permanece en float32. Los pesos se almacenan en uint8 en el dispositivo y se desquantizan a float32 justo antes de la capa que los consume, de modo que solo existen copias float32 de las capas activas. El archivo se guardó con la versión 2.6.1 del motor; versiones posteriores pueden requerir reconversión desde el ONNX.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat aplicada por el tokenizador (`ApplyChatTemplate`).
- Razonamiento de uso general y respuesta a preguntas, heredado del ajuste instructivo del Phi-3 Mini.
- Generación de código y resolución de problemas matemáticos propios de un modelo de su escala, sin datos específicos publicados para esta conversión.
- Inferencia por streaming token a token mediante `TextStreamer`, tal como muestra el ejemplo de la model card.
- Ejecución local dentro del motor de Unity sin llamadas a servicios externos.
- Soporte multilingüe: no disponible en la información de esta conversión.
- Tool calling, function calling y razonamiento multi-paso: no documentado en esta model card.
- Modo de razonamiento extendido y capacidades de visión o audio: no disponibles en esta variante.

## Casos de uso

- Diálogo con NPC en videojuegos Unity: el modelo se carga con `AutoModelForCausalLM.FromPretrainedAsync` y genera respuestas contextuales en tiempo de ejecución, usando la plantilla de chat para mantener el formato de conversación.
- Asistentes embebidos en aplicaciones de escritorio o móviles desarrolladas con Unity: al ejecutarse localmente mediante el Unity Inference Engine, no requiere conectividad ni expone datos del usuario a terceros.
- Prototipado rápido de interfaces conversacionales: el flujo de la model card (tokenizador, modelo, `TextStreamer`) permite tener una demo funcional en pocas líneas de C#.
- Generación de texto de apoyo en herramientas de autoría dentro del editor de Unity, por ejemplo borradores de descripciones o diálogos, aprovechando la integración con `Window > AI Model Hub`.
- Evaluación comparativa de cuantización: al existir variantes float16 y ONNX del mismo modelo, sirve para medir el impacto de uint8 en calidad y velocidad dentro de un mismo motor.
- Despliegue en entornos con memoria limitada pero suficiente para 3,56 GiB de pesos, como equipos de sobremesa con GPU de gama media-alta o consolas con margen de memoria.
- Investigación sobre inferencia en motor de juego: permite estudiar latencia y consumo de memoria de un LLM de 3.800 millones de parámetros dentro de un runtime de Unity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de calidad, latencia ni throughput, ni comparaciones con la variante float16 u ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 3,56 GiB; a ello hay que sumar las copias float32 de las capas activas durante la ejecución y el espacio del contexto (hasta 4.096 tokens), por lo que conviene reservar un margen adicional sobre el tamaño del archivo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo encaja en GPU de consumo con 8 GB o más de memoria; en GPUs de 6 GB el margen es ajustado.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 8 GB o más de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: Unity Inference Engine 2.6.1 o posterior mediante `tools.doji.transformers`; alternativamente, las variantes ONNX o float16 del mismo autor para otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| julienkay/Phi-3-mini-4k-instruct-sentis-uint8 | ~3.800 M | 4.096 | `.sentis` uint8 | MIT | Hugging Face, 51 descargas |
| julienkay/Phi-3-mini-4k-instruct-sentis-float16 | ~3.800 M | 4.096 | `.sentis` float16 | MIT | Hugging Face |
| julienkay/Phi-3-mini-4k-instruct-onnx | ~3.800 M | 4.096 | ONNX | MIT | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | ~3.800 M | 4.096 | safetensors | MIT | Hugging Face |

Las cuatro variantes comparten pesos y arquitectura; difieren únicamente en formato y precisión. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no está afiliado a Microsoft y no garantiza equivalencia funcional con el modelo original.
- La cuantización uint8 puede degradar la calidad de las respuestas respecto a float32 o float16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El archivo se generó con Inference Engine 2.6.1; versiones posteriores del motor pueden requerir reconversión desde el ONNX de origen.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe específica de esta conversión; deben asumirse los del Phi-3 Mini original.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Solo se documenta el uso mediante C# y el paquete `tools.doji.transformers`; no se describe integración con vLLM, llama.cpp, Ollama ni TGI.
- Licencia MIT, que permite uso comercial, pero sujeta a los términos de la licencia del modelo original de Microsoft.
- El número de descargas (51) y la ausencia de likes sugieren una adopción muy limitada; no hay evidencia de uso en producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-sentis-uint8
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Variante ONNX: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-onnx
- Variante Sentis float16: https://huggingface.co/julienkay/Phi-3-mini-4k-instruct-sentis-float16
- Paquete `tools.doji.transformers`: https://github.com/julienkay/tools.doji.transformers
- Herramienta `tools.doji.onnx-model-loader`: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
