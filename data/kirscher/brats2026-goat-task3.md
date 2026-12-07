# Kirscher/BraTS2026-GoAT-Task3

## Resumen

BraTS2026-GoAT-Task3 es un conjunto de cinco checkpoints de nnU-Net v2.6.2 publicados por Tristan Kirscher y colaboradores para la tarea 3 del desafío BraTS-GoAT 2026. No se trata de un modelo de lenguaje, sino de un modelo de segmentación de imágenes médicas especializado en la delineación de tumores cerebrales en resonancia magnética (MRI). El repositorio contiene los pesos correspondientes a cinco folds deterministas entrenados desde cero durante 1.000 épocas cada uno, con el objetivo de reproducir la submission del equipo en el desafío y servir de base para investigación en generalización entre poblaciones de pacientes con tumores cerebrales.

El modelo emplea la arquitectura `PlainConvUNet` en configuración `3d_fullres` dentro del framework nnU-Net, un pipeline de segmentación auto-configurable ampliamente adoptado en competiciones de imagen médica. La inferencia final promedia las probabilidades de los cinco folds con espejado (mirroring) de nnU-Net, sin umbrales ajustados ni filtrado de componentes conectados, lo que refleja una configuración de referencia sin post-procesado específico del desafío.

Su relevancia radica en que se publica junto al preprint arXiv:2609.15524, que evalúa la generalización de nnU-Net a través de distintas poblaciones de tumores cerebrales, y en que los checkpoints se distribuyen con hashes SHA-256 verificables y un contenedor de inferencia reproducible. El tamaño del repositorio es de 1,2 GB, coherente con cinco checkpoints de una U-Net 3D completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2.6.2, `PlainConvUNet` en configuración `3d_fullres` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `brats-challenge-data-terms` (etiquetada como `other`); el código del repositorio asociado es MIT |
| Formato de pesos | checkpoints nativos de nnU-Net (layout de `nnUNet_results`), con `SHA256SUMS` para verificación |
| Identificador de dataset | `Dataset501_BraTSGoAT` |
| Trainer / plans | `nnUNetTrainer` / `nnUNetPlans` |
| Folds | 5 folds deterministas (0–4), entrenados desde cero 1.000 épocas |
| Estrategia de inferencia | media de probabilidades equiponderada sobre folds 0–4 con mirroring de nnU-Net |
| Tarea | segmentación de tumores cerebrales en MRI |
| Pipeline HF | `image-segmentation` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net convolucional 3D pura (`PlainConvUNet`) generada automáticamente por nnU-Net v2.6.2 en su configuración `3d_fullres`. nnU-Net determina de forma automática el preprocesado, la topología de la red, el esquema de aumento de datos y el protocolo de entrenamiento a partir de las propiedades del dataset, de modo que el modelo no incorpora mecanismos de atención ni componentes transformer. Se entrenaron cinco folds deterministas desde cero, cada uno durante 1.000 épocas, sobre el dataset `Dataset501_BraTSGoAT` proporcionado por los organizadores del desafío.

No se detalla en la información disponible el número de volúmenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento adicionales más allá del entrenamiento supervisado estándar de nnU-Net. La inferencia final combina los cinco folds mediante media aritmética de probabilidades con mirroring, sin umbral ajustado ni filtrado de componentes, lo que constituye una configuración de referencia deliberadamente simple para evaluar la generalización del pipeline. El preprint asociado (arXiv:2609.15524) aborda precisamente la generalización de nnU-Net entre poblaciones de tumores cerebrales.

## Capacidades

- Segmentación semántica 3D de tumores cerebrales en volúmenes de MRI.
- Delineación de regiones tumorales según el protocolo BraTS (las clases concretas no se detallan en la información disponible).
- Procesamiento de volúmenes completos en configuración `3d_fullres`, sin parcheo 2D.
- Ensemble de cinco folds con media de probabilidades y mirroring para robustez.
- Reproducibilidad verificable mediante hashes SHA-256 y contenedor de inferencia.
- Integración con el ecosistema nnU-Net (entrenamiento, inferencia y evaluación estándar).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de la submission del desafío: cargar los cinco checkpoints en el layout `nnUNet_results` y ejecutar la inferencia estándar de nnU-Net para obtener las predicciones exactas descritas en el preprint.
- Investigación en generalización de modelos médicos: usar los folds como referencia para estudiar cómo se comporta nnU-Net en subpoblaciones de tumores cerebrales distintas a las del entrenamiento.
- Línea base para comparativas de segmentación: emplear el ensemble de cinco folds como baseline reproducible frente a nuevas arquitecturas (transformers 3D, modelos híbridos) en tareas BraTS.
- Validación de pipelines de imagen médica: integrar los checkpoints en un entorno de CI para verificar que el preprocesado, la inferencia y el post-procesado producen resultados estables y verificables por hash.
- Análisis de incertidumbre entre folds: comparar las predicciones de cada fold individual para estimar la variabilidad del modelo y detectar regiones ambiguas en la delineación tumoral.
- Formación y docencia: utilizar el repositorio y el contenedor como ejemplo completo de un flujo nnU-Net reproducible en un contexto de competición médica.
- Desarrollo de herramientas de apoyo a la investigación clínica: generar segmentaciones preliminares sobre cohorts de estudio para su revisión por especialistas, siempre en contexto de investigación y nunca para decisión clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; una U-Net 3D `3d_fullres` de nnU-Net sobre volúmenes BraTS suele requerir GPUs con al menos 16–24 GB para procesar parches 3D grandes, aunque el valor exacto depende de la configuración de parche generada por `nnUNetPlans`.
- GPU recomendadas: no especificadas en la información disponible; por el tipo de modelo, GPUs de datacenter como A100 o H100 son adecuadas, y GPUs consumer de gama alta (RTX 4090, 24 GB) podrían ser suficientes según el tamaño de parche.
- Cabe en GPU consumer: probablemente sí en GPUs de 16–24 GB, aunque no confirmado en la documentación.
- Opciones de despliegue: inferencia nativa de nnU-Net v2.6.2 y el contenedor de inferencia del repositorio `github.com/Kirscher/BraTS2026`; descarga mediante `hf download` con verificación `sha256sum -c SHA256SUMS`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BraTS2026-GoAT-Task3 | nnU-Net `PlainConvUNet` 3d_fullres, 5 folds | Segmentación de tumores cerebrales en MRI | Volúmenes MRI 3D | `brats-challenge-data-terms` | Hugging Face + GitHub Release |
| nnU-Net v2 genérico (referencia oficial) | nnU-Net auto-configurado | Segmentación médica general | Variable según dataset | Apache 2.0 (código) | GitHub oficial |
| Otros participantes BraTS-GoAT 2026 | no disponible | Segmentación de tumores cerebrales | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: los checkpoints se publican únicamente para investigación y reproducción del desafío, y no deben usarse para decisiones clínicas.
- Entrenado exclusivamente con datos BraTS-GoAT proporcionados por los organizadores; su comportamiento fuera de esa distribución no está caracterizado.
- La licencia `brats-challenge-data-terms` impone restricciones de uso y redistribución; la licencia MIT del repositorio cubre solo el código, no los datos ni los pesos derivados de terceros.
- No se documentan sesgos demográficos ni de adquisición, pero al depender de una cohorte concreta puede presentar sesgo hacia las características de esa población.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, especialmente en tumores atípicos o imágenes de baja calidad.
- La inferencia sin umbral ajustado ni filtrado de componentes puede producir predicciones con componentes espurios en casos difíciles.
- No se especifican requisitos de preprocesado distintos a los de nnU-Net; usar los checkpoints fuera del pipeline estándar puede degradar los resultados.
- No hay información sobre el número de parámetros, la composición del dataset ni métricas de validación en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kirscher/BraTS2026-GoAT-Task3
- Preprint (arXiv): https://arxiv.org/abs/2609.15524
- Página del paper en Hugging Face: https://huggingface.co/papers/2609.15524
- Repositorio de código e inferencia: https://github.com/Kirscher/BraTS2026
- Release con archivo único: https://github.com/Kirscher/BraTS2026/releases/tag/camera-ready-v1
