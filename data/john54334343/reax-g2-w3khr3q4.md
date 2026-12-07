# john54334343/reax-g2-w3khr3q4

## Resumen

Reax G2 (identificador `reax-g2-w3khr3q4`) es un modelo de lenguaje publicado en Hugging Face por el usuario `john54334343` bajo licencia Apache 2.0 y acceso restringido. Los metadatos de safetensors indican 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones), lo que lo sitúa en la franja de modelos de talla media-grande, y el repositorio ocupa 62,6 GB. La etiqueta `gemma4` sugiere una arquitectura derivada o compatible con la familia Gemma, aunque no se ha publicado documentación técnica que lo confirme.

El modelo se distribuye exclusivamente en formato safetensors y no cuenta con pipeline declarado, idiomas especificados ni model card pública más allá de los metadatos. Fue creado el 7 de diciembre de 2026 y actualizado el mismo día, sin descargas ni interacciones registradas en el momento de redactar esta ficha.

Su relevancia actual es limitada por la ausencia de documentación, benchmarks y comunidad: se trata de un checkpoint sin validación externa, con acceso gated, que debe evaluarse con cautela antes de cualquier uso en producción. La ficha siguiente recoge únicamente lo que puede inferirse de los metadatos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere familia Gemma, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline declarado | no disponible |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras). La única pista disponible es la etiqueta `gemma4` en los metadatos, que podría indicar una arquitectura basada en la familia Gemma de Google, pero no hay confirmación oficial ni detalles sobre si se trata de un fine-tuning, una destilación o un entrenamiento desde cero.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión bf16/fp16 para ~31,3 B de parámetros, lo que sugiere que no se han subido versiones cuantizadas.

## Capacidades

- Generación de texto: capacidad esperable por el tamaño, pero no verificada empíricamente.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no documentado.

No se dispone de información suficiente para confirmar ninguna capacidad concreta más allá de la generación de texto implícita en un modelo de lenguaje de este tamaño.

## Casos de uso

Dado que no hay documentación ni evaluación publicada, los casos de uso siguientes son hipotéticos y requieren validación previa por parte del equipo que adopte el modelo:

- Experimentación e investigación: serviría como checkpoint base para estudiar el comportamiento de un modelo de ~31 B bajo licencia Apache 2.0, siempre que el acceso gated sea concedido y se realice una evaluación propia.
- Fine-tuning supervisado: al publicarse en safetensors y con licencia permisiva, podría emplearse como base para ajuste fino en dominios concretos, previa verificación de la arquitectura real.
- Generación de texto en entornos controlados: uso interno para tareas de redacción o resumen, con revisión humana obligatoria dada la falta de benchmarks.
- Prototipado de pipelines de inferencia: útil para probar despliegues con vLLM o TGI a gran escala y medir throughput real, ya que no hay cifras publicadas.
- Evaluación comparativa interna: puede incluirse en suites de evaluación propias frente a modelos de tamaño similar para calibrar su calidad real.
- Docencia y formación: como ejemplo de checkpoint sin model card para enseñar prácticas de evaluación y auditoría de modelos abiertos.

No se recomienda su uso en producción sin una evaluación exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-65 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: ~32 GB (no se han publicado pesos cuantizados, habría que generarlos).
- VRAM estimada en cuantización de 4 bits: ~16-18 GB (cuantización no oficial, a generar por el usuario).
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU de 24-48 GB con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; en 4 bits podría intentarse, pero sin garantías al no existir GGUF oficial.
- Opciones de despliegue: vLLM, TGI o transformers con aceleración por hardware; llama.cpp/Ollama requerirían convertir los pesos a GGUF, paso no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reax G2 (este) | ~31,3 B | no disponible | Apache 2.0 | Gated en HF | Sin benchmarks ni model card |
| Gemma 2 27B | 27 B | 8K | Gemma license | Abierto en HF | Benchmarks públicos, ecosistema amplio |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 | Abierto en HF | Benchmarks públicos, buen soporte multilingüe |
| Mistral Small 24B | 24 B | 32K | Apache 2.0 | Abierto en HF | Benchmarks públicos, orientado a instrucciones |

La comparación se ofrece como referencia de categoría; no hay datos de rendimiento del modelo Reax G2 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación.
- Riesgo elevado de alucinación y comportamientos no documentados al no existir evaluación publicada.
- Idiomas soportados desconocidos; no puede garantizarse un rendimiento correcto en castellano ni en otros idiomas.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con ventanas largas.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que añade fricción para su adopción.
- Licencia Apache 2.0 declarada, pero al no haber documentación sobre el origen de los datos de entrenamiento no puede descartarse un riesgo de compliance si el checkpoint derivase de materiales con restricciones.
- Sin descargas ni likes registrados: no hay evidencia de uso comunitario ni de validación por terceros.
- No se han publicado pesos cuantizados; cualquier despliegue en hardware de consumo requiere conversión manual.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio antes de su adopción.

## Enlaces

- Hugging Face: https://huggingface.co/john54334343/reax-g2-w3khr3q4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
