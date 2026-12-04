# Mulatram/FuckNous-27B-GGUF

## Resumen

FuckNous-27B-GGUF es la versión cuantizada en formato GGUF del modelo base FuckNous-27B, publicado por el usuario Mulatram en Hugging Face. Se trata de un modelo de lenguaje conversacional de aproximadamente 26.900 millones de parámetros (26,9B), derivado del checkpoint original en safetensors y empaquetado para inferencia eficiente en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles con GGUF. El repositorio ocupa 45,3 GB, lo que sugiere que incluye varias cuantizaciones del mismo modelo.

La información pública disponible es muy limitada: la model card solo declara la licencia Apache 2.0, el idioma inglés y el modelo base, sin detallar arquitectura, datos de entrenamiento, benchmarks ni capacidades específicas. El nombre del modelo no aporta información técnica verificable y el autor no ha publicado documentación adicional en el repositorio. Por tanto, esta ficha se limita a los datos objetivos extraídos del propio repositorio y de los metadatos de Hugging Face.

Su relevancia actual es acotada: se trata de un modelo de 27B en formato GGUF con licencia permisiva, lo que lo hace desplegable en hardware de consumo, pero la ausencia de documentación y de resultados publicados impide evaluar su calidad frente a alternativas establecidas. Los 594 descargos registrados indican un interés moderado, pero insuficiente para considerarlo un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, sin confirmar) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la model card) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Por el número de parámetros (26,9B) y el formato de publicación, se trata con alta probabilidad de un transformer denso decoder-only, pero el autor no confirma ni la arquitectura exacta ni si emplea técnicas como atención lineal, mezcla de expertos o capas híbridas. Tampoco se especifica la longitud de contexto nativa, un dato crítico para evaluar su idoneidad en tareas de contexto largo.

Respecto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. El repositorio base (Mulatram/FuckNous-27B) tampoco aporta metadatos adicionales en la información disponible. No hay evidencia de innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) ni de procesos de alineación documentados.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia estándar (etiqueta `endpoints_compatible`).
- Despliegue en llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, etc.).
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés declarado; no se confirman otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales en inglés: al estar en GGUF, se puede ejecutar en estaciones de trabajo con GPU de consumo para validar flujos de chat sin depender de APIs externas.
- Experimentación académica con modelos de 27B cuantizados: útil para estudiar el impacto de la cuantización en la calidad de generación, aunque sin benchmarks publicados la comparación debe hacerse empíricamente.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, lo que facilita su integración en productos propietarios.
- Generación de texto offline en hardware modesto: las cuantizaciones Q4 y Q5 permiten ejecución en GPU de 24 GB o incluso en CPU con suficiente RAM, útil para entornos sin conectividad.
- Base para fine-tuning posterior: al derivar de un modelo base con licencia permisiva, se puede ajustar con datos propios, aunque la falta de documentación sobre el entrenamiento original introduce incertidumbre.
- Evaluación comparativa interna: como candidato adicional en pruebas A/B frente a modelos de tamaño similar, siempre que se validen manualmente sus salidas por la ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26,9B parámetros):
  - Cuantización Q8: ~28-30 GB.
  - Cuantización Q5: ~19-20 GB.
  - Cuantización Q4: ~15-16 GB.
  - Cuantización Q3: ~12-13 GB.
- GPU recomendadas: A100 40 GB o H100 para precisión completa y contexto largo; RTX 4090 (24 GB) para Q5/Q4; RTX 3090 (24 GB) para Q4/Q5.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo Q3/Q4 con contexto reducido) y en GPUs de 16 GB con cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen de la cuantización y del hardware. En una RTX 4090 con Q4 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| FuckNous-27B-GGUF | 26,9B | no disponible | Apache 2.0 | GGUF | no |
| Mistral Small 3 (24B) | 24B | 32k | Apache 2.0 | safetensors, GGUF | sí |
| Gemma 2 27B | 27B | 8k | Gemma license | safetensors, GGUF | sí |
| Qwen2.5 32B | 32,5B | 128k | Apache 2.0 | safetensors, GGUF | sí |

La comparativa se limita a modelos de tamaño similar con licencia permisiva y disponibilidad en GGUF. Frente a ellos, FuckNous-27B-GGUF no ofrece datos de contexto ni benchmarks, lo que impide una comparación de rendimiento rigurosa. Mistral Small 3 y Qwen2.5 32B cuentan con documentación completa y resultados publicados, por lo que son opciones más seguras para producción.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se conocen arquitectura, contexto, datos de entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad en tareas de razonamiento, código o matemáticas.
- Riesgo de alucinación desconocido: al no documentarse el entrenamiento ni la alineación, no se puede estimar la fiabilidad de las respuestas.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea deficiente.
- Sesgos: no documentados; la ausencia de información sobre el dataset impide conocer sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el nombre del modelo puede resultar inapropiado en contextos profesionales.
- Contexto limitado o desconocido: sin dato de ventana de contexto, no es apto para tareas que requieran contexto largo sin validación previa.
- Repositorio con 0 likes y autor sin historial verificable: señal de escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mulatram/FuckNous-27B-GGUF
- Modelo base: https://huggingface.co/Mulatram/FuckNous-27B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
