# JojO043456/azoo-s03-GGUF

## Resumen

azoo-s03 es un modelo de generación de código publicado por SynergieLoc en formato GGUF cuantizado Q4_K_M. No se trata de un entrenamiento desde cero, sino de la fusión de un adaptador LoRA propietario de SynergieLoc (rango 64, alpha 128, aplicado sobre todas las proyecciones lineales) con el modelo base Qwen2.5-Coder-7B-Instruct de Alibaba Cloud, seguido de conversión a GGUF y cuantización Q4_K_M. El resultado es un único fichero de 4.683.074.208 bytes (4,68 GB) con 7.615.616.512 parámetros en el modelo base.

El modelo se distribuye bajo una licencia propia denominada `synergieloc-azoo-s03-evaluation`, orientada explícitamente a evaluación técnica local no comercial. Esto lo diferencia de su base Qwen, que es Apache 2.0: el adaptador añade restricciones sobre redistribución de los pesos fusionados y sobre explotación en servicios alojados competidores. La model card indica que no se han publicado benchmarks independientes ni evaluaciones de seguridad reproducidas para esta versión fusionada y cuantizada.

Es relevante para desarrolladores que quieran evaluar el efecto de un ajuste fino LoRA sobre un modelo de código de 7B en entornos con recursos limitados, ya que el formato GGUF Q4_K_M permite ejecución local en hardware de consumo mediante Ollama o llama.cpp, aunque con las reservas de licencia mencionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | en, fr |
| Licencia | synergieloc-azoo-s03-evaluation (LicenseRef-S en metadatos GGUF); base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (fichero `azoo-s03-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros. Sobre esa base se aplicó un adaptador LoRA de rango 64 y alpha 128 sobre todas las proyecciones lineales, entrenado durante 678 pasos a lo largo de dos épocas según las notas de entrenamiento recogidas en la model card. Posteriormente, el adaptador se fusionó con los pesos del modelo base, se convirtió a GGUF y se cuantizó a Q4_K_M.

No se detalla en la información disponible la composición del dataset de entrenamiento del adaptador, el número de tokens utilizados, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del ajuste LoRA y la cadena de fusión y cuantización. El SHA-256 del fichero publicado es `af5a075d2cb8832b2e70305512dd81d35d377dfd9c4c3ce6315804f83c7ed764`.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-7B-Instruct, orientadas a generación y completado de código.
- Conversación multi-turno: el tag `conversational` y la base Instruct indican soporte de diálogo.
- Idiomas: inglés y francés declarados explícitamente en los metadatos.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con APIs compatibles con el formato de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada para esta versión fusionada.
- Modo thinking, visión o audio: no disponible.
- Capacidades de agente multi-paso: no verificadas de forma independiente; la model card remite a la web de myide como agente IA, pero no se documenta el comportamiento del modelo en ese contexto.

## Casos de uso

- Evaluación local de ajustes LoRA: el modelo permite comprobar en una máquina de desarrollo cómo afecta el adaptador de SynergieLoc al comportamiento del Qwen base, comparando salidas antes y después de la fusión.
- Asistencia de código en IDE local: integrable mediante Ollama o llama.cpp para autocompletado y generación de fragmentos en un entorno sin conexión, con revisión humana obligatoria del código generado.
- Prototipado de pipelines de generación de código en francés e inglés: útil para equipos que trabajen en esos dos idiomas y quieran validar la calidad del ajuste antes de comprometerse con una licencia comercial.
- Pruebas de cuantización: sirve como caso práctico para medir la degradación de calidad entre el modelo base en precisión completa y su versión Q4_K_M en tareas de código.
- Reproducción de experimentos: el SHA-256 publicado y la descripción de la cadena LoRA-fusión-GGUF permiten reproducir la evaluación en distintos equipos.
- Formación y docencia: adecuado para demostrar el flujo completo de ajuste fino con LoRA y despliegue local con Ollama en cursos técnicos, dado su tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe ningún benchmark público independiente ni evaluación de seguridad reproducida de forma independiente para esta versión fusionada y cuantizada.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q4_K_M ocupa 4,68 GB; la VRAM necesaria para inferencia será algo superior por el contexto y los buffers de ejecución.
- La model card advierte que el tamaño del fichero no garantiza por sí solo una ejecución completamente en VRAM en una GPU de 8 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs de consumo con 8 GB o más son candidatas, pero sin confirmación del autor.
- Despliegue: Ollama (con `Modelfile` apuntando al GGUF), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; la model card indica que dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| azoo-s03 (este) | 7.615.616.512 | no disponible | synergieloc-azoo-s03-evaluation (no comercial para estos pesos) | GGUF Q4_K_M | Fusion LoRA sobre Qwen2.5-Coder-7B-Instruct |
| Qwen2.5-Coder-7B-Instruct | 7.615.616.512 | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Modelo base, sin restricciones adicionales |
| Alternativas de 7B para código | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación directa con otras alternativas de la misma categoría no puede completarse con datos verificados a partir de la información disponible; únicamente se puede contrastar con su modelo base, del que hereda arquitectura y tamaño pero no las restricciones de licencia del adaptador.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos fusionados se publican solo para evaluación técnica local no comercial; la redistribución y los servicios alojados competidores requieren una licencia separada de SynergieLoc.
- Ausencia de benchmarks: no hay evaluaciones independientes de calidad ni de seguridad, por lo que el rendimiento real en tareas concretas debe validarse.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card recomienda revisar el código generado y las respuestas con consecuencias prácticas.
- Idiomas limitados: solo inglés y francés declarados; el rendimiento en castellano no está verificado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar casos de uso con ventanas largas.
- Cuantización Q4_K_M: puede introducir degradación respecto al modelo en precisión completa, no cuantificada en la documentación.
- Atribución: los pesos derivan de Qwen (Alibaba Cloud, Apache 2.0); deben conservarse `LICENSE-Qwen` y `NOTICE` al usar o redistribuir según los términos aplicables.
- Sin afiliación: SynergieLoc declara no estar afiliada a Alibaba Cloud.

## Enlaces

- Hugging Face: https://huggingface.co/JojO043456/azoo-s03-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- SynergieLoc: https://synergieloc.fr
- myide (agente IA): https://myide.tech
