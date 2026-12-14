# cycloevan/capa-ml

## Resumen

capa-ml es un repositorio de artefactos de investigación publicado en Hugging Face por el usuario cycloevan, no un modelo de lenguaje generativo en el sentido habitual. Contiene salidas de experimentos por fases (step1, step2, pilots, gate, eda_*), tablas derivadas, memorias de características en formato memmap de EMBER-PE y, a partir del Step 3, modelos entrenados. El repositorio se presenta explícitamente como una copia de seguridad privada de un proyecto de análisis de malware basado en capa y en el conjunto de datos EMBER2024.

El interés técnico del artefacto reside en su pipeline: extracción de huellas capa sobre binarios PE, ingeniería de características compatible con EMBER y entrenamiento de clasificadores para detección y atribución de malware. El repositorio no ejecuta ni almacena binarios; solo guarda datos derivados y pesos de modelos. La información pública disponible es muy limitada: no se documentan arquitecturas concretas, hiperparámetros, métricas ni el contenido exacto de cada checkpoint.

Dado que el repositorio ocupa 49,5 GB y alberga checkpoints entrenados, es relevante para equipos de seguridad que quieran reproducir o auditar el pipeline, pero no debe confundirse con un modelo conversacional ni con un clasificador listo para producción: la model card no describe la tarea exacta, el formato de los pesos ni las condiciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificadores de malware sobre características capa/EMBER, detalles no publicados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no aplica a un clasificador de características) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other (sin términos concretos publicados) |
| Formato de pesos | no disponible (el repositorio contiene `models/` y memorias memmap de EMBER-PE, pero no se especifica el formato de serialización) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de los modelos entrenados. El pipeline descrito trabaja sobre EMBER2024 y EMBER2024-capa, con tablas derivadas de metadatos binarios, huellas capa y una memoria de características EMBER-PE en formato memmap. Esto sugiere un enfoque clásico de aprendizaje supervisado sobre características tabulares o vectorizadas de binarios PE, posiblemente con modelos de gradient boosting o redes poco profundas, pero no se confirma en la documentación.

El repositorio organiza el trabajo en fases (step1, step2, pilots, gate, eda_*, step3) y registra cada copia de seguridad mediante `experiments/hf_backup.py`, con manifiestos JSON que incluyen sha256 por fichero y un log paralelo en `results/hf_backup_log.jsonl`. No se documentan volúmenes de entrenamiento, composición del dataset, técnicas de aumento de datos ni procesos de ajuste fino. Tampoco se indica si hubo validación cruzada, calibración o evaluación con muestras fuera de distribución.

## Capacidades

- Clasificación de binarios PE a partir de características derivadas (huellas capa y features EMBER-PE), según la estructura del repositorio.
- Extracción y almacenamiento de huellas capa como parte del pipeline de datos.
- Generación de tablas derivadas de metadatos de binarios y memorias de características reutilizables.
- Versionado reproducible de experimentos mediante manifiestos con hashes sha256 y registro de commits de git.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Detección de malware en pipelines de análisis estático: usar los clasificadores entrenados sobre características capa/EMBER para puntuar binarios PE sospechosos antes de su ejecución en sandbox, reduciendo el volumen que llega al análisis dinámico.
- Enriquecimiento de alertas SOC: integrar las puntuaciones del modelo como señal adicional en reglas de correlación, aprovechando las huellas capa para explicar qué capacidades del binario motivan la clasificación.
- Investigación académica en seguridad: reproducir el pipeline de características EMBER2024-capa y comparar clasificadores sobre el mismo conjunto de datos, usando los manifiestos para garantizar reproducibilidad.
- Auditoría de artefactos de un proyecto interno: el repositorio sirve como copia de seguridad versionada de resultados y modelos, útil para revisar la evolución de las métricas entre fases (step1, step2, step3).
- Construcción de un corpus etiquetado: reutilizar las tablas derivadas y las memorias memmap para entrenar modelos propios sin repetir la extracción de características.
- Formación de analistas: emplear las salidas EDA y las huellas capa como material didáctico sobre cómo se describen las capacidades de un binario malicioso.
- Control de calidad de un pipeline de malware: validar que las nuevas versiones de extracción de características producen hashes y distribuciones coherentes con los manifiestos previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura real de los checkpoints, que no se documenta.
- GPU recomendadas: no disponible; si los modelos son clasificadores tabulares, la inferencia puede ejecutarse en CPU sin GPU.
- Cabe en GPU de consumo: no confirmado; probablemente sí para clasificadores ligeros, pero no hay datos que lo respalden.
- Opciones de despliegue: no documentadas; el repositorio incluye memorias memmap de EMBER-PE que requieren gestión de memoria en disco y mapeo en RAM, lo que condiciona el despliegue.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 49,5 GB, por lo que la descarga y el versionado local requieren espacio significativo en disco.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cycloevan/capa-ml | Artefactos de investigación en análisis de malware (capa + EMBER2024) | No aplica | other | Hugging Face, 0 descargas, 0 likes |
| EMBER2024 (dataset) | Conjunto de datos de características de malware | No aplica | Según publicación original | Hugging Face |
| capa (herramienta) | Framework de análisis de capacidades de binarios | No aplica | Según proyecto original | GitHub |
| Modelos de detección de malware sobre EMBER | Clasificadores supervisados | No aplica | Variables | Repositorios académicos |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card describe el repositorio como una copia de seguridad privada; no es un modelo publicado con documentación de uso ni garantías de soporte.
- No se especifican la arquitectura, los hiperparámetros ni las métricas de los checkpoints, lo que impide evaluar su calidad y reproducibilidad sin acceso al repositorio de código, que figura como privado.
- La licencia "other" no concreta condiciones de uso comercial, redistribución ni atribución; debe contactarse con el autor antes de cualquier uso en producción.
- Los datos derivados provienen de EMBER2024 y EMBER2024-capa; cualquier sesgo del conjunto original (composición temporal, familias de malware sobrerrepresentadas, sesgo geográfico) se hereda en los modelos.
- Riesgo de falsos positivos y negativos en detección de malware: no hay métricas publicadas de precisión, recall ni tasas de error por familia.
- El rendimiento puede degradarse frente a binarios ofuscados, empaquetados o de familias no presentes en el entrenamiento; no se documenta evaluación fuera de distribución.
- El repositorio incluye memorias memmap de gran tamaño; su manejo incorrecto puede provocar errores de mapeo o consumo excesivo de disco.
- No se documenta ningún proceso de ejecución de binarios; el autor afirma que no se ejecuta ni almacena ningún binario, lo que limita el análisis a características estáticas.
- No hay información sobre idiomas, contexto conversacional ni capacidades generativas: no debe emplearse como modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cycloevan/capa-ml
- Repositorio de código (privado según la model card): https://github.com/seok-hee97/capa-ml
- Conjunto de datos EMBER2024 en Hugging Face: no disponible en la información proporcionada
- Conjunto de datos EMBER2024-capa en Hugging Face: no disponible en la información proporcionada
- Herramienta capa (GitHub): no disponible en la información proporcionada
- Paper de EMBER2024: no disponible en la información proporcionada
