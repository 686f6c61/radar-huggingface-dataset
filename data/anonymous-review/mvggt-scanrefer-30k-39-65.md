# anonymous-review/mvggt-scanrefer-30k-39-65

## Resumen

MVGGT ScanRefer 30k es un checkpoint de investigación para segmentación de referencias 3D (referring segmentation) sobre escenas interiores, desarrollado por el usuario anónimo `anonymous-review` en el contexto de una reproducción del pipeline MVGGT. El modelo parte de la arquitectura MVGGT inicializada desde Pi3 y RoBERTa-base, y se ha entrenado sobre el dataset ScanRefer alineado, con cuatro vistas por muestra a resolución 504 × 378. El checkpoint corresponde a 30.000 pasos de entrenamiento y reporta un 39,65 % de mIoU global sobre las 9.508 consultas de validación de MV-Refer.

La relevancia de esta ficha es acotada: se trata de un artefacto de reproducción experimental, sin model card pública completa, sin licencia declarada y sin pipeline definido en Hugging Face. No obstante, su interés técnico reside en que combina un backbone visual multi-vista (MVGGT/Pi3) con un codificador de lenguaje (RoBERTa-base) para resolver la tarea de localizar una región 3D descrita en lenguaje natural dentro de una escena.

El checkpoint tiene 1.343.862.563 parámetros (aproximadamente 1,34 mil millones) y un tamaño de repositorio de 5,4 GB en formato safetensors. La evaluación reportada emplea ocho vistas a 518 × 336 y un umbral de máscara de 0,5, distinto de la configuración de entrenamiento, lo que conviene tener en cuenta al interpretar la métrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MVGGT (backbone visual multi-vista inicializado desde Pi3) con codificador de texto RoBERTa-base |
| Parametros totales | 1.343.862.563 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con `metrics.json` y `weights.sha256` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MVGGT, inicializada a partir de los pesos oficiales de Pi3 (componente visual) y RoBERTa-base (componente lingüístico). Se trata por tanto de un modelo multimodal que fusiona representaciones de imagen multi-vista con embeddings de texto para producir una segmentación de región en 3D. El entrenamiento se realizó sobre el LMDB alineado de ScanRefer, con cuatro vistas por muestra a resolución 504 × 378, durante 30.000 pasos.

La evaluación se realizó con una configuración distinta a la de entrenamiento: ocho vistas a 518 × 336 y umbral de máscara de 0,5, sobre las 9.508 consultas de validación de MV-Refer. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura MVGGT.

## Capacidades

- Segmentación de referencias 3D: localiza una región de una escena interior a partir de una descripción en lenguaje natural.
- Procesamiento multi-vista: consume varias vistas de una misma escena (cuatro en entrenamiento, ocho en evaluación).
- Comprensión de lenguaje natural vía RoBERTa-base para interpretar las expresiones de referencia.
- Integración con el pipeline ScanRefer/MV-Refer para evaluación estandarizada.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión general, audio ni capacidades multilingües más allá de lo que permita RoBERTa-base.

## Casos de uso

- Investigación en referring segmentation 3D: sirve como checkpoint de referencia para reproducir y comparar resultados sobre MV-Refer con la métrica de mIoU global.
- Evaluación de arquitecturas multi-vista: permite estudiar cómo afecta el número de vistas (cuatro en entrenamiento frente a ocho en evaluación) al rendimiento de segmentación.
- Ablaciones de resolución: al estar entrenado a 504 × 378 y evaluado a 518 × 336, es útil para analizar la sensibilidad a cambios de resolución en el backbone visual.
- Punto de partida para fine-tuning: al inicializarse desde Pi3 y RoBERTa-base, puede servir como base para experimentos posteriores sobre otros datasets de referring segmentation.
- Robótica e interacción en interiores (uso experimental): la localización de regiones descritas en lenguaje natural es un componente relevante para tareas de manipulación guiada por instrucciones, aunque este checkpoint no está validado para producción.
- Reproducibilidad y auditoría: la inclusión de `metrics.json` y `weights.sha256` facilita la verificación de integridad y la replicación de resultados en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| MV-Refer (validacion, 9.508 consultas) | mIoU global | 39,65 % | 8 vistas, 518 × 336, umbral de mascara 0,5 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,34 mil millones de parámetros en fp32 se requieren aproximadamente 5,4 GB solo para pesos, más memoria para activaciones multi-vista.
- GPU recomendadas: no disponibles; por tamaño, cabría esperar que una GPU con 16-24 GB de VRAM (por ejemplo RTX 4090 o A10) sea suficiente en precisión reducida, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más, sujeto a la memoria de activaciones del backbone multi-vista.
- Opciones de despliegue: no documentadas; el checkpoint se distribuye como `model.safetensors` para cargar como state dict, sin integración declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos comparables de referring segmentation 3D en la información disponible.

## Limitaciones y advertencias

- Checkpoint de investigación sin licencia declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso de explotación.
- Sin model card completa ni pipeline definido: la integración requiere cargar manualmente el state dict y conocer la arquitectura MVGGT.
- Métrica reportada en configuración distinta a la de entrenamiento (ocho vistas y resolución superior), lo que puede inflar o desviar la comparación con otros trabajos.
- Entrenado exclusivamente sobre ScanRefer alineado: dominio limitado a escenas interiores de ese dataset.
- Riesgo de sobreajuste al benchmark MV-Refer y de escasa generalización a otras distribuciones de escenas o expresiones.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante expresiones ambiguas.
- No apto para producción sin validación adicional: sin datos de latencia, throughput ni estabilidad en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/anonymous-review/mvggt-scanrefer-30k-39-65
