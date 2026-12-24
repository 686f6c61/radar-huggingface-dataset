# brettmichaelgreen/scroll-jepa-3d-v2

## Resumen

Scroll-JEPA-3D es una familia de pesos en fase de prueba de concepto (POC) para visión volumétrica 3D con aprendizaje autosupervisado (SSL), desarrollada por brettmichaelgreen en el contexto del Vesuvius Challenge, la competición de detección de tinta en papiros carbonizados de Herculano. El modelo aplica el paradigma JEPA (Joint Embedding Predictive Architecture) al espacio 3D, con el objetivo de aprender representaciones volumétricas útiles a partir de escaneos sin anotaciones.

El repositorio incluye tres checkpoints: un backbone SSL 3D JEPA de 29,1 millones de parámetros (`ssl_base_ps4_v2_jepa_best.pt`), un modelo downstream de detección de tinta y normales de superficie a resolución 192³ (29,8 M, `val_abs_cos=0.892`) y un modelo POC de 10,96 M a 128³ que, según la model card, supera al modelo `DinoVol_ps192` de 65,4 M en el conjunto PHerc0009B (0,728 frente a 0,704 de ROC).

La relevancia del proyecto radica en su enfoque de eficiencia: el backbone SSL completo se entrenó en aproximadamente 5 horas en una sola GPU H200, y el modelo pequeño en 18,6 minutos, con un repo de solo 0,3 GB. Está orientado a investigadores que replican o mejoran pipelines de detección de tinta en volúmenes de tomografía de rayos X y a la comunidad de SSL volumétrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone 3D JEPA (SSL volumétrico); modelos downstream con cabecera dual de tinta y normales de superficie ("tangentslab") |
| Parametros totales | 29,1 M (backbone SSL); 29,8 M (downstream 192³); 10,96 M (POC 128³) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; ventana espacial 128³ o 192³ según checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; sin capacidad de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Scroll-JEPA-3D emplea un backbone 3D entrenado con aprendizaje autosupervisado JEPA, un paradigma en el que el modelo predice representaciones latentes de regiones enmascaradas en lugar de píxeles o vóxeles. Los checkpoints downstream son modelos de doble flujo ("dualstream") que combinan la detección de tinta con la estimación de normales de superficie ("tangentslab").

En cuanto a datos, la model card indica que todos los cubos de entrenamiento SSL y downstream se extrajeron exclusivamente de las regiones inferiores 2/3 no reservadas del Vesuvius Challenge, con cero violaciones en el tercio superior reservado del Grand Prize. Se afirma que no se usó ningún peso de DinoVol en los checkpoints del repositorio. Los tiempos de entrenamiento publicados son de aproximadamente 5 horas en una GPU H200 para el backbone base y 18,6 minutos en una GPU para el modelo POC de 128³.

## Capacidades

- Aprendizaje de representaciones 3D autosupervisado sobre volúmenes (tokenización volumétrica a parches, según el sufijo `ps4` de los checkpoints).
- Detección de tinta sobre tomografías 3D de papiros carbonizados (modelos downstream).
- Estimación de normales de superficie ("tangentslab") a partir de volúmenes.
- Extracción de características de embeddings 3D reutilizables para tareas downstream.
- Uso como componente de ensamblados: la model card reporta un aumento de ROC de +1,2 a +4,2 al combinar el modelo de 192³ con DinoVol.
- Soporte de carga directa desde el Hub mediante utilidades Python (`load_ssl_backbone_from_hub`, `load_dualstream_from_hub`).
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección de tinta en el Vesuvius Challenge: cargar `base_ps4_v2_192_tangentslab.pt` y aplicar inferencia sobre cubos 192³ extraídos de tomografías de papiros para obtener mapas de probabilidad de tinta; la model card reporta `val_abs_cos=0.892` y 0,2 % de falsos positivos en `PHerc0800_blank`.
- Preentrenamiento de representaciones para nuevos volúmenes: el backbone SSL de 29,1 M sirve de base congelada o ajustable para tareas 3D (segmentación, detección de estructuras) sobre escaneos médicos o industriales, aprovechando que el entrenamiento completo cabe en una sola GPU.
- Ensamblado de modelos para competición: combinar la salida del modelo de 192³ con DinoVol para mejorar la métrica ROC entre +1,2 y +4,2 puntos, un caso documentado en la propia model card.
- Prototipado rápido en hardware modesto: el modelo POC de 10,96 M y 128³ se entrenó en 18,6 minutos en una sola GPU y alcanza 0,728 ROC en PHerc0009B, lo que lo hace viable para iteración experimental.
- Investigación en SSL volumétrico: usar la arquitectura JEPA 3D como referencia o línea base para estudiar estrategias de enmascarado y objetivos de predicción latente en dominios 3D.
- Extracción de características para búsqueda o agrupación de parches: los embeddings del backbone permiten agrupar regiones volumétricas similares (por ejemplo, zonas con o sin tinta) sin etiquetas.

## Benchmarks y rendimiento

| Metrica | Valor | Checkpoint / condicion |
|---|---|---|
| `va_cos` (SSL) | 0,730 | `ssl_base_ps4_v2_jepa_best.pt`, 100 % de dimensiones activas |
| `val_abs_cos` (downstream) | 0,892 | `base_ps4_v2_192_tangentslab.pt` |
| Tasa de falsos positivos en `PHerc0800_blank` | 0,2 % | `base_ps4_v2_192_tangentslab.pt` |
| ROC en `PHerc0009B` (no visto) | 0,728 frente a 0,704 | `small_ps4_v2_128_tangentslab.pt` frente a `DinoVol_ps192` (65,4 M) |
| Mejora de ROC en ensamblado con DinoVol | +1,2 a +4,2 | `base_ps4_v2_192_tangentslab.pt` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints ocupan entre 44 MB (POC 128³) y 120,3 MB (downstream 192³) en disco; en FP32 el modelo de 29,8 M requiere aproximadamente 0,12 GB de pesos, por lo que la VRAM efectiva vendrá dominada por el tamaño del cubo 3D de entrada (128³ o 192³ en float32 con múltiples canales, del orden de varios GB).
- GPU recomendadas: la model card documenta entrenamiento del backbone base en 1× H200 (~5 h) y del POC en una sola GPU (18,6 min). Para inferencia, cualquier GPU con al menos 8-16 GB de VRAM debería ser suficiente según el tamaño del cubo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3080/3090/4070/4090, dado el reducido número de parámetros (10,96-29,8 M). No se han publicado cifras específicas de consumo.
- Opciones de despliegue: PyTorch (único formato publicado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | ROC PHerc0009B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scroll-JEPA-3D small (POC) | 10,96 M | 128³ | 0,728 | MIT | Hugging Face (repo del autor) |
| Scroll-JEPA-3D base downstream | 29,8 M | 192³ | no disponible | MIT | Hugging Face (repo del autor) |
| Scroll-JEPA-3D SSL backbone | 29,1 M | no disponible | no aplica (SSL) | MIT | Hugging Face (repo del autor) |
| DinoVol (`DinoVol_ps192`) | 65,4 M | 192 (ps192) | 0,704 | no disponible | no disponible en la información proporcionada |

La model card menciona únicamente a DinoVol como referencia de comparación head-to-head.

## Limitaciones y advertencias

- Son pesos en fase de prueba de concepto (POC), según la propia model card; no hay garantía de estabilidad ni de rendimiento generalizado fuera del dominio de los papiros de Herculano.
- Sesgos conocidos: no disponibles; el modelo se ha entrenado con datos de un dominio muy estrecho (volúmenes del Vesuvius Challenge).
- Riesgo de alucinación en sentido literal no aplica (modelo de visión), pero sí existe riesgo de falsos positivos en la detección de tinta; el autor reporta 0,2 % en una muestra en blanco, no una garantía global.
- Limitaciones de resolución: los checkpoints están fijados a ventanas de 128³ o 192³; no se describe soporte para otras resoluciones ni de contexto volumétrico variable.
- Restricciones de licencia: MIT, sin restricciones para uso comercial indicadas en la información disponible; deben respetarse las condiciones de los datos del Vesuvius Challenge (uso exclusivo de regiones inferiores 2/3 no reservadas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente (creado el 18 de diciembre de 2026), sin validación externa.
- No hay métricas publicadas de latencia, throughput ni precisión fuera del dominio de los papiros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brettmichaelgreen/scroll-jepa-3d-v2
- Repositorio de código independiente (MIT): https://github.com/greenbrettmichael/scroll-jepa-3d
- Pipeline principal del 3D Ink Detection Prize: https://github.com/greenbrettmichael/vesuvius-3d-ink
- Figura de comparación DinoVol frente a Scroll-JEPA-3D: `figures/dinovol_vs_scroll_jepa_solo.png` (dentro del repo del modelo)
