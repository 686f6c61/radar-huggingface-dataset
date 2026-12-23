# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una reconstruccion en formato HuggingFace Transformers (safetensors, FP16) del checkpoint GGUF publicado por HauhauCS, que a su vez deriva de Qwen/Qwen3.6-35B-A3B del equipo Qwen. El modelo original es un Mixture of Experts (MoE) multimodal de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, 256 expertos (8 enrutados por token) y 40 capas de transformer, con soporte nativo de vision y Multi-Token Prediction (MTP).

El proposito declarado de este repositorio no es entrenar ni afinar un modelo nuevo, sino reconstruir un checkpoint FP16 compatible con Transformers a partir de una publicacion publica en GGUF, preservando arquitectura, estructura de tensores, metadatos, tokenizador, funcionalidad multimodal y soporte MTP. Segun la model card, no se ha realizado entrenamiento adicional, RLHF, DPO, SFT, fusion, poda, destilacion ni modificacion de comportamiento: la etiqueta "uncensored" proviene exclusivamente del release GGUF de HauhauCS.

Es relevante ahora porque permite ejecutar en el ecosistema Transformers/vLLM/SGLang un modelo MoE multimodal de 35B cuyos pesos solo estaban disponibles en GGUF, algo util para investigacion, interoperabilidad y archivado a largo plazo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o indexados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con encoder de vision, tipo `qwen3_5_moe` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo (checkpoint FP16); el origen es un release GGUF de HauhauCS |
| Idiomas soportados | Ingles (segun metadatos `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, FP16, checkpoint fragmentado (sharded) |

Datos adicionales de arquitectura declarados: 256 expertos, 8 expertos enrutados por token, 40 capas de transformer, 1045 tensores en el checkpoint reconstruido.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con encoder de vision integrado, lo que habilita la pipeline `image-text-to-text`. Con 256 expertos y 8 activos por token sobre 40 capas, el coste computacional por token se acerca al de un modelo de ~3B mientras la capacidad efectiva de parametros es de 35B. El checkpoint reconstruido restaura ademas los tensores de Multi-Token Prediction (MTP), una tecnica de decodificacion especulativa que predice varios tokens futuros en paralelo para acelerar la generacion.

En cuanto al entrenamiento, este repositorio no aporta informacion sobre el proceso original: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o SFT en el modelo base Qwen3.6-35B-A3B. La model card indica explicitamente que la reconstruccion no ha aplicado ningun tipo de entrenamiento ni modificacion conductual. El proceso realizado fue puramente de ingenieria inversa y conversion: extraccion de tensores GGUF, analisis de bloques de cuantizacion, recuperacion del mapeo de tensores, reconstruccion de pesos en coma flotante, reconstruccion de metadatos y configuracion de HuggingFace, generacion de shards safetensors, restauracion de MTP y validacion de compatibilidad con Transformers. El detalle matematico de la desquantizacion se documenta en un archivo METHOD.md del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.6-35B-A3B; no se detallan en la model card).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con soporte de encoder de vision.
- Multi-Token Prediction (MTP) restaurado, util para decodificacion especulativa y aceleracion de inferencia.
- Compatibilidad declarada con HuggingFace Transformers, Accelerate, vLLM y SGLang.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun los metadatos del repositorio.
- Modo "uncensored": el modelo base de HauhauCS esta etiquetado como tal, aunque la model card de este repositorio no detalla que comportamientos concretos implica.

## Casos de uso

- Investigacion sobre reconstruccion de modelos: el repositorio sirve como caso de estudio reproducible de conversion GGUF a safetensors FP16, con metodologia documentada en METHOD.md, para analizar perdidas numericas y fidelidad estructural.
- Archivado a largo plazo de pesos publicos: al ofrecer un checkpoint en formato estandar de HuggingFace, facilita la preservacion de un modelo que solo existia en GGUF, reduciendo la dependencia de herramientas especificas de ese formato.
- Inferencia multimodal en pipelines Transformers: el soporte `image-text-to-text` permite integrar el modelo en flujos de descripcion de imagenes o preguntas sobre imagenes usando la API estandar de Transformers, sin conversiones adicionales.
- Despliegue con vLLM o SGLang: la compatibilidad validada con estos motores de inferencia permite servir el modelo con batching continuo y aprovechar el MTP restaurado para decodificacion especulativa en entornos de alta concurrencia.
- Evaluacion comparativa de modelos MoE: con 35B totales y ~3B activos, es un candidato para estudios de eficiencia computacional frente a modelos densos de tamano similar, midiendo latencia y calidad por token generado.
- Experimentacion educativa sobre arquitecturas MoE: las 40 capas, 256 expertos y 8 expertos activos por token lo convierten en un objeto de estudio practico para analizar enrutamiento de expertos y balanceo de carga.
- Base para analisis de seguridad y sesgo: al tratarse de un derivado etiquetado como "uncensored", puede usarse en investigacion de evaluacion de riesgos y comportamiento de modelos sin alineamiento, siempre con las advertencias correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 70 GB solo para pesos (35B x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda un minimo de 80 GB.
- VRAM estimada con cuantizacion: no disponible en este repositorio (el checkpoint es FP16); el release GGUF de origen permitiria cuantizaciones de 4-8 bits, pero no se documentan aqui.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con tensor parallelism) para FP16.
- Cabe en GPU de consumo: no en una unica GPU consumer en FP16; seria necesario cuantizar a formatos de menor precision, no disponibles en este repo.
- Opciones de despliegue: HuggingFace Transformers con Accelerate, vLLM y SGLang (todos validados segun la model card). llama.cpp y Ollama no se mencionan para este checkpoint safetensors.
- Latencia y throughput estimados: no disponibles. El MTP restaurado puede mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base original) | 35B | ~3B | No disponible | Si (vision) | Apache 2.0 (segun este repo) | Oficial del equipo Qwen |
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B | ~3B | No disponible | Si (vision) | No disponible | GGUF publico de HauhauCS |
| Este repositorio (reconstruccion FP16) | 35B | ~3B | No disponible | Si (vision) | Apache 2.0 | Safetensors FP16, 0 descargas |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B) que permitan una comparacion cuantitativa fiable. No disponible informacion de rendimiento relativo.

## Limitaciones y advertencias

- No se garantiza equivalencia numerica exacta con el checkpoint original previo a la cuantizacion: el repositorio es una reconstruccion desde GGUF y puede arrastrar errores de desquantizacion.
- El modelo esta etiquetado como "uncensored" en su linaje (release de HauhauCS); no se documenta que filtros de seguridad conserva o elimina, por lo que el riesgo de generar contenido inapropiado es relevante en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una limitacion general de los modelos de lenguaje.
- Idiomas: solo se declara ingles, lo que limita su uso en castellano u otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia Apache 2.0 declarada, pero el linaje incluye un modelo "uncensored" de terceros cuyos terminos originales no se detallan; conviene verificar la cadena de licencias antes de uso comercial.
- Tamano de repo de 0,0 GB y 0 descargas: los pesos pueden no estar realmente disponibles en el repositorio, lo que impediria su uso directo.
- La model card incluye un descargo de responsabilidad amplio: el modelo se ofrece "as is", sin garantia de precision, fiabilidad, seguridad ni idoneidad para un proposito concreto.
- El mantenedor declara no haber creado la arquitectura, los datos de entrenamiento ni el proceso de "uncensoring"; toda la responsabilidad de evaluacion recae en el usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base del que deriva (release GGUF de HauhauCS): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original del equipo Qwen: Qwen/Qwen3.6-35B-A3B (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Documento metodologico: METHOD.md (incluido en el repositorio)
