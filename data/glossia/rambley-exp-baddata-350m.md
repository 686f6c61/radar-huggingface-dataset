# glossia/Rambley-Exp-BadData-350M

## Resumen

Rambley-Exp-BadData-350M es un modelo de lenguaje de 343 millones de parámetros desarrollado por el usuario glossia, publicado en Hugging Face bajo el identificador `glossia/Rambley-Exp-BadData-350M`. Se trata de un experimento de la saga Rambley, concretamente una variante descartada que el propio autor etiqueta como "Failed model" y recomienda no usar salvo con fines de investigación. Comparte arquitectura con Rambley-V3-350M y emplea una arquitectura personalizada (`rambley_v2`, con `custom_code` en el Hub).

El interés técnico del modelo no reside en su calidad, sino en su proceso de entrenamiento: el autor documenta que fue entrenado secuencialmente en 1x PRO 6000, 8x Ascend 910B (proporcionadas por Gitcode) y 1x Ascend 910B (proporcionada por HiDevLab de Huawei), siendo uno de los primeros modelos de escala media entrenados en múltiples aceleradores con reanudación entre nodos y cambios de tamaño de mundo DDP. El resultado, sin embargo, fue un datamix que rindió peor que la versión V3, motivo por el cual se publica como experimento fallido.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB y licencia CC-BY-SA-4.0. No dispone de información sobre idiomas soportados ni de pipeline declarado en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Rambley v2 (transformer con código personalizado, `custom_code`) |
| Parámetros totales | 343.077.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la misma arquitectura que Rambley-V3-350M, identificada en los metadatos del Hub como `rambley_v2` y con requisito de `custom_code`, lo que implica que la carga del modelo requiere confiar en código remoto del repositorio. No se han publicado detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto en la información disponible.

El entrenamiento se realizó de forma secuencial en tres configuraciones de hardware distintas: primero en 1x PRO 6000, después en 8x Ascend 910B proporcionadas por Gitcode y finalmente en 1x Ascend 910B proporcionada por HiDevLab (Huawei). El autor destaca que la parte más exitosa del proyecto fue precisamente la infraestructura: reanudar el entrenamiento entre nodos y adaptarse a cambios en el tamaño del mundo DDP resultó sencillo. El datamix empleado, sin embargo, rindió "mucho peor" que la versión V3, lo que llevó a descartar el modelo como línea principal y publicarlo como experimento fallido. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño de 343 millones de parámetros y por el datamix defectuoso.
- Razonamiento elemental: el modelo muestra cierta capacidad en tareas de continuación aritmética de primaria (véase la sección de benchmarks), aunque con resultados muy irregulares.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales como modo de pensamiento, visión o audio.

## Casos de uso

- Investigación sobre entrenamiento multi-acelerador: el modelo sirve como referencia reproducible para estudiar la reanudación de entrenamiento entre nodos y el ajuste del tamaño de mundo DDP en hardware Ascend 910B, dado que el autor documenta explícitamente el procedimiento.
- Estudio de datamixes defectuosos: los benchmarks publicados permiten comparar el impacto de un datamix mal calibrado frente a Rambley-V3-350M, útil para investigar qué composiciones de datos degradan el rendimiento en modelos de 350M.
- Evaluación de pipelines de benchmarks: el autor incluye resultados detallados de tareas de continuación matemática de primaria, lo que permite validar harness de evaluación propios contra cifras publicadas.
- Análisis de arquitecturas personalizadas: al requerir `custom_code`, el repositorio puede emplearse para estudiar cómo se estructura una arquitectura de transformer de 343M con código propio y su integración en el Hub.
- Docencia y formación: como ejemplo documentado de fracaso experimental, es útil en cursos sobre entrenamiento de LLM para ilustrar la importancia del datamix y la evaluación temprana.
- Pruebas de carga de modelos con código remoto: sirve para validar flujos de despliegue que gestionan `trust_remote_code` en entornos controlados de investigación.

## Benchmarks y rendimiento

El autor publica resultados de benchmarks de evaluación estándar (0-shot, sin filtro) y de una suite propia de continuación matemática de primaria.

| Tarea | Versión | n-shot | Métrica | Valor | Stderr |
|---|---|---|---|---|---|
| arc_challenge | 1 | 0 | acc | 0,2671 | ±0,0129 |
| arc_challenge | 1 | 0 | acc_norm | 0,2875 | ±0,0132 |
| arc_easy | 1 | 0 | acc | 0,5909 | ±0,0101 |
| arc_easy | 1 | 0 | acc_norm | 0,5354 | ±0,0102 |
| hellaswag | 1 | 0 | acc | 0,3810 | ±0,0048 |
| hellaswag | 1 | 0 | acc_norm | 0,4836 | ±0,0050 |
| piqa | 1 | 0 | acc | 0,7182 | ±0,0105 |
| piqa | 1 | 0 | acc_norm | 0,7122 | ±0,0106 |

Resultados de la suite propia de continuación matemática de primaria (343.077.360 parámetros):

| Métrica | Valor |
|---|---|
| Raw continuation accuracy | 38,80 % |
| Length-normalized accuracy | 38,90 % |
| Primary (acc_norm) | 38,90 % |

Desglose por categoría (selección de las más representativas):

| Categoría | N | Raw | Normalized |
|---|---|---|---|
| addition (grades 1-2, easy) | 128 | 25,78 % | 25,78 % |
| comparison (grades 2-3, medium) | 44 | 11,36 % | 11,36 % |
| comparison_difference (grades 2-3, medium) | 48 | 31,25 % | 31,25 % |
| division (grades 3-4, medium) | 54 | 44,44 % | 42,59 % |
| geometry_area (grades 4-5, medium) | 52 | 71,15 % | 69,23 % |
| geometry_perimeter (grades 4-5, medium) | 45 | 64,44 % | 64,44 % |
| multiplication (grades 3-4, medium) | 74 | 72,97 % | 71,62 % |
| time (grades 2-3, easy) | 55 | 100,00 % | 100,00 % |
| two_step_add_subtract (grades 2-3, medium) | 46 | 15,22 % | 15,22 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 343 millones de parámetros, en FP16 se requieren aproximadamente 0,7 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a unos 0,35 GB y en 4 bits a unos 0,2 GB (estimación basada en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al requerir `custom_code` y no distribuirse en GGUF, el despliegue estándar sería mediante `transformers` con `trust_remote_code=True`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rambley-Exp-BadData-350M | 343M | no disponible | arc_easy acc_norm 0,5354; hellaswag acc_norm 0,4836 | CC-BY-SA-4.0 | Hugging Face, requiere `custom_code` |
| Rambley-V3-350M | ~350M (misma arquitectura) | no disponible | superior según el autor (datamix mejor) | no disponible | no disponible en la información proporcionada |
| Qwen2.5-0.5B | ~500M | 32K (según conocimiento general) | superior en benchmarks estándar | Apache 2.0 (según conocimiento general) | Hugging Face, ampliamente soportado |

La comparativa con modelos de la misma categoría (0,3-0,5B) no está respaldada por datos publicados en la información proporcionada; las cifras de Qwen2.5-0.5B proceden de conocimiento general y no de la búsqueda realizada. El propio autor indica que este modelo rinde peor que Rambley-V3-350M.

## Limitaciones y advertencias

- Modelo explícitamente marcado como fallido por el autor: "Failed model! Please do not use except for research purposes". No debe emplearse en producción.
- El datamix rindió "mucho peor" que la versión V3, lo que se traduce en un rendimiento pobre en tareas de razonamiento y conocimiento general (arc_challenge acc_norm 0,2875, hellaswag acc_norm 0,4836).
- Riesgo elevado de alucinación y generación incoherente dado el tamaño y la calidad del entrenamiento.
- Requiere `trust_remote_code=True` por el uso de arquitectura personalizada `rambley_v2`, lo que implica ejecutar código del repositorio; revisar el código antes de cargarlo.
- Sin información sobre idiomas soportados, sesgos conocidos ni longitud de contexto.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; revisar implicaciones para productos propietarios.
- Sin soporte documentado en runtimes de inferencia estándar (vLLM, llama.cpp, Ollama), lo que limita su despliegue.
- Sin datos de cuantización publicados; habría que generarlos manualmente si se necesita reducir huella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-Exp-BadData-350M
- Gitcode (proveedor de hardware Ascend 910B): https://gitcode.com/
- HiDevLab (Huawei, proveedor de hardware Ascend 910B): https://hidevlab.huawei.com/
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/634262af8d8089ebaefd410e/3Pp27B7Nr0X6eQZTgC1Q1.png
