# DanielNguyen121/Image-Prompt-Diversity

## Resumen

Image-Prompt-Diversity es un repositorio de investigación publicado por el usuario DanielNguyen121 en Hugging Face, etiquetado en la pipeline de `image-classification` y en el dominio de investigación sobre prompts. No se trata de un modelo entrenado para inferencia estándar: la model card describe un proyecto empírico que estudia cuándo una clase de imágenes se beneficia de un conjunto de prompts más diverso, evaluado sobre el conjunto de datos EuroSAT con el modelo de embeddings Qwen3-VL-Embedding-2B como referencia.

El repositorio contiene principalmente artefactos experimentales (informes en PDF, notebooks, matrices de protocolo, auditorías y métricas), con un tamaño de 0,4 GB. La model card advierte explícitamente de que no debe usarse para recargar imágenes ni pesos originales, y que los paquetes REC02 solo sirven para pruebas cortas de restauración, no como modelo de clasificación entrenado.

Su relevancia es limitada fuera del ámbito de la investigación: no hay pesos de un modelo de clasificación listo para producción, no consta licencia y el único idioma declarado es el vietnamita. Resulta útil únicamente como referencia metodológica para quien investigue diversidad de prompts en clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de investigación; el modelo de embedding de referencia citado es Qwen3-VL-Embedding-2B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos de modelo utilizables) |

## Arquitectura y entrenamiento

La model card no documenta ninguna arquitectura de red propia ni un proceso de entrenamiento convencional. El trabajo se organiza como un protocolo de investigación con fases A, B, C, D y E, que incluye auditorías de congelación de validación, una matriz de protocolos, revisiones de literatura y un libro de rúbricas. El modelo de referencia para calcular embeddings de imagen-prompt es Qwen3-VL-Embedding-2B, evaluado sobre EuroSAT.

El entrenamiento no se describe en los datos disponibles. La model card indica que los paquetes REC02 están destinados solo a pruebas cortas de restauración y no deben interpretarse como un clasificador entrenado. El resultado principal comunicado es un pilotaje con tres niveles de diversidad de imágenes, en el que la diferencia de precisión entre el método SPC y la línea base DataDream es de +0,016, −0,062 y −0,111 puntos porcentuales, con una interacción media de −0,128 puntos y un intervalo de confianza condicional del 95 % de [−1,462, +1,207]. El autor concluye que no hay base para aplicar una regla de cambio de estrategia.

## Capacidades

- No se describe ninguna capacidad de generación de texto, razonamiento, código o matemáticas.
- La única tarea declarada es `image-classification`, dentro de un marco experimental sobre diversidad de prompts.
- No consta soporte de tool calling, function calling ni agentes.
- No consta capacidad multilingüe: el idioma declarado es únicamente vietnamita.
- El análisis incluye calibración geométrica previa a la intervención (CAL03, sobre nueve combinaciones SPC, con 90 ángulos medios por encima de 2°) y verificación de inferencia (18 BEST sobre MoLab con 145.800 predicciones coincidentes en orden).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción metodológica de experimentos sobre diversidad de prompts: el repositorio incorpora notebooks, matrices de protocolo y auditorías que permiten replicar el diseño de fases sin partir de un modelo de producción.
- Estudio de embeddings de imagen con Qwen3-VL-Embedding-2B: la documentación y las métricas sirven para comparar comportamientos de embeddings en tareas de clasificación sobre EuroSAT.
- Auditoría de sesgos y protocolos experimentales: las revisiones, rúbricas y controles de congelación de validación son material reutilizable para diseñar estudios con gestión rigurosa de fases y semillas.
- Referencia para diseño de pruebas geométricas: los informes de calibración y de geometría previa al entrenamiento pueden guiar la validación de representaciones antes de aplicar intervenciones.
- Docencia o formación en metodología de evaluación: los informes en PDF, con resultados positivos y negativos documentados, son un ejemplo de reporte transparente de hallazgos nulos.
- Verificación de integridad de resultados: los scripts de verificación y las pruebas de inferencia (145.800 predicciones coincidentes) sirven como plantilla para auditar pipelines de evaluación.

No debe emplearse como modelo en producción: no contiene pesos de un clasificador entrenado y su licencia es desconocida.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los del pilotaje sobre diversidad de imágenes, expresados como diferencia de precisión SPC menos DataDream:

| Nivel de diversidad de imagen | Accuracy SPC − DataDream |
|---|---|
| Nivel 1 | +0,016 |
| Nivel 2 | −0,062 |
| Nivel 3 | −0,111 |

Interacción media: −0,128 puntos; intervalo de confianza condicional del 95 %: [−1,462, +1,207]. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no hay pesos de modelo utilizable en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el material está pensado para ejecución de notebooks de investigación.
- Latencia y throughput: no disponibles.
- El tamaño del repositorio (0,4 GB) corresponde a informes, métricas y artefactos de auditoría, no a pesos de inferencia listos para servicio.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos alternativos comparables; el único modelo de referencia citado es Qwen3-VL-Embedding-2B, empleado como extractor de embeddings dentro del protocolo, sin datos de comparación pública en la ficha.

## Limitaciones y advertencias

- No es un modelo entrenado utilizable: la model card indica que los paquetes REC02 solo sirven para pruebas cortas de restauración.
- Licencia desconocida: no hay autorización explícita para uso comercial ni redistribución.
- Recomendación del autor de no usar el repositorio para recargar imágenes ni pesos originales.
- El autor indica que no existe una conclusión confirmada sobre mecanismo o política adaptativa; los resultados del pilotaje no respaldan aplicar reglas de cambio de estrategia.
- Advertencia explícita de no usar el conjunto de test para entrenar el selector.
- Cobertura de idioma limitada al vietnamita en la documentación del proyecto.
- Riesgo de confundir el repositorio con un clasificador operativo: la pipeline `image-classification` aparece como etiqueta de metadatos, no como capacidad real de inferencia.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DanielNguyen121/Image-Prompt-Diversity
- Estado: `STATUS.md`, `releases/PROJECT_STATUS.txt`
- Plan: `protocols/plan.md`
- Reglas del proyecto: `PROJECT_RULES.md`
- Recuperación: `RESUME.md`
- Índice de notebooks: `notebooks/NOTEBOOK_INDEX.md`
- Informes: `reports/phase_A/A01.pdf`, `reports/phase_B/pilot.pdf`, `reports/phase_B/deep.pdf`, `reports/phase_C/CAL03.pdf`, `reports/phase_D/D01.pdf`, `reports/phase_D/D02.pdf`, `reports/Progress_v1.pdf`
- Formulación: `mathematical_formulation/C0.pdf`
- Literatura: `literature/REVIEW.pdf`, `literature/REVIEW.md`
- Protocolos y matrices: `protocols/phase_E/E00.pdf`, `protocols/matrix.csv`, `protocols/matrix_v2.csv`
- Auditorías: `audits/B_freeze/README.md`, `audits/release_pass.json`, `audits/final_all.json`
- Métricas: `metrics/phase_B/pilot.png`, `metrics/phase_B/outcomes.csv`
- Revisiones: `reviews/RUBRIC.md`
- Scripts: `scripts/verify_inference.py`
- Figuras: `figures/Progress_v1.svg`
