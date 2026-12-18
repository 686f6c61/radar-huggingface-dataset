# Bossman42069/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
`Bossman42069/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantización GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del propio identificador. El modelo deriva de la cuantización publicada por Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), que a su vez parte del Qwen4-35B-A3B original de Alibaba, y ha sido modificado mediante técnicas de "abliteration" y "tensor-transplant" para eliminar los mecanismos de rechazo y moderación del modelo base.

La relevancia de esta ficha radica en que documenta una variante de terceros, no oficial y sin verificar, orientada a red-teaming, investigación de seguridad y despliegue local sin filtros de contenido. El repositorio ocupa 272,4 GB y contiene múltiples niveles de cuantización dinámica (UD-GGUF), además de una LoRA P3 según la model card. La licencia declarada es Apache-2.0, heredada del modelo base, y los idiomas soportados son inglés y chino. No consta información sobre la longitud de contexto real, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 35B (según el identificador; recuento sin verificar) |
| Parametros activos | 3B (según el identificador; recuento sin verificar) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinámico (UD-GGUF), 9 niveles según la model card |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, orientado a `llama-cpp`) |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Tamaño del repositorio | 272,4 GB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de 3B. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base incorpora capacidad de entrada de imagen junto con texto, aunque la model card no detalla el codificador visual ni la resolución de entrada.

El proceso de entrenamiento original no está documentado en la información proporcionada: no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La variante aquí descrita añade una modificación de "abliteration" (eliminación direccional de los mecanismos de rechazo en los pesos) y un "tensor-transplant" (trasplante de tensores), además de una LoRA P3 mencionada en la model card. No hay información sobre decodificación especulativa, atención lineal ni otras innovaciones técnicas.

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y modo de pensamiento (la model card menciona "reasoning" y etiquetas think).
- Capacidad de entrada de imagen junto con texto (pipeline `image-text-to-text`).
- Soporte de contexto largo (mencionado en la model card, sin cifra concreta).
- Comportamiento "uncensored": el abliteration elimina los rechazos, lo que permite generar contenido que el modelo base rechazaría.
- Orientado a red-teaming y evaluación de seguridad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Red-teaming y evaluación de seguridad: el modelo sirve para generar prompts adversariales y respuestas sin filtros que permitan auditar la robustez de otros sistemas de moderación, gracias a su comportamiento "abliterated".
- Investigación sobre alineación y mecanismos de rechazo: al comparar las respuestas de esta variante con las del modelo base se pueden estudiar qué direcciones del espacio de activaciones codifican la negativa a responder.
- Despliegue local en hardware de consumo: al ser GGUF con 9 niveles de cuantización, puede ejecutarse con `llama.cpp` u Ollama en equipos con GPU de gama alta o incluso CPU, con un coste por token reducido gracias a los 3B parámetros activos.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o diálogos que el modelo base filtraría, en entornos controlados y con revisión humana posterior.
- Procesamiento de documentos con imágenes en inglés y chino: el pipeline `image-text-to-text` permite extraer y razonar sobre texto contenido en imágenes, útil para digitalización de archivos bilingües.
- Experimentación con cuantización dinámica: los 9 niveles UD-GGUF permiten comparar calidad frente a tamaño de archivo en un mismo modelo MoE, útil para investigar el impacto de la cuantización en modelos de mezcla de expertos.
- Análisis de conversaciones multi-turno con contexto largo: la ventana extendida (sin cifra confirmada) facilita tareas de resumen y extracción sobre documentos extensos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con cifras verificadas. Como referencia orientativa basada en el tamaño del identificador (35B totales, 3B activos), una cuantización Q4 requeriría del orden de 18-20 GB de VRAM, y Q8 del orden de 35-40 GB; estas cifras son estimaciones y no proceden de la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamaño, las cuantizaciones bajas podrían caber en GPUs de 24 GB, pero no hay dato verificado.
- Opciones de despliegue: `llama.cpp` (librería declarada `gguf`), y por compatibilidad con GGUF, Ollama y otros motores basados en llama.cpp; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bossman42069/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | apache-2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base de la cuantización) | 35B / 3B (sin verificar) | no disponible | apache-2.0 | GGUF en HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (referenciado en la model card) | 35B / 3B (sin verificar) | no disponible | apache-2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- El abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin advertencia; no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación no cuantificado; no hay benchmarks que lo evalúen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las técnicas de abliteration pueden estar sujetas a las condiciones del modelo original de Qwen; conviene verificar los términos del modelo base antes de un uso comercial.
- El recuento de parámetros no está verificado y el repositorio ocupa 272,4 GB, lo que implica un almacenamiento considerable para descargar todos los niveles.
- No hay información sobre tool calling, agentes ni contexto real, lo que limita su uso en pipelines de producción que dependan de esas capacidades.
- Modelo de terceros sin verificación de calidad ni de integridad de los pesos; se recomienda auditar antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/Bossman42069/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base de la cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante referenciada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
