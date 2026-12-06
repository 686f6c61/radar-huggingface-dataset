# kaopanboonyuen/KAO-TerraMind-A

## Resumen

KAO-TerraMind-A es un checkpoint de segmentación semántica geoespacial obtenido mediante ajuste fino del modelo fundacional TerraMind-1.0-base de IBM y la ESA sobre datos de observación de la Tierra de GISTDA (Tailandia). Lo desarrolla el usuario kaopanboonyuen como parte de una familia de tres adaptaciones controladas (KAO-A, KAO-B, KAO-C) con fines de reproducibilidad para un envío a CVPR 2027. La variante A modifica únicamente los hiperparámetros de optimización del backbone, manteniendo el resto de la receta idéntica a la línea base.

El modelo resuelve segmentación densa de 10 clases de cobertura terrestre (maíz, caña de azúcar, mandioca, arroz, otros cultivos, agua, árboles, vegetación inundada, área construida y otros) sobre imágenes Sentinel-2 L2A de 12 bandas, en teselas de 224x224 píxeles. Se apoya en TerraTorch como librería de inferencia y despliegue, con un decodificador UperNet sobre el encoder TerraMind.

Es relevante porque publica un checkpoint totalmente especificado (arquitectura, receta, métricas) en un dominio de nicho como el sudeste asiático, donde los modelos fundacionales geoespaciales genéricos suelen rendir por debajo de lo esperado. El coste computacional es contenido (99,37 M de parámetros, 15,16 ms por tesela en T4 con fp16), lo que lo hace apto para pipelines de teledetección a escala regional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder TerraMind-1.0-base (terramind_v1_base) + decodificador UperNet |
| Parametros totales | 99,37 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 12 x 224 x 224 píxeles) |
| Tipos de cuantizacion | no disponible (checkpoint fp16 en PyTorch) |
| Idiomas soportados | en, th (metadatos de la model card; la tarea es de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt): `terramind_v1_kaoA_best.pt` |
| Modalidad de entrada | Sentinel-2 L2A, 12 bandas (B1, B2, B3, B4, B5, B6, B7, B8, B8A, B9, B11, B12) |
| Clases de salida | 10 clases de cobertura terrestre |
| Librería | TerraTorch >= 1.2.4 |
| Modelo base | ibm-esa-geospatial/TerraMind-1.0-base |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura combina el encoder del modelo fundacional TerraMind-1.0-base con un decodificador UperNet construido mediante `EncoderDecoderFactory` de TerraTorch. La entrada es un parche de embedding de modalidad `S2L2A` con 12 bandas a reflectancia superficial Sentinel-2 L2A (escala x10000), normalizado con las estadísticas de preentrenamiento de TerraMind. La salida son logits por píxel sobre 10 clases.

El ajuste fino se realizó con AdamW, pérdida de entropía cruzada ponderada por clase (pesos de raíz inversa de frecuencia) más Dice con peso 0,5, 30 épocas con paciencia de early stopping de 8, batch de 16, muestreador balanceado por clase con 6.000 ventanas por época, aumentación de flips y rotaciones de 90 grados, precisión fp16 y semilla 42, sobre una única GPU NVIDIA Tesla T4. La variante A se distingue de la línea base únicamente en dos hiperparámetros: multiplicador de learning rate del backbone de 0,1 a 0,3 y weight decay de 0,01 a 0,05, permitiendo que el encoder preentrenado se aleje más de su solución original. El resto de la receta (datos, semilla, épocas, batch, muestreador, schedule y métricas) es idéntico entre las siete variantes comparadas. El protocolo de evaluación emplea una partición espacial, no aleatoria a nivel de píxel.

## Capacidades

- Segmentación semántica densa de cobertura terrestre en 10 clases sobre imágenes Sentinel-2 L2A de 12 bandas.
- Discriminación de cultivos específicos (maíz, caña de azúcar, mandioca, arroz) frente a otras coberturas.
- Detección de agua, vegetación inundada, árboles y áreas construidas en teselas de 224x224.
- Inferencia rápida: 15,16 ms por tesela en T4 con fp16 y batch 1.
- Integración con el ecosistema TerraTorch para pipelines de teledetección.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües limitadas a los metadatos; la tarea es puramente visual.

## Casos de uso

- Monitorización agrícola regional: clasificación de tipos de cultivo (arroz, maíz, caña, mandioca) sobre mosaicos Sentinel-2 de Tailandia para estimación de superficies sembradas y seguimiento de campañas.
- Cartografía de cobertura terrestre a escala de ~40.000 km²: generación de mapas de 10 clases con teselas de 224x224, apto para actualizaciones periódicas con imágenes Sentinel-2 L2A.
- Evaluación de daños por inundaciones: la clase de vegetación inundada y la de agua permiten identificar áreas afectadas en comparación con una línea base previa al evento.
- Planificación urbana: la clase de área construida facilita el seguimiento de la expansión urbana sobre series temporales de Sentinel-2.
- Reproducibilidad de investigación: sirve como checkpoint de referencia para replicar los resultados del envío a CVPR 2027 y comparar variantes de optimización, pérdida y decodificador.
- Despliegue en hardware modesto: con 99,37 M de parámetros y 15,16 ms por tesela en T4, es viable en entornos con GPUs de gama media para procesamiento por lotes de grandes volúmenes de imágenes.
- Gestión forestal y de recursos hídricos: las clases de árboles y agua permiten monitorizar masas forestales y cuerpos de agua en cuencas concretas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de GISTDA Thailand (métricas no verificadas de forma independiente):

| Metrica | Valor |
|---|---|
| mIoU (%) | 40,81 |
| Overall Accuracy (%) | 78,61 |
| Macro F1 (%) | 52,48 |
| Macro Precision (%) | 50,59 |
| Macro Recall (%) | 55,78 |

Según la model card, el mIoU de 40,81 supone -0,02 pp respecto a TerraMind-1.0-base entrenado con la misma receta, con un ranking de 4 sobre 7 variantes comparadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 99,37 M de parámetros en fp16 el checkpoint ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA Tesla T4 es la hardware de referencia declarada (15,16 ms por tesela, fp16, batch 1); cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: TerraTorch >= 1.2.4 como vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: 15,16 ms por tesela de 224x224 en T4 con fp16 y batch 1, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU (GISTDA Thailand) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAO-TerraMind-A | 99,37 M | 12 x 224 x 224 | 40,81 | Apache-2.0 | Hugging Face |
| TerraMind-1.0-base (misma receta) | no disponible | 12 x 224 x 224 | 40,83 (referencia, -0,02 pp) | Apache-2.0 (modelo base) | Hugging Face |
| KAO-B y KAO-C (mismas variantes) | no disponible | 12 x 224 x 224 | no disponible en la información | Apache-2.0 | Hugging Face |

No se dispone de datos publicados de otros modelos fundacionales geoespaciales evaluados sobre el mismo conjunto GISTDA Thailand en la información proporcionada.

## Limitaciones y advertencias

- El mIoU de 40,81 es modesto en términos absolutos y ligeramente inferior (-0,02 pp) a la línea base con la misma receta; la variante A no mejora al modelo de referencia.
- El modelo está especializado en Tailandia y en Sentinel-2 L2A; su rendimiento fuera de esa región o con otras fuentes de imagen no está documentado.
- Solo cubre 10 clases de cobertura terrestre; no es un modelo de propósito general ni admite otras tareas.
- El código de entrenamiento no se incluye mientras el paper está en revisión; solo se publica el helper de inferencia, la configuración y los resultados.
- Las métricas del model-index figuran como no verificadas (`verified: false`); no hay validación independiente.
- Riesgo de sesgo ligado a la distribución espacial del conjunto de datos (~40.000 km² de Tailandia) y a la partición espacial empleada.
- No se documentan riesgos de alucinación en el sentido generativo, pero sí posibles errores de clasificación en clases minoritarias (Macro F1 de 52,48 frente a Overall Accuracy de 78,61 sugiere desequilibrio entre clases).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base TerraMind-1.0-base.
- Para producción, validar el rendimiento en la región concreta de despliegue antes de confiar en las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KAO-TerraMind-A
- Modelo base TerraMind-1.0-base: https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base
- TerraTorch (librería): https://github.com/IBM/terratorch
