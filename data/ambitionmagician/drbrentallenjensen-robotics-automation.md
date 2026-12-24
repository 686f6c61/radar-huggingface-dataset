# ambitionmagician/drbrentallenjensen-robotics-automation

## Resumen

`ambitionmagician/drbrentallenjensen-robotics-automation` es un modelo especializado en automatización robótica industrial publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de HuggingFaceTB/SmolLM3-3B-Base (3.075 millones de parámetros en precisión completa) mediante la fusión de un adaptador especializado en robótica y automatización y su posterior cuantización a GGUF Q4_K_M (aproximadamente 1,9 GB). Su propósito es responder preguntas técnicas en inglés sobre robots industriales y cobots, cinemática y marcos de coordenadas, efectores finales, PLC y control de movimiento, sensores y visión artificial, pick-and-place, paletizado, integración de cintas transportadoras, puesta en marcha, resolución de problemas y normas de seguridad.

El modelo está pensado para uso offline en hardware modesto, sin dependencia de la nube ni de cuentas de usuario, y se distribuye como demo gratuita dentro de una familia de kits comerciales más amplios del mismo autor. Su relevancia es limitada pero concreta: demuestra el flujo completo de especialización de un modelo base de 3B mediante adaptadores y cuantización ligera, con métricas de evaluación publicadas de forma transparente (F1 de 0,2391 en el modelo base a 0,3465 tras el ajuste sobre un examen sintético de 160 preguntas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base) con adaptador especializado fusionado |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (distribución oficial, ~1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y runners compatibles); modelo base en safetensors vía HuggingFaceTB/SmolLM3-3B-Base |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer de 3.075 millones de parámetros, sobre el que el autor fusiona un adaptador especializado en robótica y automatización industrial. Tras la fusión, los pesos se convierten a GGUF con cuantización Q4_K_M, dando un artefacto de aproximadamente 1,9 GB optimizado para inferencia local en CPU y GPU consumer.

El entrenamiento del adaptador se realizó con 6.000 pares pregunta-respuesta de entrenamiento más 320 pares de validación, durante 750 pasos, con un enfoque de «un tema por modelo». El autor indica que los datos son Q&A sintéticos variados, no ejercicios plantillados, con fuga de texto literal 0/0 y un máximo de Jaccard de 4-gramas de prompt de 0,12. La evaluación se realizó sobre un examen congelado de 160 preguntas específicas de robótica y automatización, con un delta de +0,1074 de F1 medio por conjunto de tokens (de 0,2391 a 0,3465). El autor advierte explícitamente que este delta demuestra aprendizaje sobre esa distribución sintética y no dominio real de la materia. No se documentan fases de RLHF, DPO ni datos de composición del dataset más allá de lo indicado.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas técnicas sobre automatización robótica industrial.
- Explicación de conceptos: cinemática de robots, marcos de coordenadas, precisión absoluta frente a repetibilidad, clases de robots (articulados, SCARA, delta y cartesianos).
- Selección y configuración de efectores finales, pinzas y grippers para distintos tipos de carga.
- Fundamentos de PLC, control de movimiento, integración de cintas transportadoras, pick-and-place y paletizado.
- Conceptos de programación de robots, puesta en marcha (commissioning), resolución de problemas y normas de seguridad en automatización.
- Soporte para elaborar preguntas mejor formuladas dirigidas a un ingeniero de automatización cualificado y para preparación de cursos o entrevistas.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso explícito, modo «thinking», visión ni audio.
- Capacidades multilingües: únicamente inglés según los metadatos.

## Casos de uso

- Apoyo al estudio y preparación de certificaciones: el modelo actúa como compañero de repaso técnico, respondiendo preguntas sobre cinemática, seguridad y componentes de una célula robotizada con un único artefacto GGUF de 1,9 GB.
- Consulta en campo sin conectividad: al ejecutarse completamente offline con llama.cpp u Ollama, es utilizable en naves industriales, viajes o entornos sin acceso a red para aclarar terminología o recordar buenas prácticas.
- Formulación de preguntas para ingenieros: ayuda a redactar consultas más precisas y estructuradas antes de contactar con un ingeniero de automatización cualificado, reduciendo ciclos de comunicación en proyectos de integración.
- Comparación inicial de tecnologías: permite contrastar verbalmente robots articulados frente a SCARA, delta o cartesianos según requisitos de alcance, carga útil, repetibilidad o tiempo de ciclo, como punto de partida para una especificación posterior.
- Prototipado y validación de pipelines con GGUF: sirve como caso de prueba ligero para desarrolladores que quieran validar despliegues locales en llama.cpp, Ollama o entornos de inferencia offline antes de adoptar modelos mayores.
- Material didáctico y generación de cuestionarios: útil para instructores que quieran generar preguntas de repaso o guiones de ejemplos sobre celdas pick-and-place y automatización industrial.
- Investigación sobre especialización eficiente: como referencia reproducible (adaptador fusionado + Q4_K_M + métricas selladas) para estudiar cómo ajustar modelos de 3B a dominios técnicos concretos.

## Benchmarks y rendimiento

El único dato de rendimiento publicado por el autor es el resultado del examen interno de 160 preguntas específicas de robótica y automatización:

| Modelo | Examen interno (F1 medio por conjunto de tokens) | Delta |
|---|---|---|
| SmolLM3-3B-Base (sin ajuste) | 0,2391 | — |
| drbrentallenjensen-robotics-automation | 0,3465 | +0,1074 |

El umbral predefinido por el autor era delta ≥ +0,05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte que estos datos reflejan aprendizaje sobre una distribución sintética, no dominio real de la materia.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,5-3 GB para el fichero GGUF Q4_K_M (~1,9 GB) con margen para el contexto y el overhead de ejecución.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM (GTX 1650 4 GB, RTX 3050, RTX 3060, RTX 4060, RTX 4090) y también en CPU con llama.cpp.
- GPU recomendadas para mayor comodidad: RTX 3060 12 GB o superiores; en centros de datos, A100/H100 son completamente sobredimensionadas para este modelo.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-robotics-automation`), llama.cpp y cualquier runner compatible con GGUF. No se documenta compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información publicada; con 3B parámetros en Q4_K_M sobre CPU moderna o GPU consumer se esperan decenas de tokens por segundo, pero es una estimación que no consta en la ficha del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-robotics-automation | 3B (GGUF Q4_K_M) | No disponible | Robótica y automatización industrial (en) | Apache-2.0 | Hugging Face, Ollama |
| SmolLM3-3B-Base | 3B | No disponible | Modelo base generalista multilingüe | Apache-2.0 | Hugging Face |
| SmolLM3-3B-Instruct (familia SmolLM3) | 3B | No disponible | Instrucciones generales | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5-3B-Instruct | 3B | 32K (según documentación pública) | Generalista multilingüe con razonamiento | Apache-2.0 | Hugging Face, Ollama |

La comparativa se apoya en las familias de modelos de 3B más usadas como base o alternativa; los datos de contexto de SmolLM3 dependen de la documentación oficial del modelo base y no vienen detallados en la información proporcionada para este artefacto GGUF.

## Limitaciones y advertencias

- Modelo de demostración pequeño: el propio autor advierte que «puede ser fluido y estar equivocado»; requiere verificación frente a fuentes primarias para cualquier dato crítico.
- Riesgo de alucinación elevado en detalles técnicos específicos de seguridad, normativa o parámetros exactos de componentes, agravado por el tamaño reducido (3B) y la cuantización Q4_K_M.
- No es una ayuda válida para diseño de células robotizadas, validación de seguridad o puesta en marcha real: estas tareas exigen ingenieros cualificados y normativa aplicable; nunca usar para eludir sistemas de seguridad.
- Idioma limitado a inglés: no se ofrecen prestaciones contrastadas en castellano ni otros idiomas.
- Entrenamiento sobre datos sintéticos: el delta de F1 demuestra mejora sobre esa distribución y no dominio real del campo.
- Sin soporte documentado de tool calling, agentes, visión ni modo de razonamiento explícito, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache-2.0 permite uso comercial, pero el autor enmarca el modelo como demo gratuita que promociona kits comerciales; conviene revisar los términos del kit si se pretende distribuir o integrar comercialmente.
- Longitud de contexto no especificada para este artefacto GGUF: no debe asumirse el contexto del modelo base sin verificación previa en el runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-robotics-automation
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-robotics-automation
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits comerciales del autor: https://drbrentallenjensen.gumroad.com
