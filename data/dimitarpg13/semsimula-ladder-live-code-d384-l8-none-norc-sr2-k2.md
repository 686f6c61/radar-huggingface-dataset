# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2`, abreviado como K2-L8-CODE, es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: se trata de un modelo conservativo basado en energía, en el que cada capa avanza los estados de los tokens mediante un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido. La arquitectura emplea mecánica lagrangiana, integración BAOAB y geometría riemanniana (geodésicas con métrica de Jacobi), sin bloques de atención.

El modelo tiene 8 capas, una dimensión de 384 y un banco de potenciales V_θ con solo dos pozos (wells) en lugar de los ocho de la variante L8-CODE. Cuenta con 50.164.435 parámetros y se entrenó sobre 315.392.000 tokens de `codeparrot/codeparrot-clean-train` (Python), con un presupuesto de tokens idéntico al del resto de la escalera de profundidad para permitir comparaciones emparejadas paso a paso.

Su relevancia es experimental: forma parte de un estudio de ablación de mecanismos pre-registrado que pregunta si la profundidad ayuda a un modelo conservativo que va por detrás de un GPT-2 emparejado. La conclusión declarada por el autor es que, a ocho capas, eliminar seis pozos cuesta un 5,8 % de perplejidad, más que duplicar la profundidad de cuatro a ocho capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer, sin bloques de atencion; flujo de segundo orden amortiguado en un potencial escalar aprendido (Lagrangiano, integrador BAOAB, metricas riemannianas) |
| Parametros totales | 50.164.435 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (library_name: pytorch); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinámica física: cada una de las 8 capas aplica un paso Δt = 1 de un flujo amortiguado de segundo orden sobre los estados de los tokens, gobernado por un potencial escalar V_θ compartido. La colección mantiene fijo el tiempo total de integración T = L · Δt = 8 y lo reparte en más pasos de menor duración. K2-L8-CODE reduce el banco de pozos de V_θ de ocho a dos, sin cambiar nada más respecto a L8-CODE. El entrenamiento usa el checkpoint de fuerza V_φ, que recalcula solo la fuerza de pares en la pasada backward, sin checkpointing de capas.

Se entrenó exactamente con 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, desde el paso 0 con semilla 0 y los mismos lotes que SO-CODE, L4-CODE y L8-CODE, lo que permite evaluaciones emparejadas. La ejecución duró 19,0 h en una sola sesión (3,5 s por paso), con 35,0 GB de memoria pico en entrenamiento y 51,6 GB en evaluación. No hubo normas de gradiente no finitas en ningún paso registrado (L8-CODE tuvo 34 de 45 entre los pasos 1.400 y 3.600), la mediana de la norma de gradiente fue 0,38 tras el paso 2.000 y el monitor de fuga SCAF quedó limpio en las 4 auditorías. No consta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, orientada a código Python (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,67 sobre CodeParrot clean.
- Capacidad de investigación: ablación de mecanismos (número de pozos del potencial) con presupuesto de tokens emparejado frente a otras variantes de la escalera.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- No dispone de modo de pensamiento (thinking), visión, audio ni otras modalidades.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si los modelos conservativos basados en energía pueden competir con transformers de tamaño similar en modelado de código, gracias a su diseño emparejado en tokens con las demás variantes de la escalera.
- Ablación de mecanismos en modelos físicos: permite aislar el efecto del número de pozos del potencial V_θ manteniendo fijas la profundidad (8 capas), la dimensión (384) y el presupuesto de entrenamiento (315,4 M tokens).
- Reproducción de experimentos pre-registrados: los datos de ejecución (pasos, memoria, normas de gradiente, auditorías SCAF) y la semilla 0 documentados facilitan la réplica del entrenamiento y la verificación de las conclusiones del estudio.
- Evaluación de perplejidad en código Python: con 512 tokens de bloque y perplejidad de 5,67, es adecuado como referencia de línea base para medir mejoras de arquitecturas conservativas sobre CodeParrot clean.
- Estudio de integradores y geometría: el uso de BAOAB, métrica de Jacobi y geodésicas riemannianas lo convierte en un banco de pruebas para validar integradores simplécticos y formulaciones lagrangianas en modelos de lenguaje.
- Docencia y divulgación: ilustra de forma concreta cómo se construye un modelo de lenguaje sin atención, con dinámica de segundo orden y potencial escalar, para explicar conceptos de energía, mecánica lagrangiana y geometría riemanniana aplicados al aprendizaje automático.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `codeparrot/codeparrot-clean-valid`, split de validación, primeros 2 M de tokens, bloque de 512:

| Modelo | Capas | Pozos | Parametros | Perplejidad asentada | Frente a L8-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 76.572.109 | 6,00 | +12,0 % |
| L4-CODE | 4 | 8 | 76.625.361 | 5,48 | +2,4 % |
| L8-CODE | 8 | 8 | 76.731.865 | 5,35 | — |
| K2-L8-CODE (este modelo) | 8 | 2 | 50.164.435 | 5,67 | +5,8 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | no disponible | 4,96 | −7,4 % |

La perplejidad asentada de 5,67 es la media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56; 5,68; 5,76); el mejor valor fue 5,56 en el paso 18.000. Diferencias emparejadas por paso en log-perplejidad (nats, K2-L8-CODE menos el otro modelo):

| Pasos | Frente a L8-CODE | Frente a L4-CODE | Frente a SO-CODE |
|---|---:|---:|---:|
| 2.000–4.000 (5 evals) | −0,340 (DE 0,074) | +0,021 (DE 0,013) | −0,272 (DE 0,064) |
| 8.000–13.000 (11 evals) | +0,028 (DE 0,014) | +0,029 (DE 0,004) | −0,070 (DE 0,009) |
| 16.000–19.000 (7 evals) | +0,056 (DE 0,002) | +0,032 (DE 0,002) | −0,056 (DE 0,003) |

La brecha frente a ocho pozos se abrió durante el decaimiento de la tasa de aprendizaje y se mantuvo: +0,027 nats en el paso 10.000, +0,045 en el 13.000, +0,054 en el 16.000 y +0,056 con DE 0,0015 en los últimos 3.000 pasos. Frente a cuatro capas con ocho pozos la brecha se mantuvo entre +0,02 y +0,03 nats desde el paso 3.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio ocupa 0,2 GB, lo que sugiere que los pesos en precisión nativa caben con holgura en GPU de consumo, pero no se especifica el tipo de dato.
- GPU recomendadas: no disponibles. Durante el entrenamiento se usó una configuración con 35,0 GB de memoria pico (evaluación: 51,6 GB), compatible con A100/H100 de 80 GB.
- GPU de consumo: no se documenta; por el tamaño de pesos (0,2 GB) es plausible que quepa en tarjetas de consumo, aunque no hay confirmación.
- Opciones de despliegue: no se documentan (no hay GGUF, no hay integración con vLLM, llama.cpp, Ollama ni TGI); la librería es PyTorch y la arquitectura no es transformer, por lo que el soporte de esos motores no está garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot clean) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-CODE (este) | 50.164.435 | no disponible | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76.731.865 | no disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| L4-CODE | 76.625.361 | no disponible | 5,48 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible | no disponible | 4,96 | no disponible | No en el Hub |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a código Python de CodeParrot, por lo que el modelo refleja los sesgos y la distribución de ese corpus.
- Riesgo de alucinación: alto para un modelo de 50 M de parámetros entrenado en un dominio estrecho; no está pensado para uso general.
- Limitaciones de contexto e idioma: solo inglés; no se documenta la longitud de contexto máxima y las evaluaciones se hacen con bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no hay garantías de calidad para producción.
- Caveats para producción: no es un transformer, por lo que no hay soporte estándar en motores de inferencia habituales; no se documentan cuantizaciones; el rendimiento queda un 7,4 % por detrás del GPT-2 emparejado en perplejidad; los benchmarks son declarados por el autor y no están verificados; el estudio no estaba pre-registrado formalmente (se configuró el 2026-11-02 y se lanzó antes de escribir las llamadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección de profundidad en código: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
