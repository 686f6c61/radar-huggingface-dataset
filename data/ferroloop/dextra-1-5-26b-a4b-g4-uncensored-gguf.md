# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-GGUF

## Resumen

Dextra-1.5-26B-A4B-G4-Uncensored-GGUF es la versión cuantizada en formato GGUF de Dextra-1.5-26B-A4B-G4-Uncensored, un modelo multimodal de tipo image-text-to-text publicado por FerroLoop. La nomenclatura del identificador sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y del orden de 4.000 millones activos por token, derivada de la familia Gemma 4 según las etiquetas del repositorio. Los metadatos del Hub registran 25.233.142.046 parámetros de pesos completos.

El modelo está orientado a tareas de agente gráfico y uso de computadora (etiquetas `gui-agent` y `computer-use`), con procesamiento de imagen y texto, y se distribuye sin las restricciones de contenido habituales (etiqueta `uncensored`). La cuantización GGUF con `imatrix` lo hace compatible con llama.cpp, lo que permite ejecutarlo en entornos locales y en GPU de consumo.

Su relevancia radica en combinar una arquitectura MoE de tamaño medio-alto con visión pura, orientación a agentes de interfaz gráfica y una licencia Apache 2.0 permisiva, en un momento en que los flujos de automatización de escritorio necesitan modelos capaces de interpretar pantallas y ejecutar acciones. No obstante, el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y el acceso está restringido (gated), por lo que existe poca evidencia pública de su comportamiento real.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según la nomenclatura A4B; derivada de Gemma 4 según las etiquetas |
| Parámetros totales | 25.233.142.046 (metadatos del Hub); ~26B nominales |
| Parámetros activos | No disponible (la nomenclatura A4B sugiere ~4B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF cuantizado; el sufijo G4 sugiere cuantización de 4 bits, generada con imatrix; no se detallan otros niveles en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de mezcla de expertos multimodal con entrenamiento de ajuste por cuantización (base_model quantized), pero no se documentan en la ficha los detalles del entrenamiento original: ni el número de tokens, ni la composición del corpus, ni si se aplicaron fases de RLHF o DPO. Las etiquetas del repositorio apuntan a una base derivada de Gemma 4 con capacidades de visión ("pure-vision"), procesamiento conversacional de imagen y texto, y uso orientado a agentes de interfaz gráfica.

La cuantización se ha realizado con calibración imatrix (importance matrix), técnica de llama.cpp que pondera los pesos durante la compresión según su impacto en la salida. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos hibridos.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text.
- Comprensión de imágenes (vision) como entrada combinada con texto.
- Orientación a agente gráfico y automatización de escritorio (`gui-agent`, `computer-use`).
- Modo "uncensored": el autor lo distribuye sin filtros de contenido editorial.
- Soporte de cuantización GGUF para ejecución local en llama.cpp.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`) para despliegue como API.
- No hay información sobre soporte de tool calling, agentes multi-paso, thinking mode, audio o capacidades multilingües específicas.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede interpretar capturas de pantalla e identificar controles de interfaz para ejecutar acciones guiadas, aprovechando su orientación a `computer-use` y `gui-agent`.
- Agentes de navegador para flujos repetitivos: combinando visión y texto, puede analizar la página renderizada y decidir el siguiente clic o campo a rellenar en procesos como altas o extracciones.
- Asistentes técnicos en local sin conexión: la cuantización GGUF con imatrix permite ejecutar el modelo en un equipo propio con llama.cpp, evitando dependencias de nube en entornos con datos sensibles.
- Revisión de capturas y análisis visual: procesar imágenes de informes, gráficos o diagramas y producir descripciones o resúmenes conversacionales.
- Prototipos de flujos de QA visual: validar interfaces a partir de capturas y generar informes sobre elementos detectados o estados de pantalla.
- Pruebas de investigación sobre modelos sin censura editorial: para equipos que quieran estudiar comportamiento de modelos no alineados con filtros en tareas de análisis lingüístico o de seguridad.
- Despliegue ligero por API compatible: la etiqueta `endpoints_compatible` permite integrarlo detrás de un servidor tipo OpenAI o llama.cpp-server para experimentación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas; con cuantización de 4 bits y ~25,2.000 millones de parámetros totales, el peso comprimido debería rondar los 14-16 GB, aunque no se confirma en la ficha. Además, un MoE con parámetros activos bajos reduce el coste de cómputo por token.
- GPU recomendadas: no disponible; por volumen de pesos, encajaría en GPU con 16-24 GB de VRAM (RTX 4090, A5000) en cuantización de 4 bits, y en H100/A100 para mayor margen de contexto u otras cuantizaciones.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y GPUs equivalentes con cuantización de 4 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (principal, dado el formato GGUF), y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1.5-26B-A4B-G4-Uncensored-GGUF | ~25,2B totales (MoE, ~4B activos según nomenclatura) | No disponible | Sí (image-text-to-text) | Apache 2.0 | Gated en Hugging Face, 0 descargas |
| Gemma 4 (familia base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas MoE de tamaño similar (p. ej. Mistral Small o Qwen MoE) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable: el repositorio no publica benchmarks ni especificaciones de contexto, y el modelo base de Gemma 4 no se detalla en la información recibida.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al carecer de documentación sobre el entrenamiento, no se puede evaluar el origen de los datos ni posibles sesgos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación pública, no hay evidencia sobre su fiabilidad en tareas sensibles.
- Etiqueta `uncensored`: el modelo se distribuye sin filtros editoriales, lo que implica mayor riesgo de generar contenido inapropiado o inexacto en entornos productivos; conviene aplicar moderación externa.
- Contexto e idiomas: no disponible; no se especifica la longitud de ventana ni los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) en Hugging Face, requiriendo aceptar condiciones.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia de uso ni validación comunitaria; se recomienda precaución antes de producción.
- Datos de entrenamiento, contexto y arquitectura detallada no documentados: la ficha depende de inferencias a partir de la nomenclatura y las etiquetas, no de una model card completa.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
