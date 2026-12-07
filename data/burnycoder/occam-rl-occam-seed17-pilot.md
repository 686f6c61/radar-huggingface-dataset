# BurnyCoder/occam-rl-occam-seed17-pilot

## Resumen

occam-seed17-pilot es un adaptador LoRA de investigación publicado por BurnyCoder (Libor "Burny" Burian) sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un artefacto experimental de aprendizaje por refuerzo (RL) entrenado con GRPO, cuyo propósito declarado es explorar metodologías de entrenamiento con juez LLM, no ofrecer un modelo con ventajas demostradas. El propio autor advierte que el adaptador no ha demostrado ninguna ventaja sobre el modelo base ni sobre las líneas base de referencia.

El artefacto corresponde a un piloto: 4 actualizaciones de entrenamiento, 16 rollouts registrados sobre 4 tareas distintas y cero tensores modificados respecto al estado inicial. El juez de entrenamiento no superó la cualificación (0 de 3 conjuntos completados) y se aplicó una exención de juez solo para entrenamiento. La evaluación en held-out está pendiente y no se ha realizado.

Por tanto, este repositorio debe interpretarse como material de auditoría científica y reproducibilidad de un pipeline de RL con LoRA, no como un modelo listo para producción. Su relevancia actual es metodológica: documenta de forma transparente fallos de verificación, motivos de rechazo del verificador y limitaciones del proceso de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo base y codigo del proyecto; los registros del dataset conservan sus licencias de origen) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. El entrenamiento se realizó como piloto con 4 actualizaciones programadas y 16 rollouts registrados sobre 4 tareas distintas; el autor advierte explícitamente que los rollouts repetidos no constituyen tareas independientes. El resultado registrado es 0 de 16 trazas correctas, 16 trazas truncadas, 0 de 4 grupos con dispersión de recompensa y 0 tensores modificados respecto a la comparación de runtime registrada (no una reconstrucción independiente de los tensores iniciales).

Los motivos de rechazo del verificador documentados son: 10 trazas con "se esperaba exactamente una respuesta final", 4 con "se esperaba exactamente un envío de código" y 2 con "se esperaba una respuesta final numérica". El juez de entrenamiento no superó la cualificación (0 de 3 conjuntos completados) y se aplicó una exención de juez solo para entrenamiento. Las hipótesis H1, H2 y H3 figuran como no probadas. La evaluación en held-out está pendiente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- No se ha demostrado ninguna capacidad específica del adaptador; el autor indica que no tiene ventaja demostrada sobre el modelo base.
- El modelo base Qwen3.5-0.8B aporta generación de texto, pero las capacidades concretas del adaptador no están verificadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El pipeline declarado es reinforcement-learning, no text-generation; el artefacto es un adaptador de investigación, no un modelo conversacional validado.

## Casos de uso

- Auditoría de pipelines de RL: el repositorio sirve para inspeccionar cómo se registran rollouts, recompensas y rechazos del verificador en un entrenamiento GRPO con LoRA, gracias a los ficheros de evidencia y eventos publicados.
- Reproducibilidad de experimentos fallidos: los datos de entrenamiento (0 de 16 correctas, 16 truncadas) permiten estudiar modos de fallo en verificadores de respuesta final y envío de código.
- Estudio de jueces LLM para RL: la documentación de la exención de juez de entrenamiento y la falta de cualificación (0 de 3) es útil para diseñar protocolos de validación de jueces.
- Investigación sobre truncamiento en RL de modelos pequeños: las 16 trazas truncadas sobre un modelo de 0,8B ofrecen un caso concreto para analizar límites de longitud de generación y formato de respuesta.
- Docencia y formación: el artefacto y sus informes de auditoría científica pueden usarse como ejemplo de transparencia y de buenas prácticas de reporte en investigación abierta.
- Desarrollo de metodología de evaluación: la tabla de evaluación held-out pendiente y las hipótesis no probadas sirven como plantilla para definir métricas de accuracy, adequacy y producto C × A × S antes de lanzar experimentos.
- No se recomienda su uso en producción, atención al cliente, generación de código ni despliegue conversacional, dado que no hay evaluación held-out ni ventaja demostrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación held-out figura como "not evaluated" y las hipótesis H1, H2 y H3 están sin probar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un adaptador LoRA sobre un modelo de 0,8B, el requisito vendría determinado por el modelo base, no por el adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el artefacto es un adaptador PEFT (librería peft) y no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| occam-seed17-pilot | Adaptador LoRA sobre 0,8B | no disponible | Sin evaluación held-out; 0/16 trazas correctas en entrenamiento | apache-2.0 | Piloto de investigación |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | No disponible en esta ficha | apache-2.0 | Modelo base publicado |
| Otros adaptadores GRPO/LoRA sobre modelos pequeños | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto no tiene ventaja demostrada sobre el modelo base ni sobre las líneas base.
- El juez de entrenamiento no superó la cualificación (0 de 3 conjuntos completados); se aplicó una exención de juez solo para entrenamiento.
- Cero tensores modificados en la comparación de runtime registrada, lo que sugiere que el adaptador podría no incorporar cambios efectivos respecto al estado inicial.
- Las 16 trazas de entrenamiento fueron truncadas y ninguna resultó correcta; los grupos no mostraron dispersión de recompensa.
- La evaluación held-out está pendiente y las hipótesis H1, H2 y H3 no se han probado.
- La reanudación tras interrupción del entrenamiento no ha sido demostrada.
- Los registros del dataset conservan licencias de origen separadas de la Apache-2.0 del modelo base y del código.
- Riesgo de sesgos y alucinaciones: no evaluado; sin datos disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia del adaptador es Apache-2.0, pero debe verificarse la licencia del modelo base y de los datos de origen antes de cualquier uso comercial.
- En producción: no apto; se trata de un piloto de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-occam-seed17-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de artefactos: https://huggingface.co/datasets/BurnyCoder/occam-rl-artifacts
- Eventos del run: https://huggingface.co/datasets/BurnyCoder/occam-rl-artifacts/blob/main/runs/occam-seed17-pilot/events.jsonl
- Repositorio del proyecto: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
- Informe de verificación independiente: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/independent-fact-check.md
- Auditoría científica: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-11-26-scientific-audit.md
