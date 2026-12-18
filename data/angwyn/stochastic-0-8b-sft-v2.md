# Angwyn/Stochastic-0.8B-SFT-V2

## Resumen

Stochastic-0.8B-SFT-V2 es un modelo de lenguaje de aproximadamente 0,8 mil millones de parámetros publicado por el usuario Angwyn en Hugging Face, etiquetado con la librería `transformers`. El nombre sugiere una variante afinada mediante SFT (supervised fine-tuning) sobre una base de menor tamaño, pero la model card no documenta ni el modelo base, ni los datos de entrenamiento, ni el procedimiento seguido.

La ficha del repositorio es la plantilla automática de Hugging Face sin cumplimentar: todos los campos de descripción, licencia, idiomas, uso previsto y evaluación aparecen como "[More Information Needed]". El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y no incluye pipeline declarado ni metadatos de cuantización.

Su relevancia actual es limitada desde el punto de vista técnico: se trata de un checkpoint de investigación sin documentación verificable. Resulta útil únicamente como objeto de inspección para quien quiera evaluar el propio artefacto, y no es recomendable como componente de producción sin una caracterización previa por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la describe; el nombre indica un transformer de ~0,8B) |
| Parámetros totales | aproximadamente 0,8 mil millones (según el nombre del modelo; no confirmado en la card) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de `transformers`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura. La model card no indica si se trata de un transformer decoder-only estándar, híbrido o de otra familia, ni detalla el número de capas, dimensiones ocultas, cabezas de atención o tamaño de vocabulario. El identificador "0.8B" apunta a un modelo de aproximadamente 800 millones de parámetros, y el sufijo "SFT-V2" sugiere una segunda iteración de ajuste supervisado, pero ninguno de estos extremos está confirmado en la documentación.

Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, filtrado), el régimen de precisión (fp32, fp16, bf16), la existencia de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La única referencia técnica presente en los metadatos es el enlace al artículo de Lacoste et al. (2019) sobre el calculador de impacto medioambiental, que forma parte de la plantilla por defecto y no aporta información sobre el modelo.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de la familia `transformers`, pero no verificada ni documentada.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Evaluación exploratoria de checkpoints de investigación: el modelo puede cargarse con `transformers` para inspeccionar su comportamiento en prompts controlados y determinar si el ajuste SFT ha tenido efecto, dado que no existe documentación que lo acredite.
- Experimentos académicos de bajo coste: con ~0,8B de parámetros, encaja en una GPU de consumo para estudiar fenómenos de ajuste supervisado o comparar variantes de fine-tuning.
- Prototipado de pipelines de inferencia: sirve para validar integraciones con `transformers`, vLLM o llama.cpp antes de sustituir el checkpoint por un modelo documentado.
- Generación de texto en entornos con restricciones de memoria: su tamaño reducido permite ejecutarlo en hardware modesto, siempre que el usuario asuma la ausencia de garantías sobre calidad.
- Base para fine-tuning posterior: al ser un checkpoint pequeño, puede emplearse como punto de partida en experimentos de ajuste con datasets propios, aunque sin conocer la licencia ni el modelo original.
- Docencia y formación: útil para ilustrar el ciclo completo de publicación de un modelo en Hugging Face y las consecuencias de una model card incompleta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16 para ~0,8B de parámetros; alrededor de 0,5-0,8 GB en cuantización de 4 bits, estimación basada únicamente en el tamaño nominal y no en mediciones del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Compatibilidad con GPU de consumo: previsiblemente sí en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama y TGI son opciones plausibles pero no verificadas, ya que no se indica el formato de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento, licencia ni contexto que permitan una comparación rigurosa. Como referencia de categoría (modelos de ~0,8B-1B), se listan alternativas ampliamente documentadas, sin que ello implique equivalencia funcional:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stochastic-0.8B-SFT-V2 | ~0,8B (según nombre) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Hugging Face, ampliamente documentado |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente documentado |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face, ampliamente documentado |

La comparación con estos modelos es meramente orientativa: no hay datos que permitan afirmar que Stochastic-0.8B-SFT-V2 iguale o se acerque a sus capacidades.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card es la plantilla automática sin rellenar, por lo que no hay información sobre entrenamiento, datos, evaluación ni uso previsto.
- Licencia desconocida: no se especifica licencia, lo que impide determinar si el uso comercial está permitido y bloquea su adopción en producción.
- Modelo base desconocido: al no indicarse el checkpoint del que deriva, no se pueden heredar sus términos de licencia ni sus limitaciones conocidas.
- Riesgo de alucinación: no evaluado; sin benchmarks ni caracterización, no hay garantías sobre la fiabilidad de sus salidas.
- Idiomas y sesgos: no documentados; se desconoce si el modelo está sesgado hacia un idioma concreto o si presenta sesgos sociales conocidos.
- Contexto y tokenizador: no disponibles; imposible planificar aplicaciones que dependan de ventanas largas.
- Repositorio sin tracción: 0 descargas y 0 "likes" indican que no ha sido validado por la comunidad.
- Recomendación: no emplear en producción sin una evaluación propia exhaustiva y sin obtener del autor la licencia y la procedencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Angwyn/Stochastic-0.8B-SFT-V2
- Artículo citado en los metadatos (Lacoste et al., 2019, impacto medioambiental): https://arxiv.org/abs/1910.09700
- Calculador de impacto medioambiental de ML: https://mlco2.github.io/impact#compute
