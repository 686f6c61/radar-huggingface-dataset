# astu-coe-ece-0045-2025/Oro_LLM_46M_base

## Resumen

Oro_LLM_46M_base es un modelo de lenguaje de tipo Llama publicado por el usuario astu-coe-ece-0045-2025 en Hugging Face bajo licencia Apache 2.0. Con 45.953.536 parámetros (aproximadamente 46 millones), se trata de un modelo de escala muy reducida, orientado probablemente a experimentación, prototipado o entrenamiento desde cero en entornos con recursos limitados. El repositorio ocupa 0,2 GB y los pesos están en formato safetensors.

La model card publicada es mínima: únicamente declara la licencia Apache 2.0, sin información sobre arquitectura detallada, datos de entrenamiento, idiomas o capacidades. El nombre del repositorio incluye el sufijo "_base", lo que sugiere que se trata de un modelo preentrenado sin ajuste fino posterior (no instruct). No hay evidencia de benchmarks, demos ni documentación técnica adicional en la información disponible.

Su relevancia actual es limitada fuera de contextos académicos o de investigación sobre modelos pequeños: con 46 millones de parámetros y sin documentación de entrenamiento, no compite con modelos de producción, pero puede servir como punto de partida para experimentos de arquitectura, cuantización o despliegue en dispositivos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (según tag del Hub; detalles no disponibles) |
| Parametros totales | 45.953.536 (~46M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag del Hub indica arquitectura Llama, lo que apunta a un transformer decoder-only con atención causal, probablemente con normalización RMSNorm y activación SwiGLU, aunque la model card no confirma estos detalles. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni vocabulario.

No hay datos sobre el corpus de entrenamiento, número de tokens procesados, composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El sufijo "_base" del nombre sugiere que no ha recibido ajuste instruccional. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades

- Generación de texto autoregresiva básica, asumiendo el funcionamiento estándar de un modelo Llama; no hay documentación que confirme capacidades específicas.
- Razonamiento, código y matemáticas: no disponible; con 46M de parámetros y sin datos de entrenamiento, el rendimiento esperable en estas tareas es muy limitado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Experimentación académica con modelos pequeños: el tamaño de 46M parámetros permite entrenar, ajustar o evaluar el modelo en una única GPU de consumo, útil para estudiar dinámicas de entrenamiento o comparar arquitecturas tipo Llama a escala reducida.
- Prototipado de pipelines de inferencia: sirve para validar integraciones con librerías como transformers, vLLM o llama.cpp antes de escalar a modelos mayores, gracias a su reducido tamaño de repositorio (0,2 GB).
- Despliegue en dispositivos con recursos muy limitados: con cuantización a 4 bits el modelo ocuparía del orden de decenas de megabytes, lo que permitiría ejecutarlo en microcontroladores avanzados o móviles, siempre que se valide su calidad.
- Investigación sobre cuantización y compresión: al ser un modelo pequeño y con pesos safetensors, es un candidato cómodo para estudiar técnicas de cuantización, poda o destilación sin requerir infraestructura grande.
- Base para ajuste fino educativo: el sufijo "_base" y la licencia Apache 2.0 lo hacen adecuado como punto de partida para ejercicios de fine-tuning supervisado en cursos o talleres.
- Evaluación de sesgos y seguridad en modelos pequeños: permite estudiar cómo se comportan modelos de baja escala en tareas de generación libre, aunque sin documentación de entrenamiento las conclusiones serían limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 184 MB para los pesos (46M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 92 MB para los pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 46 MB; en 4 bits, aproximadamente 23 MB.
- GPU recomendadas: cualquier GPU moderna es sobrada; cabe en GTX 1050, RTX 3060, RTX 4090, A100 o H100 sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo e incluso en dispositivos integrados.
- Opciones de despliegue: transformers (formato safetensors nativo); para llama.cpp, Ollama o vLLM sería necesario convertir los pesos a GGUF o al formato esperado, ya que no se publican versiones cuantizadas.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 46M parámetros, la latencia sería muy baja en cualquier hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oro_LLM_46M_base | ~46M | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8K (según documentación pública del modelo) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0.5B | 32K (según documentación pública del modelo) | Apache 2.0 | Hugging Face |

Oro_LLM_46M_base es aproximadamente tres veces menor que SmolLM2-135M y diez veces menor que Qwen2.5-0.5B. Los modelos comparables de la misma categoría (modelos pequeños con licencia permisiva) cuentan con documentación detallada de entrenamiento y benchmarks publicados, mientras que Oro_LLM_46M_base carece de ambos. No hay datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sin model card técnica: no hay información sobre datos de entrenamiento, lo que impide evaluar sesgos, contaminación de benchmarks o calidad esperada.
- Riesgo de alucinación: con 46M de parámetros y sin ajuste instruccional documentado, la generación coherente y factual es muy limitada.
- Idiomas: no se especifican idiomas soportados; el vocabulario y la cobertura lingüística son desconocidos.
- Contexto: longitud de contexto no documentada; no se debe asumir una ventana estándar de 2K o 4K sin verificación.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al no haber documentación de entrenamiento no se puede garantizar el cumplimiento de derechos de autor sobre los datos de origen.
- Uso en producción: no recomendado sin evaluación previa; el modelo no tiene benchmarks, demos ni documentación que respalden su calidad.
- Repositorio con muy baja actividad (2 descargas, 0 likes en el momento de la consulta): no hay comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/astu-coe-ece-0045-2025/Oro_LLM_46M_base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
