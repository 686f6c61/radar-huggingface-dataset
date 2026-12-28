# ajoshimlmodels/strokefill3d-hierarchical-rf-v1

## Resumen

StrokeFill3D Hierarchical Rectified Flow es un modelo generativo de imágenes médicas tridimensionales publicado por el usuario `ajoshimlmodels` en Hugging Face. Su objetivo es estimar tejido de apariencia normal en regiones ausentes de resonancias magnéticas cerebrales ponderadas en T1, es decir, realizar *inpainting* 3D de lesiones (por ejemplo, infartos) sobre volúmenes de cerebro completos. El modelo resuelve el problema de la pérdida de señal provocada por la lesión, generando un relleno anatómicamente plausible que puede ser útil en pipelines de investigación en neuroimagen.

La propuesta técnica se apoya en un pipeline jerárquico de tres etapas basado en *rectified flow*: un modelo de contexto a 4 mm construye una guía anatómica gruesa, una segunda etapa la refina a 2 mm y una tercera etapa genera el relleno final a 1 mm condicionado por la guía y el contexto de imagen circundante. El repositorio incluye tres checkpoints (`coarse/best.pt`, `stage2/best.pt` y `stage3/best.pt`), empaquetados bajo la librería MONAI, y se distribuye con licencia Apache-2.0, lo que permite su uso comercial e investigación sin restricciones de licencia adicionales.

Es relevante ahora por su enfoque multi-escala explícito para inpainting 3D en dominios médicos, donde los modelos 2D no capturan coherencia volumétrica y los modelos 3D monolíticos a resolución completa son costosos de entrenar. Sin embargo, el repositorio tiene 0 descargas y 1 *like* en el momento de la consulta, y no se han publicado métricas cuantitativas, por lo que su madurez y validación externa son limitadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Rectified flow 3D jerárquico en tres etapas (4 mm → 2 mm → 1 mm) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen 3D, no de texto) |
| Tipos de cuantización | no disponible (checkpoints `.pt` en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoints de MONAI) |

## Arquitectura y entrenamiento

StrokeFill3D emplea un pipeline jerárquico de *rectified flow* en tres etapas que operan a resoluciones crecientes. La etapa `coarse` trabaja con contexto de 4 mm y produce una guía anatómica gruesa; la etapa `stage2` refina esa guía a 2 mm; y la etapa `stage3` genera el relleno final a 1 mm condicionado tanto por la guía de la etapa anterior como por el contexto de imagen circundante. Este diseño multi-escala reduce el coste computacional frente a un modelo 3D único a resolución completa y favorece la coherencia global antes del detalle fino.

Los checkpoints `coarse/best.pt` y `stage2/best.pt` se entrenaron durante 12.000 actualizaciones cada uno. La etapa fina a 1 mm se entrenó con 4.080 exploraciones de entrenamiento procedentes de 10 cohortes y se seleccionó en la actualización 19.000 de una ejecución de 20.000 actualizaciones, usando un conjunto de validación retenido de 40 exploraciones. Solo se incluyen pesos de inferencia y configuración del modelo; se excluyen el estado del optimizador, archivos a nivel de sujeto y rutas específicas de máquina. No se documentan en la información disponible detalles sobre composición del dataset, técnicas de aumento de datos ni procedimientos de RLHF/DPO (no aplicables a un modelo generativo de imagen).

## Capacidades

- Inpainting 3D de volúmenes de resonancia magnética cerebral T1 ponderada en regiones lesionadas.
- Generación jerárquica multi-escala: guía anatómica a 4 mm, refinamiento a 2 mm y relleno final a 1 mm.
- Condicionamiento por contexto de imagen circundante y por máscara de lesión alineada en espacio físico.
- Salida en formato NIfTI (`.nii.gz`) mediante la CLI `strokefill-inpaint`.
- Descarga automática de los tres checkpoints desde el repositorio de Hugging Face en el primer uso cuando no existe un bundle local completo.
- Integración con el ecosistema MONAI para preprocesado e inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión 2D general, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en neuroimagen sobre infartos cerebrales: el modelo permite generar un relleno anatómicamente plausible de la región lesionada para estudiar la apariencia normal esperada del tejido y comparar con la lesión real.
- Preprocesado de pipelines de análisis morfométrico: los algoritmos de segmentación y registro suelen fallar en regiones con señal ausente; un relleno a 1 mm puede mejorar la estabilidad de estos pipelines antes de la extracción de características.
- Armonización de cohortes en estudios longitudinales: cuando faltan volúmenes previos a la lesión, StrokeFill3D puede proporcionar una estimación sintética de referencia para análisis comparativos entre pacientes.
- Generación de datos sintéticos para entrenamiento de modelos de segmentación: los volúmenes rellenados pueden usarse como aumentación en tareas de detección de lesiones, siempre que se documente su naturaleza sintética.
- Validación de metodologías de inpainting 3D: el pipeline jerárquico sirve como línea base reproducible (tres checkpoints, número de actualizaciones documentado) para comparar con otros enfoques de *rectified flow* o difusión en dominios médicos.
- Control de calidad en pipelines de registro: al requerir que la T1 y la máscara de lesión estén alineadas en espacio físico, el uso del modelo obliga a verificar la calidad del registro, y la salida permite inspeccionar la coherencia anatómica del relleno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al operar sobre volúmenes cerebrales 3D a 1 mm con un pipeline de tres etapas, se espera un consumo elevado, pero no se documentan cifras.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la model card.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: inferencia mediante la CLI `strokefill-inpaint` y el ecosistema MONAI; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen 3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de inpainting 3D jerárquico con *rectified flow* para resonancia magnética cerebral, ni se han aportado datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El relleno generado es una estimación anatómicamente plausible, no una reconstrucción de la anatomía previa a la lesión del paciente; no debe interpretarse como tejido real.
- El software está destinado a investigación y no está validado para diagnóstico ni para decisiones de tratamiento.
- Se recomienda inspeccionar cuidadosamente el preprocesado, el registro, la colocación de la máscara y las salidas antes de usar los resultados.
- La T1 y la máscara de lesión deben estar alineadas en espacio físico; una alineación incorrecta degrada la calidad del relleno.
- No se documentan sesgos conocidos ni evaluación de sesgo, pero el entrenamiento con 4.080 exploraciones de 10 cohortes puede no representar poblaciones diversas.
- Riesgo de alucinación anatómica: el modelo puede generar estructuras plausibles pero incorrectas en la región rellenada.
- No se documentan limitaciones de idioma (no aplica) ni restricciones adicionales de licencia más allá de Apache-2.0.
- El repositorio tiene 0 descargas y 1 *like*, y no hay benchmarks publicados; la evidencia externa de calidad es inexistente.
- El tamaño del repositorio se reporta como 0.0 GB, lo que puede indicar un empaquetado incompleto o pesos no alojados en el repositorio; conviene verificar la disponibilidad real de los checkpoints antes de integrar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajoshimlmodels/strokefill3d-hierarchical-rf-v1
- Guía de usuario del proyecto (preprocesado, espacio de salida y configuración offline): https://github.com/ajoshiusc/StrokeFill3D/blob/main/docs/HIERARCHICAL_RF.md
- Repositorio del proyecto: https://github.com/ajoshiusc/StrokeFill3D
