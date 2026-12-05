# groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter

## Resumen

Qwen3.5-9B-V20-Reasoning-Adapter es un adaptador de pesos residuales de muy pequeño tamaño (2.097.152 parámetros en FP32) diseñado por el usuario groxaxo para inyectar capacidades de razonamiento matemático sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo ni de un fine-tuning convencional: es un conjunto de pesos que se acopla mediante hooks personalizados a cuatro capas MLP concretas (15, 19, 20 y 29) del transformer base en BF16, modificando su comportamiento sin alterar el resto de la red.

El adaptador se entrenó sobre pasos intermedios y respuestas finales verificadas por solver, y su tesis central es la transferencia de conocimiento en el espacio de pesos: un ajuste de apenas 2 millones de parámetros puede producir una mejora medible en tareas de razonamiento. Según la model card, V20 resuelve 224 de 384 problemas retenidos (58,3 %) frente a 82 de 384 (21,4 %) del Qwen3.5-9B congelado, una ganancia pareada de 35,2 puntos porcentuales.

Es relevante ahora porque propone una vía de bajo coste computacional para especializar modelos de razonamiento, y porque publica pesos, código de reproducción y controles (answer-only, modelo congelado) que permiten auditar la afirmación. El repositorio, sin embargo, tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados o que el artefacto es de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de pesos sobre transformer Qwen3.5-9B; 64 canales en capas MLP 15, 19, 20 y 29 |
| Parametros totales | 2.097.152 (adaptador); el modelo base Qwen3.5-9B no se especifica en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible; los pesos del adaptador se publican en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El adaptador es un residuo de 64 canales y 2.097.152 parámetros en FP32 que se inyecta en las capas MLP 15, 19, 20 y 29 del Qwen3.5-9B fijado en BF16. La integración no se realiza mediante PEFT/LoRA estándar, sino a través de hooks personalizados descritos en el código de reproducción del autor, lo que implica que el cargador publicado es necesario para utilizarlo. El modelo base se ancla a un commit concreto (c202236235762e1c871ad0ccb60c8ee5ba337b9a), lo que garantiza reproducibilidad pero ata el adaptador a esa revisión exacta.

El entrenamiento se realizó sobre pasos intermedios y respuestas finales verificadas por solver, con un brazo de control "answer-only" entrenado solo con respuestas finales. La evaluación se hizo bajo un límite de 384 tokens de salida sobre cuatro familias de problemas generados, con un conjunto retenido de 384 problemas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El autor reporta además pruebas de preservación: tras retirar V20, las 84 respuestas ordinarias y los 100 veredictos de código archivados coincidieron, lo que sugiere que el adaptador no degrada capacidades generales fuera de su dominio.

## Capacidades

- Razonamiento matemático con pasos intermedios: el adaptador está específicamente entrenado para producir cadenas de resolución verificables por solver.
- Generación de respuestas finales a problemas matemáticos bajo un presupuesto de salida fijo (384 tokens en la evaluación).
- Mejora en problemas de estructura estándar: 160/192 frente a 69/192 del modelo congelado.
- Mejora en problemas de estructura más difícil: 64/192 frente a 13/192 del modelo congelado.
- Preservación de capacidades generales: según el autor, las respuestas ordinarias y los veredictos de código no se alteran al retirar el adaptador.
- Generación de texto (pipeline text-generation), heredada del modelo base.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Resolución de problemas matemáticos en producción educativa: el adaptador puede integrarse en una plataforma de tutoría para generar soluciones paso a paso verificables, aprovechando su entrenamiento sobre pasos intermedios validados por solver y su bajo coste de almacenamiento (2 M de parámetros).
- Evaluación de técnicas de transferencia de conocimiento en el espacio de pesos: investigadores pueden replicar el experimento con el código publicado y comparar el brazo V20 con el control answer-only para estudiar cuánto rendimiento aporta el entrenamiento sobre pasos intermedios frente al entrenamiento solo con respuestas.
- Ajuste de bajo coste sobre un modelo base existente: equipos que ya despliegan Qwen3.5-9B pueden añadir el adaptador mediante los hooks publicados sin reentrenar el modelo completo ni duplicar los 9.000 millones de parámetros.
- Benchmarking de razonamiento matemático: el conjunto de 384 problemas retenidos y las cuatro familias generadas sirven como banco de pruebas reproducible para comparar variantes de adaptadores sobre el mismo base anclado.
- Investigación en interpretabilidad de capas MLP: al concentrarse en las capas 15, 19, 20 y 29, el adaptador permite estudiar qué capas medias del transformer son más sensibles a la especialización en razonamiento.
- Control de regresión en pipelines de código: dado que el autor reporta preservación de 100 veredictos de código, el adaptador puede probarse en entornos donde se requiere mejorar matemáticas sin degradar tareas de programación, siempre validando con el propio conjunto de preservación.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 384 problemas retenidos, con límite de 384 tokens de salida:

| Modelo | Estructura estándar | Estructura más difícil | Combinado |
|---|---:|---:|---:|
| Qwen3.5-9B congelado | 69/192 | 13/192 | 82/384 (21,4 %) |
| Control answer-only | 64/192 | 25/192 | 89/384 (23,2 %) |
| V20 (adaptador) | 160/192 | 64/192 | 224/384 (58,3 %) |

La ganancia pareada de V20 sobre el control answer-only fue de 35,2 puntos porcentuales, con un intervalo del 95 % de 31,0 a 39,6. En el subconjunto de 96 tareas de razonamiento más difíciles, V20 resolvió 6/96 frente a 8/96 del modelo congelado, es decir, no superó al base en esa categoría. El autor señala que el presupuesto fijo de salida afectó a la frecuencia con que cada modelo devolvía una respuesta final, y que el prompt de evaluación compacto elicitaba prosa sin certificados verificables por máquina. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable; 2.097.152 parámetros en FP32 equivalen a unos 8 MB, más el overhead de los hooks.
- VRAM para el modelo base: la del Qwen3.5-9B en BF16, aproximadamente 18 GB de pesos más caché KV; no se detalla en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; dependerán del modelo base y de la longitud de contexto efectiva.
- Cabe en GPU de consumo: el adaptador por sí solo sí; el conjunto base más adaptador depende del tamaño del base y de la cuantización aplicada, dato no especificado.
- Opciones de despliegue: el autor publica un cargador propio con hooks personalizados; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato de adaptador no estándar probablemente requiera el código del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3.5-9B-V20-Reasoning-Adapter | 2,1 M (adaptador) + base 9B | no disponible | 224/384 (58,3 %) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B congelado | 9B | no disponible | 82/384 (21,4 %) | según modelo base | Hugging Face |
| Control answer-only (mismo autor) | 2,1 M (adaptador) | no disponible | 89/384 (23,2 %) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparación con adaptadores LoRA de terceros sobre el mismo base en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo congelado en el subconjunto de 96 tareas de razonamiento más difíciles (6/96 frente a 8/96), por lo que su ventaja se concentra en problemas de estructura estándar.
- El benchmark se limita a cuatro familias de problemas generados y 384 problemas retenidos; no hay validación en benchmarks académicos estándar como GSM8K o MATH.
- El prompt de evaluación elicitaba prosa sin certificados verificables por máquina, lo que limita la verificabilidad automática de las soluciones.
- El presupuesto fijo de 384 tokens de salida condiciona los resultados y puede no reflejar el comportamiento con presupuestos mayores.
- El adaptador requiere un cargador con hooks personalizados y un commit concreto del modelo base; no es un adaptador PEFT estándar y su portabilidad a otras herramientas es limitada.
- El repositorio figura con 0 descargas, 0 likes y tamaño 0.0 GB, lo que genera dudas sobre la disponibilidad efectiva de los pesos en el momento de la consulta.
- No se documentan sesgos, composición del dataset de entrenamiento ni riesgos de alucinación específicos.
- Licencia apache-2.0 declarada, pero conviene verificar que el modelo base Qwen3.5-9B permita el uso comercial en la revisión anclada.
- No hay información sobre idiomas soportados ni sobre rendimiento fuera del dominio matemático más allá de las pruebas de preservación reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter
- Modelo base anclado: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Pesos V20: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter/resolve/main/v20_solver_steps.safetensors
- Pesos del control answer-only: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter/resolve/main/v20_answer_only.safetensors
- Manifiesto de hashes: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter/blob/main/release_manifest.json
- Anuncio de release: https://huggingface.co/groxaxo/Qwen3.5-9B-V20-Reasoning-Adapter/blob/main/ANNOUNCEMENT.md
- Informe completo y código de reproducción: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/blob/f6dfe44b117afd986a38b55b58359fb026952e31/experiments/qwen35-9b-v20/README.md
- Instrucciones de reproducción: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/blob/f6dfe44b117afd986a38b55b58359fb026952e31/experiments/qwen35-9b-v20/README.md#reproduce
- Resumen del benchmark y preservación: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/blob/f6dfe44b117afd986a38b55b58359fb026952e31/experiments/qwen35-9b-v20/run/summary.json
