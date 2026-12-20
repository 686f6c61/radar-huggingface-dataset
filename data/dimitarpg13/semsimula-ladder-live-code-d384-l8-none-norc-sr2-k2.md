# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2

## Resumen

K2-L8-CODE es un modelo de lenguaje experimental de 50,16 M de parámetros desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia "semsimula" (Semantic Simulation, generación 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, en el que cada capa avanza los estados de los tokens mediante un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido V_θ. La inferencia es libre de atención y de memoria constante.

Este checkpoint concreto es un brazo de ablación de un estudio escalonado ("ladder study") sobre código Python: mantiene ocho capas con Δt = 1 (tiempo total de integración T = L · Δt = 8 fijo) pero reduce el banco de pozos del potencial de ocho a dos, eliminando 26,57 M de parámetros respecto a L8-CODE. La pregunta que responde es si la profundidad cambia lo que aportan los seis pozos extra.

El resultado declarado por el autor es que, a ocho capas, los seis pozos adicionales valen más (+5,8 % de perplejidad) que la segunda duplicación de profundidad (+3,3 % frente a cuatro capas con ocho pozos). El modelo se entrenó con exactamente 315.392.000 tokens de CodeParrot clean y alcanza una perplejidad de validación asentada de 5,67 en bloques de 512 tokens, frente a 4,96 de un GPT-2 emparejado en parámetros no publicado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar lagrangiano (V_θ) con integración BAOAB y métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | 50.164.435 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque de atención por un flujo hamiltoniano/lagrangiano amortiguado: cada una de las ocho capas aplica un paso Δt = 1 de un integrador BAOAB sobre un potencial escalar aprendido V_θ, con una fuerza de par (V_φ-force) que se recalcula solo en la pasada backward. El modelo es "fully conservative" y usa geometría riemanniana con métrica de Jacobi para definir las geodésicas del flujo. El banco de pozos del potencial tiene dos pozos en esta variante (K2), frente a los ocho de L8-CODE, lo que reduce el total de parámetros de 76.731.865 a 50.164.435. Fuera de los embeddings, el modelo tiene 11,6 M de parámetros frente a los 14,2 M de un GPT-2 emparejado.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de `codeparrot/codeparrot-clean-train`, con el schedule WSD del estudio escalonado durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo, desde el paso 0 con semilla 0 y sobre los mismos lotes que SO-CODE, L4-CODE y L8-CODE, de modo que las evaluaciones son emparejadas paso a paso. La ejecución duró 19,0 h en una sola sesión (3,5 s por paso), con pico de 35,0 GB de memoria en entrenamiento y 51,6 GB en evaluación, sin normas de gradiente no finitas en ningún paso registrado (mediana 0,38 tras el paso 2.000, máximo 2,02 en el paso 650 durante warmup) y monitor SCAF limpio en las cuatro auditorías. El brazo se configuró el 2026-11-02 sin pre-registro formal.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada específicamente a código Python.
- Modelado de lenguaje con perplejidad de validación de 5,67 en bloques de 512 tokens sobre CodeParrot clean.
- Inferencia sin atención y con memoria constante respecto a la longitud de secuencia, gracias al flujo de segundo orden en lugar de un mecanismo de atención.
- Capacidad de investigación en ablaciones controladas de mecanismo (profundidad, número de pozos, presupuesto de tokens emparejado).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado únicamente en inglés.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como punto de datos reproducible en un estudio escalonado con presupuesto de tokens y lotes emparejados, útil para comparar mecanismos (número de pozos, profundidad) sin confundir variables.
- Estudio de eficiencia de memoria en inferencia: al ser libre de atención y de memoria constante, es adecuado para experimentos sobre escalado de longitud de secuencia en entornos con VRAM limitada.
- Prototipado de modelos de lenguaje físicamente informados: permite validar integradores BAOAB, potenciales gaussianos anisótropos y métricas de Jacobi en un caso real de modelado de código.
- Evaluación de perplejidad en código Python: puede usarse como referencia de línea base para medir el efecto de cambios de potencial en `codeparrot-clean-valid` con la misma partición a nivel de fichero.
- Docencia y divulgación: ilustra cómo un modelo de lenguaje puede formularse como sistema conservativo con potencial escalar, con código y métricas públicas para reproducir el experimento.
- Ablación de mecanismos en pipelines de investigación: su diseño de brazos (SO, L4, L8, K2-L8) permite integrarlo en estudios comparativos con GPT-2 emparejado en parámetros no embeddings (11,6 M frente a 14,2 M).

## Benchmarks y rendimiento

| Modelo | Capas | Pozos | Parametros | Perplejidad asentada | Frente a L8-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 76.572.109 | 6,00 | +12,0 % |
| L4-CODE | 4 | 8 | 76.625.361 | 5,48 | +2,4 % |
| L8-CODE | 8 | 8 | 76.731.865 | 5,35 | — |
| K2-L8-CODE (este modelo) | 8 | 2 | 50.164.435 | 5,67 | +5,8 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | 4,96 | −7,4 % |

La perplejidad de 5,67 es la media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56, 5,68 y 5,76); el mejor valor es 5,56 en el paso 18.000. La métrica se calcula sobre los primeros 2 M de tokens de los ficheros de validación de CodeParrot con partición a nivel de fichero. El autor declara que la métrica no está verificada (`verified: false`).

Diferencias emparejadas por paso en log-perplejidad (nats, K2-L8-CODE menos el otro modelo):

| Pasos | Frente a L8-CODE | Frente a L4-CODE | Frente a SO-CODE |
|---|---:|---:|---:|
| 2.000–4.000 (5 evals) | −0,340 (SD 0,074) | +0,021 (SD 0,013) | −0,272 (SD 0,064) |
| 8.000–13.000 (11 evals) | +0,028 (SD 0,014) | +0,029 (SD 0,004) | −0,070 (SD 0,009) |
| 16.000–19.000 (7 evals) | +0,056 (SD 0,002) | +0,032 (SD 0,002) | −0,056 (SD 0,003) |

La brecha frente a ocho pozos se abrió en la fase de decaimiento del learning rate y se mantuvo: +0,027 nats en el paso 10.000, +0,045 en el 13.000, +0,054 en el 16.000 y +0,056 con SD de 0,0015 en los últimos 3.000 pasos. Frente a cuatro capas con ocho pozos la brecha se mantuvo en +0,02 a +0,03 nats desde el paso 3.500. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 50,16 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,2 GB en pesos, y el repo completo pesa 0,2 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia en fp32 o fp16.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 50 M de parámetros.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, el autor reporta 3,5 s por paso con el checkpoint de fuerza V_φ y sin checkpointing de capas, con pico de 35,0 GB en entrenamiento y 51,6 GB en evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-CODE (este) | 50,16 M | No disponible (eval. a 512) | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76,73 M | No disponible (eval. a 512) | 5,35 | CC-BY-4.0 | Hugging Face |
| L4-CODE | 76,63 M | No disponible (eval. a 512) | 5,48 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76,57 M | No disponible (eval. a 512) | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | ~14,2 M (sin embeddings) | No disponible | 4,96 | No disponible | No publicado en el Hub |

La comparativa relevante es interna a la colección "depth-on-code" del mismo autor, con lotes y presupuesto de tokens emparejados. Frente al GPT-2 emparejado en parámetros no embeddings (11,6 M frente a 14,2 M), el modelo conservativo queda un 7,4 % por detrás en perplejidad.

## Limitaciones y advertencias

- Es un modelo de investigación y ablación, no un modelo listo para producción: el propio autor lo enmarca como estudio escalonado con métrica no verificada.
- Riesgo de alucinación: no evaluado; no hay benchmarks de generación, razonamiento ni código funcional (HumanEval, MBPP) publicados.
- Solo inglés y solo código Python (CodeParrot clean); no hay evidencia de generalización a otros dominios o idiomas.
- Longitud de contexto no documentada; las evaluaciones se limitan a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad.
- Sin soporte declarado de tool calling, agentes, visión ni modo de pensamiento; no es adecuado para aplicaciones de asistente o agentes.
- La arquitectura no transformer implica que las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) probablemente no lo soporten sin adaptación.
- El brazo no tiene pre-registro formal (configurado el 2026-11-02 y lanzado antes de escribir las llamadas), lo que limita la fuerza confirmatoria de la conclusión.
- La comparación con GPT-2 emparejado se basa en un modelo no publicado en el Hub, por lo que no es reproducible de forma directa.
- El autor reporta que L8-CODE tuvo 34 de 45 normas de gradiente no finitas en los pasos 1.400–3.600 sobre los mismos lotes, mientras que este modelo no tuvo ninguna; la diferencia temprana de rendimiento puede deberse a esa inestabilidad y no solo al número de pozos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- L8-CODE (ocho capas, ocho pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- L4-CODE (cuatro capas, ocho pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- SO-CODE (dos capas, ocho pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección "depth-on-code" (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
