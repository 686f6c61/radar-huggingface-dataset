# lilypond/zils-mini-r1

## Resumen

zils-mini-r1 es un modelo de lenguaje de la familia Qwen3.5 publicado por el usuario lilypond en Hugging Face, con un total de 4.539.265.536 parámetros en pesos y un repositorio de 9,1 GB en formato safetensors. Según la model card, se trata de un "cuerpo" de modelo de decisión (decision model) afinado en BF16 y destinado al pool de modelos denominado `d3-mini`. La información pública disponible es mínima: la model card apenas contiene la licencia y las etiquetas, sin descripción de arquitectura, datos de entrenamiento ni resultados.

El modelo se etiqueta con `qwen3_5`, lo que indica que parte de una arquitectura Qwen3.5 (transformer denso, previsiblemente), y con `custom_code`, lo que implica que su carga requiere `trust_remote_code=True` y ejecutar código del repositorio. La licencia Apache-2.0 permite uso comercial sin restricciones significativas, lo que lo hace potencialmente interesante para experimentación, aunque la ausencia de documentación y de benchmarks limita seriamente su evaluación.

Su relevancia actual es limitada: se trata de un modelo recién creado (diciembre de 2026) con cero descargas y cero likes, sin pipeline declarado y sin idiomas especificados. Cualquier evaluación rigurosa requiere inspeccionar los archivos del repositorio y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (según tag `qwen3_5`), transformer denso; detalles no disponibles |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "fine-tuned BF16 decision model body" para el pool `d3-mini`. El tag `qwen3_5` sugiere que la base es un modelo de la familia Qwen3.5, pero no se especifica el checkpoint exacto de partida, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla qué significa exactamente "decision model" en este contexto: podría referirse a un modelo orientado a tareas de toma de decisiones o a un componente de un sistema de enrutamiento o mezcla de modelos (soup pool), pero no hay información que lo confirme.

El tag `custom_code` indica que el repositorio incluye código Python propio que debe ejecutarse al cargar el modelo, lo que sugiere modificaciones sobre la arquitectura estándar de Qwen3.5 o capas de adaptación específicas. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto: capacidad esperable por su base Qwen3.5, aunque no está documentada explícitamente.
- Razonamiento y tareas de decisión: el modelo se etiqueta como `decision-modeling`, lo que sugiere especialización en este tipo de tareas, sin detalles sobre el formato.
- Código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación experimental de modelos de decisión: el modelo puede utilizarse como banco de pruebas para investigar qué aporta un ajuste fino orientado a "decision modeling" sobre una base Qwen3.5, comparando su comportamiento con el checkpoint original.
- Integración en el pool `d3-mini`: si el usuario dispone del resto de componentes del pool, zils-mini-r1 puede actuar como uno de los "cuerpos" candidatos en un sistema de mezcla o enrutamiento de modelos.
- Prototipado de pipelines de decisión automatizada: con 4,54 mil millones de parámetros y pesos BF16, cabe en una GPU de 16-24 GB y permite iterar rápidamente en tareas de clasificación o selección de acciones, siempre que se valide su calidad con datos propios.
- Investigación sobre carga de modelos con `custom_code`: útil para estudiar cómo se comportan los repositorios que requieren `trust_remote_code`, incluyendo riesgos de seguridad y portabilidad.
- Base para ajuste fino adicional: al estar en BF16 y con licencia Apache-2.0, puede servir como punto de partida para fine-tuning en dominios específicos sin restricciones comerciales.
- Benchmarking interno de infraestructura: su tamaño moderado lo hace adecuado para medir throughput y latencia en servidores de inferencia (vLLM, TGI) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB (estimaciones orientativas; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 con contexto moderado; RTX 4080/4070 Ti (16 GB) viables en 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB en BF16 y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: al requerir `custom_code`, es necesario usar Transformers con `trust_remote_code=True`; vLLM, TGI o llama.cpp podrían no soportar el código personalizado sin adaptaciones. No hay GGUF publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-r1 | ~4,54 B | no disponible | Apache-2.0 | Hugging Face, safetensors con custom_code |
| Qwen3.5 base (checkpoint de partida, no confirmado) | no disponible | no disponible | según checkpoint | Hugging Face |
| Modelos densos de ~4-7 B de la familia Qwen | ~4-7 B | habitualmente 32K-128K según versión | Apache-2.0 en muchas variantes | Hugging Face |
| Llama 3.2 3B / 1B | 3,2 B / 1,2 B | 128K | Llama Community License | Hugging Face |

La comparación cuantitativa no es posible: zils-mini-r1 no publica contexto, benchmarks ni detalles de entrenamiento, y su base exacta no está confirmada. Frente a alternativas consolidadas como Llama 3.2 o los modelos Qwen oficiales, carece de documentación y de ecosistema de cuantizaciones (GGUF), lo que reduce su atractivo para producción.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad sin pruebas propias.
- Riesgo de alucinación: desconocido; no hay benchmarks ni evaluaciones publicadas.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de ajuste, no se puede descartar la presencia de sesgos.
- Código personalizado: el tag `custom_code` obliga a ejecutar código del repositorio al cargar el modelo, con el riesgo de seguridad que implica en entornos de producción; conviene auditar los archivos antes de usarlo.
- Compatibilidad limitada: la falta de cuantizaciones oficiales (GGUF, AWQ, GPTQ) y de soporte confirmado en vLLM/TGI/llama.cpp complica el despliegue eficiente.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base del que deriva (si es Qwen3.5) podría tener condiciones adicionales que no se detallan; verificar el checkpoint de origen.
- Adopción nula: cero descargas y cero likes en el momento de la consulta; no hay evidencia comunitaria de funcionamiento correcto.
- Contexto e idiomas desconocidos: no se puede asumir soporte multilingüe ni ventanas largas sin verificarlo empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/lilypond/zils-mini-r1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
