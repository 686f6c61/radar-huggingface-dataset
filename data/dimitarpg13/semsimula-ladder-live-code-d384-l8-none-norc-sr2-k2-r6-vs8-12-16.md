# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje "conservativo" basado en mecánica lagrangiana y potenciales escalares aprendidos, sin atención, sin rutas de registro y sin campos de intercambio. Cada fuerza sobre un token es el gradiente de un potencial aprendido a contexto fijo, lo que permite una inferencia de memoria constante y una formulación física del cómputo.

El modelo tiene 8 capas, dos pozos ("wells") de rango 6 y 53.115.092 parámetros totales (14,5 millones fuera de los embeddings). Está entrenado sobre código Python de CodeParrot con un presupuesto de 315.392.000 tokens y una innovación central: el número de pasos de integración N se muestrea en cada paso de optimizador entre {8, 12, 16} sobre un tiempo de integración fijo T = 8. Esto le permite "refinarse" de forma cualificada: al ejecutarlo con más pasos pequeños sobre el mismo tiempo, computa la misma función dentro de 0,01 nats en todos los conteos de pasos entre 8 y 16, incluidos seis que nunca vio durante el entrenamiento.

Su relevancia es fundamentalmente de investigación: es un estudio de ablación pre-registrado sobre arquitecturas no-transformer, atención libre y memoria constante, con una perplexity de validación de 5,65 en código Python, un 13,9 % por detrás de un GPT-2 emparejado por presupuesto de tokens (4,96).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no-transformer, sin atención), basado en mecánica lagrangiana y potencial escalar; 8 capas, 2 pozos de rango 6, integrador BAOAB con paso variable |
| Parametros totales | 53.115.092 (14,5 M fuera de los embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("conservative language model") en el que toda fuerza aplicada a un token es el gradiente de un potencial escalar aprendido a contexto fijo, con una única excepción medida: el término straight-through de la selección top-k de la fuente del potencial de pares, que puede eliminarse en evaluación a un coste de 0,0006 nats. No hay atención, ni ruta de registro, ni campo de intercambio. El modelo usa un potencial gaussiano anisotrópico, geometría riemanniana con geodésicas de Jacobi, integración BAOAB y un espacio de Fock. La inferencia tiene memoria constante.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), los mismos lotes que su modelo padre K2-L8-R6-CODE. La innovación clave es el muestreo del número de pasos N sobre el tiempo fijo T = 8 en cada paso de optimizador, extraído de {8, 12, 16}: N = 8 en 6.525 pasos, N = 12 en 6.416 pasos y N = 16 en 6.309 pasos. Entrenar con varios conteos de pasos no añade parámetros. El entrenamiento se ejecutó en dos sesiones de Colab, con 5,5 s por paso, pico de memoria de 63,6 GB en entrenamiento y 55,4 GB en evaluación; sin gradientes no finitos ni pasos omitidos en los 385 pasos registrados. El gradiente tuvo mediana de 0,41 tras el paso 2.000, con un único pico de 3,97 en el paso 12.000 (grupo V_φ, recortado; la pérdida cayó). El monitor de fuga SCAF estuvo limpio en todas las auditorías.

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con evaluación en bloques de 512 tokens.
- Refinamiento por conteo de pasos: al subdividir las 8 capas en más pasos más pequeños sobre el mismo tiempo de integración, la función computada se mantiene dentro de 0,01 nats para N entre 8 y 16 (incluidos seis conteos no vistos en entrenamiento) y dentro de 0,08 nats a N = 32.
- Inferencia con memoria constante, sin coste cuadrático de atención.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modelo de investigación con formulación física (energía, mecánica lagrangiana); sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como banco de pruebas controlado para estudiar si las capas de una red pueden interpretarse como muestras de un flujo continuo, comparando el comportamiento con N variable frente a su padre entrenado solo a N = 8.
- Estudio de ablaciones de mecanismo: permite aislar el efecto de pozos (wells), rango y número de pasos sobre la perplexity en código, con presupuesto de tokens emparejado frente a GPT-2.
- Experimentos de memoria constante en inferencia: útil para validar despliegues donde la ventana de atención impondría un coste de memoria creciente, ya que el modelo no usa atención.
- Docencia y divulgación sobre modelos de energía: el modelo ilustra de forma concreta cómo un potencial escalar aprendido puede generar texto sin mecanismo de atención.
- Evaluación de refinamiento numérico: sirve para probar integradores (BAOAB) y esquemas de paso variable en modelos generativos, midiendo la penalización en nats al cambiar N.
- Reproducción de estudios pre-registrados: el modelo está pensado para replicar resultados de la escalera de profundidad (ladder study) en código, con métricas de salud de entrenamiento registradas.
- Generación de código en producción: no recomendado; el modelo está 13,9 % por detrás de un GPT-2 emparejado y no declara soporte de herramientas ni contexto largo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Modelo | Capas | Pozos | Rango | Entrenado a N | Perplexity asentada | Frente al GPT-2 emparejado |
|---|---:|---:|---:|---|---:|---:|
| L8-CODE | 8 | 8 | 4 | 8 | 5,35 | +8,0 % |
| K2-L8-CODE | 8 | 2 | 4 | 8 | 5,67 | +14,3 % |
| K2-L8-R6-CODE | 8 | 2 | 6 | 8 | 5,54 | +11,8 % |
| **K2-L8-R6-VS-CODE (este modelo)** | 8 | 2 | 6 | 8, 12, 16 | **5,65** | **+13,9 %** |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | — |

- Perplexity de validación en bloque 512, a N = 8, sobre los primeros 2M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero).
- Valor asentado 5,65: media de las log-perplexities de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56, 5,65, 5,74); mejor valor 5,56 en el paso 18.000.
- Penalización de refinamiento (ln(PPL_N / PPL_8) en nats, paso 18.000) para el padre entrenado solo a N = 8: +3,683 a N = 4, +0,690 a N = 6, +0,251 a N = 12. El modelo variable-step mantiene la función dentro de 0,01 nats entre N = 8 y 16 y 0,08 nats a N = 32; el padre pierde 1,3 y 1,7 nats a N = 24 y 32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 53,1 M de parámetros en fp32, los pesos ocupan unos 0,21 GB; en fp16, unos 0,11 GB.
- GPU recomendadas: no disponible. El entrenamiento usó picos de 63,6 GB (entrenamiento) y 55,4 GB (evaluación), lo que indica GPU de clase A100/H100 de 80 GB para entrenar.
- Cabe en GPU de consumo: sí, por tamaño de pesos (muy por debajo de 1 GB), aunque no se han publicado requisitos de inferencia.
- Opciones de despliegue: PyTorch (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser no-transformer y sin atención, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponible. Durante entrenamiento se registraron 5,5 s por paso con 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-L8-R6-VS-CODE (este) | 53,1 M | No disponible (evaluado a 512) | 5,65 | CC-BY-4.0 | Hugging Face |
| K2-L8-R6-CODE (padre, N = 8) | 53,1 M | No disponible | 5,54 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 53,1 M aprox. | No disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | No disponible (14,2 M fuera de embeddings) | No disponible | 4,96 | No disponible | No en el Hub |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo solo se ha entrenado con código Python de CodeParrot, por lo que hereda los sesgos y la distribución de ese corpus.
- Riesgo de alucinación: no evaluado; es un modelo de investigación sin alineación declarada (sin RLHF/DPO mencionados).
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada y las evaluaciones se hicieron con bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no se ha validado para producción.
- Caveats para producción: rendimiento 13,9 % por detrás de un GPT-2 emparejado; sin soporte declarado de tool calling, agentes ni cuantización; arquitectura no-transformer sin soporte en motores de inferencia estándar; métricas de benchmark marcadas como no verificadas; el entrenamiento se ejecutó en sesiones de Colab con relanzamientos, lo que conviene tener en cuenta al reproducir.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16
- Modelo padre K2-L8-R6-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Modelo K2-L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección "depth-on-code": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de refinamiento y variable-step: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
