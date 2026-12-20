# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2

## Resumen

semsimula-ladder-live-code-d384-l8-none-norc-sr2 (L8-CODE) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, un estudio de ablation sobre modelos conservativos de lenguaje (language models con potencial escalar y mecánica lagrangiana) entrenados sobre código Python del dataset CodeParrot. El modelo tiene 76.731.865 parámetros y 8 capas, y es el punto de mayor profundidad de una colección ("ladder") que compara 2, 4 y 8 capas manteniendo fijo el tiempo total de integración T = L · Δt = 8.

A diferencia de un transformer, no usa atención: cada capa avanza los estados de token mediante un paso Δt de un flujo amortiguado de segundo orden en un potencial aprendido (formulación tipo BAOAB con potencial gaussiano anisotrópico y geometría riemanniana). El objetivo del estudio es medir si la profundidad ayuda en código bajo un presupuesto de tokens idéntico (315.392.000 tokens). El resultado declarado es que sí ayuda, con rendimiento decreciente: perplejidad de validación 5,35 frente a 5,48 en 4 capas y 6,00 en 2 capas, cerrando el 60% de la brecha con un GPT-2 emparejado (4,96).

Es relevante ahora como evidencia empírica reproducible (pre-registrada, con evaluaciones emparejadas paso a paso) sobre alternativas no-transformer con memoria constante en inferencia, un área de interés creciente para despliegues con requisitos de memoria acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; flujo conservativo de segundo orden (BAOAB) en potencial escalar aprendido, con métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | 76.731.865 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de SemSimula y se describe como un "conservative language model" basado en un potencial escalar V_θ con un banco de pozos compartido entre capas, más V_φ y canales de contexto. Cada capa aplica un paso Δt de un integrador BAOAB sobre un flujo amortiguado de segundo orden; con 8 capas y Δt = 1 se mantiene el tiempo total de integración T = 8, de modo que la profundidad añade pasos de integración, no capacidad. Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los 159.756 parámetros adicionales respecto a SO-CODE (2 capas) corresponden al código de profundidad de las seis capas nuevas (11.520), sus escalas V_φ (6) y sus compuertas de destrucción de registro (148.230), que no tienen camino hacia los tokens en este modelo solo conservativo. La inferencia tiene memoria constante por construcción (attention-free).

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de codeparrot/codeparrot-clean-train, con el schedule WSD de la colección durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. SO-CODE, L4-CODE y L8-CODE parten del paso 0 con semilla 0 y los mismos batches, por lo que sus evaluaciones están emparejadas paso a paso. La validación se hizo sobre los primeros 2 millones de tokens de codeparrot/codeparrot-clean-valid con split a nivel de fichero (ningún fichero aparece en train y valid). No se menciona RLHF ni DPO. El entrenamiento se ejecutó en dos sesiones de Colab (29,5 h, 5,5 s por paso con checkpointing de capas), con reanudación en el paso 15.500 y el sampler de batches restaurado. Se registraron 34 de 45 pasos con norma de gradiente no finita entre los pasos 1.400 y 3.600 (actualizaciones omitidas, causa no diagnosticada; ninguno después del paso 3.600).

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación declarada de 5,35 en bloques de 512 tokens.
- Inferencia con memoria constante (sin atención, sin caché KV creciente con la longitud).
- Estudio controlado de profundidad: misma arquitectura y presupuesto de tokens que las variantes de 2 y 4 capas.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente multi-paso documentadas.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de datos reproducible (semilla 0, batches compartidos, evaluaciones emparejadas) para estudiar el efecto de la profundidad en modelos conservativos frente a transformers de igual profundidad.
- Experimentos de ablation de mecanismos: comparar L8-CODE con SO-CODE (2 capas), L4-CODE (4 capas), FOCK-CODE (ruta de registro Fock) y FO-b-CODE (flujo de primer orden) aísla el efecto de cada componente bajo presupuesto de tokens idéntico.
- Prototipado de inferencia con memoria acotada: al ser attention-free, permite medir el coste real de generar secuencias largas sin caché KV, útil para validar hipótesis de despliegue en dispositivos con memoria limitada.
- Evaluación de modelos de lenguaje sobre código: su perplejidad en CodeParrot clean (validación, bloques de 512) puede usarse como línea base para comparar tokenizadores, schedules o inicializaciones en tareas de modelado de código Python.
- Docencia y divulgación: el modelo y su colección documentan de forma explícita el diseño experimental (pre-registro, salud del entrenamiento, análisis emparejado) y sirven como ejemplo práctico de metodología de ablation.
- Reproducción de resultados: con 0,3 GB de pesos en PyTorch y licencia CC-BY-4.0, es viable reproducir las evaluaciones de perplejidad en hardware modesto para verificar los números declarados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Capas | Δt | Perplejidad asentada | Frente a la profundidad anterior | Frente a SO-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE (línea base) | 2 | 4 | 6,00 | — | — |
| L4-CODE | 4 | 2 | 5,48 | −8,5% | −8,5% |
| L8-CODE (este modelo) | 8 | 1 | 5,35 | −2,4% | −10,7% |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4,96 | — | −17,3% |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | — | −5,6% |
| FO-b-CODE | 2 | — | 6,55 | — | +9,2% |

Métrica: perplejidad de validación en bloque 512 sobre los primeros 2 millones de tokens de codeparrot/codeparrot-clean-valid (split a nivel de fichero). La cifra asentada de L8-CODE es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,26; 5,36; 5,45); mejor valor 5,26 en el paso 18.000.

Diferencias emparejadas por paso (media de la diferencia en log-perplejidad, nats, con desviación estándar):

| Pasos | L8-CODE − L4-CODE | L8-CODE − SO-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | +0,362 (SD 0,073), +43,6% | +0,069 (SD 0,054), +7,1% |
| 8.000–13.000 (11 evals) | +0,001 (SD 0,011), +0,1% | −0,098 (SD 0,006), −9,3% |
| 16.000–19.000 (7 evals) | −0,024 (SD 0,002), −2,4% | −0,112 (SD 0,003), −10,6% |

El modelo va por detrás al principio, iguala a 4 capas hacia el paso 8.000 y se adelanta desde el paso 10.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,7 M de parámetros, los pesos en fp32 ocupan unos 0,3 GB (tamaño del repo), por lo que la inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en dos sesiones de Google Colab (entorno no detallado en la información disponible).
- Cabe en GPU consumer: sí, por tamaño de parámetros; el modelo declara inferencia con memoria constante al ser attention-free.
- Opciones de despliegue: la model card solo indica PyTorch (library_name: pytorch). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, 5,5 s por paso con checkpointing de capas en Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Perplejidad (CodeParrot clean, bloque 512) | Licencia / disponibilidad |
|---|---:|---:|---:|---|
| L8-CODE (este modelo) | 76.731.865 | 8 | 5,35 | CC-BY-4.0, en el Hub |
| SO-CODE | 76.572.109 | 2 | 6,00 | CC-BY-4.0, en el Hub |
| L4-CODE | no disponible | 4 | 5,48 | CC-BY-4.0, en el Hub |
| GPT-2 emparejado (8 capas, d = 384) | no disponible | 8 | 4,96 | no en el Hub |
| FOCK-CODE | no disponible | no disponible | 5,66 | no en el Hub |

La comparación relevante es interna a la colección: L8-CODE cierra el 60% de la brecha de SO-CODE frente al GPT-2 emparejado (4 capas cerraba el 47%) y mantiene una brecha del 8,0% a igual profundidad. No se dispone de comparación con modelos públicos de código de tamaño similar.

## Limitaciones y advertencias

- Es un modelo de investigación: la model card lo etiqueta como "research" y no documenta uso en producción ni evaluación en tareas downstream (solo perplejidad).
- Solo inglés y solo entrenado en código Python de CodeParrot; no hay evidencia de generalización a otros lenguajes de programación o idiomas naturales.
- Riesgo de alucinación: no evaluado; al ser un modelo de 76,7 M de parámetros y sin ajuste por instrucciones, la generación libre de código puede ser incoherente.
- Sin soporte documentado de tool calling, agentes, chat ni instrucciones; el pipeline es text-generation puro.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El entrenamiento tuvo 34 de 45 pasos con norma de gradiente no finita entre los pasos 1.400 y 3.600 (actualizaciones omitidas, causa no diagnosticada), lo que puede afectar la reproducibilidad exacta.
- El entrenamiento se reanudó en el paso 15.500; aunque el autor reporta correlación de cambios paso a paso de 0,991 tras la reanudación (0,994 antes), la ejecución no fue continua.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se ofrecen garantías ni evaluación de seguridad.
- Longitud de contexto máxima no documentada; las evaluaciones usan bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE (2 capas, línea base): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (4 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "depth-on-code" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
