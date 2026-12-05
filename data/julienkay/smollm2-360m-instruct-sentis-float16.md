# julienkay/SmolLM2-360M-Instruct-sentis-float16

## Resumen

SmolLM2-360M-Instruct-sentis-float16 es una conversión no oficial del modelo SmolLM2-360M-Instruct de Hugging Face al formato `.sentis` propietario de Unity Inference Engine, realizada por el desarrollador julienkay. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los mismos que los del modelo original, únicamente reempaquetados para que puedan ejecutarse dentro del motor de inferencia de Unity (Sentis) mediante el paquete tools.doji.transformers. El objetivo es permitir la ejecución de un LLM generativo dentro de aplicaciones y videojuegos hechos con Unity, sin depender de servicios externos.

El modelo subyacente, SmolLM2-360M-Instruct, es un transformer decoder-only de 360 millones de parámetros entrenado por Hugging Face, con licencia Apache 2.0. Esta conversión mantiene la licencia original y conserva el tokenizador y la configuración del modelo de origen sin cambios. El único artefacto modificado es el archivo de pesos `model.sentis`, que ocupa 0,76 GiB tras la cuantización a float16.

La relevancia de esta ficha es acotada: no aporta mejoras de calidad, contexto ni capacidades respecto al modelo original, sino que resuelve un problema de integración (despliegue en Unity). Cualquier evaluación de rendimiento o calidad debe remitirse al modelo base SmolLM2-360M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | float16 en pesos de rango 2 o superior usados como entrada de MatMul, Gemm, Conv, ConvTranspose y Gather; resto de pesos en float32 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis` (Unity Inference Engine 2.6.1); existe version ONNX en repo separado |

## Arquitectura y entrenamiento

Esta publicacion no entrena ni modifica el modelo: es una conversion de formato. El punto de partida es el export ONNX de julienkay/SmolLM2-360M-Instruct-onnx, que a su vez deriva del modelo original de Hugging Face. La conversion se realizo con tools.doji.onnx-model-loader mediante la llamada `OnnxModelLoader.Save(onnxPath, sentisPath, QuantizationType.Float16)`.

La estrategia de cuantizacion es selectiva: solo los pesos de rango 2 o superior que actuan como entrada de pesos en capas MatMul, Gemm, Conv, ConvTranspose y Gather se almacenan en float16; el resto permanece en float32. En tiempo de ejecucion los pesos float16 se mantienen en ese formato en el dispositivo y se convierten a float32 justo antes de la capa que los lee por primera vez, de modo que solo existen copias float32 de las capas activas. El archivo se guardo con Inference Engine 2.6.1 y el autor advierte de que versiones posteriores del motor pueden requerir reconvertir desde el ONNX.

Para detalles de arquitectura interna, datos de entrenamiento, tokens vistos y proceso de alineacion (RLHF/DPO), hay que consultar la model card del modelo base SmolLM2-360M-Instruct, que no forma parte de la informacion proporcionada en esta busqueda.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-360M-Instruct (modelo ajustado para instrucciones).
- Aplicacion de plantilla de chat mediante `tokenizer.ApplyChatTemplate` con mensajes de rol usuario.
- Generacion por streaming token a token mediante `TextStreamer` y `GenerateAsync`.
- Configuracion de generacion ajustable (por ejemplo `MaxNewTokens`) a traves de `GenerationConfig`.
- Integracion nativa en proyectos Unity mediante el paquete tools.doji.transformers y la ventana AI Model Hub.
- Tool calling, function calling, agentes multi-paso, vision, audio y modo thinking: no disponibles en la informacion proporcionada; el modelo base de 360M no esta orientado a estas funciones.

## Casos de uso

- Dialogos dentro de un videojuego en Unity: el modelo puede generar respuestas de NPC en tiempo de ejecucion sin conexion a red, cargando el archivo `.sentis` desde el AI Model Hub y usando la plantilla de chat incluida.
- Prototipado rapido de interfaces conversacionales en el editor de Unity: al ejecutarse en el propio motor, permite iterar sobre prompts y plantillas de chat sin montar un backend de inferencia aparte.
- Asistentes embebidos en aplicaciones de escritorio o moviles construidas con Unity: el tamano reducido del modelo (0,76 GiB en float16) facilita su empaquetado junto al binario.
- Generacion de texto auxiliar de baja latencia en herramientas internas: respuestas cortas controladas con `MaxNewTokens` para tareas de autocompletado o sugerencias.
- Educacion y demos tecnicas: ejemplo funcional de como llevar un LLM a Unity Inference Engine, util para talleres o pruebas de concepto de IA local en motores de juego.
- Pruebas de integracion continua del pipeline de conversion: sirve como caso de referencia para validar tools.doji.onnx-model-loader y la compatibilidad con versiones concretas de Inference Engine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de calidad ni de velocidad; cualquier dato de evaluacion debe buscarse en la documentacion del modelo base SmolLM2-360M-Instruct.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 0,76 GiB en float16; a ello hay que sumar las copias float32 temporales de las capas activas y el estado de inferencia (KV cache y buffers), por lo que el consumo real sera superior y no esta cuantificado en la informacion disponible.
- GPU recomendadas: no especificadas por el autor. Al tratarse de Unity Inference Engine, la compatibilidad depende de los backends que soporte el motor en la plataforma objetivo (GPU de escritorio, movil o compute shaders).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, pero no hay confirmacion explicita en la informacion proporcionada.
- Opciones de despliegue: Unity Inference Engine 2.6.1 con el paquete tools.doji.transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Entorno de ejecucion |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-sentis-float16 (esta ficha) | 360M | no disponible | `.sentis` | Apache 2.0 | Unity Inference Engine |
| SmolLM2-360M-Instruct (Hugging Face) | 360M | no disponible en esta busqueda | safetensors | Apache 2.0 | Transformers, vLLM, llama.cpp, etc. |
| SmolLM2-360M-Instruct-onnx (julienkay) | 360M | no disponible | ONNX | Apache 2.0 | ONNX Runtime y motores compatibles |

La comparativa se limita al mismo modelo en distintos formatos, porque la informacion proporcionada no incluye alternativas de otros autores con datos verificables. No se dispone de cifras de rendimiento para comparar calidad entre ellos.

## Limitaciones y advertencias

- Conversion no oficial: no esta mantenida por Hugging Face ni por Unity; el soporte depende del autor de la conversion.
- Versionado fragil: el archivo se guardo con Inference Engine 2.6.1 y puede requerir reconversion si se usa una version posterior del motor.
- Cuantizacion parcial: solo parte de los pesos esta en float16; el resto sigue en float32, con el coste de memoria asociado y conversiones en tiempo de ejecucion.
- Capacidades limitadas por el modelo base: 360 millones de parametros implican menor calidad de razonamiento y mayor riesgo de alucinacion que modelos de mayor tamano; no hay datos de evaluacion en esta ficha.
- Idiomas: no se documenta la cobertura linguistica en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y atribucion del modelo original.
- Ausencia de datos de benchmark: no se puede garantizar un nivel de calidad concreto en produccion sin evaluar el modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/SmolLM2-360M-Instruct-sentis-float16
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Version ONNX: https://huggingface.co/julienkay/SmolLM2-360M-Instruct-onnx
- Paquete tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- Herramienta de conversion tools.doji.onnx-model-loader: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentacion de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
