# clouddevaakash/murmur-cleanup-2b-fp16

## Resumen

murmur-cleanup-2b-fp16 es un ajuste fino del modelo base unsloth/Qwen3.5-2B, publicado por el usuario clouddevaakash en Hugging Face. Se trata de la versión fusionada y sin cuantizar (fp16) de un adaptador LoRA entrenado sobre datos de "cleanup" de Murmur, un pipeline orientado a dictado por voz. El modelo no está pensado como un asistente generalista, sino como un componente especializado en la limpieza y normalización de transcripciones de dictado antes de que lleguen a su destino final.

El checkpoint contiene 1.881.825.088 parámetros reales en safetensors (aproximadamente 1,88 mil millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. La model card indica que esta release sirve como fuente para construir versiones MLX (macOS) y GGUF (Windows), y remite a la model card de la release cuantizada para detalles sobre formato de entrada, evaluación y licencia.

Su relevancia actual es acotada pero concreta: cubre una tarea de nicho (post-procesado de dictado) con un modelo de menos de 2B parámetros y licencia Apache 2.0, lo que facilita su integración en aplicaciones de productividad personal o herramientas de accesibilidad sin depender de APIs externas. El repositorio tiene 313 descargas y ningún "like" en el momento de la consulta, lo que sugiere un uso incipiente y una validación comunitaria todavía escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles completos no disponibles |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en este repo; existen builds GGUF y MLX derivados (no detallados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | unsloth/Qwen3.5-2B (revision fffbc0d8) |
| Tamano del repo | 3,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un checkpoint de la familia Qwen3.5 con arquitectura transformer y tag `qwen3_5_text`, orientado a generación de texto. Sobre esa base se aplicó un ajuste fino mediante LoRA, que posteriormente se fusionó con los pesos originales para producir este checkpoint en fp16 sin cuantizar. La model card identifica el adaptador resultante como `s3-o2-e3-s3410` y lo describe como "modified from the original: fine-tuned on Murmur's cleanup data".

La información pública no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset de cleanup, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Lo que sí queda claro es la finalidad: transformar texto de dictado en texto limpio y estructurado, una tarea de reescritura controlada más que de razonamiento abierto.

## Capacidades

- Limpieza de texto de dictado: normalización de transcripciones, corrección de muletillas, puntuación y formato, según la descripción del autor.
- Generación de texto conversacional: heredada del modelo base Qwen3.5-2B.
- Especialización en una única tarea: el ajuste fino está orientado a "text-cleanup", no a instrucciones generales.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es el objetivo del ajuste.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking, visión o audio: no disponibles en esta release.

## Casos de uso

- Post-procesado de dictado en aplicaciones de notas: el modelo recibe la transcripción cruda de un motor ASR y devuelve texto con puntuación, mayúsculas y eliminación de repeticiones, integrándose como paso intermedio antes de guardar la nota.
- Herramientas de accesibilidad: usuarios que dictan texto largo pueden beneficiarse de una capa de limpieza local que no envía datos a la nube, gracias al tamaño reducido del modelo (1,88B) y a la licencia Apache 2.0.
- Integración en editores de texto y correo: un complemento puede invocar el modelo para convertir dictado desestructurado en párrafos coherentes antes de insertarlos en el documento.
- Generación de builds ligeros para escritorio: al ser la fuente de versiones MLX y GGUF, permite empaquetar la funcionalidad en macOS y Windows con llama.cpp u Ollama, sin GPU dedicada.
- Pipelines de transcripción por lotes: procesar grabaciones de reuniones, limpiar cada transcripción y almacenar la versión final, usando el modelo en fp16 sobre una GPU modesta.
- Prototipado de asistentes de voz: servir como componente de "capa de limpieza" en un sistema mayor donde un LLM de mayor tamaño se encarga del razonamiento y este modelo se limita a normalizar la entrada.
- Evaluación comparativa de técnicas de ajuste: útil para investigadores que quieran reproducir el pipeline LoRA + merge sobre Qwen3.5-2B en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 3,8 GB solo para pesos (1,88B × 2 bytes), más overhead de activaciones y KV cache; un presupuesto práctico de 5-6 GB es razonable para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100; cualquier GPU con al menos 6-8 GB de VRAM puede ejecutarlo en fp16.
- GPU de consumo: sí, cabe en tarjetas de gama media con 8 GB o más; en GPUs con 6 GB podría requerir cuantización a 8 bits o inferior.
- Opciones de despliegue: transformers (formato nativo de este repo), llama.cpp/Ollama mediante los builds GGUF derivados, MLX en macOS, y potencialmente vLLM o TGI si el soporte de la arquitectura Qwen3.5 está disponible.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 1,88B, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| murmur-cleanup-2b-fp16 | 1,88B | no disponible | Apache 2.0 | Limpieza de dictado (fine-tune) |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Generación de texto general |
| Modelos de limpieza de texto comerciales (p. ej. APIs de post-procesado ASR) | no disponible | no disponible | propietaria | Limpieza de transcripciones |

La comparación directa con alternativas específicas de limpieza de dictado no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización mediante LoRA, no el tamaño ni la arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-2B, puede heredar sesgos del corpus original del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; en tareas de limpieza puede alterar contenido si la instrucción no está bien acotada.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto; no se recomienda asumir cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y de los datos de entrenamiento de Murmur, que la model card remite a la release cuantizada.
- Madurez: repositorio con 0 likes y 313 descargas; sin benchmarks publicados ni validación comunitaria amplia.
- Uso previsto restringido: es un modelo de limpieza de dictado, no un asistente general; usarlo fuera de ese dominio puede dar resultados pobres.
- Dependencia de la release cuantizada: la documentación de formato de entrada y evaluación está en otra model card, lo que complica la reproducibilidad desde este repo.

## Enlaces

- Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-2b-fp16
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Release cuantizada de referencia (mencionada en la model card, sin URL directa): no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
