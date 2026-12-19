# FatUnc6969/FORGE-2-Qwen3.5-4B

## Resumen

FORGE-2-Qwen3.5-4B es un adaptador LoRA (formato PEFT) desarrollado por FatUnc6969 sobre el modelo base Qwen/Qwen3.5-4B, especializado en diseño de robots validados mediante simulación física en MuJoCo. El modelo recibe un brief en lenguaje natural con restricciones de masa, coste, potencia y envolvente, y devuelve un diseño completo de robot: tamaño de ruedas, batalla, vía, altura libre, lastre, par y velocidad de motor, neumáticos, configuración de tracción, ángulo de arado y ajustes del controlador, junto con la aritmética de ingeniería que los justifica.

Su relevancia radica en la metodología de entrenamiento: todas las etiquetas del conjunto de datos provienen de experimentos simulados en MuJoCo (no de opiniones generadas por LLM), lo que evita el colapso observado en su predecesor FORGE-1. El adaptador ocupa 0.4 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0.4 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-4B. No se especifica en la información disponible el rango del adaptador, los módulos objetivo ni la configuración exacta de entrenamiento.

El entrenamiento se estructura en fases sucesivas sobre un conjunto de datos sintético generado por un optimizador CMA-ES que ejecuta simulaciones MuJoCo. El espacio de diseño comprende 12 campos continuos más tipo de tracción y neumático, compilados a un modelo MuJoCo con controlador de motor DC par-velocidad, retención de rumbo y control de tracción. Se cubren cuatro familias de tareas (escalada de colina, escalada de escalones, empuje tipo sumo contra un oponente resistente y arrastre de trineo), seis superficies y cinco regímenes de restricción (generoso, masa ajustada, coste, potencia y envolvente). Las fases de entrenamiento documentadas son: fase 1 con objetivos del optimizador, notas fundamentadas y filas de rediseño; fase 2a añadiendo aritmética desglosada de masa y coste; fase 2b con 2.152 filas de rediseño on-policy a partir de fallos del propio modelo; y fase 2c con el esquema borrador → comprobación honesta → revisión de notas, que elevó la puntuación en dev de 0.441 a 0.641 y redujo los diseños que violan algún límite de 66 a 13. También se probó DPO sobre 12.000 pares elegidos/rechazados, que degradó el rendimiento en dev (0.336) y no se adoptó.

## Capacidades

- Diseño de robots completos a partir de briefs en lenguaje natural con restricciones numéricas (masa, coste, potencia, envolvente).
- Generación de parámetros mecánicos: tamaño de rueda, batalla, vía, altura libre, lastre y su ubicación, par y velocidad de motor, neumáticos, disposición de tracción y ángulo de arado.
- Generación de ajustes de controlador: velocidad de crucero, rampa y control de tracción.
- Aritmética de ingeniería desglosada (masa, coste, potencia) que justifica cada decisión de diseño.
- Lectura e interpretación de informes de simulación MuJoCo para rediseñar tras un fallo (aprendizaje a partir de la pérdida).
- Bucle iterativo con simulador: tres rondas de simulación y rediseño mejoran la puntuación de 0.660 a 0.716 en test_iid.
- Especialización en cuatro familias de tareas: escalada de colina, escalada de escalones, empuje sumo y arrastre de trineo.
- No se documentan capacidades de tool calling, agentes genéricos, visión, audio ni multilingüismo.

## Casos de uso

- Diseño preliminar de rovers de exploración planetaria: dado un brief con límites de masa (por ejemplo, ≤ 18 kg), coste (≤ 900 USD) y potencia (≤ 400 W) para ascender una pared de cráter de 22° sobre regolito, el modelo devuelve el diseño mecánico completo y la aritmética que verifica el cumplimiento de cada límite.
- Generación de candidatos de diseño para optimización posterior: el modelo produce en una sola pasada el 85% de la puntuación del optimizador CMA-ES (que requiere unas 250 simulaciones por brief), por lo que sirve como inicializador eficiente de pipelines de optimización.
- Rediseño asistido tras fallo en simulación: el modelo lee el informe de MuJoCo y propone una revisión con el ahorro asociado a cada cambio, lo que añade +0.056 en test_iid y +0.074 en contextos no vistos respecto al diseño de una sola pasada.
- Exploración de compromisos entre restricciones: los cinco regímenes de restricción (masa, coste, potencia, envolvente, generoso) permiten generar variantes de un mismo robot para analizar qué parámetro limita el diseño.
- Docencia e ingeniería de diseño robótico: el modelo expone la aritmética de masa, coste y potencia detrás de cada decisión, lo que lo hace útil como herramienta de apoyo en asignaturas de diseño mecánico y robótica.
- Generación de datos sintéticos para entrenamiento: los diseños validados en simulación pueden usarse como datos etiquetados para entrenar otros modelos de diseño o controladores.
- Evaluación comparativa de tareas de ingeniería: el conjunto de 480 briefs congelados y la evaluación exclusivamente por MuJoCo permiten usar el modelo como referencia en benchmarks de diseño físico.

## Benchmarks y rendimiento

Resultados sobre 480 briefs de test congelados, puntuados exclusivamente por MuJoCo (intervalos de confianza bootstrap al 95% emparejados por brief):

| Metodo | test_iid (240) | test_ood (120) | test_ctx (120) |
|---|---|---|---|
| Optimizador CMA-ES (~250 simulaciones por brief, techo) | 0.778 | 0.411 | 0.752 |
| FORGE-2 + bucle de simulador (3 rondas) | 0.716 | 0.366 | 0.671 |
| FORGE-2, una sola pasada, sin simulador | 0.660 | 0.330 | 0.598 |
| Heuristica fisica escrita a mano | 0.556 | 0.125 | 0.515 |
| Recuperacion: 10 diseños de entrenamiento mas cercanos, primero factible | 0.546 | 0.226 | 0.553 |
| DeepSeek-V4.1-Flash (razonamiento) | 0.514 | 0.124 | 0.457 |
| Regresor gradient-boosted sobre caracteristicas del brief | 0.313 | 0.129 | 0.267 |
| Mejor diseño fijo por tarea | 0.304 | 0.077 | 0.247 |
| Qwen3.5-4B base + mismo bucle de simulador (3 rondas) | 0.126 | – | – |
| Qwen3.5-4B base (mismo prompt) | 0.040 | 0.018 | 0.074 |

Desglose por familia de tarea (test_iid, una pasada → bucle; optimizador): colina 0.823 → 0.884 (0.887) · escalones 0.575 → 0.677 (0.779) · sumo 0.521 → 0.550 (0.644) · arrastre 0.721 → 0.752 (0.801).

Comparaciones adicionales reportadas por el autor: frente al base, +0.620 [+0.570, +0.669] en test_iid; el base rompe algún límite de masa, coste, potencia o tamaño en 168 de 240 briefs frente a 15 de FORGE-2. Frente a DeepSeek-V4.1-Flash, +0.147 [+0.096, +0.198] en iid y +0.206 en OOD. En un subconjunto de 80 briefs de test_iid, GLM-5.2 queda +0.232 [+0.134, +0.333] por detrás y Qwen3.5-397B +0.342 [+0.247, +0.436] por detrás. El aprendizaje a partir de la pérdida añade +0.056 [+0.036, +0.077] en iid, +0.036 en OOD y +0.074 en ctx, todos significativos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.4 GB; el modelo base Qwen3.5-4B requiere memoria adicional para los pesos completos.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de la cuantización del modelo base Qwen3.5-4B, no documentada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo base (4B) sugiere que puede caber en GPU de consumo con cuantización adecuada, pero no se aportan datos.
- Opciones de despliegue: no se documentan (PEFT/LoRA es compatible con frameworks estándar de Hugging Face, pero no se especifica ninguno).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test_iid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE-2-Qwen3.5-4B | 4B (base) + LoRA | No disponible | 0.660 (una pasada) / 0.716 (bucle) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-4B base | 4B | No disponible | 0.040 (mismo prompt) | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash | No disponible | No disponible | 0.514 | No disponible | No disponible |
| GLM-5.2 | No disponible | No disponible | 0.232 por detrás en subconjunto de 80 briefs | No disponible | No disponible |
| Qwen3.5-397B | 397B | No disponible | 0.342 por detrás en subconjunto de 80 briefs | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en diseño de robots para las cuatro familias de tareas de MuJoCo documentadas; no se ha evaluado en otras tareas de ingeniería ni de propósito general.
- El rendimiento en contextos no vistos (test_ctx: 0.598 una pasada, 0.671 con bucle) y en física OOD (0.330 / 0.366) es notablemente inferior al de iid (0.660 / 0.716), lo que indica menor generalización fuera de la distribución de entrenamiento.
- El modelo depende del simulador MuJoCo para la validación física; sin el bucle de simulación, la puntuación cae de 0.716 a 0.660 y los diseños que violan límites aumentan.
- Riesgo de alucinación en la aritmética de ingeniería: la fase 2a del entrenamiento mostró que el modelo podía calcular correctamente la masa ("-> 16.47 kg") y aun así declarar "dentro del límite de 13 kg"; la fase 2c mitiga este problema pero no lo elimina.
- El conjunto de datos de entrenamiento es sintético y generado por un optimizador CMA-ES; los diseños pueden reflejar sesgos del espacio de diseño y de las superficies simuladas.
- No se documentan sesgos lingüísticos ni culturales, ni el comportamiento en idiomas distintos del inglés.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del modelo base Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por parte de la comunidad.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni opciones de despliegue, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B
- Vídeo comparativo base vs FORGE-2: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B/resolve/main/assets/forge2_vs_base.mp4
- Vídeo de aprendizaje desde simulación: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B/resolve/main/assets/forge2_learns_from_simulation.mp4
- Visualización de resultados: https://huggingface.co/datasets/FatUnc6969/FORGE-2-robot-design-data/resolve/main/assets/visualize_test_results.png
- Dataset de diseño de robots: https://huggingface.co/datasets/FatUnc6969/FORGE-2-robot-design-data
