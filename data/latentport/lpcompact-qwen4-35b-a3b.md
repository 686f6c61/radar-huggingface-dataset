# latentport/LPCompact-Qwen4-35B-A3B

## Resumen

LPCompact-Qwen4-35B-A3B es un selector de compactación de memoria de atención aprendido, desarrollado por Simon P. Villani bajo el proyecto LatentPort, que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo de lenguaje completo, sino de un artefacto auxiliar (un selector entrenado) que decide qué entradas del KV-cache conservar y cuáles descartar durante la inferencia, expuesto a través de la API `state.compact()` de la librería LatentPort. El problema que resuelve es el coste creciente de memoria del KV-cache en contextos largos: en lugar de retener todas las claves y valores de atención, el selector puntúa los valores de atención en las capas 3, 15 y 31 y retiene bloques completos de cuatro tokens en las diez capas de atención dispersa.

El modelo base declarado es Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque los datos reales de safetensors del repositorio indican únicamente 196.865 parámetros, correspondientes al propio selector y no al modelo base. La licencia es Apache-2.0 para el selector y el código de LatentPort, mientras que los pesos del modelo base conservan sus licencias upstream.

La relevancia actual del artefacto reside en que aborda uno de los cuellos de botella prácticos de los modelos de contexto largo: la compactación selectiva del estado de atención permite mantener historiales de 65.536 y 131.072 tokens con una ratio de compactación 8×, preservando las primeras y últimas 512 posiciones y con un suelo de 1.024 posiciones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos del selector aún no se han subido o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 196.865 (solo el selector; el modelo base no está incluido en el repo) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero el selector no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens evaluados con compactación; activación normal a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | BF16 (único backend soportado según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); pesos base con licencia upstream |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El selector es un componente aprendido que opera sobre las activaciones de atención del modelo base Qwen4-35B-A3B. Puntúa los valores de atención en las capas 3, 15 y 31, retiene bloques completos de cuatro tokens en las diez capas de atención dispersa y preserva el estado recurrente, el contexto de n-gramas y el reloj de continuación lógica. La política de compactación mantiene las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones, y la ratio por defecto es 8 (puede ajustarse a `ratio=4` para retener más memoria). El resultado soporta append, save/load y fork a nivel de sesión.

El entrenamiento se realizó sobre el modelo base BF16 congelado, que proporcionó todas las características y la supervisión derivada de atención. Se usó un warm-up de etiquetas de registro con 16 historiales independientes de 16K y 256 actualizaciones AdamW, seguido de un entrenamiento de utilidad con 32 historiales adicionales que abarcan 16K, 32K, 64K y 128K, 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en el espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado toma únicamente tensores de estado. No se documentan innovaciones como decodificación especulativa ni atención lineal; la innovación principal es la compactación selectiva del KV-cache guiada por atención.

## Capacidades

- Compactación selectiva de KV-cache: reduce el almacenamiento de atención reteniendo bloques de cuatro tokens en diez capas de atención dispersa.
- Preservación de estado recurrente, contexto de n-gramas y reloj de continuación lógica durante la compactación.
- Soporte de sesiones con append, save/load y fork sobre el estado compactado.
- Control de capacidad a nivel de sesión para reservar espacio a más entrada.
- Ajuste de ratio de compactación (por defecto 8, configurable a 4 para mayor retención).
- Operación sobre historiales largos (evaluado hasta 131.072 tokens).
- No soporta tool calling, function calling, agentes ni capacidades multimodales por sí mismo; depende del modelo base Qwen4-35B-A3B.
- Compatibilidad restringida a secuencia única, texto y BF16 con el checkpoint fijado.

## Casos de uso

- Recuperación de información en repositorios de código: el selector permite mantener historiales largos de código y consultas sobre funciones concretas; en la evaluación, la tarea de búsqueda de funciones de repositorio retuvo 32/32 aciertos con compactación 8×, lo que lo hace adecuado para asistentes de código con contexto extenso.
- Seguimiento de decisiones en conversaciones largas: la tarea "latest decision" mantuvo 32/32 aciertos, útil para agentes que deben recordar la última decisión tomada en un hilo multi-turno sin recargar todo el historial.
- Consulta de registros estructurados: la tarea de lookup de registros estructurados retuvo 32/32, adecuada para pipelines de extracción de datos sobre documentos largos donde se consultan campos concretos.
- Búsqueda de dos saltos en documentos: aunque perdió 2 y ganó 2 respuestas (30/32), sigue siendo viable para tareas de question answering multi-documento donde el contexto supera la ventana física.
- Asistentes con memoria de sesión persistente: el soporte de save/load y fork del estado compactado permite serializar el contexto de una sesión y reanudarla, útil en aplicaciones de chat con historial de 65K-131K tokens.
- Reserva de capacidad para entrada adicional: los controles de capacidad a nivel de sesión permiten planificar el espacio de contexto en aplicaciones que reciben entrada incremental, como monitorización de logs o análisis de flujos continuos.
- Evaluación de modelos de contexto largo: el artefacto sirve como componente de investigación para medir la retención de información bajo compactación en distintos historiales sintéticos.

## Benchmarks y rendimiento

Los datos de evaluación provienen de la model card y comparan memoria completa frente a compactación 8× sobre ocho historiales independientes por longitud, con ocho sondas por historial.

| History tokens | Full memory | 8× compaction | Full-memory answers retained |
| ---: | ---: | ---: | ---: |
| 65.536 | 62/64 | 63/64 | 61/62 |
| 131.072 | 64/64 | 63/64 | 63/64 |

| Task, both lengths combined | Full memory | 8× compaction | Lost after compaction | Gained after compaction |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 32/32 | 0 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 30/32 | 30/32 | 2 | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados proceden de un único seed de entrenamiento y tareas sintéticas de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el selector aislado; depende del modelo base Qwen4-35B-A3B en BF16 (aproximadamente 70 GB para 35B parámetros en BF16, estimación no confirmada en la información).
- GPU recomendadas: no disponible; la model card solo exige CUDA PyTorch y Python 3.11+.
- Cabe en GPU consumer: no disponible; el modelo base de 35B en BF16 no cabe en GPU consumer típicas, pero el selector en sí es de 196.865 parámetros.
- Opciones de despliegue: librería LatentPort 0.4.14 o superior con `pip install "latentport[qwen4]>=0.4.14"`; backend BF16; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de compactación de KV-cache con selector aprendido sobre Qwen4-35B-A3B. El artefacto es específico del modelo base y del runtime LatentPort.

## Limitaciones y advertencias

- La compactación es con pérdida (lossy) y dependiente de la tarea; la retención de respuestas varía según el historial y el modelo base.
- Reduce el almacenamiento de KV de atención, pero no los pesos del modelo base ni toda la memoria de trabajo pico.
- Una fuente compactada no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados usan un único seed de entrenamiento y tareas sintéticas de recuperación; la generalización a dominios reales no está validada.
- Solo soporta secuencia única, texto y BF16 con el checkpoint fijado; no hay soporte multilingüe documentado ni multimodal.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible para el selector; depende del modelo base.
- Restricciones de licencia: Apache-2.0 para selector y código LatentPort; los pesos base Qwen4-35B-A3B y las dependencias del runtime conservan sus licencias upstream, que deben verificarse para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que puede indicar que los artefactos no están completamente disponibles o son de tamaño despreciable.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen4-35B-A3B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LinkedIn del autor: https://au.linkedin.com/in/simon-villani
