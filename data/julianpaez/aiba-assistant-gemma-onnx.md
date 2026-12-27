# Julianpaez/aiba-assistant-gemma-ONNX

## Resumen

`Julianpaez/aiba-assistant-gemma-ONNX` es una conversión a formato ONNX de un ajuste fino del modelo `google/functiongemma-270m-it`, una variante de FunctionGemma con 270 millones de parámetros orientada a *function calling* y uso como asistente ligero. Lo publica el usuario Julianpaez bajo el identificador "aiba-assistant" (AI Builder Academy assistant) y el repositorio ocupa 0,4 GB, lo que es coherente con pesos de un modelo de 270 M en precisión reducida.

El modelo hereda la arquitectura Gemma 3 text y la licencia Gemma, y se distribuye en formato ONNX, lo que lo hace directamente consumible por runtimes como ONNX Runtime u ONNX Runtime GenAI sin necesidad de conversión adicional. Su relevancia práctica está en el despliegue en entornos con recursos muy limitados (CPU, dispositivos de borde) donde un asistente de *tool calling* de cientos de millones de parámetros es suficiente y un modelo de miles de millones resulta inviable.

La información pública del repositorio es muy escasa: no se documentan idiomas, longitudes de contexto, datos de entrenamiento ni benchmarks propios, y el modelo registra 0 descargas y 0 *likes* en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3 text, segun el tag `gemma3_text`) |
| Parametros totales | 270 millones (heredados de `google/functiongemma-270m-it`) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce la precision exacta de los pesos) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*fine-tune*) de `google/functiongemma-270m-it`, que a su vez pertenece a la familia FunctionGemma de Google, una especialización de Gemma 3 text enfocada en *function calling* y ejecución de herramientas. La arquitectura subyacente es un transformer decoder-only de 270 millones de parámetros, y el artefacto publicado ha sido exportado a ONNX, presumiblemente mediante cuantización o conversión de los pesos originales.

No se dispone de información sobre el conjunto de datos del ajuste fino, el número de tokens de entrenamiento, si hubo etapas de RLHF, DPO u otro alineamiento posterior, ni sobre innovaciones técnicas específicas introducidas por el autor. Todo lo relativo al entrenamiento debe considerarse no disponible más allá de la cadena de modelos base indicada en los metadatos.

## Capacidades

- Generación de texto en el contexto de un asistente conversacional.
- *Function calling* / *tool calling*: es la capacidad central heredada de FunctionGemma, orientada a emitir llamadas estructuradas a herramientas.
- Razonamiento multi-paso básico en el marco de un asistente con herramientas, limitado por el tamaño del modelo.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido (*thinking*): no disponible.
- Capacidades de visión o audio: no disponibles (el tag apunta a `gemma3_text`, variante textual).
- Integración en pipelines ONNX Runtime / ONNX Runtime GenAI por el formato de los pesos.

## Casos de uso

- Asistente de *tool calling* en dispositivos de borde: con 270 M de parámetros y formato ONNX, el modelo puede ejecutarse en CPU o en SoC de baja potencia para interpretar comandos del usuario y emitir llamadas a funciones locales (agenda, recordatorios, control de dispositivos) sin depender de la nube.
- Automatización de flujos internos con funciones acotadas: en un *backend* que expone un conjunto pequeño de herramientas (consulta de bases de datos, envío de correos, creación de tickets), el modelo actúa como capa de enrutamiento entre lenguaje natural y llamadas estructuradas con coste de inferencia mínimo.
- Prototipado rápido de agentes en local: para desarrolladores que quieran validar un bucle de agente con herramientas en su portátil sin GPU, la variante ONNX se carga directamente en ONNX Runtime y permite iterar sobre *prompts* y esquemas de herramientas.
- *Fallback* ligero en sistemas con presupuesto de latencia estricto: cuando el modelo principal no está disponible o la petición es de baja complejidad, el asistente 270 M puede resolver llamadas triviales y delegar el resto al modelo grande.
- Educación y demostraciones de FunctionGemma: al ser un *fine-tune* específico de un dominio ("AI Builder Academy"), sirve como ejemplo reproducible de cómo adaptar un modelo de *tool calling* y exportarlo a ONNX para su distribución.
- Inferencia embebida en aplicaciones de escritorio o móviles: el tamaño de 0,4 GB del repositorio encaja en aplicaciones que no pueden asumir varios gigabytes de pesos y necesitan un asistente con funciones muy concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 a 0,6 GB en función de la precisión real de los pesos ONNX (el repositorio ocupa 0,4 GB); no se especifica el tipo de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es sobradamente pequeño para RTX 3060, RTX 4090, A100 o H100, en los que el consumo de memoria será marginal.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM e incluso en CPU.
- Opciones de despliegue: ONNX Runtime y ONNX Runtime GenAI son las vías naturales; también es posible convertirlo a GGUF para llama.cpp/Ollama, aunque esa conversión no se documenta en el repositorio.
- Latencia y throughput: no disponibles; en CPU y con 270 M de parámetros se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julianpaez/aiba-assistant-gemma-ONNX | 270 M | no disponible | ONNX | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/functiongemma-270m-it | 270 M | no disponible en la informacion | safetensors (modelo base) | Gemma Terms of Use | Hugging Face (modelo oficial de Google) |
| google/gemma-3-270m-it | 270 M | no disponible en la informacion | safetensors | Gemma Terms of Use | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500 M | 32 K (referencia de la familia) | safetensors, GGUF | Apache 2.0 | Hugging Face |

La diferencia principal frente a `google/functiongemma-270m-it` es el ajuste fino y la exportación a ONNX; frente a `gemma-3-270m-it`, la especialización en *function calling*. Qwen2.5-0.5B-Instruct es una alternativa de tamaño comparable con licencia permisiva (Apache 2.0) y contexto amplio, aunque no está especializada en *tool calling*.

## Limitaciones y advertencias

- Al tratarse de un modelo de 270 M de parámetros, la capacidad de razonamiento y de generalización es muy limitada; no es adecuado para tareas complejas de multi-paso sin apoyo de herramientas externas.
- Riesgo de alucinación elevado en generación libre, especialmente al emitir argumentos de llamadas a funciones.
- No se documentan idiomas soportados ni longitud de contexto; el comportamiento fuera del dominio de ajuste es desconocido.
- El ajuste fino es de autor individual, sin evaluación publicada ni benchmarks; no hay garantía de calidad en producción.
- La licencia Gemma Terms of Use impone restricciones y obligaciones específicas (incluida la redistribución de los términos) que deben revisarse antes de cualquier uso comercial.
- El repositorio no incluye información sobre la precisión exacta de los pesos ONNX ni sobre el proceso de exportación, lo que dificulta reproducir la conversión.
- Modelo con 0 descargas y 0 *likes*: no hay evidencia comunitaria de uso ni de validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Julianpaez/aiba-assistant-gemma-ONNX
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
