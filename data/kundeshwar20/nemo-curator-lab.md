# kundeshwar20/nemo-curator-lab

## Resumen

`kundeshwar20/nemo-curator-lab` no es un modelo de lenguaje, sino un repositorio de laboratorio práctico publicado en Hugging Face que demuestra el uso de NeMo Curator 1.4, la herramienta de NVIDIA para la curación de datos de preentrenamiento de LLM. El repositorio contiene 16 documentos sintéticos creados a mano, cada uno con un problema plantado deliberadamente (duplicados exactos, paráfrasis, codificación rota, banners de cookies, PII, texto en hindi y francés, spam, menús de navegación, clickbait, etc.), junto con scripts que ejecutan cada etapa de un pipeline de curación y permiten observar exactamente qué cambia en cada paso.

El objetivo es didáctico: sirve como material de referencia reproducible para ingenieros de datos e investigadores que necesitan entender cómo funcionan las etapas de limpieza Unicode, identificación de idioma con fastText, filtros heurísticos Gopher/C4, deduplicación exacta por MD5, deduplicación difusa con MinHash y LSH, deduplicación semántica con embeddings y vLLM, clasificación de calidad con FineWeb-Edu, filtrado por perplejidad con GPT-2 y redacción de PII.

Es relevante porque documenta una ejecución real sobre un servidor compartido con 8 GPU H100 dentro de Docker, incluyendo los problemas encontrados (conflictos de versiones de `numba` entre vLLM y RAPIDS, configuración de memoria compartida de Ray, selección de GPU) y sus soluciones. No contiene pesos de modelo ni artefactos de inferencia; es un conjunto de scripts y datos de ejemplo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un laboratorio de curación de datos basado en NeMo Curator 1.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de ejemplo incluye documentos en inglés, hindi y francés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (contiene scripts Python y datos sintéticos, no pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no entrena ni distribuye un modelo. Su "arquitectura" es un pipeline de curación de datos compuesto por diez etapas ejecutables de forma independiente. Las etapas 0 a 3, 8 y 9 (creación del dataset, limpieza Unicode y NFC, eliminación de párrafos boilerplate de C4, identificación de idioma con fastText, filtros heurísticos Gopher/C4, filtrado por perplejidad con GPT-2 y redacción de PII) se ejecutan en CPU. Las etapas 4 a 7 (deduplicación exacta MD5, deduplicación difusa MinHash + LSH, deduplicación semántica con embeddings mediante vLLM y clasificación de calidad FineWeb-Edu) requieren GPU NVIDIA y dependen de RAPIDS (cuDF/cuML) y CUDA, por lo que no funcionan en CPU ni en GPU AMD.

El laboratorio está diseñado para ejecutarse dentro de un contenedor Docker (`kundeshwar/kundeshwar_container:latest`) con Python 3.10 y RAPIDS 24.08 preinstalados, creando un entorno virtual con Python 3.12 mediante `uv`, ya que NeMo Curator 1.4 exige Python 3.11 o superior. La instalación completa con soporte CUDA requiere un fichero de override del tag v1.4.0 para resolver el conflicto entre las versiones de `numba` que fijan vLLM y RAPIDS, y para obtener la build especial `vllm[flashinfer]==0.22.0+cu129` que no está en PyPI. El consumo de GPU del laboratorio completo es inferior a 10 GB.

## Capacidades

- Ejecución reproducible de un pipeline completo de curación de datos para preentrenamiento de LLM sobre un dataset controlado de 16 documentos.
- Limpieza de texto: normalización Unicode, normalización NFC y eliminación de párrafos boilerplate según las heurísticas de C4.
- Identificación de idioma mediante fastText.
- Filtrado heurístico con las reglas de Gopher y C4 (longitud, proporción de caracteres, repeticiones, etc.).
- Deduplicación exacta por hash MD5.
- Deduplicación difusa mediante MinHash y LSH (localidad sensible al hash).
- Deduplicación semántica basada en embeddings generados con vLLM.
- Clasificación de calidad de documentos con el clasificador FineWeb-Edu.
- Filtrado por perplejidad usando GPT-2.
- Redacción de información personal identificable (PII).
- Comparación entre etapas: el script `compare.py` muestra qué documentos se han eliminado, modificado o mantenido intactos entre dos fases del pipeline.
- Versión didáctica de la matemática de deduplicación en Python puro, sin GPU (`dedup_explained_cpu.py`).
- Descarga opcional de datos reales de Common Crawl (aproximadamente 1 GB) para sustituir el dataset sintético.

## Casos de uso

- Formación de ingenieros de datos: el laboratorio permite a un equipo nuevo en NeMo Curator ejecutar cada etapa sobre documentos con problemas conocidos y verificar que el comportamiento del pipeline coincide con lo esperado antes de aplicarlo a un corpus real.
- Validación de configuraciones de filtros: al conocer de antemano qué documento debería eliminarse en cada etapa, se pueden ajustar umbrales de los filtros Gopher/C4, del clasificador FineWeb-Edu o del filtro de perplejidad y medir el impacto con `compare.py`.
- Depuración de pipelines de preentrenamiento en producción: los scripts sirven como referencia para reproducir problemas de deduplicación (falsos positivos de MinHash, umbrales de similitud) en un entorno controlado antes de tocar un corpus de terabytes.
- Diseño de políticas de privacidad: la etapa de redacción de PII sobre documentos con datos personales plantados permite evaluar la cobertura del redactor y documentar el proceso ante equipos de cumplimiento.
- Estimación de coste computacional: el reparto explícito entre etapas de CPU y etapas que requieren GPU (RAPIDS, vLLM) y el consumo inferior a 10 GB de VRAM permiten dimensionar la infraestructura necesaria para curar un corpus mayor.
- Preparación de entornos reproducibles: la documentación de Docker, `uv`, memoria compartida de Ray, selección de GPU y conflictos de dependencias sirve como plantilla para montar un entorno de curación de datos estable en un clúster compartido con H100.
- Docencia e investigación: el dataset sintético con problemas etiquetados es útil para evaluar nuevas heurísticas de filtrado o comparar herramientas de curación alternativas sobre una base común y pequeña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay inferencia de un LLM propio); el laboratorio completo consume menos de 10 GB de VRAM según la model card.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 10 GB libres para las etapas 4 a 7; la ejecución documentada se realizó sobre un servidor compartido con 8 GPU H100 usando una sola GPU (la número 7).
- GPU consumer: no se especifica compatibilidad con GPU de consumo; las etapas 4 a 7 dependen de RAPIDS (cuDF/cuML) y CUDA, por lo que se requiere una GPU NVIDIA compatible con CUDA 12.
- Restricciones: las etapas 4 a 7 no funcionan en CPU ni en GPU AMD. Las etapas 0 a 3, 8 y 9 funcionan solo con CPU.
- Opciones de despliegue: contenedor Docker `kundeshwar/kundeshwar_container:latest` con Python 3.10 y RAPIDS 24.08; instalación de NeMo Curator 1.4 mediante `uv` con Python 3.12; variantes `nemo-curator[text_cpu]==1.4.0` y `nemo-curator[text_cuda12]` con override del tag v1.4.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue del laboratorio (vLLM se usa internamente en la etapa de deduplicación semántica).
- Memoria compartida: se requiere `--shm-size=16g` en Docker para que Ray funcione correctamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Etapas cubiertas | Requiere GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kundeshwar20/nemo-curator-lab` | Laboratorio didáctico sobre NeMo Curator 1.4 | Limpieza, langid, heurísticas, dedup exacta/difusa/semántica, calidad, perplejidad, PII | Sí para las etapas 4-7 | Apache 2.0 | Hugging Face |
| NeMo Curator (NVIDIA) | Framework de curación de datos | Conjunto completo de etapas de producción | Sí (RAPIDS, vLLM) | Apache 2.0 | NGC, PyPI, GitHub |
| DataTrove (Hugging Face) | Framework de curación de datos | Limpieza, filtros, deduplicación | Opcional | Apache 2.0 | GitHub, PyPI |
| datatrove / FineWeb pipeline | Pipeline de curación usado para FineWeb | Limpieza, filtros, dedup MinHash | Opcional | Apache 2.0 | GitHub |

No se dispone de datos de rendimiento comparativos entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no puede usarse para inferencia. Cualquier evaluación como modelo arrojará resultados sin sentido.
- El dataset de ejemplo es sintético y consta de solo 16 documentos; los resultados no son extrapolables directamente a corpus reales de miles de millones de documentos.
- Las etapas 4 a 7 dependen de RAPIDS y CUDA y no funcionan en CPU ni en GPU AMD; en entornos sin GPU NVIDIA el laboratorio queda reducido a las etapas de CPU.
- La instalación con soporte CUDA requiere un fichero de override del tag v1.4.0 de NeMo Curator para resolver el conflicto de versiones de `numba` entre vLLM y RAPIDS y para obtener la build `+cu129` de vLLM, que no está en PyPI.
- La ejecución documentada asume rutas concretas (`/fsx/kundeshwar.pundalik/...`) y un contenedor concreto; es necesario adaptarlas al entorno propio.
- El uso de `--gpus all` sin fijar `CUDA_VISIBLE_DEVICES` puede hacer que Ray ocupe la GPU 0, que en el servidor documentado estaba saturada; hay que seleccionar explícitamente una GPU con memoria libre.
- Un contenedor nuevo pierde todo lo que esté fuera de la ruta montada: el binario de `uv`, el token de Ray (`~/.ray/auth_token`) y la caché de Hugging Face deben recrearse.
- La licencia Apache 2.0 permite uso comercial del código y los scripts, pero no se ofrece ninguna garantía sobre su idoneidad para producción.
- No se han publicado resultados de benchmarks ni métricas de calidad del pipeline en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kundeshwar20/nemo-curator-lab
- NeMo Curator (NVIDIA), documentación y repositorio: no disponible en la información proporcionada
- Imagen Docker del laboratorio: `kundeshwar/kundeshwar_container:latest` (Docker Hub)
- Paper o blog de NeMo Curator 1.4: no disponible en la información proporcionada
- Dataset Common Crawl (descarga opcional del laboratorio): no disponible en la información proporcionada
