# KrynexAI/KrynexAI-1.4-150M-Mobile-Model

## Resumen

KrynexAI 1.4 150M Mobile Model es un modelo de lenguaje causal de tipo decoder basado en la arquitectura Llama, con aproximadamente 150 millones de parametros (134.515.008 segun los metadatos del Hub) y una ventana de contexto de 8.192 tokens. Lo publica KrynexAI a partir del modelo base HuggingFaceTB/SmolLM2-135M y esta pensado para generacion de texto de baja latencia y despliegue en dispositivo (on-device) o en entornos edge con requisitos de memoria muy reducidos.

Su relevancia radica en el peso: el autor declara unos 270 MB en bfloat16/fp16, lo que permite ejecutarlo en moviles, navegadores via transformers.js y hardware sin GPU dedicada, con soporte de safetensors, ONNX y GGUF. Es un modelo base compacto (verificado como base-model en los metadatos) orientado a generacion, chat conversacional basico y experimentacion local.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 27 de diciembre de 2026) y ocupa 3,2 GB. La propia model card advierte de que aproximadamente la mitad de los ficheros originales se dejaron sin modificar y pueden no reflejar el estado actual del proyecto, lo que obliga a verificar los pesos antes de usarlos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama (causal LM) |
| Parametros totales | 134.515.008 segun metadatos del Hub; el autor indica ~150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | bfloat16, fp16, GGUF y ONNX (segundo los tags y la model card) |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal); tambien ONNX y GGUF |
| Modelo base | HuggingFaceTB/SmolLM2-135M |
| Tamano del repositorio | 3,2 GB |
| Libreria / framework | transformers (PyTorch), tensorboard, transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de arquitectura derivada de Llama, segun la model card. Parte de SmolLM2-135M de Hugging Face, pero la informacion disponible no detalla que modificaciones concretas se introdujeron respecto al modelo base ni si hubo continuacion de preentrenamiento. La model card afirma un entrenamiento sobre una mezcla de contenido web, codigo y datos educativos, aunque no especifica el numero exacto de tokens ni proporciones.

No se documentan en la informacion disponible etapas de RLHF, DPO u otros ajustes por preferencias, ni tecnicas avanzadas como decodificacion especulativa, atencion lineal o mecanismos de "thinking". El contexto declarado de 8.192 tokens es notable para un modelo de este tamano, pero no se indica la estrategia de entrenamiento en contextos largos. La advertencia del autor sobre ficheros no actualizados puede afectar a la coherencia real de los pesos frente a las especificaciones declaradas.

## Capacidades

- Generacion de texto autoregresiva en modo base, sin formato de chat documentado.
- Uso previsto de generacion general, chat conversacional basico y completado de texto segun los tags del Hub ("chat", "conversational", "generate").
- Cobertura multilingue limitada a ingles, frances y chino (segun la model card).
- Compatibilidad con la API de transformers (AutoTokenizer, AutoModelForCausalLM) y con los endpoints gestionados (tag "endpoints_compatible").
- Soporte de exportacion a ONNX y GGUF para ejecucion optimizada y despliegue en navegador o dispositivos con recursos limitados.
- No hay evidencia de soporte de tool calling, function calling, razonamiento en varios pasos, agentes, vision o audio en la informacion disponible.
- Precisiones bfloat16 y fp16 para inferencia en GPU o CPU con aceleracion.

## Casos de uso

- Autocompletado y generacion de texto en dispositivos moviles: con unos 270 MB en bfloat16 y contexto de 8.192 tokens, puede ejecutarse localmente en telefonos y tabletas para asistencia basica sin conexion, gracias al formato ONNX y a las cuantizaciones GGUF.
- Asistentes integrados en aplicaciones de escritorio: al ser compatible con transformers.js, puede desplegarse en navegadores o en Electron para generacion de descripciones, resumenes cortos y respuestas a consultas frecuentes.
- Generacion aumentada con recuperacion en edge: con 8.192 tokens de contexto y bajo consumo de VRAM puede servir de generador de respuestas en pipelines con pocos documentos recuperados en dispositivos sin GPU.
- Aplicaciones de privacidad local: al no requerir API externa, es adecuado para clasificacion ligera de texto, reformulacion y generacion de borradores donde los datos no deben salir del dispositivo.
- Prototipado de pipelines de hipotesis y pruebas de prompt: permite validar flujos de generacion y herramientas como transformers o text-generation-inference con un coste de memoria minimo antes de escalar a modelos grandes.
- Educacion y demostraciones tecnicas: sirve para ensenar el funcionamiento de un causal LM, su tokenizacion y la cuantizacion en entornos con recursos restringidos, dado su tamano reducido y su licencia permisiva.
- Filtrado y Etiquetado ligero de texto en batch: para tareas simples de generacion de etiquetas o reformulacion masiva en ingles, frances y chino, aprovechando la disponibilidad de GGUF para CPU.

## Benchmarks y rendimiento

El autor publica metricas en la model card para el modelo. Los valores son los siguientes:

| Benchmark | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42,1 |
| ARC (promedio) | 43,9 |
| PIQA | 68,4 |
| MMLU (cloze) | 31,5 |
| CommonsenseQA | 33,9 |
| OpenBookQA | 34,6 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible, ni resultados de HumanEval, GSM8K u otros benchmarks de codigo o razonamiento. Tampoco se indica si estos resultados corresponden a evaluaciones de zero-shot o few-shot ni sobre que version concreta de los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en bfloat16/fp16 (sin KV cache), con un peso aproximado de 270 MB; las versiones cuantizadas GGUF reducen el uso a cifras del orden de cientos de megabytes o menos segun el nivel de cuantizacion.
- GPU recomendadas: el modelo cabe en cualquier GPU de consumo; para maximo throughput se recomienda una GPU moderna con soporte bfloat16 (por ejemplo, RTX 4090 o A100/H100 si se sirven muchas instancias). Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual, y tambien en dispositivos moviles o navegador via ONNX y transformers.js.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference, vLLM (no confirmado en la informacion disponible, aunque usa arquitectura Llama), llama.cpp para GGUF, ONNX Runtime y Ollama (ya que distribuye pesos GGUF compatibles, aunque no se cita expresamente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.4 150M | ~135M-150M | 8.192 | Apache-2.0 | Hugging Face, safetensors, ONNX, GGUF |
| HuggingFaceTB/SmolLM2-135M | 135M | 8.192 | Apache-2.0 | Hugging Face, safetensors, GGUF |
| Otros SLM de ~150M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos publicados entre KrynexAI 1.4 y SmolLM2-135M en la informacion proporcionada. Al derivar directamente de SmolLM2-135M con la misma licencia y un contexto similar, las diferencias prácticas dependen de las modificaciones del autor, que no estan documentadas.

## Limitaciones y advertencias

- Riesgo alto de alucinacion y errores factuales por el tamano reducido (135-150M) y las metricas publicadas (MMLU cloze de 31,5).
- La model card incluye una advertencia explicita: el repositorio puede contener ficheros inexactos, desactualizados o inadecuados, y aproximadamente la mitad de los ficheros originales se dejaron sin modificar. Verificar los pesos antes de usarlos.
- Cobertura linguistica limitada a ingles, frances y chino; no se declara soporte de espanol.
- No hay formato de chat ni plantilla de instruccion documentada; la bondad de sus respuestas conversacionales no esta garantizada.
- No hay evidencia de soporte de tool calling, agentes ni razonamiento avanzado; no es adecuado para tareas que requieran estas capacidades.
- Licencia Apache-2.0: uso comercial permitido, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El repositorio presenta 0 descargas y 0 likes, lo que sugiere escaso uso y validacion comunitaria.
- No se recomienda para tareas de precision sin evaluacion propia, especialmente en entornos de produccion.
- La model card incluye un video independiente de 44 minutos que muestra pruebas y fallos del modelo; el propio autor reconoce limitaciones y alucinaciones.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Video de revision: https://www.youtube.com/watch?v=qpV0DnLezzc
- Licencia Apache-2.0: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model/blob/main/LICENSE
- TensorBoard y metadatos del repositorio: no disponibles como enlaces directos en la informacion proporcionada.
