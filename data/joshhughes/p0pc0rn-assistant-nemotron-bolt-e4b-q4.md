# JoshHughes/p0pc0rn-assistant-nemotron-bolt-e4b-q4

## Resumen

p0pc0rn-assistant-nemotron-bolt-e4b-q4 es una conversión cuantizada a 4 bits del modelo NVIDIA Nemotron 3.5 Bolt E4B (BF16), publicada por el desarrollador independiente Joshua Hughes dentro del proyecto p0pc0rn, una aplicación on-device que ejecuta generación de imágenes, vídeo y texto mediante WebGPU en el teléfono. NVIDIA post-entrenó este modelo a partir de Gemma 4 E4B de Google, de modo que la arquitectura subyacente es la de un transformer de la familia Gemma con aproximadamente 4.000 millones de parámetros efectivos (la designación E4B corresponde a esa escala).

El modelo no se distribuye en formato estándar de Hugging Face ni de Transformers, sino en un contenedor propio llamado `pocketflux.pack/1`, compuesto por 90 shards `.pfw` con datos de tensores en bruto y un `manifest.json` que describe offsets, formas, codificación y hashes SHA-256 por cada bloque de 16 MiB. Esto implica que solo el motor WebGPU de la aplicación p0pc0rn puede leerlo; no es un checkpoint cargable con `transformers`, `vLLM` ni `llama.cpp`.

Su relevancia es acotada pero concreta: demuestra un pipeline de cuantización group-wise a 4 bits (grupos de 32) que incluye embeddings, cabeza de salida y embeddings por capa, manteniendo las capas de normalización en float32, y empaqueta el resultado para inferencia en navegador o dispositivo móvil. El repositorio ocupa 4,68 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, post-entrenado por NVIDIA como Nemotron 3.5 Bolt) |
| Parametros totales | No disponible (designación E4B, escala ~4B efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits group-wise (grupos de 32) en todos los tensores, incluidos embedding y cabeza de salida; normas en float32 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (modelo base Gemma 4 bajo Apache 2.0) |
| Formato de pesos | `pocketflux.pack/1` (90 shards `.pfw` + `manifest.json`); no es un checkpoint de Transformers |
| Tamano del repositorio | 4,68 GB |
| Tokenizer | Tokenizer de NVIDIA (basado en Gemma), en formato compacto del motor; plantilla de chat de NVIDIA sin modificar |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (revision 49843eed) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar la cadena de procedencia: Gemma 4 E4B de Google como base, post-entrenado por NVIDIA para producir Nemotron 3.5 Bolt E4B, y posteriormente convertido y cuantizado por el proyecto p0pc0rn. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el post-entrenamiento de NVIDIA; esa información correspondería a la model card del modelo base, no incluida aquí.

La innovación técnica destacable de esta publicación es el esquema de cuantización y empaquetado: cuantización a 4 bits en grupos de 32 aplicada de forma uniforme, incluyendo los embeddings de entrada (que también actúan como cabeza de salida) y los embeddings por capa, con las normas conservadas en float32. El contenedor `pocketflux.pack/1` incluye verificación de integridad mediante SHA-256 por cada chunk de 16 MiB, lo que permite descarga y validación incremental en el dispositivo. El modelo se acompaña de un drafter separado (`p0pc0rn-assistant-drafter-gemma4-e4b`) para respuestas rápidas, lo que sugiere decodificación especulativa en el motor, aunque la model card no lo confirma explícitamente.

## Capacidades

- Generación de texto orientada a tareas de escritura y de agente dentro de la aplicación p0pc0rn.
- Razonamiento multi-paso y ejecución de tareas de agente (la model card lo describe como el modelo que "piensa y escribe" en tareas de escritura y agente).
- Procesamiento exclusivamente de texto: las imágenes quedan delegadas al modelo asistente (`p0pc0rn-assistant-gemma4-e2b-q4`).
- Plantilla de chat de NVIDIA conservada sin modificaciones, lo que preserva el formato de conversación del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de escritura on-device: el modelo está diseñado para redactar textos dentro de la app p0pc0rn, ejecutándose localmente vía WebGPU sin enviar datos a servidores, lo que resulta adecuado para contenido sensible que el usuario no quiere transmitir.
- Tareas de agente en el dispositivo: la model card lo posiciona como el "cerebro grande" para tareas de agente, de modo que puede encadenar pasos de razonamiento y generar acciones dentro de la aplicación.
- Generación de texto sin conexión: al empaquetarse en 4,68 GB y ejecutarse en WebGPU, permite generar texto en un teléfono sin conectividad una vez descargado el pack.
- Prototipado de inferencia WebGPU: sirve como referencia práctica de un pipeline de cuantización a 4 bits con verificación de integridad por chunks, útil para desarrolladores que construyan motores de inferencia en navegador.
- Separación de roles en una app multimodal: combinado con el modelo asistente y el drafter del mismo proyecto, permite arquitecturas donde un modelo pequeño gestiona el chat y este modelo más grande asume la escritura y el razonamiento complejo.
- Distribución de modelos con licencias aceptadas explícitamente: el pack incluye el mecanismo de aceptación de licencia antes de la descarga, un patrón reutilizable para publicar modelos con licencias restrictivas en aplicaciones de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB de almacenamiento para los pesos cuantizados a 4 bits; la memoria en tiempo de ejecución dependerá del motor WebGPU y del contexto, pero se sitúa en el orden de 5-6 GB como mínimo razonable.
- GPU recomendadas: el destino declarado es WebGPU en dispositivos móviles; no se especifican modelos de GPU de escritorio.
- Compatibilidad con GPU de consumo: el tamaño de 4,68 GB permite en principio cargar el pack en GPUs de consumo con 8 GB o más de VRAM, aunque el formato propietario impide usarlo fuera del motor p0pc0rn.
- Opciones de despliegue: exclusivamente el motor WebGPU de la aplicación p0pc0rn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers ni un GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| p0pc0rn-assistant-nemotron-bolt-e4b-q4 | ~4B (E4B) | No disponible | pocketflux.pack/1 (4 bits) | OpenMDW-1.1 | Solo motor WebGPU de p0pc0rn |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | ~4B (E4B) | No disponible | BF16 (Transformers) | OpenMDW-1.1 | vLLM, TGI, Transformers |
| Gemma 4 E4B (Google) | ~4B (E4B) | No disponible | Safetensors | Apache 2.0 | Transformers, llama.cpp, Ollama |
| JoshHughes/p0pc0rn-assistant-gemma4-e2b-q4 | ~2B (E2B) | No disponible | pocketflux.pack/1 (4 bits) | No disponible | Solo motor WebGPU de p0pc0rn |

La comparación relevante es con el modelo base BF16 de NVIDIA, que ofrece los mismos pesos sin cuantizar en un formato estándar y es la opción recomendada para cualquier uso fuera de la aplicación p0pc0rn. Frente a Gemma 4 E4B, la diferencia principal es la licencia (OpenMDW-1.1 frente a Apache 2.0) y el post-entrenamiento adicional de NVIDIA.

## Limitaciones y advertencias

- Formato propietario: los shards `.pfw` solo los lee el motor WebGPU de p0pc0rn; no se pueden cargar con herramientas estándar de inferencia, lo que limita severamente su reutilización.
- Licencia OpenMDW-1.1: no es una licencia permisiva al estilo Apache o MIT; requiere revisar los términos en el enlace oficial antes de cualquier uso comercial, y la aplicación exige aceptación explícita antes de la descarga.
- Procedencia en cascada: el modelo acumula la licencia OpenMDW-1.1 de NVIDIA y la Apache 2.0 del Gemma 4 subyacente; los avisos están en `NOTICE.md` y deben conservarse.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe, por lo que no debe asumirse un rendimiento adecuado fuera del inglés sin evaluación previa.
- Longitud de contexto no documentada: impide planificar casos de uso con conversaciones o documentos largos.
- Sin benchmarks publicados: no hay datos objetivos de calidad, lo que hace arriesgado asumir un rendimiento concreto frente a alternativas.
- Riesgo de alucinación: inherente a los modelos de ~4B parámetros; no se documentan medidas de mitigación.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Cuantización agresiva a 4 bits: aunque se preservan las normas en float32, la cuantización de embeddings y cabeza de salida puede degradar la calidad respecto al BF16 original; no se aportan comparativas de degradación.
- Ausencia de tracción: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoshHughes/p0pc0rn-assistant-nemotron-bolt-e4b-q4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo asistente del mismo proyecto: https://huggingface.co/JoshHughes/p0pc0rn-assistant-gemma4-e2b-q4
- Drafter del mismo proyecto: https://huggingface.co/JoshHughes/p0pc0rn-assistant-drafter-gemma4-e4b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- X oficial del proyecto: https://x.com/p0pc0rnapp
- X del autor: https://x.com/joshhughes___
