# BOMBO12234/hearing-the-rhythm-models

## Resumen

Hearing the Rhythm es un conjunto de modelos de clasificación de texto en árabe desarrollado por Adham Bassam, Marwan Gamal y Omar Maher como proyecto del curso CSAI 468 NLP en la Universidad de Newgiza (otoño de 2026). La tarea consiste en clasificar un verso clásico árabe (formato `hemistich # hemistich`, con diacríticos opcionales) en uno de los 14 metros prosódicos (bahr) del árabe clásico.

El repositorio incluye dos modelos: un CAMeLBERT-CA afinado sobre versos sin diacríticos (109 M de parámetros) y un BiGRU a nivel de carácter de 3 capas (2,9 M de parámetros) entrenado con *diacritic dropout*. Ambos se combinan mediante un ensemble con pesos 0,5/0,5 elegidos sobre el conjunto de desarrollo, con un umbral de 0,6 para marcar la predicción como "unsure". El modelo está orientado a la investigación en procesamiento del lenguaje árabe y a aplicaciones de análisis prosódico, con licencia MIT y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CAMeLBERT-CA (transformer BERT) y BiGRU a nivel de carácter (3 capas) |
| Parámetros totales | 109 M (CAMeLBERT-CA) + 2,9 M (BiGRU) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal es CAMeLBERT-CA, un modelo BERT preentrenado para árabe clásico, afinado para clasificación de versos sin diacríticos. El segundo componente es una BiGRU a nivel de carácter de 3 capas y 2,9 M de parámetros, entrenada con *diacritic dropout* para forzar al modelo a aprender patrones prosódicos independientes de la vocalización.

El ensemble combina las probabilidades de ambos modelos con pesos 0,5/0,5 seleccionados sobre el conjunto de desarrollo, y aplica un umbral de 0,6 para emitir la etiqueta "unsure" cuando la confianza es baja. El entrenamiento se realizó sobre el dataset ARBML/MetRec (Al-shaibani, Alyafeai y Ahmad, 2020), con licencia MIT. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable dado que se trata de un modelo de clasificación y no generativo.

## Capacidades

- Clasificación de versos árabes clásicos en 14 metros prosódicos (bahr).
- Entrada en formato `hemistich # hemistich`, con diacríticos opcionales.
- Manejo de texto sin diacríticos gracias al entrenamiento con *diacritic dropout* del BiGRU.
- Detección de incertidumbre mediante umbral de confianza (0,6) que permite emitir la etiqueta "unsure".
- Pipeline de `text-classification` compatible con la librería `transformers`.
- Aplicación web Gradio incluida en el repositorio (`app/`).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas, al ser un modelo de clasificación.

## Casos de uso

- Análisis prosódico automático de corpus poéticos árabes: el modelo permite etiquetar grandes colecciones de versos clásicos con su metro correspondiente, facilitando estudios filológicos y métricos a escala.
- Herramientas educativas de métrica árabe: integrado en una aplicación Gradio o web, puede servir a estudiantes de poesía árabe para verificar el bahr de un verso introducido manualmente.
- Enriquecimiento de bases de datos literarias: clasificación automática de poemas digitalizados para añadir metadatos de metro y facilitar búsquedas y filtrados.
- Investigación en PLN árabe: el ensemble y el BiGRU con *diacritic dropout* sirven como línea base reproducible para experimentos de clasificación prosódica.
- Preprocesamiento para sistemas de generación poética: etiquetar versos generados o recuperados para filtrar por metro antes de su publicación o evaluación.
- Detección de errores métricos en ediciones digitales: el umbral "unsure" permite señalar versos cuya métrica no encaja con ninguno de los 14 metros, útiles para revisión editorial.
- Análisis de diacritización: comparar el rendimiento con y sin diacríticos ayuda a evaluar la robustez de pipelines de texto árabe no vocalizado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial de AraMeter/MetRec (8.316 versos):

| Modelo | macro-F1 (verso tal cual) | macro-F1 (sin diacríticos) | Accuracy |
|---|---|---|---|
| char TF-IDF + regresión logística | 56,07 | 30,33 | 57,09 |
| CAMeLBERT-CA | 95,30 | 95,30 | 95,61 |
| char BiGRU + diacritic dropout | 97,03 | 94,24 | 97,14 |
| **ensemble** | **97,30** | **96,19** | **97,53** |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para CAMeLBERT-CA en fp32 (109 M de parámetros); el BiGRU (2,9 M) requiere menos de 100 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), aplicación Gradio incluida en `app/app.py`, y el notebook `Try_Final_Demo.ipynb` para Google Colab.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hearing the Rhythm (ensemble) | 109 M + 2,9 M | no disponible | 97,30 (con diacríticos) / 96,19 (sin) | MIT | Hugging Face |
| CAMeLBERT-CA (base) | 109 M | no disponible | 95,30 | MIT | Hugging Face |
| char TF-IDF + regresión logística | no aplica | no aplica | 56,07 | MIT | incluido en el proyecto |
| char BiGRU + diacritic dropout | 2,9 M | no disponible | 97,03 | MIT | incluido en el proyecto |

No se dispone de información sobre otros modelos comparables de clasificación de metros árabes en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe clásico y en la tarea de clasificación de metros; no es un modelo generativo ni multilingüe.
- La entrada debe respetar el formato `hemistich # hemistich`; entradas mal formateadas pueden degradar el rendimiento.
- El umbral de 0,6 para "unsure" es una decisión de diseño del proyecto y puede no ser óptimo para todos los dominios.
- El rendimiento cae en ausencia de diacríticos (de 97,30 a 96,19 en el ensemble), aunque sigue siendo alto.
- Al tratarse de un proyecto académico de curso (CSAI 468, Universidad de Newgiza), no se documentan sesgos específicos ni validación en producción.
- La licencia MIT permite uso comercial, pero no se especifican garantías ni soporte.
- No se dispone de información sobre el contexto máximo de entrada ni sobre cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/BOMBO12234/hearing-the-rhythm-models
- Dataset ARBML/MetRec: https://huggingface.co/datasets/ARBML/MetRec
- Notebook de demostración: `Try_Final_Demo.ipynb` (incluido en el repositorio del proyecto)
- Aplicación Gradio: `app/app.py` (incluida en el repositorio del proyecto)
