# anatolicvs/openpi-libero-finetunes

## Resumen

`anatolicvs/openpi-libero-finetunes` es un repositorio de pesos que recoge tres réplicas de ajuste fino (fine-tuning) sobre los modelos vision-language-action (VLA) de Physical Intelligence publicados en el framework openpi: pi0, pi0-FAST y pi0.5. El autor, `anatolicvs`, reproduce la receta completa de entrenamiento sobre las demostraciones del benchmark LIBERO (`physical-intelligence/libero`) y evalúa tanto sus propios checkpoints como los publicados oficialmente con el mismo protocolo de 2.000 ensayos en simulador (50 por cada una de las 40 tareas).

El objetivo es verificar si las cifras de éxito reportadas por Physical Intelligence se sostienen al reentrenar los modelos con la receta pública. Los tres pesos resultantes alcanzan tasas de éxito del 92,2 % (pi0), 93,5 % (pi0-FAST) y 97,0 % (pi0.5) en el conjunto de las 40 tareas LIBERO, con intervalos de Wilson del 95 % estrechos, lo que confirma la reproducibilidad del pipeline de openpi.

Los modelos son VLA basados en transformadores que combinan percepción visual, comprensión de instrucciones en lenguaje natural y predicción de acciones motoras en robótica. El repositorio ocupa 14,9 GB en total y almacena los pesos en bfloat16 en formato Orbax, listos para ser servidos con openpi. Su relevancia actual radica en que proporciona checkpoints verificados y con estadísticas de normalización incluidas, útiles como referencia para investigación en manipulación robótica y para validar el propio pipeline de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformador; pi0 con flow matching, pi0-FAST con tokenización FAST y pi0.5 como versión mejorada de pi0 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat16 (checkpoints almacenados); el entrenador guarda en 32 bits y el servidor openpi convierte a bfloat16 al cargar |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | Orbax (bfloat16), con estadísticas de normalización en `assets/` y `results.json` y `SHA256SUMS` por carpeta |

Tamaños por checkpoint: `pi0_libero/` 5,1 GB, `pi0_fast_libero/` 4,6 GB y `pi05_libero/` 5,3 GB.

## Arquitectura y entrenamiento

Los tres modelos pertenecen a la familia de modelos visión-lenguaje-acción de Physical Intelligence. pi0 predice un bloque (chunk) de acciones mediante flow matching; pi0-FAST serializa las acciones como tokens con el tokenizador FAST y las predice secuencialmente; pi0.5 es una versión ampliada de pi0 con mejor generalización en entornos abiertos. Todos parten de los pesos base de openpi (`pi0_base`, `pi0_fast_base`, `pi05_base`) y se ajustan durante 30.000 pasos con las configuraciones respectivas de LIBERO en openpi.

Los datos de entrenamiento son las demostraciones del dataset `physical-intelligence/libero`. El ajuste de pi0 consumió 3,6 horas en 4 GPUs NVIDIA H200, con pérdida de entrenamiento que descendió de 0,181 a 0,0109 (media de los últimos 1.000 pasos); pi0-FAST, 4,0 horas y pérdida de 15,051 a 0,5601; pi0.5, 23,1 horas y pérdida de 0,088 a 0,0050. En los tres casos `nvidia-smi` mostró 130 GiB por GPU, atribuidos a la reserva anticipada de memoria de JAX (`XLA_PYTHON_CLIENT_MEM_FRACTION=0.92`) y no al consumo real del modelo. En pi0-FAST se entrenó sin la transformación delta adicional de las acciones LIBERO (issue 1047 de openpi), por lo que los pesos deben servirse con esa transformación desactivada y con las estadísticas de normalización del directorio `assets/`.

## Capacidades

- Control robótico mediante política vision-language-action: recibe observaciones visuales e instrucciones de lenguaje natural y produce acciones motoras.
- Predicción de bloques de acciones mediante flow matching (pi0 y pi0.5) o mediante generación secuencial de tokens con tokenizador FAST (pi0-FAST).
- Ejecución de tareas de manipulación de largo horizonte del benchmark LIBERO-10.
- Generalización a entornos abiertos mejorada en pi0.5.
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`).
- No dispone de tool calling, modo de razonamiento explícito ni capacidades de audio documentadas.

## Casos de uso

- Investigación en manipulación robótica: usar los checkpoints como línea base reproducible para comparar algoritmos de VLA sobre el mismo protocolo de 2.000 ensayos y las mismas 40 tareas LIBERO.
- Validación de pipelines de entrenamiento: los datos de `results.json` (pérdida, velocidad, memoria GPU) permiten verificar que una réplica propia del pipeline de openpi converge de forma comparable.
- Desarrollo de políticas robóticas en simulación: servir `pi05_libero/` con openpi para obtener la mayor tasa de éxito documentada (97,0 %) en tareas de manipulación antes de transferir a hardware real.
- Estudio de tokenización de acciones: comparar pi0-FAST (93,5 %) frente a pi0 (92,2 %) para evaluar la representación de acciones como tokens frente a flow matching en un mismo banco de pruebas.
- Benchmarking interno de laboratorios: emplear las tasas de éxito con intervalos de Wilson del 95 % como referencia estadística al evaluar nuevos checkpoints con el mismo número de ensayos.
- Evaluación de reproducibilidad científica: comparar los 226 ensayos resueltos solo por el ajuste de pi0-FAST frente a los 74 del checkpoint publicado (p < 0,0001) para analizar discrepancias entre recetas de entrenamiento.

## Benchmarks y rendimiento

Tasa de éxito en el simulador LIBERO (50 ensayos por tarea, 40 tareas, intervalos de Wilson del 95 %):

| Suite | pi0 | pi0-FAST | pi0.5 | pi0 publicado | pi0-FAST publicado | pi0.5 publicado |
|---|---|---|---|---|---|---|
| Spatial | 97,4 % [95,6; 98,5] | 95,6 % [93,4; 97,1] | 98,2 % [96,6; 99,0] | 94,8 % [92,5; 96,4] | 96,0 % [93,9; 97,4] | 98,4 % [96,9; 99,2] |
| Object | 95,8 % [93,7; 97,2] | 98,4 % [96,9; 99,2] | 99,0 % [97,7; 99,6] | 96,0 % [93,9; 97,4] | 98,4 % [96,9; 99,2] | 97,6 % [95,8; 98,6] |
| Goal | 91,6 % [88,8; 93,7] | 94,4 % [92,0; 96,1] | 97,0 % [95,1; 98,2] | 92,2 % [89,5; 94,2] | 87,6 % [84,4; 90,2] | 97,8 % [96,1; 98,8] |
| Long (LIBERO-10) | 84,2 % [80,7; 87,1] | 85,6 % [82,2; 88,4] | 93,8 % [91,3; 95,6] | 83,4 % [79,9; 86,4] | 61,6 % [57,3; 65,8] | 92,8 % [90,2; 94,8] |
| Todas (40 tareas) | 92,2 % [91,0; 93,3] | 93,5 % [92,3; 94,5] | 97,0 % [96,2; 97,7] | 91,6 % [90,3; 92,7] | 85,9 % [84,3; 87,4] | 96,7 % [95,8; 97,3] |

Resultados del test de signos de dos colas sobre los mismos 2.000 estados iniciales:

| Modelo | Solo este ajuste | Solo el publicado | p-valor |
|---|---|---|---|
| pi0 | 110 | 97 | 0,4043 |
| pi0-FAST | 226 | 74 | < 0,0001 |
| pi0.5 | 51 | 44 | 0,5384 |

Pérdida de entrenamiento (media de los últimos 1.000 pasos), tiempo y recursos:

| Modelo | Pérdida inicial | Pérdida final | Tiempo (4 × H200) |
|---|---|---|---|
| pi0 | 0,181 | 0,0109 | 3,6 h |
| pi0-FAST | 15,051 | 0,5601 | 4,0 h |
| pi0.5 | 0,088 | 0,0050 | 23,1 h |

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta; los pesos ocupan entre 4,6 y 5,3 GB en bfloat16 (más activaciones, memoria que no se cuantifica en la información disponible).
- Entrenamiento: los tres ajustes se ejecutaron en 4 GPUs NVIDIA H200 con 130 GiB visibles por GPU, valor correspondiente a la reserva anticipada de JAX (`XLA_PYTHON_CLIENT_MEM_FRACTION=0.92`) y no al consumo medido del modelo.
- GPUs recomendadas: H200 (documentadas para entrenamiento); para inferencia se cita el servidor de políticas de openpi, sin especificaciones de GPU.
- Cabeza en GPU de consumo: no disponible.
- Despliegue: servidor de políticas de openpi (`scripts/serve_policy.py` con `policy:checkpoint`, commit `215abfb`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de los tiempos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito LIBERO (40 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0 (este ajuste) | No disponible | No disponible | 92,2 % | gemma | Pesos en este repositorio |
| pi0-FAST (este ajuste) | No disponible | No disponible | 93,5 % | gemma | Pesos en este repositorio |
| pi0.5 (este ajuste) | No disponible | No disponible | 97,0 % | gemma | Pesos en este repositorio |
| pi0 / pi0-FAST / pi0.5 publicados por Physical Intelligence | No disponible | No disponible | 91,6 % / 85,9 % / 96,7 % | gemma | Checkpoints publicados en openpi |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse sobre el dataset sintético LIBERO, el dominio se restringe a las tareas y entornos de ese benchmark.
- Riesgo de alucinación: no documentado; en robótica se traduce en posibles predicciones de acción incorrectas, sin una medida de incertidumbre más allá de las tasas de éxito.
- Limitaciones de idioma: los idiomas soportados no están disponibles en la información proporcionada.
- Licencia `gemma`: impone restricciones de uso que deben revisarse antes de cualquier despliegue comercial.
- pi0-FAST requiere servir los pesos con la transformación delta de LIBERO desactivada; mantener las estadísticas normalizadas de `assets/` junto a los pesos, ya que la política las necesita.
- El checkpoint publicado de pi0-FAST falla en la mayoría de los ensayos si se evalúa con la normalización por cuantiles por defecto del código actual de openpi (issue 849); se evaluó con normalización z-score.
- La memoria de entrenamiento reportada (130 GiB por GPU) proviene de la reserva de JAX y no debe interpretarse como requisito real del modelo.
- Repositorio sin descargas ni valoraciones publicadas en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/openpi-libero-finetunes
- openpi (repositorio oficial): https://github.com/Physical-Intelligence/openpi
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
