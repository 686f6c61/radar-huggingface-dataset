# caduobristo/calcadas-curitiba

## Resumen

`caduobristo/calcadas-curitiba` es un repositorio de clasificadores de visión por computador para evaluar la calidad y el estado de las aceras (aceras) de Curitiba, Brasil, desarrollado por el usuario caduobristo en colaboración con el IPPUC (Instituto de Pesquisa e Planejamento Urbano de Curitiba). No es un modelo de lenguaje generativo, sino un conjunto de cabezas de clasificación y pipelines de scikit-learn calibrados sobre representaciones extraídas de DINOv2, orientados a la triaje automatizado de vía pública con explicabilidad.

El problema que resuelve es el sesgo cultural del *petit-pavé* y de los pavimentos de piedra portuguesa: los modelos genéricos de calidad de acera confunden patrones decorativos con defectos reales (ondulaciones, grietas). La versión 4, recomendada para producción, se entrenó sobre 1.171 imágenes de 10 vías y ofrece un pipeline binario de triaje con 85,4 % de accuracy y 0,856 de weighted F1, además de un etiquetador multi-label de 11 clases de defectos y obstáculos.

El repositorio está pensado para integrarse en flujos de inspección urbana y movilidad, con pesos en formato `.pth` (PyTorch) y `.joblib` (scikit-learn), licencia MIT y soporte de idiomas portugués e inglés en la documentación. Su relevancia actual radica en la combinación de transfer learning sobre DINOv2 con supervisión débil *Teacher-Student* para reducir falsos positivos en pavimentos íntegros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 (ViT-Large 1024D o ViT-Base 768D) con cabezas lineales de clasificación y pipelines scikit-learn |
| Parametros totales | No disponible (el repo no publica el recuento de parámetros de las cabezas; el backbone DINOv2-Large tiene ~304 M y el Base ~86 M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt) e inglés (en) en documentación y etiquetas |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state_dict) y `.joblib` (pipelines scikit-learn) |

## Arquitectura y entrenamiento

El sistema no entrena un transformer desde cero: extrae representaciones de 1024 dimensiones con DINOv2-Large o de 768 dimensiones con DINOv2-Base, partiendo de los modelos preentrenados del Project Sidewalk (`projectsidewalk/sidewalk-tagger-ai-surfaceproblem`), y sobre esas embeddings ajusta cabezas lineales y pipelines de clasificación. La versión 4 incluye un etiquetador multi-label de 11 clases de defectos y obstáculos físicos, entrenado con supervisión débil en esquema *Teacher-Student*, que excluye deliberadamente la clase `brick/cobblestone` para evitar que el patrón de piedra portuguesa se confunda con ondulaciones o grietas.

Los pipelines de clasificación se calibraron sobre el dataset v4 (1.171 imágenes en 10 vías) y el v3 (750 imágenes en 6 vías) como línea base. Se publican tres escenarios: binario (`Transitável` frente a `Inadequada` + `Sem calçada`), de 3 clases con rechazo (`Adequada`, `Inadequada Geral`, `Não identificável`) y de 3 clases sin rechazo (`Adequada`, `Com Defeito`, `Sem calçada`). No se documentan en la model card el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni si hubo RLHF/DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Clasificación binaria de transitabilidad de aceras: separa `Transitável` de situaciones críticas que requieren intervención.
- Clasificación multiclase con rechazo: distingue `Adequada`, `Inadequada Geral` y `Não identificável` (útil para descartar imágenes no evaluables).
- Clasificación multiclase sin rechazo: `Adequada`, `Com Defeito` y `Sem calçada`.
- Etiquetado multi-label de 11 clases de defectos y obstáculos físicos sobre imágenes de acera.
- Explicabilidad: al ser cabezas lineales sobre embeddings DINOv2, permite inspeccionar la contribución de características y reducir falsos alarmes en pavimentos de piedra portuguesa.
- Transfer learning específico para el dominio de Curitiba, corrigiendo el sesgo cultural del *petit-pavé*.
- Soporte de inferencia en CPU y GPU mediante PyTorch y scikit-learn; no requiere tool calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Triaje masivo de aceras a partir de imágenes de street view: el pipeline binario v4 permite priorizar qué tramos requieren inspección presencial, con 85,4 % de accuracy y 0,856 de weighted F1 sobre el conjunto de validación.
- Planificación de mantenimiento urbano: el etiquetador de 11 clases identifica defectos y obstáculos concretos para generar órdenes de reparación priorizadas por tipo de patología.
- Inventario de accesibilidad: la clase `Sem calçada` permite detectar tramos sin acera y alimentar mapas de accesibilidad para movilidad reducida.
- Control de calidad de datos de campo: la clase de rechazo `Não identificável` del escenario 3 con rechazo evita que imágenes borrosas u obstruidas contaminen las estadísticas de estado de la vía.
- Seguimiento temporal de intervenciones: al estar organizado por versiones de dataset (v3, v4), permite comparar el estado de una misma vía antes y después de una obra.
- Investigación en sesgos culturales de visión artificial: sirve como caso de estudio reproducible de cómo el *petit-pavé* y la piedra portuguesa generan falsos positivos en modelos genéricos de calidad de acera.
- Integración en pipelines de inspección con dron o vehículo instrumentado: al usar DINOv2 como extractor y cabezas ligeras, el coste de inferencia es bajo y puede ejecutarse en lotes sobre grandes volúmenes de imágenes.

## Benchmarks y rendimiento

| Escenario (v4) | Métrica | Valor |
|---|---|---|
| Clasificador binario (Cenário 5) | Accuracy | 85,4 % |
| Clasificador binario (Cenário 5) | Weighted F1 | 0,856 |
| Clasificador 3 clases con rechazo (Cenário 4) | Accuracy | 75,7 % |
| Clasificador 3 clases sin rechazo (Cenário 3) | Accuracy | No disponible |
| Tagger multi-label 11 clases | Métricas | No disponible |

No se han publicado resultados comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: las cabezas lineales y los pipelines `.joblib` son ligeros (del orden de megabytes); el coste real lo determina el backbone DINOv2. DINOv2-Base (768D) cabe en GPUs de consumo con 4-8 GB de VRAM en FP16; DINOv2-Large (1024D) requiere del orden de 8-12 GB en FP16, aunque el dato exacto no se publica en la model card.
- GPU recomendadas: RTX 3060/4060 o superiores para DINOv2-Base; RTX 4090, A100 o H100 para procesar lotes grandes con DINOv2-Large.
- Cabe en GPU de consumo: sí, especialmente con el backbone Base y en inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch para el backbone y las cabezas `.pth`; scikit-learn + joblib para los pipelines de clasificación; exportación a ONNX o TorchScript no documentada pero viable para servir el extractor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caduobristo/calcadas-curitiba | Clasificador de aceras sobre DINOv2 | Imagen (1024D / 768D) | 85,4 % accuracy binario | MIT | Hugging Face |
| projectsidewalk/sidewalk-tagger-ai-surfaceproblem | Tagger de superficie de acera (backbone de partida) | Imagen | No disponible en esta ficha | No disponible | Hugging Face |
| DINOv2 (Meta) | Backbone visual auto-supervisado | Imagen | Métricas genéricas de visión, no específicas de aceras | Licencia DINOv2 (no MIT) | Hugging Face / GitHub |

La comparativa con alternativas específicas de calidad de acera no está disponible en la información proporcionada; el resto de modelos de la tabla no son equivalentes funcionales directos.

## Limitaciones y advertencias

- Dominio geográfico restringido: entrenado sobre 1.171 imágenes de 10 vías de Curitiba (v4); la generalización a otras ciudades o tipos de pavimento no está validada.
- Sesgo cultural inverso: el ajuste para el *petit-pavé* y la piedra portuguesa puede reducir la sensibilidad a defectos reales en esos mismos pavimentos.
- El escenario de 3 clases con rechazo baja al 75,7 % de accuracy, insuficiente para decisiones automáticas sin revisión humana.
- Riesgo de falsos negativos en la clase `Sem calçada` y en obstáculos poco representados en el dataset.
- No es un modelo generativo: no admite prompts en lenguaje natural ni tool calling; su uso requiere un pipeline de extracción de embeddings previo.
- Licencia MIT permite uso comercial, pero no se documentan garantías ni limitaciones de responsabilidad sobre decisiones urbanas tomadas a partir de sus salidas.
- No se publican métricas del etiquetador multi-label de 11 clases ni del escenario de 3 clases sin rechazo, lo que impide evaluar su fiabilidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/caduobristo/calcadas-curitiba
- Backbone de partida (Project Sidewalk): https://huggingface.co/projectsidewalk/sidewalk-tagger-ai-surfaceproblem
- DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- No se han encontrado en la búsqueda web papers, blogs, demos ni repositorios adicionales asociados a este modelo.
