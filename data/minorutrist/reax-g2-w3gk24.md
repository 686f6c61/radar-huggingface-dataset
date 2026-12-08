# minorutrist/reax-g2-w3gk24

## Resumen

Reax-g2-w3gk24 es un modelo de lenguaje publicado por el usuario minorutrist en Hugging Face bajo una licencia Apache 2.0, con acceso restringido (gated). Se distribuye en formato safetensors y cuenta con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande. El repositorio ocupa 62,6 GB, un tamaño coherente con pesos en precisión de 16 bits para ese número de parámetros.

La etiqueta `gemma4` en el repositorio sugiere que el modelo deriva de la familia Gemma 4 de Google, aunque no se dispone de confirmación oficial por parte del autor ni de documentación que lo acredite. La etiqueta `reax` podría indicar un proceso de ajuste fino o una variante específica, pero no hay información pública que lo verifique. El modelo fue creado el 8 de diciembre de 2026 y no registra descargas ni interacciones en el momento de redactar esta ficha.

La relevancia de este modelo es limitada por la ausencia de documentación técnica, model card sustantiva y resultados de evaluación. Se trata de un artefacto de pesos sin pipeline declarado ni idiomas especificados, por lo que cualquier evaluación de sus capacidades requeriría descargar los pesos y realizar pruebas propias. Su interés principal radica en explorar la arquitectura subyacente (presumiblemente Gemma 4) y en la posibilidad de que sea un ajuste comunitario, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la etiqueta `gemma4` sugiere derivación de Gemma 4, sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La etiqueta `gemma4` apunta a que podría tratarse de una variante o ajuste de la familia Gemma 4 de Google, que emplea transformers decoder-only con atención multi-cabeza y mecanismos de atención local/global, pero no hay confirmación en la información disponible. Tampoco se especifica si el modelo es denso o mezcla de expertos (MoE); el número de parámetros totales (31,3 mil millones) es compatible con un modelo denso de tamaño medio-grande.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado. La etiqueta `reax` no viene acompañada de documentación que explique su significado. No se conocen innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) asociadas a esta publicación.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se especifican capacidades multilingües ni idiomas concretos.
- No se indica la existencia de modo de razonamiento (thinking), visión, audio ni otras modalidades.
- La única información funcional es que se trata de un modelo de lenguaje con pesos safetensors, presumiblemente para generación de texto, pero sin pipeline declarado.

## Casos de uso

- Evaluación comparativa de arquitecturas: el modelo puede emplearse en experimentos controlados para comparar el rendimiento de la supuesta base Gemma 4 frente a otras variantes, siempre que se validen sus capacidades con pruebas propias.
- Investigación sobre ajustes comunitarios: útil para estudiar cómo se comportan los pesos derivados de un modelo base cuando se publican sin model card, analizando diferencias de perplejidad o coherencia.
- Generación de texto experimental: en entornos de laboratorio, se podría usar para tareas de continuación de texto y análisis de calidad, pero sin garantías de producción.
- Aprendizaje y docencia: sirve como ejemplo de repositorio gated con licencia permisiva para ilustrar flujos de acceso y descarga de pesos en Hugging Face.
- Base para cuantización propia: al disponer de pesos safetensors, un equipo podría generar cuantizaciones GGUF o AWQ para experimentar con despliegue en hardware limitado, asumiendo el coste de validación.
- Pruebas de integración con frameworks: se puede utilizar para verificar la compatibilidad de pipelines de inferencia (transformers, vLLM) con modelos de ~31B parámetros y licencia Apache 2.0.
- Fine-tuning posterior: dado que la licencia Apache 2.0 lo permite, podría servir como punto de partida para ajustes específicos, aunque la falta de documentación sobre el entrenamiento original añade riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits (si se genera): alrededor de 32 GB, lo que permitiría su uso en una A100 de 40 GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits (si se genera): alrededor de 16-18 GB, viable en una RTX 4090 de 24 GB con contexto limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16; A100 40 GB o 2× RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Cabe en GPU de consumo solo mediante cuantización agresiva (4 bits) y con contexto reducido; no es viable en FP16 en GPUs de 24 GB.
- Opciones de despliegue: no hay artefactos GGUF ni integraciones publicadas; sería necesario generar cuantizaciones propias para llama.cpp u Ollama. Para vLLM o TGI se requeriría confirmar compatibilidad con la arquitectura subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-g2-w3gk24 | 31,3 B | No disponible | Apache 2.0 | Gated en HF | Sin documentación ni benchmarks |
| Gemma 2 27B (Google) | 27 B | 8K | Gemma license | Público en HF | Modelo base documentado con benchmarks |
| Mistral Small 24B | 24 B | 32K | Apache 2.0 | Público en HF | Amplia documentación y ecosistema |
| Qwen 2.5 32B | 32,5 B | 128K | Apache 2.0 | Público en HF | Benchmarks publicados y soporte multi-idioma |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo reax, por lo que la elección frente a alternativas consolidadas carece de base empírica.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay información sobre entrenamiento, datos, sesgos o evaluación, lo que impide valorar su calidad.
- Riesgo elevado de alucinación y comportamientos no documentados al no conocerse el proceso de alineación.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- La longitud de contexto es desconocida, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede retrasar la descarga y añade una barrera operativa.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentación sobre el origen de los datos de entrenamiento podría plantear riesgos legales no evaluados.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- No se garantiza compatibilidad con frameworks estándar sin pruebas previas; la arquitectura exacta no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/minorutrist/reax-g2-w3gk24
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
