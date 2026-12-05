# julienkay/SmolLM2-360M-Instruct-onnx

## Resumen

SmolLM2-360M-Instruct-onnx es una exportación no oficial a formato ONNX del modelo SmolLM2-360M-Instruct de Hugging Face, realizada por el desarrollador julienkay. El objetivo es hacer que este pequeño modelo de lenguaje de 360 millones de parámetros sea utilizable dentro del motor de inferencia de Unity (Unity Inference Engine) y del paquete tools.doji.transformers, lo que permite ejecutar generación de texto en aplicaciones y videojuegos creados con Unity sin depender de servicios en la nube.

La relevancia de esta exportación radica en que el ONNX oficial del repositorio original emplea operadores contrib de Microsoft (GroupQueryAttention, RotaryEmbedding, SkipSimplifiedLayerNormalization) que Unity Inference Engine no puede importar. Esta versión se ha reexportado con operadores estándar únicamente (opset 17) y pesos en float32, manteniendo los archivos de configuración y tokenizador del modelo original.

El modelo base, SmolLM2-360M-Instruct, es un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face, pensado para tareas de generación de texto y conversación en entornos con recursos limitados. Esta exportación conserva la licencia Apache 2.0 del original y se distribuye como un repositorio de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | float32 en esta exportacion ONNX; existe una version float16 en formato .sentis |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, operadores estandar); pesos float32 de 1,52 GiB; version alternativa .sentis float16 |

## Arquitectura y entrenamiento

Esta ficha describe una exportacion, no un entrenamiento nuevo. El modelo subyacente es SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros. La exportacion a ONNX se realizo con la herramienta `tools/causal_lm/make_models.py` del repositorio tools.doji.transformers, generando un unico modelo que procesa el prompt y cada token nuevo de forma autorregresiva.

La interfaz de entrada y salida sigue el esquema de las exportaciones de optimum: entradas `input_ids`, `attention_mask`, `position_ids` y `past_key_values.{i}.key/value`; salidas `logits` y `present.{i}.key/value`. Los pesos, la cache KV y los logits se mantienen en float32. La diferencia clave respecto al ONNX oficial es la eliminacion de operadores contrib de Microsoft para garantizar la compatibilidad con Unity Inference Engine. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con cache KV, adecuada para respuestas conversacionales.
- Soporte de plantilla de chat mediante `ApplyChatTemplate` y `ChatMessage.User`, lo que permite formatear turnos de conversacion.
- Generacion por streaming token a token mediante `TextStreamer`.
- Integracion con el ecosistema Unity a traves de Doji AI Model Hub y el paquete tools.doji.transformers.
- Ejecucion local en el motor de inferencia de Unity, sin llamadas a servicios externos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o modo de razonamiento extendido: no disponibles en la informacion proporcionada para esta exportacion.

## Casos de uso

- Dialogos con NPC en videojuegos Unity: el modelo puede generar respuestas conversacionales en tiempo de ejecucion dentro del motor, usando la plantilla de chat y el streaming de tokens para mostrar el texto progresivamente.
- Asistentes embebidos en aplicaciones de escritorio o moviles creadas con Unity: al ejecutarse localmente mediante Unity Inference Engine, permite respuestas sin conexion y sin coste por token de API.
- Prototipado rapido de interfaces conversacionales: el parrafo de ejemplo de la model card (pregunta sobre la capital de Francia con `MaxNewTokens = 64`) sirve como punto de partida para validar pipelines de generacion en el editor.
- Educacion y demostraciones tecnicas: su tamano reducido (1,52 GiB en float32) facilita incluirlo en tutoriales sobre inferencia ONNX en Unity y sobre exportacion de modelos.
- Generacion de texto auxiliar en herramientas internas: descripciones, resumenes cortos o respuestas plantilla donde no se requiere un modelo grande.
- Pruebas de integracion CI en proyectos Unity: al ser un artefacto ONNX determinista y ligero, puede usarse para validar que el pipeline de importacion y generacion funciona antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 1,52 GiB; la cache KV y los logits anaden overhead adicional no cuantificado en la informacion disponible. La version float16 en formato .sentis reduce aproximadamente a la mitad el espacio de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de 360 millones de parametros, es viable en GPUs de consumo, aunque el motor objetivo (Unity Inference Engine) puede ejecutar en CPU o GPU segun la plataforma.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: Unity Inference Engine con el paquete tools.doji.transformers; formato .sentis float16 como alternativa sin conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-onnx (esta ficha) | 360 M | no disponible | ONNX opset 17, float32 | Apache 2.0 | Hugging Face, 193 descargas |
| SmolLM2-360M-Instruct (original) | 360 M | no disponible | safetensors / ONNX con operadores contrib | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct-sentis-float16 | 360 M | no disponible | .sentis float16 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Exportacion no oficial: no esta mantenida por Hugging Face ni por el equipo de SmolLM2; posibles divergencias con futuras versiones del modelo base.
- Al ser un modelo de 360 millones de parametros, su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en preguntas factuales.
- No se dispone de informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad del modelo base en esta ficha.
- La longitud de contexto no esta documentada en la informacion proporcionada; conviene consultar la model card del modelo base antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la exportacion no ofrece garantias sobre el artefacto ONNX.
- Requiere Unity Inference Engine y el paquete tools.doji.transformers; no es directamente compatible con otros runtimes ONNX sin validacion adicional.
- El repositorio tiene un uso muy bajo (193 descargas, 1 like), lo que reduce la probabilidad de que los problemas de integracion esten reportados y resueltos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/SmolLM2-360M-Instruct-onnx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Version .sentis float16: https://huggingface.co/julienkay/SmolLM2-360M-Instruct-sentis-float16
- Paquete tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- Documentacion de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
