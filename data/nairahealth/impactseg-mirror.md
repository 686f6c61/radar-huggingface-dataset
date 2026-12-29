# NairaHealth/IMPACTSeg-mirror

## Resumen

IMPACTSeg es un modelo de segmentación anatómica y aprendizaje de representaciones sobre imagen médica volumétrica (CT, CBCT y MRI), desarrollado por Hémon y colaboradores y publicado en arXiv:2611.32903 (2026). El repositorio analizado, `NairaHealth/IMPACTSeg-mirror`, no es un modelo original de NairaHealth: es un espejo (mirror) de los ficheros publicados por los autores, redistribuidos sin cambios bajo la misma licencia Apache-2.0 para garantizar su disponibilidad.

El problema que resuelve es la segmentación consistente de estructuras anatómicas entre distintas modalidades de imagen (TC, CBCT y RM), con representaciones compartidas entre modalidades. Se distribuye en dos variantes: una 3D (checkpoints de aproximadamente 608 MB cada uno, en 5 folds) y una 2.5D (checkpoints de aproximadamente 205 MB cada uno, en 5 folds). El interés actual radica en la creciente demanda de modelos de dominio público y licencia permisiva para pipelines de imagen médica en investigación, así como en la reproducibilidad mediante verificación por SHA-256 de cada fichero.

Un aviso del propio repositorio: se trata de modelos para investigación y no son dispositivos médicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imagen médica; se desconoce la arquitectura concreta, p. ej. red convolutional o transformer) |
| Parametros totales | no disponible (no se publican recuentos; los checkpoints 3D pesan ~608,6 MB y los 2.5D ~205,6 MB en safetensors, lo que da una cota orientativa en FP32/FP16) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible (se distribuyen únicamente pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 folds por variante), además de `Prediction.yml` y `app.json` |

## Arquitectura y entrenamiento

La model card disponible en este repositorio es un índice de espejo y no describe la arquitectura del modelo. El título del artículo de referencia indica que IMPACTSeg aborda "segmentación anatómica consistente y aprendizaje de representaciones a través de CT, CBCT y MRI". Se desconoce el número de parámetros, la composición del conjunto de entrenamiento, el número de tokens/voxels de entrenamiento, si hubo entrenamiento adversarial o la estrategia de validación cruzada más allá de la presencia de 5 folds (`fold1.safetensors` a `fold5.safetensors`) por variante.

Lo que sí puede inferirse con datos concretos es la organización de los artefactos: dos configuraciones (`fine-3d` y `fine-2.5d`), cada una con cinco checkpoints; el tamaño en disco sugiere un modelo 3D sensiblemente mayor que el 2.5D. Los ficheros `app.json` y `Prediction.yml` apuntan a una definición de aplicación/inferencia (previsiblemente basada en MONAI, formato habitual para este tipo de modelos de segmentación), pero no se confirma en la información disponible.

## Capacidades

- Segmentación semántica de estructuras anatómicas en imagen médica volumétrica (CT, CBCT y MRI), según el título del artículo de referencia.
- Variante 3D: procesa volúmenes completos, orientada a segmentación volumétrica.
- Variante 2.5D: procesa cortes o pilas de cortes, con menor huella de disco y, presumiblemente, menor coste computacional.
- Aprendizaje de representaciones compartidas entre modalidades (CT/CBCT/MRI), según el título del artículo.
- No es un modelo generativo ni de lenguaje: no soporta generación de texto, razonamiento, código ni tool calling.
- Soporte de agentes, visión generalista o capacidades multilingües: no disponible / no aplica.

## Casos de uso

- Segmentación de volúmenes de TC en investigación clínica: usar la variante 3D con el checkpoint adecuado de los 5 folds para obtener máscaras de estructuras anatómicas sobre series volumétricas anonimizadas.
- Segmentación en CBCT (radioterapia guiada por imagen): la cobertura de CBCT en el título del artículo permite aplicar el modelo a reconstrucciones de haz cónico, con la ventaja de que la segmentación es consistente con la de TC.
- Segmentación en RM: emplear el modelo como segmentador multi-modal en estudios de resonancia magnética, aprovechando el entrenamiento a través de CT/CBCT/MRI.
- Evaluación reproducibilidad y auditoría de modelos médicos: el espejo conserva cada fichero identificado por SHA-256, por lo que encaja en auditorías de trazabilidad de checkpoints.
- Integración en pipelines de preprocesado para radiómica: generar máscaras de regiones de interés antes de la extracción de características radiómicas.
- Experimentación con ensembles por folds: al disponer de 5 checkpoints por variante, se puede construir un ensemble o hacer validación cruzada reproducible.
- Despliegue de investigación con la variante 2.5D en entornos con recursos limitados: checkpoints de ~205 MB frente a ~608 MB de la 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye métricas de segmentación (ni Dice, ni Householder, ni comparaciones). Los datos completos están en el artículo arXiv:2611.32903, no citado con resultados en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Orientativamente, checkpoints de ~608,6 MB (variante 3D) y ~205,6 MB (2.5D) en safetensors; para inferencia con volumen completo la demanda depende del tamaño del parche de entrada, no publicado.
- GPU recomendadas: no hay guía publicada; por tamaño de checkpoint, una GPU consumer (RTX 4090 o similar) debería soportar la variante 2.5D y presumiblemente la 3D con tamaño de parche moderado; sin confirmación por parte de los autores.
- Cabe en GPU consumer: plausible por volumen de pesos (menos de 1 GB), pero la memoria de activaciones durante la segmentación 3D es el factor limitante y no está documentada.
- Opciones de despliegue: los ficheros `app.json` y `Prediction.yml` sugieren un pipeline de inferencia definido por el autor (probablemente MONAI), pero no se especifica el framework en la información proporcionada. No hay confirmación de vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IMPACTSeg (este repositorio) | Segmentación anatómica CT/CBCT/MRI | no disponible (checkpoints 3D ~608 MB, 2.5D ~205 MB) | no aplica | no disponible en esta ficha | Apache-2.0 | Espejo en Hugging Face; originales en HCedric/IMPACTSeg |
| Alternativas de segmentación multi-modal | Segmentación en imagen médica | no disponible | no aplica | no disponible | variable | no disponible en la información proporcionada |

No se dispone de datos comparativos publicados en la información suministrada; la comparativa detallada debe consultarse en el artículo arXiv:2611.32903.

## Limitaciones y advertencias

- No es un dispositivo médico: la propia model card indica "For research only: they are not medical devices". No apto para diagnóstico o decisión clínica sin validación regulatoria.
- Licencia Apache-2.0: permisiva para uso comercial, pero la condición de investigación queda establecida en la model card del autor; se recomienda revisar la licencia del autor original antes de uso comercial.
- Repositorio espejo: los ficheros no provienen de NairaHealth, sino de los autores de IMPACTSeg, y se ofrecen sin soporte ni mantenimiento. La fuente preferida es el repositorio de los autores.
- Riesgo de alucinación: no aplica (modelo de segmentación, no generativo); sin embargo, pueden darse falsos positivos/negativos en estructuras patológicas o poco representadas, no cuantificados en esta información.
- Sesgos de dominio: se desconoce la composición demográfica y por equipos/modalidades del conjunto de entrenamiento; puede haber degradación en distribuciones fuera de dominio (distintos escáneres, protocolos o poblaciones).
- Tamaños de entrada y preprocesado no documentados en el espejo; requiere consultar los ficheros `app.json`/`Prediction.yml` y el repositorio del autor.
- No se han publicado métricas en este repositorio; la evaluación debe acudir al artículo y a validaciones propias.
- No aplica como modelo de lenguaje: cualquier uso como generador de texto, código o agente queda fuera de su naturaleza.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/NairaHealth/IMPACTSeg-mirror
- Repositorio original de los autores en Hugging Face: https://huggingface.co/HCedric/IMPACTSeg
- Repositorio GitHub del proyecto: https://github.com/HEMONCedric/IMPACTSeg
- Artículo: https://arxiv.org/abs/2611.32903
- Proyecto Naira: https://github.com/amlarraz/Naira
