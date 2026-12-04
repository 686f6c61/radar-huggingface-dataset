# g3a/crosswatch-artifacts

## Resumen

CrossWatch artifacts es un repositorio de artefactos de investigación publicado por el usuario g3a en Hugging Face, no un modelo generativo al uso. Contiene los pesos entrenados (`best.pt`/`model.pt`), predicciones de validación y test, métricas, cachés de características (profundidad y embeddings DINOv2) y figuras asociadas al proyecto CrossWatch, orientado a la predicción de cruce de peatones sobre el conjunto de datos PIE bajo el protocolo PAB (Pedestrian Action Benchmark).

El contenido está pensado para clonarse junto al repositorio de código del proyecto mediante un script de sincronización (`scripts/hf_sync.py`), lo que indica que los artefactos no son autónomos: dependen de una base de código concreta (commit `73c7e42`, rama `optimize`) para poder ejecutarse o reproducirse. El tamaño del repositorio es de 0,3 GB.

Su relevancia es acotada y de carácter investigador: sirve para reproducir resultados, inspeccionar predicciones y reutilizar características precomputadas en experimentos de predicción de intención peatonal. La licencia es de solo investigación y el autor advierte explícitamente de que parte de los datos derivados (características de profundidad) provienen de un modelo con licencia research-only, por lo que no deben hacerse públicos sin revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de un pipeline de predicción de cruce peatonal; pesos en PyTorch `.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión por computador, sin interfaz de lenguaje) |
| Licencia | research-only (license: other) |
| Formato de pesos | PyTorch (`.pt`); cachés de características y embeddings; CSV de predicciones; JSON de métricas |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo entrenado. Lo que sí se documenta es la composición del repositorio: por un lado, directorios `runs/<name>/` con pesos (`best.pt`, `model.pt`), predicciones de validación y test (`val_preds.csv`, `test_preds.csv`) y métricas (`metrics.json`); por otro, `data/cache/` con el índice de muestras, características de profundidad y embeddings DINOv2, además de posibles recortes PCPA. También se incluyen tablas de resultados (`opt_results.md`, `opt_compare.md`, `results.md`), registros y vídeos de demostración.

El entrenamiento se enmarca en la predicción de cruce de peatones sobre PIE siguiendo el protocolo PAB. Las características de profundidad derivan del conjunto `DJPAUL25/pie-pedestrian-depth`, generado con Apple Depth Pro 2 bajo licencia de solo investigación, y los embeddings provienen de DINOv2. No se especifican en la información proporcionada el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO, algo por otra parte ajeno a este tipo de tareas.

## Capacidades

- Predicción de cruce de peatones (clasificación de intención) sobre el conjunto PIE bajo protocolo PAB.
- Extracción y reutilización de características visuales mediante embeddings DINOv2.
- Uso de características de profundidad precomputadas como señal auxiliar.
- Generación de predicciones por muestra en formato CSV para validación y test.
- Evaluación reproducible mediante métricas agregadas en JSON y tablas comparativas.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Reproducción de resultados de investigación: clonar el repositorio de código en el commit indicado y sincronizar los artefactos para volver a obtener las métricas publicadas en `results.md`.
- Comparación de variantes de modelo: los directorios `runs/<name>/` y las tablas `opt_compare.md` permiten contrastar configuraciones de entrenamiento sobre el mismo protocolo PAB.
- Análisis de errores: los ficheros `val_preds.csv` y `test_preds.csv` permiten estudiar falsos positivos y falsos negativos por escena o por muestra.
- Reutilización de características: las cachés de embeddings DINOv2 y de profundidad evitan recomputar extractores costosos en nuevos experimentos sobre PIE.
- Desarrollo de sistemas de asistencia a la conducción: servirían como base para prototipos de predicción de intención peatonal en entornos urbanos, siempre en ámbito de investigación.
- Documentación y divulgación: las figuras y vídeos de demostración incluidos facilitan la preparación de publicaciones o presentaciones del proyecto.
- Verificación de pipelines: el índice de muestras y las cachés permiten validar que un entorno de ejecución reproduce exactamente las entradas esperadas por los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye tablas de resultados (`opt_results.md`, `opt_compare.md`, `results.md`) y ficheros `metrics.json`, pero su contenido numérico no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura del modelo, que no se documenta.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con los datos aportados; el tamaño del repositorio (0,3 GB) sugiere que los pesos y cachés son manejables en disco, pero no implica nada sobre memoria de GPU.
- Opciones de despliegue: no se contemplan servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI); la ejecución se realiza mediante el script del repositorio de código (`uv run scripts/hf_sync.py pull`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (predicción de cruce peatonal sobre PIE/PAB) ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está restringido; debe revisarse antes de cualquier aplicación productiva.
- Dependencia de código externo: los artefactos no son autónomos y requieren el repositorio del proyecto en el commit `73c7e42` (rama `optimize`).
- Restricciones de publicación: las características de profundidad derivan de Apple Depth Pro 2 bajo licencia de solo investigación; el autor advierte de no hacer público el contenido sin comprobación previa.
- Ámbito muy específico: la tarea se limita a la predicción de cruce peatonal sobre PIE; no es un modelo de propósito general.
- Sin información sobre sesgos: no se documentan sesgos demográficos, geográficos ni de condiciones de iluminación, pese a ser relevantes en visión aplicada a peatones.
- Riesgo de sobreajuste al protocolo: los resultados solo son válidos bajo el protocolo PAB y el conjunto PIE; la generalización a otros dominios no está evaluada.
- Idiomas y contexto: no aplica soporte multilingüe ni ventana de contexto, al no tratarse de un modelo de lenguaje.
- Fecha de creación futura en los metadatos (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/g3a/crosswatch-artifacts
- Conjunto de características de profundidad referenciado: https://huggingface.co/DJPAUL25/pie-pedestrian-depth
- PIE (Rasouli et al., ICCV 2019): no se proporciona enlace directo en la información disponible.
- Repositorio de código del proyecto CrossWatch: no se proporciona URL en la información disponible.
