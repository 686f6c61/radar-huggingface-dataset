# canhdu/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt

## Resumen

`canhdu/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt` es una cuantización publicada en Hugging Face por el usuario `canhdu` sobre un modelo base denominado Qwen4-35B-A3B. Por la nomenclatura del repositorio, se trata de una variante cuantizada en formato IQ3_S (3 bits, método de cuantización de i-quants) generada con herramientas tipo Basalt, presumiblemente aplicando un pipeline de calibración denominado GSQ-RCO en el nombre del fichero. El modelo base aparenta ser un modelo Mixture of Experts (MoE) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones de parámetros activos por token, siguiendo la convención de nombres de la familia Qwen (por ejemplo, el patrón `A3B` de los modelos Qwen3 MoE publicados con anterioridad).

La relevancia de esta publicación reside en que una cuantización de 3 bits sobre un MoE de 35B permite reducir sustancialmente la huella de memoria frente a los pesos en bf16, lo que facilita su despliegue en GPUs de consumo y en entornos con VRAM limitada. No obstante, la model card publicada no contiene información técnica: únicamente declara licencia Apache 2.0, sin descripción de arquitectura, entrenamiento, capacidades, benchmarks ni instrucciones de uso. Asimismo, el repositorio no registrará descargas ni likes en el momento de la consulta y no está etiquetado con idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura del modelo base, MoE tipo transformer; no confirmado en la ficha) |
| Parametros totales | no disponible (por nomenclatura, 35B aproximados; no confirmado) |
| Parametros activos | no disponible (por nomenclatura, 3B aproximados; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3 bits, segun el sufijo del nombre del repositorio); no se confirma en la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF u otro; por la nomenclatura IQ3_S suele implicar GGUF) |

## Arquitectura y entrenamiento

No hay información detallada en la model card. El identificador del repositorio sugiere que se trata de una cuantización de un modelo MoE con aproximadamente 35B de parámetros totales y unos 3B activos, pero esta inferencia procede exclusivamente del nombre y no está respaldada por documentación del autor.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, procesos de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El sufijo `GSQ-RCO` del nombre del fichero apunta a algún esquema particular de calibración o cuantización, pero no hay descripción que lo aclare.

## Capacidades

- No se documentan capacidades en la model card publicada.
- Por analogía con la nomenclatura del modelo base, cabría esperar generación de texto, razonamiento, código y matemáticas, pero no hay evidencia en el repositorio.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte para agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma modo de razonamiento explícito ni etiquetas think.
- No se confirma visión ni audio.

## Casos de uso

Dado que la model card no documenta capacidades ni recomienda aplicaciones, sólo pueden plantearse escenarios hipotéticos sujetos a verificación por el usuario:

- Evaluación de cuantizaciones de 3 bits sobre modelos MoE de 35B: interesante para comparar la degradación de calidad frente a versiones Q4, Q5 o bf16 en tareas de generación y razonamiento.
- Despliegue en GPU de consumo con VRAM limitada: si los pesos ocupan aproximadamente 15-18 GB en IQ3_S (estimación basada en 35B × 3 bits ≈ 13 GB de pesos más overhead), cabría cargarlos en GPUs de 24 GB como la RTX 4090 o RTX 3090.
- Pruebas de inferencia local con llama.cpp u otras herramientas que soporten GGUF y q-i-quants, para validar la viabilidad del formato.
- Experimentación en entornos de investigación con restricciones de memoria, siempre que se valide antes el comportamiento real del modelo cuantizado.
- Fine-tuning ligero o LoRA sobre pesos de bajo bit-width: sólo si el formato resultante lo permite, aspecto no documentado.
- Referencia comparativa en estudios de destilación o compresión de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia, un modelo MoE de 35B en IQ3_S ocuparía aproximadamente 13-18 GB de pesos, dependiendo del tamaño real de los embeddings y del overhead.
- GPU recomendadas: no hay recomendaciones del autor. Si la estimación anterior se cumple, cabría en GPUs con 24 GB (RTX 3090, RTX 4090, A10G) y en GPUs de datacenter A100 (40/80 GB) o H100 (80 GB) con holgura.
- Cabe en GPU de consumo: presumiblemente en tarjetas de 24 GB; no confirmado.
- Opciones de despliegue: no documentadas. Si el repositorio contiene GGUF con i-quants, sería compatible con llama.cpp, Ollama o servidores tipo llama-cpp-python, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para establecer comparaciones fiables; no disponible.

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| canhdu/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt | no disponible (~35B por nombre) | no disponible | apache-2.0 | Cuantización IQ3_S sin model card técnica |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card está vacía salvo la declaración de licencia; no hay garantía de que el checkpoint funcione correctamente ni de las instrucciones para cargarlo.
- Al ser una cuantización de 3 bits, es esperable cierta degradación de calidad respecto al modelo base, aunque no se cuantifica.
- No se confirma la licencia real del modelo base: Apache 2.0 figura en la ficha, pero la licencia del modelo original puede imponer restricciones adicionales no reflejadas.
- No hay información sobre idiomas, sesgos, riesgos de alucinación ni restricciones de contexto.
- El repositorio no tiene descargas ni likes, lo que impide usar métricas de la comunidad como señal de calidad.
- Se recomienda auditar el checkpoint antes de usarlo en producción (integridad del GGUF, calidad por muestreo, comportamiento en prompts de seguridad).

## Enlaces

- Hugging Face: https://huggingface.co/canhdu/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt
