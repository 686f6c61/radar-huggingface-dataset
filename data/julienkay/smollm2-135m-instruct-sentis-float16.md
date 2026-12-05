# julienkay/SmolLM2-135M-Instruct-sentis-float16

## Resumen

SmolLM2-135M-Instruct-sentis-float16 es una conversion no oficial del modelo SmolLM2-135M-Instruct de Hugging Face, realizada por el desarrollador julienkay, para su uso con Unity Inference Engine (Sentis) y el paquete de Unity tools.doji.transformers. El modelo original es un transformer decoder-only de 135 millones de parametros orientado a generacion de texto y conversacion, disenado para ejecutarse en entornos con recursos limitados. Esta version concreta traslada los pesos al formato propietario `.sentis` con cuantizacion float16, lo que permite integrar el modelo directamente en proyectos de Unity sin depender de runtimes de Python.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo ni de un fine-tune, sino de un artefacto de despliegue: el interes esta en la cadena de conversion (PyTorch a ONNX y de ahi a `.sentis`) y en las restricciones practicas que impone el runtime de Unity. El repositorio ocupa 0,3 GB y el archivo `model.sentis` pesa 0,30 GiB, coherente con 135 millones de parametros almacenados mayoritariamente en float16.

El modelo hereda las capacidades del SmolLM2-135M-Instruct original (generacion de texto, conversacion multi-turno, instrucciones basicas), pero no anade ninguna capacidad nueva. Su publico objetivo son desarrolladores de videojuegos y aplicaciones interactivas en Unity que necesitan inferencia local de un modelo conversacional pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | float16 para pesos de rango 2 o superior en capas MatMul, Gemm, Conv, ConvTranspose y Gather; float32 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis` (Unity Inference Engine 2.6.1); existe version ONNX en repositorio separado |
| Tamano del artefacto | 0,30 GiB (`model.sentis`); repositorio de 0,3 GB |
| Version de runtime | Unity Inference Engine 2.6.1 |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-135M-Instruct de Hugging Face: un transformer decoder-only de 135 millones de parametros entrenado por Hugging Face para generacion de texto e instrucciones. La model card de esta conversion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui.

La innovacion tecnica de este artefacto no esta en el entrenamiento, sino en el proceso de conversion. El autor parte de una exportacion ONNX (publicada en julienkay/SmolLM2-135M-Instruct-onnx) y la convierte con tools.doji.onnx-model-loader mediante la llamada `OnnxModelLoader.Save(onnxPath, sentisPath, QuantizationType.Float16)`. La cuantizacion aplica float16 solo a los pesos de rango 2 o superior que actuan como entrada de peso en capas MatMul, Gemm, Conv, ConvTranspose y Gather; el resto permanece en float32. En dispositivo, los pesos se mantienen en float16 y se convierten a float32 justo antes de la capa que los lee por primera vez, de modo que solo existen copias float32 de las capas en ejecucion. Este esquema reduce el uso de memoria sin requerir kernels float16 en todas las operaciones.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (chat template) aplicable mediante `tokenizer.ApplyChatTemplate`.
- Conversacion multi-turno basica, heredada del modelo Instruct original.
- Seguimiento de instrucciones simples, limitado por el tamano de 135 millones de parametros.
- Generacion con streaming token a token mediante `TextStreamer`.
- Configuracion de generacion ajustable (por ejemplo `MaxNewTokens`) a traves de `GenerationConfig`.
- Integracion nativa en proyectos Unity mediante el paquete tools.doji.transformers y el flujo `AutoTokenizer` / `AutoModelForCausalLM`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Dialogo NPC en videojuegos Unity: el modelo puede generar respuestas conversacionales en tiempo de ejecucion dentro del propio motor, sin servidor externo, gracias a su tamano reducido y a la integracion con Unity Inference Engine.
- Prototipado rapido de interfaces conversacionales: util para validar flujos de chat y plantillas de prompt en el editor de Unity antes de invertir en modelos mayores.
- Asistentes embebidos en aplicaciones de escritorio o moviles creadas con Unity: el artefacto de 0,30 GiB permite incluirlo en builds sin dependencias de Python.
- Generacion de texto contextual en entornos offline: escenarios sin conectividad donde se necesita producir texto a partir de una entrada del usuario.
- Educacion y demostraciones tecnicas: ejemplo reproducible de la cadena PyTorch a ONNX a `.sentis`, util para equipos que evaluan el runtime de Unity para IA generativa.
- Filtrado o clasificacion ligera de texto mediante prompting: tareas simples de etiquetado o reformulacion donde la latencia y el consumo de memoria priman sobre la calidad.
- Pruebas de integracion continua en proyectos Unity: validar que el pipeline de carga de modelos y el streaming de tokens funcionan antes de sustituir por un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto en disco ocupa 0,30 GiB y en ejecucion las copias float32 de las capas activas incrementan el consumo por encima de esa cifra.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base de 135 millones de parametros es apto para GPUs de gama baja y para ejecucion en CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque la model card no confirma requisitos concretos ni GPUs probadas.
- Opciones de despliegue: Unity Inference Engine 2.6.1 con el paquete tools.doji.transformers; la version ONNX del mismo autor permite otros runtimes ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.sentis`.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el archivo se guardo con Inference Engine 2.6.1; una version posterior puede requerir reconvertirlo desde el ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-sentis-float16 (este) | 135 M | no disponible | `.sentis` float16 | Apache 2.0 | Hugging Face, 114 descargas |
| SmolLM2-135M-Instruct (original) | 135 M | no disponible | safetensors | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct-onnx (mismo autor) | 135 M | no disponible | ONNX | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento frente a alternativas de otros autores. La diferencia practica entre las tres versiones es el formato de despliegue, no la capacidad del modelo.

## Limitaciones y advertencias

- Es una conversion no oficial: el autor no es Hugging Face y no hay garantia de equivalencia numerica exacta con el modelo original.
- El formato `.sentis` esta ligado a Unity Inference Engine 2.6.1; versiones posteriores pueden exigir reconversion desde ONNX.
- El modelo base de 135 millones de parametros tiene capacidad limitada de razonamiento, matematicas y codigo; es propenso a respuestas superficiales o incorrectas en tareas complejas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por la ausencia de datos de evaluacion publicados para esta conversion.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base y de las dependencias de Unity utilizadas.
- No hay soporte documentado de tool calling ni de modo de razonamiento extendido.
- El repositorio tiene 0 likes y 114 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/SmolLM2-135M-Instruct-sentis-float16
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Version ONNX del mismo autor: https://huggingface.co/julienkay/SmolLM2-135M-Instruct-onnx
- Paquete tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- Herramienta de conversion tools.doji.onnx-model-loader: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentacion de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
