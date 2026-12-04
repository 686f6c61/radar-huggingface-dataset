# Dongkkka/groot_n17_task1059_v3_catd_15k

## Resumen

`Dongkkka/groot_n17_task1059_v3_catd_15k` es un checkpoint de política robótica (policy checkpoint) construido sobre la arquitectura Gr00tN1d7 y publicado por el usuario Dongkkka en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un modelo de control visomotáctil entrenado para una tarea concreta de manipulación robótica: `Task_001059_BGF_right_hand_tape` sobre el robot humanoide ROBOTIS AI Worker SH5 Rev1. El pipeline declarado es `robotics` y el checkpoint incorpora entrada táctil además de la observación visual y propioceptiva.

El modelo se enmarca en el trabajo descrito por el autor como "Current-Anchored Thermal De-Drifting (CATD)" para IJCAI 2027, una técnica de preprocesado táctil que ancla la señal a cero para reducir la deriva térmica de los sensores. El checkpoint corresponde a la variante `catd` de la ablación, con `use_tactile=true`, y se distribuye como pesos safetensors en 3 shards con un total de 3.144.022.064 parámetros (aproximadamente 3,14 mil millones) y un tamaño de repositorio de 12,6 GB.

Su relevancia es acotada y muy específica: es un artefacto de investigación reproducible para una tarea y un robot determinados, con garantías declaradas de ausencia de fuga temporal entre entrenamiento y test. No es un modelo de propósito general ni está pensado para reutilización fuera de su dominio robótico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (identificador `groot`), política visomotáctil |
| Parámetros totales | 3.144.022.064 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards) |

## Arquitectura y entrenamiento

La arquitectura declarada es `groot`, correspondiente a la familia Gr00tN1d7, un modelo de política para control robótico que consume observaciones visuales, propioceptivas y táctiles y produce acciones. El contrato verificado del checkpoint es `{"arch": "groot", "use_tactile": true, "shards": 3}`, lo que confirma la entrada táctil y el empaquetado en tres fragmentos safetensors. No se detalla en la información disponible el número de capas, dimensión oculta ni el mecanismo interno de atención.

El entrenamiento se realizó exclusivamente sobre el tramo cronológico `chron 15..82`, que comprende 68 episodios y 30.513 frames. El split de test de alta temperatura fuera de distribución (`chron 0..14`, 15 episodios) se mantiene separado con una fuga declarada del 0,0 %. Para el modo `catd` se empleó el frontend táctil `Dongkkka/task1059_paperstudy_catd_frontend` con anclaje a cero (`G2_L2_plus_URDF_Jac`, CATD v2). El autor indica convergencia completa con scheduler de tasa de aprendizaje coseno y paridad anti-colapso mediante `proprio_dropout=0.25` idéntico en las variantes `catd`, `raw` y `no_tactile`. El checkpoint se distribuye sin optimizador, scheduler ni checkpoints intermedios, y se declara compatible al 100 % con inferencia `cyclo_intelligence`.

## Capacidades

- Control robótico de manipulación para la tarea `Task_001059_BGF_right_hand_tape` sobre ROBOTIS AI Worker SH5 Rev1.
- Fusión de entrada táctil con observación visual y propioceptiva (`use_tactile=true`).
- Preprocesado táctil CATD v2 con anclaje a cero para mitigar la deriva térmica del sensor.
- Inferencia compatible con el runtime `cyclo_intelligence` en formato limpio (sin estado de entrenamiento).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; no aplican a este artefacto.

## Casos de uso

- Reproducción de experimentos CATD: el checkpoint sirve como referencia `catd` para comparar contra las variantes `raw` y `no_tactile` en la ablación del paper, gracias a la paridad de `proprio_dropout=0.25` entre las tres.
- Evaluación de generalización fuera de distribución: el split `chron 0..14` de alta temperatura permite medir la robustez de la política ante condiciones térmicas no vistas, con fuga declarada del 0,0 %.
- Despliegue en el robot ROBOTIS AI Worker SH5 Rev1: la política puede cargarse en el runtime `cyclo_intelligence` para ejecutar la tarea de cinta en la mano derecha.
- Estudio de sensores táctiles: al usar el frontend `G2_L2_plus_URDF_Jac`, el modelo permite analizar el impacto del anclaje a cero en la señal táctil frente a la deriva térmica.
- Base para ajuste fino en tareas análogas: sus 3,14 mil millones de parámetros y su licencia Apache 2.0 permiten partir de este checkpoint para reentrenar en tareas de manipulación relacionadas.
- Validación de pipelines de datos: el reparto cronológico estricto y el recuento de 30.513 frames lo convierten en un caso de prueba para verificar herramientas de gestión de datasets robóticos sin fuga temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 3,14 mil millones de parámetros en fp16 ocuparían en torno a 6,3 GB de pesos, y en fp32 unos 12,6 GB, cifra que coincide con el tamaño del repositorio; a ello habría que sumar el coste de las observaciones visuales y táctiles.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; por tamaño de pesos, una GPU con 12-16 GB de VRAM podría albergarlos en precisión reducida, pero no se confirma compatibilidad ni rendimiento.
- Opciones de despliegue: runtime `cyclo_intelligence` (declarado compatible al 100 %); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma familia Gr00tN1d7 ni resultados comparables para las variantes `raw` y `no_tactile`, más allá de su mención en la ablación.

## Limitaciones y advertencias

- Modelo de política específico de una única tarea (`Task_001059_BGF_right_hand_tape`) y un único robot (ROBOTIS AI Worker SH5 Rev1); no es reutilizable directamente en otras tareas o plataformas.
- Sin capacidades de lenguaje: no procesa ni genera texto, por lo que no debe evaluarse con benchmarks de NLP.
- El rendimiento fuera del tramo térmico de entrenamiento (`chron 15..82`) no está cuantificado en la información disponible, pese a la garantía de ausencia de fuga.
- Riesgo de sobreajuste al entorno de recogida de datos: 68 episodios y 30.513 frames son un volumen reducido.
- Dependencia del frontend táctil CATD v2 (`Dongkkka/task1059_paperstudy_catd_frontend`); un preprocesado distinto puede degradar el comportamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación posterior a la actual, lo que sugiere un artefacto de investigación no validado por la comunidad.
- No se documentan sesgos, pero al tratarse de un modelo robótico los riesgos se trasladan a la seguridad física durante la ejecución de la política.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/groot_n17_task1059_v3_catd_15k
- Frontend táctil CATD v2: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
