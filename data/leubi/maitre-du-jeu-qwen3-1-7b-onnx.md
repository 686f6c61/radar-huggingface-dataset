# Leubi/maitre-du-jeu-qwen3-1.7b-onnx

## Resumen

Maître du jeu es una conversión a ONNX Runtime GenAI de Qwen/Qwen3-1.7B, el modelo denso de 1.700 millones de parámetros de la familia Qwen3 de Alibaba. El autor, Leubi, lo publica cuantizado en int4 y optimizado para CPU, con el objetivo declarado de servir como motor local de una aplicación móvil de narración de partidas de rol («Maître du jeu», .NET MAUI para Android e iOS) que funciona sin clave de API ni conexión durante la partida.

El interés técnico no está en el modelo base, sino en el empaquetado: pesos int4 en formato ONNX con el model builder de onnxruntime-genai 0.20.0, un `genai_config.json` con ventana de contexto de 40.960 tokens y soporte de *guidance* para forzar salidas JSON con esquema. Es un ejemplo práctico de despliegue de un LLM pequeño en dispositivos de gama media mediante `Microsoft.ML.OnnxRuntimeGenAI` en C#.

La relevancia es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de que, con 1,7B de parámetros, la creatividad y el seguimiento de instrucciones son limitados. Resulta útil como referencia de pipeline de conversión ONNX int4 para CPU y como caso de integración en aplicaciones .NET, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a grafo ONNX Runtime GenAI |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (según `genai_config.json`) |
| Tipos de cuantizacion | int4 (pesos), con `accuracy_level=4` en el model builder |
| Idiomas soportados | Francés e inglés (declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, ~1 GB) |
| Librería de inferencia | onnxruntime-genai 0.20.0 |
| Ejecución | CPU (target `-e cpu`) |
| Tamaño del repositorio | 1,1 GB |
| Tokenizer | `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` (plantilla Qwen3) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; esos datos corresponden a la model card de Qwen/Qwen3-1.7B, que no se ha incluido en esta ficha.

La contribución de este repositorio es la conversión: se ejecutó el model builder de onnxruntime-genai 0.20.0 con cuantización int4 y target CPU, generando un grafo ONNX con los pesos en un fichero de datos separado de aproximadamente 1 GB. La configuración resultante expone 40.960 tokens de contexto y una plantilla de chat compatible con Qwen3, que incluye el mecanismo de etiquetas think del modelo original: el autor documenta cómo desactivar el modo de reflexión insertando un bloque think vacío tras la plantilla de conversación en el `PromptFormatter` de C#.

Como innovación destacable del empaquetado, la model card menciona el uso de `GeneratorParams.SetGuidance("json_schema", schema, false)` para generar JSON restringido por esquema, lo que resulta útil en aplicaciones móviles donde la salida debe parsearse de forma determinista. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en francés e inglés.
- Razonamiento básico y seguimiento de instrucciones cortas, según las propias limitaciones declaradas por el autor.
- Modo de reflexión (etiquetas think) heredado de Qwen3, desactivable mediante la plantilla de chat.
- Generación de JSON restringido por esquema mediante *guidance* de onnxruntime-genai.
- Ejecución completamente local en CPU, sin conexión de red ni clave de API.
- Integración en aplicaciones .NET mediante el paquete NuGet `Microsoft.ML.OnnxRuntimeGenAI` 0.20.0.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Narración de partidas de rol en una app móvil: es el caso de uso original; el modelo genera descripciones, respuestas de PNJ y avances de trama en el dispositivo, con el contexto de 40.960 tokens para mantener el estado de la partida a lo largo de una sesión.
- Asistente conversacional offline en Android e iOS: al ejecutarse en CPU con pesos int4 de ~1 GB, permite desplegar un chat local sin backend ni costes de inferencia por token.
- Generación de JSON estructurado en aplicaciones .NET: mediante `SetGuidance` con un esquema, se pueden producir objetos de datos (fichas de personaje, inventarios, eventos) que la app valide y consuma directamente.
- Prototipado de pipelines ONNX en C#: sirve como referencia reproducible del comando del model builder y de la configuración `genai_config.json` para equipos que quieran convertir otros modelos Qwen a ONNX int4.
- Clasificación y extracción de información en francés sobre textos cortos: con instrucciones breves y salida JSON, puede etiquetar o resumir entradas en una app francófona.
- Pruebas de integración continua de apps MAUI: al ser un artefacto de ~1 GB ejecutable en CPU, permite tests de extremo a extremo del cliente de chat sin depender de servicios externos.
- Educación y demos de IA en el dispositivo: escenarios donde la privacidad exige que ningún texto salga del teléfono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni latencia/throughput, y el autor solo describe cualitativamente el rendimiento en francés como «correcto» con creatividad y seguimiento de consignas limitados.

## Requisitos de hardware

- VRAM: no aplica; el target de la conversión es CPU. El fichero de pesos int4 ocupa aproximadamente 1 GB, por lo que la RAM necesaria para cargar el modelo ronda ese orden de magnitud más el overhead del runtime y el KV cache del contexto utilizado.
- GPU: no se documenta soporte GPU en esta conversión (target `cpu`). Para GPU habría que generar un artefacto ONNX distinto o usar los pesos originales de Qwen3-1.7B con otro runtime.
- GPU de consumo: irrelevante para este artefacto; el modelo base de 1,7B sí cabría en GPUs de consumo con cuantización, pero no es el formato publicado aquí.
- Despliegue: onnxruntime-genai 0.20.0, con paquete NuGet `Microsoft.ML.OnnxRuntimeGenAI` para C#/.NET MAUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no consumen este formato directamente.
- Latencia y throughput: no disponibles. El contexto configurado de 40.960 tokens en CPU implica un KV cache considerable; en un móvil conviene limitar la longitud efectiva de contexto para mantener latencias aceptables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leubi/maitre-du-jeu-qwen3-1.7b-onnx | 1,7B | 40.960 | ONNX int4, onnxruntime-genai (CPU) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | safetensors (transformers) | Apache-2.0 | Hugging Face, modelo base |
| Conversiones GGUF de Qwen3-1.7B | 1,7B | Según configuración | GGUF, llama.cpp / Ollama | Apache-2.0 | Ampliamente disponibles en la comunidad |

La comparación relevante es de empaquetado, no de calidad: frente al modelo base en safetensors, esta versión gana en portabilidad a CPU y en integración con .NET, y pierde precisión por la cuantización int4. Frente a las conversiones GGUF, la diferencia es el ecosistema de destino (llama.cpp/Ollama frente a onnxruntime-genai). No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Capacidad limitada por tamaño: el autor advierte explícitamente de que con 1,7B de parámetros la creatividad y el cumplimiento de instrucciones son limitados; recomienda consignas cortas y validar las propuestas con reglas en la aplicación.
- Riesgo de alucinación: alto en un modelo de este tamaño, especialmente en nombres propios, reglas de juego y datos factuales.
- Idiomas: solo se declaran francés e inglés; el español no está soportado oficialmente y su calidad no está documentada.
- Cuantización int4: introduce pérdida de precisión frente a los pesos originales; no se han publicado evaluaciones del impacto.
- Contexto: aunque la configuración declara 40.960 tokens, usar ese contexto completo en CPU móvil es poco realista por memoria y latencia.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el fichero `LICENSE` original y cumplir las condiciones de atribución.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado el mismo día; sin garantías de mantenimiento ni soporte.
- Formato específico: los pesos ONNX de onnxruntime-genai no son directamente intercambiables con otras herramientas de inferencia sin reconversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Leubi/maitre-du-jeu-qwen3-1.7b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Herramienta de conversión: onnxruntime-genai (model builder), versión 0.20.0
- Paquete .NET: `Microsoft.ML.OnnxRuntimeGenAI` 0.20.0 (NuGet)
