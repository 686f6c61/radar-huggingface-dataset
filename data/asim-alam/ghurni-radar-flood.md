# asim-alam/ghurni-radar-flood

## Resumen

Ghurni Radar Flood es un modelo de segmentación de imágenes orientado a la detección de agua superficial en imágenes de radar Sentinel-1, desarrollado por el usuario asim-alam dentro del proyecto Ghurni, enfocado en respuesta a desastres. El modelo marca agua abierta visible (ríos, estanques) en recortes de 512x512 píxeles con dos canales (VV y VH), y se distribuye en formato ONNX con una licencia estrictamente de investigación.

Se trata de un piloto de investigación con rendimiento modesto: en 295 recortes de Bangladesh anotados con etiquetas proxy ópticas, alcanza un IoU de agua de 0,368, por debajo del baseline clásico VV Otsu (0,474). El autor advierte explícitamente de que no debe usarse para decisiones operativas o críticas de seguridad sin revisión humana, y de que el artefacto disponible en el repositorio es un candidato que no superó el criterio de aceptación frente a Otsu.

La relevancia del modelo es fundamentalmente metodológica: documenta de forma transparente un flujo de entrenamiento con Sen1Floods11, una validación geográfica separada (Mekong y Pakistán para umbrales, Bangladesh como test), y publica métricas, manifiestos de partición y notas de licencias, lo que lo convierte en un ejemplo de trazabilidad en modelos de observación de la Tierra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación (el autor menciona un U-Net en el experimento previo; la arquitectura exacta del candidato actual no está detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 512x512) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | research-only (license: other) |
| Formato de pesos | ONNX (entrada `image` float32 [1,2,512,512] en orden VV, VH; salida `logits` float32 [1,1,512,512]) |

## Arquitectura y entrenamiento

El modelo es una red de segmentación de imágenes que procesa recortes de radar Sentinel-1 de 512x512 con dos canales (VV y VH), con los valores en dB recortados externamente al rango [-30, 0]. La salida es un mapa de logits de un solo canal; los valores superiores a cero clasifican agua tras aplicar un desplazamiento de umbral seleccionado en validación. El autor menciona que un experimento previo con arquitectura U-Net obtuvo un IoU de agua de 0,0017 frente a 0,5299 de VV Otsu en un checkset de 61 recortes de 2024, y que el modelo actual ("chip-relative logistic") se evalúa en un holdout independiente de 2019-2023. Ninguno de los dos candidatos superó el criterio de aceptación frente a Otsu.

El entrenamiento utilizó imágenes de Sen1Floods11 con etiquetas manuales; las regiones de Mekong y Pakistán se reservaron para la selección del umbral de decisión, y el conjunto de test es el Bangladesh checkset v2, con máscaras derivadas de observaciones Sentinel-2 cercanas libres de nubes (etiquetas proxy ópticas, no verificadas sobre el terreno). No se dispone de información sobre el número de tokens, composición completa del dataset ni si hubo ajuste fino con RLHF/DPO (no aplica en un modelo de segmentación).

## Capacidades

- Segmentación binaria de agua superficial (clase agua frente a no agua) en imágenes de radar Sentinel-1.
- Detección de agua abierta visible: ríos, estanques y superficies de agua expuestas.
- Procesamiento de recortes de 512x512 píxeles con canales VV y VH en dB.
- Inferencia vía ONNX Runtime con entrada y salida float32 de formas fijas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No tiene capacidades multilingües ni de generación de texto.
- Limitaciones conocidas de detección: puede perder agua bajo vegetación y confundir suelo húmedo, sombra de radar o marismas mareales con agua.

## Casos de uso

- Mapeo exploratorio de inundaciones en Bangladesh: el modelo puede generar máscaras preliminares de agua sobre recortes Sentinel-1 para priorizar zonas de inspección, siempre acompañadas de una línea base previa al evento y evidencia de campo, tal como recomienda el autor.
- Investigación comparativa de baselines: sirve como referencia documentada para comparar métodos de segmentación de agua en radar frente a umbralización clásica (VV Otsu), con métricas y manifiestos de partición publicados.
- Prototipado de pipelines de respuesta a desastres: integrable como paso de segmentación en un flujo ONNX que procese teselas Sentinel-1 y produzca mapas de agua para revisión humana posterior.
- Evaluación de metodologías de etiquetado proxy: útil para estudiar el sesgo de usar máscaras derivadas de Sentinel-2 como sustituto de verdad terreno en áreas sin encuestas de campo.
- Análisis de detección de obstrucciones viarias: el autor indica que las personas que revisen posibles bloqueos de carreteras necesitan una línea base previa al evento y evidencia de campo, por lo que el modelo solo aportaría una señal preliminar.
- Docencia y formación en teledetección: ejemplo transparente de un flujo completo (entrenamiento, selección de umbral, validación geográfica separada, informe de paridad ONNX) con todas sus métricas y limitaciones publicadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 295 recortes de Bangladesh (checkset v2, etiquetas proxy ópticas):

| Metodo | Clase | Precision | Recall | IoU |
|---|---|---:|---:|---:|
| Chip-relative logistic | not_water | 0.803 | 0.998 | 0.802 |
| Chip-relative logistic | water | 0.987 | 0.369 | 0.368 |
| VV Otsu | not_water | 0.912 | 0.713 | 0.668 |
| VV Otsu | water | 0.528 | 0.823 | 0.474 |

Experimento previo (U-Net, checkset de 61 recortes de 2024): IoU de agua de 0,0017 frente a 0,5299 de VV Otsu. El autor aclara que estas cifras no miden una mejora emparejada sobre las mismas imágenes. Los ejemplos con peor puntuación son `failure-BD_20190919_S2A_MSIL2A_20190919T042701_R133_T45QYF_20201004T144840_0.png`, `failure-BD_20190919_S2A_MSIL2A_20190919T042701_R133_T46QCM_20201004T144842_2.png` y `failure-BD_20190919_S2A_MSIL2A_20190919T042701_R133_T46QCM_20201004T144842_3.png`. La latencia y la comprobación de paridad de 20 recortes están en los archivos de métricas del repositorio, no en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo es una red de segmentación sobre entradas de 512x512 con 2 canales en float32, por lo que el consumo es bajo (del orden de cientos de MB a pocos GB según el tamaño real de la red, que no se detalla).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM, dado el tamaño de entrada y la ausencia de parámetros publicados que sugieran un modelo grande.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imágenes).
- Latencia y throughput: no disponibles en la model card; se remite a los archivos de métricas del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Rendimiento (IoU agua) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ghurni Radar Flood (chip-relative logistic) | Segmentación de agua en Sentinel-1, ONNX | no disponible | 512x512, 2 canales (VV, VH) | 0,368 (Bangladesh checkset v2) | research-only | Hugging Face |
| VV Otsu (baseline clásico) | Umbralización sobre canal VV | no aplica | imagen completa | 0,474 (mismo checkset) | no aplica (método) | implementación propia |
| U-Net del experimento previo | Segmentación de agua en Sentinel-1 | no disponible | no disponible | 0,0017 (checkset 2024 de 61 recortes) | no disponible | referenciado en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al baseline VV Otsu en el conjunto de test (IoU de agua 0,368 frente a 0,474); el candidato no superó el criterio de aceptación del autor.
- Recall bajo en la clase agua (0,369): el modelo tiende a omitir agua, con precisión alta (0,987) pero cobertura insuficiente.
- Puede perder agua bajo vegetación y confundir suelo húmedo, sombra de radar o marismas mareales con agua.
- Las etiquetas de test son proxies ópticos derivados de Sentinel-2, no verdad terreno; no hubo encuestas de campo.
- Licencia research-only: restringe el uso comercial y cualquier uso operativo sin revisión.
- El autor declara explícitamente que es un piloto de investigación y no debe usarse para decisiones operativas o críticas de seguridad sin revisión humana.
- Para evaluar posibles bloqueos de carreteras se requiere una línea base previa al evento y evidencia de campo adicional.
- Las imágenes de ejemplo y los paneles de superposición de Bangladesh se omiten del repositorio por términos de redistribución restrictivos o no resueltos de las imágenes fuente.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la máscara de agua, especialmente en los escenarios citados (vegetación, suelo húmedo, sombra, marismas).
- No hay información sobre sesgos geográficos más allá de que el entrenamiento usó Sen1Floods11 y la validación Mekong/Pakistán/Bangladesh; el rendimiento fuera de esas regiones no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/asim-alam/ghurni-radar-flood
- Sen1Floods11: https://github.com/cloudtostreet/Sen1Floods11
- Bangladesh checkset v0.1.0: https://github.com/deluair/bangladesh-water-ml/releases/tag/v0.1.0
