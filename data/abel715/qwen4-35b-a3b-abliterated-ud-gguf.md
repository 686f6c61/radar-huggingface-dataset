# Abel715/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
Abel715/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, publicada por el usuario Abel715 a partir del modelo base unsloth/Qwen4-35B-A3B-GGUF. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para inferencia local con llama.cpp y orientado a tareas de razonamiento, contexto largo y generacion multimodal de texto a partir de imagen y texto.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, la cuantizacion dinamica "UD" (Unsloth Dynamic) que reduce el peso en disco y VRAM manteniendo calidad; por otro, la tecnica de "abliteration" o "tensor transplant", que elimina la capa de rechazo del modelo alineado para permitir casos de uso de red-teaming, investigacion de seguridad y generacion sin restricciones. El repositorio ocupa 272,4 GB e incluye multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica UD (multiples niveles; la model card menciona "all 9 tiers") |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad total de 35B. La variante "abliterated" se obtiene mediante tecnicas de tensor transplant y abliteration sobre el modelo alineado, eliminando selectivamente las direcciones de activacion asociadas al rechazo. El autor indica el uso de LoRA (tag "lora") y de cuantizacion dinamica UD de Unsloth.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card menciona etiquetas think y soporte de razonamiento, pero no se detallan los datos de entrenamiento ni las innovaciones tecnicas concretas mas alla de la cuantizacion dinamica y el tensor transplant.

## Capacidades
- Generacion de texto y razonamiento, con soporte de modo de pensamiento (etiquetas think).
- Capacidades multimodales de imagen-texto a texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidades habituales de la familia Qwen4, aunque no se detallan benchmarks).
- Contexto largo (tag "long-context"), aunque la longitud exacta no esta disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades multilingues limitadas a ingles y chino.
- Generacion sin censura (uncensored) orientada a red-teaming y casos de uso sin restricciones.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo abliterated permite generar respuestas sin rechazo para probar la robustez de sistemas de moderacion y estudiar vulnerabilidades de modelos alineados.
- Investigacion academica sobre alineacion: util para comparar el comportamiento de un modelo alineado frente a su version abliterated en tareas de sesgo, toxicidad y rechazo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde se requiere evitar rechazos por contenido sensible, con revision humana posterior.
- Inferencia local en hardware de consumo: al ser GGUF con cuantizacion dinamica y solo 3B parametros activos, puede ejecutarse en GPUs de gama consumer mediante llama.cpp u Ollama.
- Procesamiento de documentos con imagenes: gracias al pipeline image-text-to-text, puede extraer texto o describir imagenes en flujos de digitalizacion.
- Prototipado de asistentes en ingles y chino: para aplicaciones bilingues que no requieran otros idiomas y donde se prefiera un modelo ligero en inferencia.
- Analisis de contexto largo: para resumir o consultar documentos extensos, aunque la longitud exacta de contexto no esta confirmada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 272,4 GB e incluye multiples niveles de cuantizacion, por lo que el peso por nivel varia. Con 3B parametros activos, la VRAM necesaria depende del nivel GGUF elegido.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: probable en niveles de cuantizacion bajos (p. ej. Q4) gracias a los 3B parametros activos, pero no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (tag "llama-cpp"), Ollama y otros motores compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Abel715/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- El proceso de abliteration elimina la capa de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion y supervision humana en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Soporte limitado a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad legal y etica del contenido generado por un modelo sin censura.
- La longitud de contexto no esta confirmada, por lo que no se debe asumir un valor concreto en produccion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio es muy grande (272,4 GB), lo que puede dificultar la descarga y el almacenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/Abel715/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio relacionado (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
