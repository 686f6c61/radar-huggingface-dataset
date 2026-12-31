# cycloevan/capa-ml

## Resumen

`capa-ml` (ID `cycloevan/capa-ml`) es un repositorio de Hugging Face que actúa como copia de seguridad privada de los artefactos de investigación de un proyecto de análisis de malware basado en la herramienta `capa` de Mandiant. El autor es el usuario `cycloevan`, vinculado a un repositorio de GitHub privado (`seok-hee97/capa-ml`) cuya rama activa es `research/capa-feature-layer`.

El repositorio no contiene una model card convencional ni describe un modelo desplegable: agrupa salidas de experimentos (`results/`), tablas procesadas (`data/processed/`), manifiestos de copia (`manifests/`) y, a partir del paso 3, modelos entrenados (`models/`). El objetivo declarado es el entrenamiento de clasificadores sobre características extraídas con `capa` y sobre el conjunto de datos EMBER2024 / EMBER2024-capa, disponible en el Hub de Hugging Face y no copiado en este repo.

Su relevancia es limitada fuera del proyecto: el repositorio no documenta arquitectura, hiperparámetros, métricas de evaluación ni instrucciones de uso, y la licencia figura como `other` sin texto asociado. Con 89,8 GB de tamaño y ninguna descarga registrada, debe tratarse como un archivo de trabajo, no como un artefacto listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio almacena artefactos de experimentos y modelos entrenados sin describir su arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (los archivos se agrupan por directorios: `results/`, `data/processed/`, `models/`, `manifests/`) |

## Arquitectura y entrenamiento

No se documenta una arquitectura concreta. Los directorios dejan entrever un flujo experimental por fases: `results/step1/`, `results/step2/`, `results/pilots/`, `results/gate/`, `results/eda_*` y `results/step3/`. En `data/processed/` se almacenan tablas derivadas, entre ellas metadatos binarios, huellas generadas por `capa` (fingerprints) y un memmap de características de EMBER-PE. Los modelos entrenados aparecen únicamente a partir del paso 3 (`models/`).

Los datos de origen son EMBER2024 y EMBER2024-capa, disponibles en el Hub de Hugging Face y no incluidos en el repositorio. La model card afirma explícitamente que «ningún binario se ejecuta ni se almacena». Cada copia se realiza mediante `experiments/hf_backup.py` y se registra en `manifests/` con hashes sha256; la última copia documentada es `manifests/20261231T075441Z_08b8b70.json`, correspondiente al commit git `08b8b70` (157 archivos, 1,11 GB dentro del ámbito de la copia). No hay información sobre número de tokens, composición del dataset de entrenamiento, técnicas de ajuste (RLHF, DPO) ni innovaciones de inferencia.

## Capacidades

- Análisis estático de ficheros PE mediante características derivadas de `capa` (extracción de reglas de capacidades).
- Procesamiento de características de formato EMBER (metadatos binarios, memmaps EMBER-PE).
- Almacenamiento y versionado de salidas experimentales por fases (`step1`, `step2`, `pilots`, `gate`, `eda_*`, `step3`).
- Trazabilidad de copias de seguridad mediante manifiestos JSON con sha256 por archivo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de malware PE: el repositorio aloja las tablas de características derivadas (huellas de `capa` y memmap EMBER-PE) que servirían de entrada a un clasificador entrenado en el paso 3; se usaría como fuente de datos preprocesados para reproducir o continuar los experimentos.
- Auditoría de reproducibilidad de experimentos: los manifiestos con sha256 y el registro `results/hf_backup_log.jsonl` permiten verificar que las salidas de cada fase coinciden bit a bit con las de una ejecución dada.
- Investigación sobre detección basada en capacidades de `capa`: al separar `results/` por fase, un investigador puede comparar el rendimiento de distintas configuraciones de extracción de características sin reejecutar el pipeline completo.
- Trazabilidad de cadenas experimentales: el mapeo entre commits git (`08b8b70`) y copias en el Hub permite reconstruir qué versión del código produjo cada conjunto de modelos o tablas.
- Punto de partida para entrenamiento en entornos sin acceso a los binarios originales: como EMBER2024 no se copia en el repositorio, el flujo evita distribuir muestras ejecutables y trabaja únicamente con características derivadas.
- Integración en un pipeline de análisis de malware offline: los modelos de `models/`, una vez documentados, podrían servir como etapa de clasificación previa sobre características de `capa` antes de un análisis dinámico en sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, AUC, F1 ni comparativas con otros sistemas de detección.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la arquitectura de los modelos almacenados en `models/`, que no se describe.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: no disponible; el repositorio no documenta servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) ni scripts de carga de modelos.
- Almacenamiento: el repositorio ocupa 89,8 GB, por lo que la descarga completa exige espacio en disco considerable; la última copia registrada cubre 1,11 GB en 157 archivos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cycloevan/capa-ml | Repositorio de artefactos de experimentos (malware, capa, EMBER2024) | No disponible | No aplica | other | Hugging Face Hub |
| EMBER2024 / EMBER2024-capa | Conjuntos de datos de características para análisis de malware PE | No aplica | No aplica | No disponible en la información proporcionada | Hugging Face Hub (fuente de datos citada) |
| Alternativas de clasificación de malware PE con características de `capa` | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de información sobre otros modelos comparables en la documentación consultada.

## Limitaciones y advertencias

- No existe model card funcional: no se describen arquitectura, entrenamiento, evaluación ni uso previsto, lo que impide validar su comportamiento.
- La licencia figura como `other` sin texto de licencia asociado; no se puede determinar si el uso comercial está permitido.
- El repositorio se presenta como «copia de seguridad privada» de un proyecto con repositorio de GitHub privado; el código de entrenamiento no es accesible al público.
- No se almacenan binarios, pero tampoco se garantiza que los archivos incluidos no contengan datos sensibles derivados de muestras de malware.
- La copia más reciente procede de una rama con cambios sin confirmar (`uncommitted changes`), por lo que el estado del repositorio puede no ser reproducible contra un commit limpio.
- Ausencia total de métricas: cualquier uso en producción requeriría reentrenar y evaluar los modelos, asumiendo riesgo de falsos positivos y negativos no cuantificado.
- El tamaño de 89,8 GB frente a 1,11 GB documentados en la última copia sugiere historial acumulado de varias copias, lo que dificulta identificar el estado canónico.
- Riesgo de alucinación y sesgos: no aplica directamente al no ser un modelo generativo, pero los clasificadores subyacentes heredan los sesgos de EMBER2024 y de las reglas de `capa`, no analizados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cycloevan/capa-ml
- Repositorio de código (privado, citado en la model card): https://github.com/seok-hee97/capa-ml
- Fuente de datos citada, EMBER2024 / EMBER2024-capa: disponible en el Hugging Face Hub (enlace concreto no proporcionado en la información disponible)
- Manifiesto de la última copia: `manifests/20261231T075441Z_08b8b70.json` (ruta interna del repositorio)
- Registro de copias: `results/hf_backup_log.jsonl` (ruta interna del repositorio)
