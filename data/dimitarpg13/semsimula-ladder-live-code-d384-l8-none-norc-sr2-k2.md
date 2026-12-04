# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2

## Resumen

semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2 (abreviado K2-L8-CODE) es un modelo de lenguaje de investigación desarrollado por el usuario independiente dimitarpg13 dentro de la familia SemSimula, un linaje de modelos conservativos de lenguaje basados en mecánica lagrangiana en lugar de la atención transformer. El modelo genera texto sobre código Python y forma parte de un estudio de ablación de mecanismos (denominado ladder study) que mide qué aporta cada componente arquitectónico al rendimiento final.

El modelo resuelve una pregunta experimental concreta: en un modelo conservativo de ocho capas, ¿qué aporta el número de pozos (wells) del banco de potenciales V_θ? K2-L8-CODE entrena con dos pozos en lugar de ocho, manteniendo fijo el tiempo total de integración T = L · Δt = 8. El resultado es un modelo de 50,16 millones de parámetros que alcanza una perplejidad de validación asentada de 5,67 sobre CodeParrot clean, un 5,8 % peor que la variante de ocho pozos (5,35) pero con 26,57 millones de parámetros menos.

Su relevancia es fundamentalmente metodológica: publica comparaciones emparejadas paso a paso contra modelos hermanos entrenados sobre los mismos lotes, con resultados pre-registrados y monitorización de salud del entrenamiento. No es un modelo orientado a producción, sino una pieza de evidencia en un programa de investigación sobre modelos de lenguaje sin atención y con memoria constante en inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin atención): flujo dinámico de segundo orden amortiguado en un potencial escalar aprendido, integrado con BAOAB sobre espacio de Fock |
| Parámetros totales | 50.164.435 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch; safetensors no confirmado), repositorio de 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo conservativo de lenguaje: cada capa avanza los estados de los tokens un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido V_θ, en lugar de aplicar atención y capas feed-forward. El modelo tiene ocho capas con Δt = 1, de modo que el tiempo total de integración es T = 8. La integración numérica emplea BAOAB (esquema de splitting para dinámica de Langevin) y el formalismo de espacio de Fock. El banco de potenciales V_θ contiene dos pozos (wells) con potencial gaussiano anisotrópico, en lugar de los ocho de la variante L8-CODE. La inferencia es de memoria constante por construcción (attention-free). El entrenamiento usa el checkpoint de fuerza V_φ, que recalcula solo la fuerza de pares en la pasada hacia atrás, sin checkpointing por capa.

El entrenamiento consumió exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean, con el schedule WSD del ladder durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Se usaron los mismos lotes que SO-CODE, L4-CODE y L8-CODE con semilla 0, lo que permite evaluaciones emparejadas paso a paso. La ejecución duró 19,0 horas en una sesión (3,5 s por paso), con pico de memoria de 35,0 GB en entrenamiento y 51,6 GB en evaluación, sin normas de gradiente no finitas en ningún paso registrado (frente a 34 de 45 en L8-CODE entre los pasos 1.400 y 3.600), mediana de norma de gradiente de 0,38 tras el paso 2.000 y monitor de fugas SCAF limpio en las 4 auditorías. No se registró ningún brazo pre-registrado.

## Capacidades

- Generación de texto y código Python: modelado de lenguaje autorregresivo sobre bloques de 512 tokens.
- Razonamiento de código a nivel de modelado estadístico, sin entrenamiento específico de instrucciones ni de razonamiento multi-paso.
- No soporta tool calling ni function calling (no se menciona en la model card).
- No soporta agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- Sin modo de pensamiento, visión ni audio.
- Inferencia con memoria constante, propiedad estructural de la arquitectura.
- No dispone de plantilla de chat ni de ajuste por instrucciones.

## Casos de uso

- Investigación sobre arquitecturas sin atención: el modelo sirve como punto de datos controlado para estudiar si los mecanismos conservativos escalan con la profundidad y con el número de pozos del potencial, manteniendo fijo el tiempo de integración T = 8.
- Ablación de mecanismos reproducibles: dado que comparte lotes y semilla con SO-CODE, L4-CODE y L8-CODE, permite comparaciones emparejadas paso a paso sin ruido de datos, útil para validar metodologías de evaluación de arquitecturas.
- Estudio de eficiencia de parámetros: con 50,16 M de parámetros frente a los 76,73 M de L8-CODE, sirve para analizar la curva de compromiso entre capacidad (pozos) y tamaño del modelo en una tarea de código.
- Benchmarking de modelos de lenguaje conservativos: su perplejidad de 5,67 sobre CodeParrot clean (primeros 2 M de tokens de validación) proporciona una referencia pública para futuros modelos de la familia.
- Enseñanza de mecánica lagrangiana aplicada a aprendizaje automático: el modelo ilustra de forma ejecutable cómo un flujo de segundo orden en un potencial aprendido puede sustituir a la atención.
- Reproducción de experimentos de física informada: los detalles de entrenamiento (BAOAB, espacio de Fock, métrica de Jacobi, geodésicas riemannianas) permiten replicar el pipeline en entornos de investigación con recursos moderados.
- Evaluación de estabilidad de entrenamiento: la ausencia de gradientes no finitos frente a L8-CODE lo convierte en un caso de estudio sobre la relación entre número de pozos y salud del entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Capas | Pozos | Parámetros | Perplejidad asentada | Frente a L8-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 76.572.109 | 6,00 | +12,0 % |
| L4-CODE | 4 | 8 | 76.625.361 | 5,48 | +2,4 % |
| L8-CODE | 8 | 8 | 76.731.865 | 5,35 | — |
| K2-L8-CODE (este modelo) | 8 | 2 | 50.164.435 | 5,67 | +5,8 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | no disponible | 4,96 | −7,4 % |

La perplejidad asentada de 5,67 es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56, 5,68 y 5,76); el mejor valor es 5,56 en el paso 18.000. La evaluación se realiza a bloque 512 sobre los primeros 2 M de tokens de los ficheros de validación de CodeParrot, con partición a nivel de fichero.

Diferencias emparejadas por paso (nats, K2-L8-CODE menos el otro modelo, con desviación típica de las diferencias por evaluación):

| Pasos | Frente a L8-CODE | Frente a L4-CODE | Frente a SO-CODE |
|---|---:|---:|---:|
| 2.000–4.000 (5 evals) | −0,340 (DT 0,074) | +0,021 (DT 0,013) | −0,272 (DT 0,064) |
| 8.000–13.000 (11 evals) | +0,028 (DT 0,014) | +0,029 (DT 0,004) | −0,070 (DT 0,009) |
| 16.000–19.000 (7 evals) | +0,056 (DT 0,002) | +0,032 (DT 0,002) | −0,056 (DT 0,003) |

La brecha frente a ocho pozos se abre durante la decaída del learning rate y se mantiene: +0,027 nats en el paso 10.000, +0,045 en el 13.000, +0,054 en el 16.000 y +0,056 con DT de 0,0015 en los últimos 3.000 pasos. Los seis pozos adicionales valen 0,056 nats a ocho capas, mientras que duplicar de cuatro a ocho capas con ocho pozos vale 0,024 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el modelo tiene 50,16 M de parámetros, por lo que en fp32 ocuparía aproximadamente 0,2 GB de pesos y en fp16 unos 0,1 GB, más activaciones del integrador de 512 tokens.
- VRAM en entrenamiento: pico de 35,0 GB; pico de 51,6 GB en evaluación, según el autor.
- GPU recomendadas: no especificadas; por el pico de memoria en evaluación, se requiere al menos una GPU de 48 GB (A100 40 GB no bastaría para evaluación; A100 80 GB o H100 sí).
- Cabe en GPU de consumo: sí para inferencia, dado el tamaño reducido de los pesos; no para reproducir el entrenamiento o la evaluación completos con los picos declarados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura no transformer hace improbable el soporte directo en estos motores. El despliegue natural es PyTorch con el código del autor.
- Latencia y throughput: no disponible. El autor reporta 3,5 s por paso de entrenamiento (lote de 32 × 512) con el checkpoint de fuerza V_φ.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| K2-L8-CODE (este) | 50,16 M | 512 | 5,67 | CC BY 4.0 | Hugging Face |
| L8-CODE | 76,73 M | 512 | 5,35 | CC BY 4.0 | Hugging Face |
| L4-CODE | 76,63 M | 512 | 5,48 | CC BY 4.0 | Hugging Face |
| SO-CODE | 76,57 M | 512 | 6,00 | CC BY 4.0 | Hugging Face |
| GPT-2 emparejado | 14,2 M fuera de embeddings | no disponible | 4,96 | no disponible | no disponible (no en el Hub) |

La comparación relevante dentro de la familia es la de K2-L8-CODE frente a L8-CODE: elimina seis pozos y 26,57 M de parámetros a cambio de 0,32 puntos de perplejidad. Frente al GPT-2 emparejado, el modelo conservativo sigue un 7,4 % por detrás en perplejidad, aunque con una arquitectura sin atención y memoria constante en inferencia.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional.
- Perplejidad de validación de 5,67, un 7,4 % peor que el GPT-2 emparejado y un 5,8 % peor que L8-CODE; el autor reconoce que el modelo conservativo sigue por detrás del transformer de referencia.
- Contexto limitado a 512 tokens, insuficiente para la mayoría de aplicaciones de producción con documentos largos.
- Solo inglés; sin capacidades multilingües declaradas.
- Riesgo de alucinación no evaluado; no hay datos de benchmarks de generación, razonamiento ni código funcional más allá de la perplejidad.
- Sin soporte documentado de tool calling, agentes ni plantillas de chat.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no está validado para producción y su autor no ofrece garantías.
- Los resultados de benchmarks están declarados por el autor y no verificados (`verified: false`); las comparaciones emparejadas dependen de los mismos lotes y semilla y no se han replicado de forma independiente.
- La arquitectura no transformer implica que las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) probablemente no lo soporten sin trabajo de adaptación.
- El entrenamiento requirió 35 GB de VRAM y la evaluación 51,6 GB, lo que limita la reproducción a hardware de gama alta.
- El brazo no se pre-registró (el autor indica que se configuró el 2026-11-02 y se lanzó antes de escribir las llamadas), lo que reduce el rigor metodológico frente a otros brazos de la colección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección depth-on-code (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Modelo L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo SO-CODE (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Dataset CodeParrot clean (train): https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean (valid): https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
