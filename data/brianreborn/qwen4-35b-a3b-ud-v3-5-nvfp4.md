# BrianReborn/Qwen4-35B-A3B-UD-v3.5-NVFP4

## Resumen
Qwen4-35B-A3B-UD-v3.5-NVFP4 es una recuantización a NVFP4 del checkpoint GGUF dinámico v3.5 del modelo Qwen4-35B-A3B (MoE de 35.000 millones de parámetros totales y 3,000 millones activos), es decir, de su versión en precisión BF16. Lo produce el usuario BrianReborn a partir de la conversión de Unsloth, sin reentrenamiento ni ajuste fino: el único cambio respecto al original es la conversión de formato. La arquitectura Qwen4 es un híbrido de atención lineal y atención dispersa con ventana nativa de 1,000,000 de tokens y la capacidad multiuso (texto e imagen) añadida por el checkpoint fuente, ya que el repo se etiqueta como image-text-to-text.

El objetivo de esta release es empaquetar los pesos en safetensors ya cuantizados a NVFP4 en 11 shards, con la disposición de tensores y los ficheros auxiliares (config, tokenizer, índice) que espera el motor de inferencia móvil tensorfold-android. El modelo base mantiene licencia Apache 2.0 y un tamaño de repositorio de 77,4 GB. Es relevante ahora porque permite probar modelos MoE de 35B en dispositivos o entornos con recursos muy limitados, sin depender de pipelines de cuantización tradicionales, a expensas de la pérdida de precisión que esta compresión implica.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida (atención lineal + atención dispersa) |
| Parámetros totales | 35B (según nombre y base Qwen4-35B-A3B; recuento no verificado) |
| Parámetros activos | 3B (según nombre y base Qwen4-35B-A3B) |
| Longitud de contexto | 1,000,000 tokens (según la model card del modelo base) |
| Tipos de cuantización | NVFP4 (pesos a 4 bits en formato ModelOpt; ficheros auxiliares indicados como 8-bit en los tags) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, layouts NVFP4 de ModelOpt), con pesos de visión en shard 6 |

## Arquitectura y entrenamiento
La familia Qwen4, de la que deriva este modelo, se basa en un diseño MoE ultra-disperso: el checkpoint activa 3B de los 35B parámetros en cada paso. Su arquitectura combina atención lineal y atención dispersa para reducir de forma drástica el coste del KV cache en secuencias largas, de modo que la ventana nativa de 1,000,000 de tokens sea viable con menos memoria. La documentación del modelo base menciona además características propias del diseño Qwen4: offload de n-gramas (Engram) a SSD para reducir el uso de RAM y VRAM, la posibilidad de intercambiar esos n-gramas, y decodificación especulativa MTP (multi-token prediction) opcional e integrada en todas las cuantizaciones.

El proceso de producción de este repo no incluye entrenamiento, RLHF ni ningún ajuste: se partió del BF16 de unsloth/Qwen4-35B-A3B-GGUF en la revisión 61e125a455b30ec3f2c024c3dc241c12587fad19, se generó el checkpoint NVFP4 con ModelOpt y se reempaquetaron las tablas y ficheros auxiliares (model.safetensors.index.json con 124.267 entradas, config.json, generation_config.json, hf_quant_config.json y tokenizer) copiados de RadixArk/Qwen4-35B-A3B-NVFP4. Los pesos visuales provienen del mmproj-BF16.gguf de la misma revisión. No se dispone de detalles sobre el entrenamiento original del modelo base en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento de uso general con un MoE de 35B y 3B activos.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con los pesos de visión presuntamente empaquetados en el shard 6.
- Razonamiento prolongado y flujos agente con contexto muy largo: la ventana nativa de 1,000,000 de tokens es una característica de la arquitectura Qwen4.
- Soportar codificación orientada a entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos a través de herramientas), según la documentación de Qwen4.
- Mejora de la eficiencia de tokens mediante un modo de pensamiento más conciso y menos rondas de interacción, según la documentación de Qwen4.
- Decodificación especulativa de tipo MTP que la documentación menciona como opcional.
- No se documentan en la información disponible capacidades de tool calling, function calling, audio ni el funcionamiento multilingüe del modelo.

## Casos de uso
- Prototipos locales de Qwen4 MoE en dispositivos con memoria reducida: el formato NVFP4 y el empaquetado en 11 shards están pensados para el motor móvil tensorfold-android, de forma que un equipo puede probar un modelo de 35B en lugar de ejecutar GGUF estándar.
- Tareas de imagen-texto y análisis de documentos: el pipeline image-text-to-text permite describir imágenes, extraer datos de capturas o ilustraciones y responder preguntas sobre contenidos visuales con los pesos de visión del shard 6.
- Inferencia sobre documentos extensos: la ventana de 1,000,000 de tokens de la arquitectura Qwen4 permite resumir, consultar y cruzar manuales, expedientes o registros largos sin trocear manualmente.
- Experimentación con cuantización y herramientas de cuantización: como recuantización documentada desde BF16 con ModelOpt, sirve para medir el impacto de NVFP4 frente a GGUF o NVFP8 en la misma tarea.
- Análisis de superposición de memoria y fallos de servicio: al existir un layout de 11 shards y un pipeline móvil propio, es útil para comparar la calidad y los fallos de carga frente a versiones GGUF.
- Flux de trabajo agente con muchas llamadas: el diseño MoE, con solo 3B parámetros activos, abarata cada paso en comparación con un modelo denso de 35B, siempre que el software de inferencia acepte el formato NVFP4.
- Desarrolladores de agentes y automatización: la documentación Qwen4, del modelo base, recoge casos de trabajo agente prolongado y de uso profesional con herramientas; este checkpoint sirve para evaluar capacidades conservando el formato cuantizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repo ocupa 77,4 GB en safetensors NVFP4 repartidos en 11 shards; el tamaño del repo no debe interpretarse como un requisito fijo de VRAM, pues la carga depende del motor y de cuántos shards se carguen a la vez.
- No se dispone de una estimación de VRAM fiable para NVFP4 en esta información: el checkpoint no se ha cargado en un móvil todavía, según el autor, y la documentación de Unsloth indica que los GGUF de 3 bits del mismo modelo caben en 18 GB de RAM con su aplicación de escritorio.
- La arquitectura Qwen4 del modelo base está pensada para ahorrar KV cache mediante atención lineal y dispersa, por lo que el coste de 1M de tokens es menor que en atención completa, aunque no se proporcionan cifras.
- GPU recomendadas: no disponibles en la información. Cualquier GPU con soporte NVFP4 (H100, Blackwell y posteriores) sería el entorno natural, pero no hay cifras en la documentación.
- Opciones de despliegue mencionadas: llama.cpp y Unsloth Desktop (para los GGUF fuente); el motor tensorfold-android para este layout NVFP4. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La documentación del modelo base menciona MTP como acelerador, sin cifras concretas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-v3.5-NVFP4 (este) | 35B totales / 3B activos | 1M (según base) | Apache 2.0 | safetensors NVFP4, 11 shards | Recuantización sin cambios de pesos |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | 1M | Apache 2.0 | GGUF (BF16 y cuantizaciones dinámicas) | Fuente BF16 del checkpoint; disponible de la que deriva este repo |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | 1M | Apache 2.0 | safetensors NVFP4 | Origen de los ficheros auxiliares copiados; layout y aplicaciones distintos |

No están disponibles en la información otros modelos comparables fuera de la familia Qwen4.

## Limitaciones y advertencias
- Es una recuantización a NVFP4 del BF16 de Unsloth: se debe esperar degradación de calidad respecto al original, aunque no se cuantifica en la información disponible.
- El checkpoint no se ha cargado en un móvil o dispositivo destino (declarado por el autor), por lo que la fiabilidad de carga no está verificada.
- Depende de un motor concreto (tensorfold-android): los nombres de capas, el índice de 124.267 entradas y los ficheros auxiliares están adaptados a ese loader y a su modelo de 11 shards. Otros runtimes pueden no cargarlo.
- El formato NVFP4 limita las plataformas de inferencia: no se documenta soporte en CPU ni en GPUs sin aceleración NVFP4.
- Licencia Apache 2.0 sin restricciones adicionales conocidas; no obstante, el repo contiene un segundo README con la model card del modelo base, cuyas instrucciones de GGUF no aplican a estos ficheros.
- No se documentan sesgos ni riesgos de idioma porque no hay información sobre el idioma del modelo; la ventana de 1M no implica que la calidad se mantenga en toda su longitud.
- Los tags declaran «8-bit» mientras que el título y el modelo son NVFP4: hay ambigüedad entre la precisión de los pesos y de los ficheros auxiliares.

## Enlaces
- Hugging Face: https://huggingface.co/BrianReborn/Qwen4-35B-A3B-UD-v3.5-NVFP4
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Origen de ficheros auxiliares NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Issue de seguimiento (tensorfold-android): https://github.com/brianreborn/tensorfold-android/issues/32
- Guía de GGUFs dinámicos Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
