# cbc-528a/vidino-agri

## Resumen

ViDINO Agriculture es un sistema de clasificación y segmentación de enfermedades de plantas construido sobre un backbone DINOv2 ViT-S/14 congelado. Lo desarrolla el usuario cbc-528a y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto en el ámbito agrícola: identificar entre 90 clases de enfermedades y estados sanos en cultivos, además de ofrecer una ruta few-shot para clases no vistas y una segmentación experimental de tejido anómalo.

La arquitectura separa dos cabezas independientes sobre un mismo embedding de 384 dimensiones: un clasificador lineal de 90 clases (`classifier.pt`, ~140 KB) y un decodificador convolucional de segmentación (`segmentation.pt`, ~575 KB). El backbone es DINOv2 ViT-S/14 con 22,06 M de parámetros y parches de 14 px, que nunca recibe gradientes. Esta separación permite versionar y sustituir cada cabeza por separado.

El modelo está orientado al contexto agrícola vietnamita, con datos de arroz, durián y otros cultivos, e incluye auditorías de procedencia y licencias de cada fuente de datos. Es relevante para desarrolladores que necesiten un sistema ligero de diagnóstico visual de cultivos con requisitos de hardware modestos y una ruta explícita para detectar clases nuevas mediante few-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S/14 congelado + cabeza lineal de clasificación + decodificador convolucional de segmentación |
| Parametros totales | 22,06 M (backbone) + ~140 KB (clasificador) + ~575 KB (segmentador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 px para clasificación, 518 px para segmentación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch); backbone vía `facebook/dinov2-small` o `torch.hub` `dinov2_vits14` |

## Arquitectura y entrenamiento

El backbone es DINOv2 ViT-S/14, un transformer de visión con 22,06 M de parámetros, token CLS de 384 dimensiones y parches de 14 px. Se mantiene completamente congelado: no se ha escrito ningún gradiente en sus pesos. El autor documenta que un intento de preentrenamiento continuo adaptado al dominio falló estructuralmente, porque Meta no publica la cabeza de preentrenamiento DINO y el objetivo de prototipos colapsa a la solución uniforme. Este diagnóstico queda registrado en `reports/stage2_diagnosis.md`.

La clasificación se entrena sobre embeddings cacheados a 224 px (redimensionado del lado corto a 256 con bicúbico, recorte central a 224, normalización ImageNet). La cabeza es una única capa lineal de 384 a 90 con pesos de clase inversos a la frecuencia y raíz cuadrada, entrenada con AdamW (lr 1e-3, weight decay 1e-4, batch 256, early stopping), alcanzando un top-1 de validación de 0,8653. Los datos de clasificación suman 122.234 filas que, tras deduplicación, quedan en 70.395 imágenes únicas, con splits de 45.488 entrenamiento, 5.813 validación y 5.836 test sobre 90 clases. Se documentan conflictos de etiqueta (2.509 filas con la misma foto bajo dos etiquetas), duplicación masiva en el conjunto de arroz (70,9 %) y heterogeneidad de calidad en la fuente 17C67DHC. La segmentación usa un decodificador convolucional a 518 px (rejilla nativa de preentrenamiento de 37×37 tokens) y se marca como vista previa experimental con cobertura limitada de cultivos.

## Capacidades

- Clasificación de imágenes en 90 clases de enfermedades y estados sanos de cultivos, con top-1 de validación de 0,8653.
- Clasificación few-shot sobre el mismo embedding, sin pesos adicionales, para clases mostradas en el momento de la consulta.
- Segmentación experimental de tejido anómalo mediante decodificador convolucional (vista previa l2-v0.1, cobertura limitada).
- Inferencia rápida: ~20 ms/imagen a 224 px en una GTX 1070 para clasificación; ~1 s/imagen a 518 px con inferencia por teselas para fotos de 1–4 kpx.
- Soporte de dos idiomas en la documentación y etiquetas: inglés y vietnamita.
- No incluye detección automática de novedad ni open-set: decidir si una enfermedad es nueva es responsabilidad del llamador, y para eso existe la ruta few-shot.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de visión, no un LLM).

## Casos de uso

- Diagnóstico de enfermedades en campo: una aplicación móvil captura una foto de hoja y el clasificador devuelve una de las 90 clases conocidas en ~20 ms, adecuado para dispositivos con GPU modesta o incluso CPU.
- Triaje previo a consulta experta: el sistema filtra imágenes sanas frente a sospechosas y deriva solo los casos anómalos a un agrónomo, reduciendo carga de revisión manual.
- Clasificación few-shot de cultivos no cubiertos: cuando aparece una enfermedad fuera de las 90 clases, el llamador proporciona ejemplos de la nueva clase y la ruta few-shot clasifica sin reentrenar el backbone.
- Segmentación de tejido afectado para cuantificación: el decodificador experimental permite estimar el área foliar dañada en fotos de 1–4 kpx, útil para seguimiento de severidad, con la cautela de su cobertura limitada.
- Monitorización de cultivos vietnamitas: arroz y durián están entre las fuentes principales, por lo que encaja en despliegues agrícolas de Vietnam con etiquetas en vietnamita.
- Investigación en visión agrícola: el repositorio incluye auditoría de licencias por fuente, checksums y script de verificación, lo que facilita reproducibilidad y comparación de cabezas versionadas por separado.
- Integración en pipelines de inspección: al ser pesos pequeños (~140 KB y ~575 KB) sobre un backbone de 88 MB, se puede empaquetar en servicios ligeros o en el borde sin dependencia de `transformers.pipeline`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 de validación (clasificación, 90 clases) | 0,8653 |
| Precisión test cubierto (Tier 2, cabeza ponderada) | 0,8610 |
| Precisión test bruto (todas las filas) | 0,8393 |
| Precisión test 17C limpio (n=491) | 0,857 |
| Precisión test 17C ruidoso (n=2.830) | 0,760 |
| Fuga por duplicados de baja frecuencia | 0,4 % (13/3.321) |
| Mejora de cabeza ponderada vs no ponderada | +0,6 corregido por cobertura, +2,4 macro top-1 |
| Latencia clasificación (GTX 1070, 224 px) | ~20 ms/imagen |
| Latencia segmentación (GTX 1070, 518 px, teselas) | ~1 s/imagen para 1–4 kpx |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: el backbone DINOv2 ViT-S/14 ocupa ~88 MB en pesos; con activaciones a 224 px cabe holgadamente en GPUs de 4 GB o menos. La segmentación a 518 px con teselas requiere más memoria, pero sigue siendo modesta.
- GPU recomendadas: cualquier GPU consumer reciente sirve; el autor reporta ~20 ms/imagen en una GTX 1070 para clasificación. Para segmentación por teselas, una RTX 3060 o superior reduce el tiempo por imagen.
- Cabe en GPU consumer: sí, en GTX 1070 y modelos superiores; también es viable en CPU para clasificación a 224 px, aunque con mayor latencia.
- Opciones de despliegue: PyTorch nativo con `torch.hub` (`dinov2_vits14`) o `facebook/dinov2-small`; el paquete de inferencia está en el repositorio GitHub `vi_cultural_dinov2`. No se usa `transformers.pipeline` porque la llamada multi-tarea (clasificar + segmentar) no encaja en un único pipeline de HF.
- Latencia y throughput: ~20 ms/imagen para clasificación y ~1 s/imagen para segmentación con teselas en GTX 1070; el throughput escala con la GPU disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViDINO Agriculture | 22,06 M (backbone) + cabezas ligeras | 224 px clasificación, 518 px segmentación | Top-1 val 0,8653; test cubierto 0,8610 | Apache-2.0 | Hugging Face + GitHub |
| DINOv2 ViT-S/14 (base) | 22,06 M | 518 px nativo | No disponible como clasificador de enfermedades | Apache-2.0 | Hugging Face (`facebook/dinov2-small`) |
| PlantVillage (clasificadores típicos) | variable | variable | No disponible en la información | CC BY-SA 3.0 (dataset) | Uso como eval-only en este proyecto |
| PlantDoc (clasificadores típicos) | variable | variable | No disponible en la información | CC BY 4.0 (dataset) | Uso como suplemento en este proyecto |

La comparación directa con clasificadores específicos de enfermedades no está disponible en la información proporcionada; los datasets PlantVillage y PlantDoc se usan aquí como fuentes de evaluación y suplemento, no como modelos comparables publicados.

## Limitaciones y advertencias

- La segmentación está marcada como vista previa experimental (l2-v0.1) con cobertura limitada de cultivos; no debe usarse en producción sin validación adicional.
- No hay detección automática de novedad ni open-set: el modelo no decide si una enfermedad es nueva; esa responsabilidad recae en el llamador mediante la ruta few-shot.
- El backbone está congelado y el preentrenamiento continuo adaptado al dominio falló estructuralmente, por lo que no hay adaptación de dominio en los pesos del backbone.
- Heterogeneidad de calidad en la fuente 17C67DHC: 42,5 % de imágenes limpias en entrenamiento frente a 15 % en test; algunas clases son enteramente ruidosas (oruga de soja mediana 0,31, mancha anular de caña 0,19). El ruido de clase confunde y el denoising no lo corrige (baja la precisión de 0,867 a 0,800 mediana).
- 137 filas de test de yuca 17C quedan sin cobertura (sin par de entrenamiento) y se excluyen de la métrica cubierta.
- Conflictos de etiqueta: 2.509 filas con la misma foto bajo dos etiquetas; 1.212 descartadas y 1.297 mantenidas solo para entrenamiento, excluidas de validación y test.
- Fuga por duplicados de baja frecuencia del 0,4 % (13/3.321), aceptada pero documentada.
- Idiomas limitados a inglés y vietnamita; el etiquetado y la documentación no cubren otros contextos agrícolas.
- Licencia Apache-2.0 permite uso comercial, pero las fuentes de datos tienen licencias mixtas (Apache-2.0, CC BY 4.0, CC BY-NC, CC BY-SA 3.0, CC BY-NC-ND) y el repositorio incluye `DATA_LICENSES.md` con la auditoría por fuente; conviene revisarla antes de un despliegue comercial.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de falsos positivos/negativos en clases con ruido o baja representación.

## Enlaces

- Hugging Face: https://huggingface.co/cbc-528a/vidino-agri
- Backbone DINOv2 ViT-S/14: https://huggingface.co/facebook/dinov2-small
- Repositorio de inferencia (GitHub): `vi_cultural_dinov2` (referenciado en la model card)
- Dataset PlantDoc: https://huggingface.co/datasets/plantdoc (referenciado como suplemento)
- Dataset PlantVillage: referenciado como eval-only (CC BY-SA 3.0)
- Dataset PlantSeg: referenciado como eval-only (CC BY-NC-ND)
- Dataset Rice Disease & Crop Recommendation: referenciado como fuente principal (Apache-2.0)
- Dataset Vietnamese Durian Leaf Disease: referenciado como fuente principal (CC BY 4.0)
- Dataset 17C67DHC: referenciado como expansión Tier 2 (CC BY 4.0)
