# luoxd96/AI-Risk-HNC

## Resumen

AI-Risk-HNC es un modelo de segmentación tumoral y análisis de supervivencia en imagen médica, específicamente orientado a cáncer de cabeza y cuello (head and neck cancer, HNC) sobre tomografías computarizadas (CT). Lo publica el usuario luoxd96 en Hugging Face y se apoya en la arquitectura nnU-Net, un framework de referencia para segmentación 3D en imagen médica. El modelo aborda un problema clínico concreto: la estimación de pronóstico (supervivencia) y la delineación automática de tumores a partir de volúmenes CT 3D.

Es relevante en el contexto actual de investigación en oncología computacional, donde la integración de segmentación y análisis de riesgo a partir de imagen médica permite apoyar decisiones clínicas y estudios retrospectivos. El repositorio se asocia al dataset luoxd96/AI-Risk-HNC-MDACC, lo que sugiere entrenamiento o evaluación sobre datos del MD Anderson Cancer Center (MDACC). El acceso está restringido (gated) y el repositorio ocupa 0.3 GB, coherente con pesos de un modelo 3D de tamaño moderado.

La información pública disponible es limitada: no se detallan parámetros, contexto de datos de entrenamiento ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (según tags del repositorio); red 3D para segmentación y análisis de supervivencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada en imagen médica) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio en PyTorch, 0.3 GB; probablemente checkpoints .pth) |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia nnU-Net, un framework de segmentación 3D que se auto-configura (preprocesado, arquitectura, augmentation y entrenamiento) según el problema. Los tags indican tareas de tumo

r segmentation, computed tomography y head-and-neck cancer, así como survival analysis y prognosis, lo que sugiere una combinación de rama de segmentación con una rama o módulo de predicción de supervivencia sobre las características aprendidas.

No se dispone de información sobre número de tokens (no aplica), composición del dataset de entrenamiento (más allá de la referencia al dataset luoxd96/AI-Risk-HNC-MDACC), ni sobre técnicas de regularización o validación cruzada empleadas. Tampoco se documenta si hubo supervisión por múltiples radiólogos, ni detalles sobre el preprocesado (reescalado de HU, resolución isotrópica) o las métricas de validación. No hay evidencia de uso de RLHF o DPO (no aplica en imagen médica).

## Capacidades

- Segmentación 3D automática de tumores en CT de cabeza y cuello.
- Análisis de supervivencia / predicción de pronóstico a partir de imagen CT. Se infiere de los tags: survival-analysis y prognosis, así como el nombre AI-Risk-HNC.
- Procesamiento de volúmenes 3D (tag: 3d).
- Framework base nnU-Net (tag: nnunet), con preprocesado y entrenamiento estandarizados.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo; no son aplicables.

## Casos de uso

- Investigación oncológica en cabeza y cuello: segmentación automática de tumores en TC para cuantificar volumen tumoral en cohortes retrospectivas, reduciendo el tiempo de delineado manual por radiólogos.
- Apoyo a radioterapia (radioterapia de intensidad modulada): generación inicial de contornos del volumen tumoral bruto (GTV) como punto de partida para planificación, siempre con revisión experta.
- Análisis de supervivencia en estudios clínicos: predicción de riesgo/pronóstico a partir de TC para estratificar pacientes en grupos de alto y bajo riesgo en estudios observacionales.
- Modelado de riesgo radiómico: extracción de características asociadas a supervivencia para investigación sobre biomarcadores de imagen.
- Validación de pipelines de investigación: benchmark de segmentación 3D sobre datos tipo MDACC usando nnU-Net, comparando configuraciones.
- Formación y docencia en imagen médica: ejemplo reproducible de segmentación + pronóstico en CT 3D para cursos de IA en salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información pública; el tamaño del repo (0.3 GB) sugiere un modelo 3D de tamaño moderado, pero la VRAM de inferencia depende de la resolución del volúmenes CT y del batch usado.
- GPU recomendadas: no disponibles. Para nnU-Net 3D en imagen médica suelen usarse GPUs con memoria alta (por ejemplo A100 o similares), pero no está confirmado en la documentación.
- Consumer GPU: no cuantificado en la información disponible. La inferencia podría ser viable en GPUs de gama alta con memoria suficiente según la resolución del volumen, aunque no hay datos confirmados.
- Opciones de despliegue: PyTorch (librería del repo); nnU-Net (framework). No se documentan inferencia con llama.cpp/Ollama (no aplican), ni vLLM/TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico (CT de cabeza y cuello), no generalizable a otras modalidades o localizaciones sin reentrenamiento.
- No se documentan métricas de rendimiento ni validación externa en la información pública.
- Riesgo de alucinación aplicado a segmentación: riesgo de contornos incorrectos en tumores con bordes poco definidos o artefactos; requiere revisión clínica.
- Sesgos: posibles sesgos de centro de origen (datos MDACC), equipo y protocolos de adquisición; se desconoce la diversidad de la cohorte.
- Licencia MIT: permite uso comercial con condiciones de la licencia, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No es un producto clínico certificado; su uso debe ser estárictamente de investigación o apoyo, nunca decisión clínica autónoma.
- No apto para uso directo en producción médica sin validación regulatoria (por ejemplo MDR/CE o FDA) y sin acuerdo de uso.

## Enlaces

- Hugging Face: https://huggingface.co/luoxd96/AI-Risk-HNC
- Dataset asociado: https://huggingface.co/datasets/luoxd96/AI-Risk-HNC-MDACC
- Repositorio nnU-Net (referencia de arquitectura): https://github.com/MIC-DKFZ/nnUNet (enlace externo conocido; no aparece en la búsqueda)
- No se encontraron papers, blogs, otros repositorios ni demos en la información proporcionada.
