# julienkay/SmolLM2-1.7B-Instruct-sentis-float16

## Resumen

SmolLM2-1.7B-Instruct-sentis-float16 es una conversión no oficial del modelo SmolLM2-1.7B-Instruct de Hugging Face, empaquetada por julienkay para su uso con Unity Inference Engine (anteriormente conocido como Sentis) y el paquete de Unity tools.doji.transformers. El modelo original es un transformer decoder-only de 1.700 millones de parámetros, afinado para instrucciones, y esta conversión preserva los pesos en formato float16 dentro del formato propietario `.sentis` que consume el motor de inferencia de Unity.

La relevancia de esta ficha radica en que permite ejecutar un LLM de 1.7B parámetros directamente dentro de proyectos Unity, sin depender de servicios externos ni de runtimes Python. El archivo `model.sentis` ocupa 3,38 GiB, lo que lo hace viable en hardware de escritorio con GPU dedicada, y los archivos de configuración y tokenizer son los originales de Hugging Face sin modificar, lo que facilita la integración con el ecosistema de herramientas de julienkay.

Al tratarse de una conversión de formato y no de un modelo nuevo, las capacidades, limitaciones y comportamiento del modelo son las del SmolLM2-1.7B-Instruct original. Esta ficha documenta tanto la conversión como el modelo base subyacente, indicando explícitamente cuando un dato no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Llama, según el tag `llama`) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Float16 (pesos float16 en dispositivo, con copias float32 temporales por capa); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis` (Unity Inference Engine); existe una version ONNX en julienkay/SmolLM2-1.7B-Instruct-onnx |

## Arquitectura y entrenamiento

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.7B parámetros desarrollado por Hugging Face, etiquetado como arquitectura tipo Llama. Esta conversión concreta no modifica la arquitectura: se parte del export ONNX del mismo autor (julienkay/SmolLM2-1.7B-Instruct-onnx), cuyos pesos ya estaban en float16, y se transforman al formato `.sentis` mediante `tools.doji.onnx-model-loader` con la llamada `OnnxModelLoader.Save(onnxPath, sentisPath, QuantizationType.Float16)`.

La innovación técnica de esta conversión es el esquema de cuantización selectiva: solo los pesos de rango 2 o superior que actúan como entrada de peso en capas MatMul, Gemm, Conv, ConvTranspose y Gather se almacenan en float16; el resto permanece en float32. En tiempo de ejecución, los pesos float16 se castean a float32 justo antes de la capa que los lee por primera vez, de modo que solo existen copias float32 de las capas activas. El archivo se guardó con Inference Engine 2.6.1. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el modelo es una versión Instruct, por lo que está afinado para seguir instrucciones y mantener diálogos multi-turno mediante plantilla de chat.
- Plantilla de chat integrada: el tokenizer original incluye `ApplyChatTemplate`, lo que permite formatear mensajes de usuario de forma consistente con el entrenamiento.
- Generación en streaming: el paquete tools.doji.transformers expone `TextStreamer`, que permite emitir tokens de forma incremental a medida que se generan.
- Integración nativa en Unity: se ejecuta dentro del motor de Unity mediante Unity Inference Engine, sin proceso externo ni servidor Python.
- Generación de código y razonamiento básico: heredado del modelo base SmolLM2-1.7B-Instruct, aunque no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- NPCs conversacionales en videojuegos Unity: el modelo se integra directamente en el motor mediante `AutoModelForCausalLM.FromPretrainedAsync` y `GenerateAsync`, permitiendo diálogos dinámicos con personajes no jugables sin conexión a servicios externos. Su tamaño de 1.7B y el archivo de 3,38 GiB lo hacen viable en equipos de desarrollo y en builds de escritorio.
- Asistentes dentro de herramientas de autoría: al ejecutarse en el editor de Unity, puede usarse para generar descripciones, diálogos o texto de relleno durante el desarrollo, con streaming de tokens visible en la consola mediante `TextStreamer`.
- Prototipado rápido de interfaces conversacionales: la API de C# (`ApplyChatTemplate`, `Encode`, `GenerateAsync`) permite construir prototipos de chat en pocas líneas, útil para validar mecánicas de juego o flujos de UI antes de invertir en infraestructura mayor.
- Aplicaciones de escritorio offline con Unity: al no requerir backend remoto, encaja en herramientas internas o aplicaciones que deben funcionar sin conectividad, siempre que el hardware del usuario pueda cargar el modelo en memoria.
- Educación y demos técnicas: sirve para demostrar inferencia de LLM dentro de un motor de juego, con un modelo pequeño y licencia Apache 2.0 que facilita su redistribución en materiales didácticos.
- Sustitución de texto en pipelines de contenido: generación de variaciones de texto, resúmenes cortos o respuestas plantilla dentro de flujos de producción de contenido gestionados desde Unity, aprovechando la plantilla de chat del tokenizer original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `model.sentis` ocupa 3,38 GiB; a ello hay que sumar las copias float32 temporales de las capas activas y el espacio del tokenizer y buffers de activaciones, por lo que se recomienda al menos 6-8 GB de VRAM libre para operar con holgura.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, una GPU de escritorio con 8 GB o más (por ejemplo, gama RTX 3060/4060 en adelante) debería ser suficiente; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamaño.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en GPUs de consumo con 8 GB o más de VRAM, aunque el autor no publica requisitos mínimos oficiales.
- Opciones de despliegue: Unity Inference Engine 2.6.1 (versión con la que se guardó el archivo); el paquete tools.doji.transformers para la API de C#; existe una versión ONNX en julienkay/SmolLM2-1.7B-Instruct-onnx para otros runtimes. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-sentis-float16 (esta ficha) | 1.7B | No disponible | `.sentis` (float16) | Apache 2.0 | Hugging Face, 113 descargas |
| SmolLM2-1.7B-Instruct (original) | 1.7B | No disponible | safetensors y otros | Apache 2.0 | Hugging Face (modelo base) |
| SmolLM2-1.7B-Instruct-onnx (mismo autor) | 1.7B | No disponible | ONNX (float16) | Apache 2.0 | Hugging Face |
| Otros modelos de ~1.7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es entre formatos del mismo modelo: la versión `.sentis` está pensada exclusivamente para Unity Inference Engine, mientras que la versión ONNX sirve para runtimes compatibles con ONNX y el modelo original para el ecosistema Transformers de Python. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Conversión no oficial: el autor indica explícitamente que es una conversión no oficial; los términos de licencia del modelo original (Apache 2.0) siguen aplicándose.
- Compatibilidad de versión: el archivo se guardó con Inference Engine 2.6.1; una versión posterior del motor puede requerir reconvertir desde el archivo ONNX.
- Formato propietario: el archivo `.sentis` solo es utilizable con Unity Inference Engine, lo que limita su portabilidad frente a safetensors u ONNX.
- Tamaño del modelo: con 1.7B parámetros, es un modelo pequeño; es previsible una capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño, aunque no se documentan métricas concretas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones específicas de fidelidad en la información disponible.
- Idiomas: no se especifica la cobertura lingüística; no debe asumirse soporte multilingüe sin verificación.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar los términos del modelo base y del motor de inferencia de Unity.
- Memoria en tiempo de ejecución: aunque los pesos están en float16, las copias float32 temporales por capa incrementan el consumo real de memoria respecto al tamaño del archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julienkay/SmolLM2-1.7B-Instruct-sentis-float16
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Versión ONNX del mismo autor: https://huggingface.co/julienkay/SmolLM2-1.7B-Instruct-onnx
- Paquete tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- Herramienta de conversión tools.doji.onnx-model-loader: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
