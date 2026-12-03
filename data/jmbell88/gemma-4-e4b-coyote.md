# jmbell88/Gemma-4-E4B-Coyote

## Resumen

Gemma-4-E4B-Coyote es una versión cuantizada a NVFP4 (4 bits en coma flotante) del modelo `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario jmbell88. No se trata de un modelo nuevo ni de un reentrenamiento: el autor solo ha modificado el formato de los pesos mediante GPTQ calibrado, manteniendo intactos el tokenizador, la plantilla de chat y los procesadores del lanzamiento original de Gemma 4. El modelo base es un transformer de tipo `Gemma4ForConditionalGeneration` con 42 capas de decodificador, tamaño oculto de 2560 y 6.616.618.314 parámetros totales, con capacidades multimodales de imagen y audio.

La relevancia de esta ficha es acotada y conviene dejarla clara desde el principio: los pesos están construidos exclusivamente para Coyote, el motor de inferencia privado de la aplicación de escritorio Mimir. El propio autor advierte que llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama, LM Studio y cualquier otro motor fallarán al cargarlos o producirán salidas incorrectas. Además, Coyote solo funciona en tarjetas NVIDIA de la serie RTX 50, lo que restringe el despliegue a hardware muy concreto.

Por tanto, esta publicación no es una alternativa generalista al modelo original de Google, sino un artefacto de distribución para un ecosistema cerrado. Quien necesite Gemma 4 E4B en otros entornos debe acudir a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer con 42 capas de decodificador, hidden size 2560, embeddings por capa |
| Parametros totales | 6.616.618.314 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16k en la configuración medida por el autor (`--ctx 16384`); el máximo del modelo base no se detalla |
| Tipos de cuantizacion | NVFP4 con GPTQ calibrado (FP4 E2M1, escala FP8 E4M3 por grupo de 16 valores, escala global FP32 por tensor); embeddings, normas, `layer_scalar`, codificadores de visión y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 10,67 GB; repo total 10,70 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original de Google DeepMind: un transformer de 42 capas con tamaño oculto 2560 y embeddings por capa (`embed_tokens_per_layer`, `per_layer_model_projection`, `per_layer_projection_norm`), además de codificadores de visión y audio que permiten entrada multimodal. El modelo base es la variante instruction-tuned (`-it`) de Gemma 4 E4B, por lo que incorpora el ajuste por instrucciones de Google; los detalles concretos sobre volumen de tokens de preentrenamiento, composición del dataset y si hubo RLHF o DPO no se recogen en la información disponible y deben consultarse en la model card original de Google.

La única modificación respecto al original es la cuantización. Las capas lineales del decodificador y la cabeza de salida (`lm_head`) se han convertido a NVFP4 mediante GPTQ calibrado con búsqueda de escala 4 y sin rotación. Cada valor FP4 (E2M1) se empaqueta dos por byte, con una escala FP8 (E4M3) por grupo de 16 valores y una escala global FP32 por tensor. Se mantienen en BF16 los embeddings de tokens, las normas, `q_norm`/`k_norm`, `layer_scalar`, los embeddings por capa y todos los codificadores multimodales. Los ajustes exactos figuran en `hf_quant_config.json` con `producer: coyote 0.1.0`.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base instruction-tuned.
- Entrada de imágenes: el catálogo de Mimir marca la visión como soportada y el codificador visual se conserva en BF16.
- Entrada de audio: igualmente marcada como soportada, con el codificador de audio preservado en BF16.
- Razonamiento y matemáticas: capacidades propias de Gemma 4 E4B-it, aunque no se documentan métricas para esta build cuantizada.
- Generación de código: no se detalla explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no se especifican los idiomas cubiertos.
- Modo thinking: no se menciona en la model card de esta build.

## Casos de uso

- Asistente de escritorio integrado en Mimir: es el caso de uso previsto por el autor. El modelo se descarga desde el catálogo de Mimir y se ejecuta con Coyote en una RTX 50, ofreciendo conversación multimodal (texto, imagen y audio) dentro de la aplicación Ravens sin configuración adicional por parte del usuario.
- Análisis de capturas de pantalla o documentos escaneados en local: gracias al codificador visual en BF16, el modelo puede describir o razonar sobre imágenes sin enviar datos a la nube, algo relevante para flujos con requisitos de privacidad.
- Transcripción y comprensión de audio en el escritorio: el codificador de audio permite procesar entradas de voz en la misma máquina, útil para dictado o resumen de reuniones siempre que se opere dentro de Mimir.
- Prototipado de asistentes personales en hardware de consumo de gama alta: con unos 13,2 GiB de VRAM a 16k de contexto en una RTX 5090 de 32 GiB, cabe holgadamente y deja margen para el resto del sistema.
- Evaluación comparativa de cuantización NVFP4 frente a BF16: el artefacto sirve para medir la degradación introducida por el formato de 4 bits en tareas concretas, tal como recomienda el propio autor.
- Distribución de modelos cuantizados en entornos controlados: si una organización ya utiliza Mimir y Coyote como stack estándar, este repo simplifica el despliegue al evitar conversiones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay cifras para esta build y que, al ser NVFP4 un formato con pérdida, deben medirse las diferencias frente al original en la tarea concreta antes de confiar en él.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,2 GiB con Coyote a 16k de contexto y pool de caché de prefijos activado; unos 11,2 GiB con el pool desactivado. Son cifras medidas por el autor con Coyote 1.6.0 en una RTX 5090 de 32 GiB.
- GPU recomendadas: exclusivamente tarjetas NVIDIA de la serie RTX 50 (por ejemplo, RTX 5090). Coyote solo funciona en esa generación.
- GPU de consumo: sí, pero limitado a la serie RTX 50; no hay soporte para generaciones anteriores ni para GPUs de centro de datos según la información disponible.
- Opciones de despliegue: únicamente Coyote dentro de la aplicación Mimir. No hay soporte para vLLM, llama.cpp, Ollama, TGI, SGLang, Transformers ni LM Studio.
- Latencia y throughput: no disponibles. El contexto mayor incrementa el consumo de memoria y una tarjeta con menos memoria libre recibe un pool más pequeño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motores compatibles |
|---|---|---|---|---|---|
| Gemma-4-E4B-Coyote | 6,62 B | 16k (medido) | NVFP4 GPTQ, safetensors | Apache 2.0 | Solo Coyote (RTX 50) |
| google/gemma-4-E4B-it | 6,62 B | no disponible en esta ficha | BF16, safetensors | Apache 2.0 | Transformers, vLLM, TGI, etc. |
| Otras cuantizaciones de Gemma 4 E4B (GGUF, AWQ, GPTQ estándar) | 6,62 B | según build | GGUF, safetensors | Apache 2.0 | llama.cpp, Ollama, vLLM, LM Studio |

La comparación relevante no es de calidad, sino de portabilidad: frente al original de Google o a cuantizaciones estándar, esta build pierde compatibilidad con prácticamente todos los motores del ecosistema a cambio de un formato optimizado para un runtime propietario.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en Coyote. Cualquier otro motor fallará o producirá salidas incorrectas, según el propio autor.
- Hardware limitado: requiere una GPU NVIDIA RTX 50; no hay soporte para A100, H100, RTX 40 ni GPUs AMD.
- Pérdida de precisión: NVFP4 es un formato de 4 bits con pérdida; se esperan diferencias respecto al modelo original y no hay benchmarks publicados que las cuantifiquen.
- Idiomas no documentados: no se especifica la cobertura lingüística de esta build.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones específicas para esta cuantización.
- Sesgos: no se documentan sesgos conocidos en la información disponible; deben consultarse las limitaciones declaradas en la model card original de Google.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor remite a los términos de uso y limitaciones de la model card original de Gemma 4, que conviene revisar.
- Dependencia de un ecosistema cerrado: la aplicación Mimir y el motor Coyote son privados, lo que limita la auditabilidad y la reproducibilidad del despliegue.
- Sin soporte del autor para otros entornos: no se ofrece asistencia fuera de Mimir.

## Enlaces

- Hugging Face: https://huggingface.co/jmbell88/Gemma-4-E4B-Coyote
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
