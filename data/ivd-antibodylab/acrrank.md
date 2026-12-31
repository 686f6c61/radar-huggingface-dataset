# IVD-AntibodyLab/acrrank

## Resumen

ACRRank es el componente de ranking de candidatos condicionado por antígeno del flujo de trabajo AbGROLoop, desarrollado por IVD-AntibodyLab. El repositorio contiene un único fichero de inferencia, `AbGROLoop_ACRRank_ranker.pt`, que ordena candidatos dentro de un mismo grupo específico de antígeno para apoyar tareas de diseño de anticuerpos. Es relevante porque no funciona como un modelo aislado, sino como una pieza de un pipeline cerrado con dependencias fijadas por versión.

El modelo no es un generador de texto ni un modelo de lenguaje general: no se publican parámetros, arquitectura base propia ni ventana de contexto convencional. Para ejecutarse requiere el checkpoint oficial exacto ESMC 600M de diciembre de 2024 y las instantáneas fijas de PALM antibody RoFormer Heavy y Light registradas en el lock de la release de GitHub de AbGROLoop; el runtime verifica cada fichero antes de cargarlo.

La salida es una ordenación relativa dentro de cada grupo de antígeno: el rango 1 indica la predicción más fuerte dentro de ese grupo. Las puntuaciones internas no están calibradas como afinidades y no deben compararse entre grupos de antígenos distintos. La licencia AbGROLoop Use-Only License 1.0 permite uso sin modificar, pero prohíbe modificación y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ranker de inferencia sobre ESMC 600M y PALM antibody RoFormer Heavy/Light) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | abgroloop-use-only-1.0 (licencia "other", uso sin modificar permitido; modificacion y redistribucion prohibidas) |
| Formato de pesos | `.pt` (PyTorch), fichero `AbGROLoop_ACRRank_ranker.pt` |

## Arquitectura y entrenamiento

La información disponible indica que ACRRank es un ranker de inferencia condicionado por antígeno que depende de dos componentes externos con versión bloqueada: el checkpoint ESMC 600M de diciembre de 2024 y las instantáneas fijas de PALM antibody RoFormer Heavy y Light. El runtime comprueba todos los ficheros requeridos antes de cargarlos, lo que implica un contrato de reproducibilidad estricto basado en el lock de la release de GitHub de AbGROLoop.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El checkpoint contiene únicamente los pesos del ranker: no incluye ejemplos de entrenamiento, estado del optimizador, rutas locales ni pesos base de terceros. El procesamiento se realiza por lotes limitados por la memoria de la GPU sobre el conjunto completo de candidatos validados; el tamaño de lote no descarta filas, de modo que todos los supervivientes conservan su rango dentro del antígeno en `AbGROLoop_ranking.csv`.

## Capacidades

- Ranking de candidatos de anticuerpos condicionado por antígeno dentro de un mismo grupo.
- Asignación de rangos relativos por grupo: rango 1 equivale a la predicción más fuerte del grupo.
- Procesamiento del conjunto completo de candidatos validados por lotes de memoria GPU sin descartar filas.
- Integración en el flujo de trabajo completo de AbGROLoop, con verificación de ficheros y lock de versión.
- Exportación de rangos intra-antígeno a `AbGROLoop_ranking.csv`.
- Generación de texto: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Priorización de bibliotecas de anticuerpos candidatos: dentro de un mismo antígeno, ACRRank ordena todos los candidatos validados y permite seleccionar los de rango más alto para validación experimental posterior, conservando el rango de cada candidato en `AbGROLoop_ranking.csv`.
- Filtrado en pipelines de diseño computacional: integrado en el flujo AbGROLoop, actúa como etapa de ranking tras la generación de candidatos, sin eliminar filas del conjunto validado y manteniendo la trazabilidad de cada superviviente.
- Selección de variantes para ensayos de unión: al ordenar candidatos por antígeno, permite reducir el número de variantes a sintetizar priorizando las de rango superior dentro de cada grupo.
- Reproducción de resultados publicados: el lock de versión y la verificación de ficheros (ESMC 600M diciembre 2024 y PALM antibody RoFormer Heavy/Light) permiten reproducir exactamente los rankings reportados con la revisión del modelo fijada.
- Evaluación comparativa interna de campañas de diseño: para un mismo antígeno, se pueden comparar ordenaciones entre rondas de candidatos, siempre que no se comparen puntuaciones entre grupos de antígenos distintos.
- Control de calidad en entornos de investigación con GPU: el procesamiento por lotes ajustado a la memoria GPU permite ejecutar el ranking sobre pools grandes de candidatos sin pérdida de filas, manteniendo el orden relativo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de ESMC 600M y de PALM antibody RoFormer Heavy/Light, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible; el modelo se ejecuta en GPU y procesa los candidatos en lotes limitados por la memoria de la GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante el flujo de trabajo AbGROLoop y el fichero `AbGROLoop_ACRRank_ranker.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. ACRRank es un ranker específico de anticuerpos condicionado por antígeno, acoplado al flujo AbGROLoop y con dependencias de versión bloqueadas (ESMC 600M diciembre 2024 y PALM antibody RoFormer Heavy/Light), por lo que no se dispone de alternativas equivalentes con datos verificables para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACRRank (AbGROLoop) | no disponible | no disponible | no disponible | abgroloop-use-only-1.0 | Hugging Face (repo vacío de 0.0 GB; solo fichero de inferencia referenciado) |
| Alternativas comparables | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- Las puntuaciones internas no están calibradas como afinidades y no deben compararse entre grupos de antígenos distintos.
- El rango 1 es una ordenación relativa dentro del grupo, no un umbral absoluto de afinidad.
- Las predicciones son evidencia computacional y requieren validación independiente.
- El uso correcto exige el flujo de trabajo completo de AbGROLoop y conservar la revisión del lock del modelo junto a los resultados reportados.
- La licencia AbGROLoop Use-Only License 1.0 permite el uso sin modificar, pero prohíbe la modificación y la redistribución.
- El ranker requiere el checkpoint oficial exacto ESMC 600M de diciembre de 2024 y las instantáneas fijas de PALM antibody RoFormer Heavy y Light; cualquier otra versión no está soportada por el runtime.
- El repositorio en Hugging Face figura con tamaño de 0.0 GB y sin descargas ni likes, por lo que la disponibilidad efectiva de los pesos debe verificarse en la release de GitHub.
- No se dispone de información sobre sesgos, idiomas soportados, cuantizaciones ni latencia.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de sobreinterpretar los rankings como estimaciones cuantitativas de afinidad.

## Enlaces

- Hugging Face: https://huggingface.co/IVD-AntibodyLab/acrrank
- Licencia (GitHub): https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
- Repositorio GitHub AbGROLoop: https://github.com/IVD-AntibodyLab/AbGROLoop
