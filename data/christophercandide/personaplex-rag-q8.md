# ChristopherCandide/personaplex-rag-q8

## Resumen

PersonaPlex q8 (RAG build) es una exportación cuantizada a 8 bits del modelo de voz PersonaPlex, publicada por el usuario ChristopherCandide en Hugging Face. Según la model card, se trata de una build privada empleada por el bot de voz HIVE Planner, con pesos en formato safetensors dentro de la ruta `q8-export-2026-11-23/model.q8.safetensors` y un tamaño de repositorio de 8,7 GB. La model card indica que el modelo base está licenciado por NVIDIA bajo sus propios términos y que el autor de la subida afirma tener permiso para compartir esta versión cuantizada.

La información pública disponible es muy escasa: no se especifican arquitectura, número de parámetros, longitud de contexto, idiomas soportados ni resultados de benchmarks. La etiqueta `speech` y la descripción como "modelo de voz" sugieren un sistema orientado a procesamiento de habla (posiblemente reconocimiento o síntesis), pero no hay datos que permitan confirmar la tarea exacta, el pipeline ni las capacidades reales. El sufijo "RAG" en el nombre apunta a una integración con recuperación aumentada, aunque la model card no detalla cómo se implementa.

Por su relevancia práctica, esta ficha debe interpretarse como una referencia de disponibilidad más que como una evaluación técnica: el modelo es de descarga pública pero con licencia "other" y procedencia declarada como privada, lo que limita su uso en producción sin una revisión legal previa. Cualquier dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (8 bits) según el nombre y la model card |
| Idiomas soportados | no disponible |
| Licencia | other (modelo base licenciado por NVIDIA bajo sus propios términos) |
| Formato de pesos | safetensors (`q8-export-2026-11-23/model.q8.safetensors`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento. La model card únicamente identifica el artefacto como una exportación cuantizada a q8 del modelo de voz PersonaPlex, sin detallar si se trata de un transformer, un modelo híbrido o una arquitectura específica para habla. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada es la cuantización a 8 bits del checkpoint original, que reduce el espacio en disco y presumiblemente los requisitos de memoria en inferencia, aunque no se aportan métricas de degradación de calidad respecto al modelo base. El repositorio ocupa 8,7 GB, un dato coherente con una exportación q8 de un modelo de tamaño medio, pero insuficiente para inferir el número de parámetros con precisión.

## Capacidades

- Procesamiento de habla: la etiqueta `speech` y la descripción como "modelo de voz" indican capacidades relacionadas con audio, pero no se especifica si cubre reconocimiento automático del habla, síntesis, diarización u otra tarea.
- Integración con RAG: el sufijo "RAG build" sugiere un uso dentro de un pipeline de recuperación aumentada, aunque no se documenta el mecanismo.
- Uso en bot de voz: la model card menciona su empleo por el bot HIVE Planner, lo que implica algún tipo de interacción conversacional por voz.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Integración en asistentes de voz: el modelo podría emplearse como componente de un bot conversacional por voz similar al HIVE Planner, siempre que se validen previamente sus capacidades reales de reconocimiento y generación de habla.
- Prototipado de pipelines RAG con entrada de voz: dado el sufijo "RAG build", podría servir para experimentar con recuperación aumentada aplicada a consultas habladas, aunque la falta de documentación exige una evaluación empírica antes de usarlo.
- Investigación sobre cuantización q8 en modelos de habla: el artefacto permite comparar la calidad del checkpoint cuantizado frente al modelo base de NVIDIA, si se dispone de acceso a este último.
- Evaluación de licencias en proyectos internos: útil como caso de estudio para equipos que necesiten revisar la trazabilidad legal de pesos derivados de modelos con licencia "other".
- Pruebas de despliegue en entornos con memoria limitada: el formato q8 y el tamaño de 8,7 GB permiten experimentar con inferencia en hardware de gama media, sujeto a que la arquitectura subyacente lo permita.
- Reproducción de entornos de voz para demos: podría utilizarse en demostraciones internas del bot HIVE Planner o de sistemas similares, sin garantías de soporte ni mantenimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (8,7 GB) sugiere que los pesos q8 ocupan aproximadamente esa cifra, por lo que se necesitaría al menos esa cantidad de memoria más el espacio para activaciones y buffers, pero no se confirma.
- GPU recomendadas: no disponible. Sin conocer la arquitectura ni el número de parámetros, no es posible recomendar modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada. Un checkpoint de 8,7 GB podría caber en GPUs con 12-16 GB de VRAM si la arquitectura es compatible, pero es una estimación no verificada.
- Opciones de despliegue: no disponible. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros motores; el formato safetensors requiere un runtime compatible con la arquitectura del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base de NVIDIA con suficiente precisión ni ofrece datos de arquitectura, parámetros o rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other" con modelo base de NVIDIA: el uso comercial requiere revisar los términos del modelo original y confirmar la validez de la autorización declarada por el uploader.
- Procedencia privada: la model card indica que el repositorio es privado y que la exportación se usó en un bot concreto, lo que reduce la trazabilidad y el soporte.
- Falta de documentación técnica: no hay datos sobre arquitectura, parámetros, contexto ni idiomas, lo que impide evaluar su idoneidad para producción.
- Riesgo de alucinación y sesgos: no evaluable sin información sobre el entrenamiento y sin benchmarks publicados.
- Posible degradación por cuantización: la exportación q8 puede introducir pérdida de calidad respecto al modelo base, pero no se aportan métricas.
- Sin mantenimiento conocido: cero descargas y cero likes en el momento de la consulta, sin garantías de actualizaciones o corrección de errores.
- Restricciones de idioma: no se especifican los idiomas soportados, por lo que no se puede asumir cobertura del castellano.

## Enlaces

- Hugging Face: https://huggingface.co/ChristopherCandide/personaplex-rag-q8
- Repositorio de código y scripts: https://github.com/TheChrisHatfield/HIVE_CODE_PLANNER (rutas `code-improvements/personaplex-migrate/` y `scripts/personaplex_q8_*`)
