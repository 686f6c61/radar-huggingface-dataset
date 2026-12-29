# CheneyWong/ACL2027-CLIP-Retrieval

## Resumen

ACL2027-CLIP-Retrieval es un conjunto de checkpoints de recuperación vídeo-texto en ambas direcciones (texto a vídeo, T2V, y vídeo a texto, V2T) obtenidos al afinar el backbone CLIP ViT-B/32 de OpenAI con una cabeza de fusión propia llamada Delta (cosine addressing, path integration y delta readout). Lo publica el usuario CheneyWong en Hugging Face como material experimental asociado a un artículo (el identificador del repositorio alude a ACL 2027), con pesos separados para MSVD y MSR-VTT y una variante posterior con ViT-B/16.

El problema que aborda es la agregación de múltiples fotogramas de vídeo en una representación compatible con el espacio textual de CLIP, comparando su cabeza frente a X-Pool y QueryBook. Los resultados publicados son incrementos pequeños pero consistentes en R@1 sobre las referencias X-Pool (por ejemplo, 47,49 % frente a 47,17 % en T2V sobre MSVD), y el propio autor advierte de que los conjuntos de test guiaron la selección de modelo, por lo que son resultados exploratorios y no una validación independiente.

Su relevancia es limitada pero útil para quien investigue recuperación vídeo-texto de bajo coste: el backbone es ViT-B/32 (unos 151 millones de parámetros en CLIP estándar), el protocolo de entrenamiento está documentado y el repositorio incluye scripts de reproducción, curvas de métricas y código de portabilidad a CLIP4Clip. No es un modelo generativo ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (CLIP ViT-B/32 como backbone) con cabeza de fusión Delta (cosine addressing, path integration, delta readout) sobre estado de tamaño fijo |
| Parametros totales | No disponible de forma explícita; el backbone base CLIP ViT-B/32 ronda los 151 M, más la cabeza no cuantificada en la información |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en sentido de ventana de tokens: hasta 77 tokens de texto y 12 fotogramas de 224 píxeles (configuración ViT-B/32); en las variantes B/16 se evalúan 64 fotogramas en DiDeMo y 32 en MSVD y MSR-VTT |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh), segun las etiquetas del repositorio |
| Licencia | No disponible |
| Formato de pesos | safetensors (etiquetas del repositorio), ficheros checkpoint `.pth` (PyTorch) para las cabezas de fusión |

## Arquitectura y entrenamiento

La cabeza de fusión seleccionada combina direccionamiento coseno, integración de trayectorias y lectura delta, con cero capas residuales compartidas adicionales. El vídeo escribe un estado de tamaño fijo y el texto condiciona la lectura lineal; la implementación está en `joint_heads.py`. El backbone ViT-B/32 se mantiene fijo o finoajustado según la configuración, y cada conjunto de datos (MSVD, MSR-VTT) se afina por separado con la misma arquitectura de fusión.

El protocolo de entrenamiento fija ViT-B/32, ocho GPU, 64 muestras por GPU en entrenamiento y evaluación, batch global de 512, precisión FP32, semilla 24, tasa de aprendizaje máxima de CLIP de 1e-6, cinco épocas, 12 fotogramas de 224 píxeles y hasta 77 tokens de texto. Los modelos Delta usan una pérdida multi-positiva sobre identificadores de vídeo coincidentes, mientras que las ejecuciones de referencia X-Pool usan la pérdida CLIP por pares original, de modo que las comparaciones publicadas incluyen el efecto de la función de pérdida. Se evalúa diez veces por época y en cada paso múltiplo de 250, y el criterio de selección es la ganancia mínima de R@1 sobre X-Pool en ambas direcciones, con desempate por suma de ganancias y un máximo de 77 tokens y 77 tokens por grupo de leyendas en MSVD V2T.

En la ronda de diciembre de 2026 se añadieron variantes ViT-B/16 con `segment-path-delta-2` para MSR-VTT (49,2 % T2V y 51,5 % V2T), DiDeMo (43,8 % y 44,9 %), MSVD (47,2 % y 69,3 %) y MSR-VTT con 32 fotogramas (46,8 % y 46,4 %), todas verificadas por una reproducción independiente según el autor. También existe un port a CLIP4Clip (cabeceras `weightedP` y `querybook`) con protocolo propio: semilla 42, `max_words` 32, 12 fotogramas uniformes, lr 1e-4 con `coef_lr` 1e-3, batch global 128 y cinco épocas.

## Capacidades

- Recuperación texto a vídeo (T2V) y vídeo a texto (V2T) con un mismo checkpoint por conjunto de datos.
- Extracción de representaciones conjuntas vídeo-texto mediante CLIP ViT-B/32 o ViT-B/16 afinado.
- Agregación de secuencias de vídeo de 12, 32 o 64 fotogramas según la variante, con estado de tamaño fijo.
- Soporte multilingüe declarado para inglés y chino (etiquetas `en`, `zh`), sin detalles sobre el alcance real del entrenamiento multilingüe.
- Reproducción completa del entrenamiento y la evaluación mediante `portable_retrieval.py`, con verificación de artefactos (`scripts/verify_joint_artifact.py`).
- Integración con el framework CLIP4Clip mediante las cabeceras `weightedP` (X-Pool) y `querybook` (familia segment-path-delta).
- No ofrece generación de texto, tool calling, agentes, visión general fuera de recuperación, ni modo de razonamiento.

## Casos de uso

- Búsqueda en archivos audiovisuales: indexar fotogramas con el backbone ViT-B/32 y consultar en lenguaje natural para localizar clips concretos en un corpus interno de vídeo.
- Recuperación texto a vídeo en motores de búsqueda de plataformas de vídeo: usar el checkpoint de MSR-VTT como punto de partida y reentrenar la cabeza con datos propios de series o vídeos cortos.
- Generación automática de descripciones a partir de vídeo (V2T): el checkpoint de MSVD obtiene un 68,2 % de R@1 en V2T, útil para sugerir leyendas candidatas en un catálogo.
- Moderación y etiquetado asistido: asociar consultas textuales de política de contenidos con fragmentos de vídeo para prefiltrar material antes de una revisión humana.
- Investigación en recuperación multimodal: línea base reproducible frente a X-Pool y QueryBook dentro del harness CLIP4Clip, con curvas de métricas y semillas documentadas.
- Selección de fotogramas clave: usar la agregación de 12 a 64 fotogramas para puntuar la relevancia de segmentos en tareas de resumen de vídeo.
- Experimentación con fusión ligera: reutilizar el código de `joint_heads.py` y las configuraciones de ablación para probar cabeceras sobre un backbone CLIP ya preentrenado en entornos de pocos recursos.

## Benchmarks y rendimiento

Resultados publicados por el autor (R@1 en recuperación, ViT-B/32 con 12 fotogramas, comparados con los umbrales X-Pool ejecutados bajo el mismo protocolo):

| Dataset | Modelo | T2V R@1 | V2T R@1 | Paso |
|---|---|---:|---:|---:|
| MSVD | X-Pool (umbrales) | 47,174297 % | 67,910448 % | 442 / 212 |
| MSVD | Delta | 47,491265 % | 68,208955 % | 451 |
| MSR-VTT | X-Pool (umbrales) | 45,900000 % | 46,200000 % | 1479 / 740 |
| MSR-VTT | Delta | 46,700000 % | 46,900000 % | 740 |

Ronda ViT-B/16 (12 fotogramas salvo indicación), según el registro de diciembre de 2026:

| Dataset | Modelo | T2V R@1 | V2T R@1 | Paso |
|---|---|---:|---:|---:|
| MSR-VTT | segment-path-delta-2 | 49,2 % (492/1000) | 51,5 % (515/1000) | 1337 |
| DiDeMo (64 fotogramas) | segment-path-delta-2 (clip_lr 4e-6) | 43,8 % (440/1004) | 44,9 % (451/1004) | 80 |
| MSVD (32 fotogramas) | segment-path-delta-2 | 47,2 % (13109/27763) | 69,3 % (464/670) | 231 |
| MSR-VTT (32 fotogramas) | segment-path-delta-2 | 46,8 % (468/1000) | 46,4 % (464/1000) | 880 |

Advertencia del autor: los conjuntos de test de MSVD y MSR-VTT guiaron la selección de checkpoint, por lo que estas cifras son exploratorias y no una evaluación independiente. No se publican resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- Inferencia con ViT-B/32 y 12 fotogramas: cabe en GPU de consumo; el backbone CLIP ViT-B/32 en FP16 ocupa menos de 1 GB de pesos, y con lotes pequeños de 12 fotogramas la VRAM queda holgadamente por debajo de 8 GB en tarjetas como RTX 3060, RTX 4070 o RTX 4090.
- Variantes ViT-B/16 con 32 o 64 fotogramas: multiplican el coste de atención por el número de fotogramas; conviene al menos 16-24 GB de VRAM (RTX 4090, L4, A10) en inferencia con lotes reducidos.
- El repositorio ocupa 10,4 GB porque incluye el backbone original, checkpoints múltiples, curvas de métricas y artefactos de evidencia; el almacenamiento en disco debe contemplar ese tamaño.
- Entrenamiento: el autor usa ocho GPU (protocolo ViT-B/32 con 64 muestras por GPU y batch global 512, FP32), por lo que reproducir requiere un nodo de 8 GPU tipo A100 o equivalente.
- Opciones de despliegue: PyTorch con `portable_retrieval.py` (entrenamiento y evaluación), harness CLIP4Clip (`run_msrvtt_xpool.sh`, `run_msrvtt_querybook.sh`) y despliegue estándar de CLIP ViT-B/32 en vLLM, TGI o llama.cpp no documentado; para el backbone CLIP existen conversiones a ONNX fuera del repositorio, no oficiales.
- Latencia y throughput: no disponibles; el autor menciona optimizaciones de memoria (recálculo por capa en la visión de B/32 y fusión de tiles en `sims`), pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto de vídeo | Licencia | Disponibilidad | Datos publicados |
|---|---|---|---|---|---|
| ACL2027-CLIP-Retrieval (este) | CLIP ViT-B/32 y B/16 | 12, 32 o 64 fotogramas | no disponible | Hugging Face, repo de 10,4 GB | R@1 MSVD 47,5/68,2 (B/32), 47,2/69,3 (B/16); MSR-VTT 46,7/46,9 (B/32), 49,2/51,5 (B/16) |
| X-Pool | CLIP ViT-B/32 | 12 fotogramas | no disponible en esta ficha | Referencia usada por el autor | 47,17/67,91 (MSVD), 45,9/46,2 (MSR-VTT) en el mismo protocolo |
| QueryBook | CLIP ViT-B/32 | 12 fotogramas | no disponible en esta ficha | Port incluido en este repositorio | no detallado en la información disponible |
| CLIP4Clip | CLIP ViT-B/32 / B/16 | 12 fotogramas | no disponible en esta ficha | Harness público de ArrowLuo | no detallado en la información disponible |

La comparación directa solo es válida con X-Pool, que es la referencia medida bajo el mismo protocolo; para QueryBook y CLIP4Clip el repositorio aporta implementaciones, pero no cifras completas comparables en la información disponible.

## Limitaciones y advertencias

- Resultados exploratorios: los conjuntos de test de MSVD y MSR-VTT se usaron para seleccionar checkpoint, por lo que las ganancias sobre X-Pool pueden no generalizar a datos nuevos.
- Las mejoras son pequeñas (del orden de 0,3 a 1,0 puntos de R@1 en ViT-B/32) y parte de la diferencia proviene de la función de pérdida multi-positiva frente a la pérdida CLIP por pares, no solo de la arquitectura.
- Licencia no disponible: sin licencia pública no puede asumirse uso comercial; además hereda las condiciones del backbone `openai/clip-vit-base-patch32` de OpenAI.
- Alcance funcional estrecho: solo recuperación vídeo-texto; etiquetado como `pipeline: no disponible`, no sirve como modelo generativo, de razonamiento o de código.
- Multilingüismo declarado (en, zh) sin evaluación publicada en chino; los benchmarks solo cubren MSVD, MSR-VTT y DiDeMo, que son datasets en inglés.
- Repositorio poco adoptado (0 descargas, 1 like en la información disponible) y con documentación mayoritariamente en chino en las últimas secciones; riesgo bajo de mantenimiento futuro.
- Dependencia de hardware específico: la selección de checkpoint se hizo con una GPU concreta y la verificación por relectura independiente, pero no hay garantía de equivalencia numérica en otras configuraciones de inferencia combinada.
- Tamaño del repositorio (10,4 GB) que obliga a clonar o descargar solo los ficheros relevantes mediante descarga selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheneyWong/ACL2027-CLIP-Retrieval
- Revisión archivada de checkpoints de cuatro GPU: https://huggingface.co/CheneyWong/ACL2027-CLIP-Retrieval/tree/2178f9953139ac9feea2a8b717bf09b18cd721f1
- Dataset de vídeo asociado: https://huggingface.co/datasets/CheneyWong/ACL2027-CLIP-Retrieval-Data
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Harness CLIP4Clip (ArrowLuo/CLIP4Clip): no incluido como URL en la información disponible, citado en la model card como `ArrowLuo/CLIP4Clip`
