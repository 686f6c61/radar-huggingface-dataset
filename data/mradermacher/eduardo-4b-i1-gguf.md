# mradermacher/Eduardo-4b-i1-GGUF

## Resumen

Eduardo-4b-i1-GGUF es la versión cuantizada en formato GGUF del modelo Eduardo-4b, desarrollado originalmente por el grupo eth-nlped y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.841 millones de parámetros (4,84B) especializado en educación, tutoría y pedagogía matemática, afinado mediante técnicas de aprendizaje por refuerzo (reinforcement learning) y RL multi-turno sobre el dataset dmacjam/eduardoRL-transfer-dataset. El modelo base es eth-nlped/Eduardo-4b, y esta versión i1-GGUF emplea cuantización con imatrix para preservar la calidad en tamaños reducidos.

La relevancia de esta ficha radica en que ofrece una vía práctica de desplegar un modelo educativo especializado en hardware de consumo, gracias al rango de cuantizaciones que va desde 1,8 GB (IQ1_S) hasta 4,1 GB (Q6_K). El modelo está etiquetado como conversacional y orientado a tutoría, con soporte declarado para matemáticas y pedagogía, lo que lo hace candidato para asistentes educativos locales.

No obstante, la información pública disponible es limitada: la model card del repositorio cuantizado no detalla arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables en la información proporcionada y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base eth-nlped/Eduardo-4b; transformer presumible por el pipeline, sin confirmar) |
| Parametros totales | 4.841.450.496 (4,84B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (cuantizacion con imatrix) |
| Idiomas soportados | en (ingles; segun la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; repo de 61,8 GB con todos los quants) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base eth-nlped/Eduardo-4b más allá de su naturaleza como modelo de lenguaje de 4,84B parámetros. El pipeline declarado es reinforcement-learning, y las etiquetas de la model card incluyen reinforcement-learning y multi-turn-rl, lo que indica que el ajuste se realizó mediante aprendizaje por refuerzo, incluyendo episodios multi-turno. El dataset de entrenamiento declarado es dmacjam/eduardoRL-transfer-dataset, orientado a educación, tutoría, matemáticas y pedagogía. No consta el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO adicionales.

Esta versión concreta es una cuantización GGUF producida por mradermacher empleando cuantización con imatrix (importance matrix), una técnica que estima la importancia de cada tensor para preservar la calidad en cuantizaciones agresivas. La model card indica que los quants estáticos están disponibles en un repositorio separado (mradermacher/Eduardo-4b-GGUF) y que, si el modelo es de visión, los archivos mmproj se encontrarían en ese repositorio estático; no se confirma en la información disponible que el modelo tenga capacidades de visión.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Tutoría educativa y pedagogía: el modelo está especializado y ajustado con RL para tareas de enseñanza.
- Razonamiento matemático y resolución de problemas de matemáticas, según las etiquetas de la model card.
- Conversación multi-turno, reforzada mediante multi-turn-rl durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no consta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no confirmadas; la model card menciona genéricamente que "si es un modelo de visión" los mmproj estarían en el repo estático, sin confirmar que lo sea.

## Casos de uso

- Tutoría matemática local: el modelo puede desplegarse en un equipo de consumo con cuantizaciones de 3-4 GB (Q4_K_M, Q5_K_M) para asistir a estudiantes en la resolución paso a paso de problemas, aprovechando su ajuste específico en pedagogía y matemáticas.
- Asistente educativo en el aula sin conexión: al ser un GGUF ejecutable con llama.cpp u Ollama, permite montar un asistente de enseñanza en entornos con conectividad limitada o requisitos de privacidad, sin enviar datos de alumnos a servidores externos.
- Generación de explicaciones didácticas: dado su entrenamiento en pedagogía, puede emplearse para redactar explicaciones adaptadas a distintos niveles, aunque la ausencia de benchmarks publicados obliga a validar la calidad empíricamente.
- Diálogo multi-turno de refuerzo educativo: su ajuste con multi-turn-rl lo hace adecuado para sesiones conversacionales de repaso guiado, donde el modelo mantiene el hilo pedagógico a lo largo de varios turnos.
- Prototipado de chatbots educativos: investigadores pueden usar las distintas cuantizaciones (desde IQ2 hasta Q6_K) para estudiar el equilibrio calidad/tamaño en tareas de tutoría antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de quant más el archivo imatrix, lo que permite analizar la degradación de calidad en tareas matemáticas y pedagógicas según el nivel de compresión.
- Despliegue en edge devices: con cuantizaciones de 1,8-2,3 GB (IQ1/IQ2), el modelo puede ejecutarse en dispositivos con recursos muy limitados para tareas de asistencia educativa básica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del quant, más overhead de contexto y KV cache):
  - i1-IQ1_S / IQ1_M: ~1,8 GB de pesos; ~2,5-3 GB de VRAM en total.
  - i1-IQ2_XXS a IQ2_M: ~1,9-2,2 GB; ~2,5-3,5 GB en total.
  - i1-Q3_K_S a Q3_K_L: ~2,4-2,9 GB; ~3-4 GB en total.
  - i1-IQ4_XS a Q4_K_M: ~3,0-3,2 GB; ~3,5-4,5 GB en total (recomendado Q4_K_M).
  - i1-Q5_K_S / Q5_K_M: ~3,5-3,6 GB; ~4-5 GB en total.
  - i1-Q6_K: ~4,1 GB; ~5-6 GB en total.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) es suficiente para los quants Q4-Q6; para IQ1-IQ3 basta con 4 GB. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamaño y no se justifica salvo por agregación de muchas instancias.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluidas GPUs de gama media y baja (GTX 1650 4 GB para IQ2-IQ3; RTX 3060 12 GB para Q6_K con contexto amplio).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el formato no es directamente compatible con vLLM o TGI sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (benchmarks) del modelo Eduardo-4b ni de sus competidores en la información proporcionada, por lo que la comparación se limita a características estructurales verificables.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Eduardo-4b-i1-GGUF (este) | 4,84B | no disponible | cc-by-4.0 | GGUF (24 quants) |
| Modelo base eth-nlped/Eduardo-4b | 4,84B | no disponible | cc-by-4.0 | safetensors (Hugging Face) |
| Alternativas de ~4B especializadas en educación | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (educación/matemáticas, ~4B) con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; no hay evidencia de soporte de castellano ni de otros idiomas, lo que limita su uso en entornos hispanohablantes sin validación previa.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con RL sobre un dataset específico, pueden aparecer sesgos pedagógicos o de estilo no evaluados.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas y educativas, la ausencia de benchmarks publicados impide estimar la fiabilidad de las respuestas, por lo que se recomienda validación humana en contextos de producción.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues que requieran ventanas largas.
- Restricciones de licencia: cc-by-4.0 permite uso comercial y modificaciones con atribución; es necesario citar al autor original (eth-nlped) y al cuantizador (mradermacher) según corresponda.
- Caveat de producción: la model card del repo cuantizado no documenta la arquitectura, el contexto ni el proceso de entrenamiento del modelo base; para un despliegue serio conviene consultar la model card original de eth-nlped/Eduardo-4b.
- Calidad de cuantizaciones extremas: los quants IQ1 e IQ2 (1,8-2,2 GB) degradan notablemente la calidad; la propia model card los describe como "for the desperate" o "mostly desperate", y no se recomiendan para uso educativo real.
- Fecha de creación del repositorio: la información indica 2026-12-05, lo que puede deberse a un error de metadatos o a una fecha futura; conviene verificar la vigencia del modelo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Eduardo-4b-i1-GGUF
- Modelo base original: https://huggingface.co/eth-nlped/Eduardo-4b
- Quants estáticos: https://huggingface.co/mradermacher/Eduardo-4b-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Eduardo-4b-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/dmacjam/eduardoRL-transfer-dataset
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico comparativo de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
