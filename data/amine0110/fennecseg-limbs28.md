# amine0110/fennecseg-limbs28

## Resumen

FennecSeg limbs28 es un modelo de segmentación 3D para imagen médica (tomografía computarizada, CT) desarrollado por el autor de Hugging Face amine0110 dentro del proyecto FennecSeg. Su tarea específica es la segmentación de huesos de las extremidades: 28 estructuras correspondientes a huesos de brazo, mano, pierna y pie. Se distribuye como un repositorio de 0,1 GB con licencia Apache-2.0 y se consume a través de la librería `fennecseg`, que expone el modelo mediante el comando `fennecseg predict`.

Este repositorio concreto (`amine0110/fennecseg-limbs28`) es un repositorio legado: según la model card, el modelo se ha movido al repositorio principal `amine0110/fennecseg` (carpeta `limbs28/`, etiqueta `limbs28-v0.1.0`) y es gratuito desde diciembre de 2026 sin necesidad de solicitud de acceso. El repositorio se mantiene abierto para que las versiones antiguas de la librería (0.3.0 y anteriores) y la extensión de 3D Slicer que buscan `limbs28` en esta ruta sigan funcionando.

La relevancia actual es práctica: permite segmentar automáticamente estructuras óseas de extremidades en estudios CT 3D sin entrenamiento propio, integrándose en flujos clínicos o de investigación mediante la CLI de `fennecseg` y la extensión de 3D Slicer. No es un modelo de lenguaje: es un modelo de segmentación de imágenes médicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación 3D para CT; no se detalla backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada en volumen 3D CT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; librería `fennecseg`) |
| Libreria | fennecseg |
| Tarea | Segmentación 3D de 28 huesos de extremidades (brazo, mano, pierna, pie) |
| Modalidad de entrada | CT (volumen NIfTI, segun el ejemplo `scan.nii.gz`) |
| Tamano del repositorio | 0,1 GB |
| Estado del repositorio | Legado; el modelo activo vive en `amine0110/fennecseg` (carpeta `limbs28/`, tag `limbs28-v0.1.0`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los tags indican que se trata de un modelo de segmentación 3D para CT (`medical-imaging`, `ct`, `segmentation`, `3d`), y la librería asociada es `fennecseg`. No se especifica si emplea una U-Net 3D, un transformer de segmentación, un híbrido u otra topología, ni el número de parámetros.

Tampoco se han publicado en la información disponible detalles sobre el conjunto de datos de entrenamiento (número de volúmenes CT, procedencia, anotaciones, resolución), el proceso de optimización, ni si hubo aumentación de datos o validación cruzada. La única información operativa es la salida esperada: 28 clases de huesos de extremidades (brazo, mano, pierna y pie) sobre un volumen CT de entrada en formato NIfTI.

## Capacidades

- Segmentación 3D automática de 28 estructuras óseas de extremidades (brazo, mano, pierna y pie) en volúmenes CT.
- Procesamiento de imágenes médicas en formato NIfTI (entrada `scan.nii.gz`, salida `seg.nii.gz`).
- Ejecución mediante interfaz de línea de comandos: `fennecseg predict scan.nii.gz -o seg.nii.gz --model limbs28`.
- Integración con la extensión de 3D Slicer para visualización y flujo clínico.
- Compatibilidad con versiones antiguas de la librería `fennecseg` (0.3.0 y anteriores) que resuelven el modelo en este repositorio.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Planificación quirúrgica ortopédica: el modelo segmenta automáticamente huesos de brazo, mano, pierna y pie en CT preoperatorios, proporcionando máscaras 3D que el cirujano puede revisar en 3D Slicer para planificar osteotomías o colocación de implantes.
- Análisis cuantitativo de densidad ósea y morfometría: a partir de las 28 máscaras generadas se pueden calcular volúmenes, longitudes y ángulos de estructuras óseas de extremidades para estudios de investigación o seguimiento.
- Integración en pipelines de investigación con NIfTI: el comando `fennecseg predict` permite procesar lotes de estudios CT en scripts de Python o shell, generando segmentaciones reproducibles para cohortes de estudio.
- Soporte a radiología en 3D Slicer: la extensión de 3D Slicer puede invocar el modelo para cargar segmentaciones preliminares que el radiólogo corrige manualmente, reduciendo el tiempo de delineación.
- Educación y formación médica: visualización de anatomía ósea de extremidades segmentada en 3D para material docente y simulaciones.
- Control de calidad de estudios CT: la segmentación de huesos de extremidades permite detectar volúmenes incompletos o artefactos en estudios de miembros antes de su uso clínico.
- Prototipado de aplicaciones de imagen médica: al ser Apache-2.0 y de tamaño reducido (0,1 GB), es adecuado para integrar en prototipos y demos sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (0,1 GB) sugiere un modelo compacto, pero no se especifica el pico de memoria durante la inferencia sobre volúmenes CT 3D, que depende del tamaño del volumen y de la estrategia de parcheo.
- GPU recomendadas: no disponible. No se indican GPU concretas (A100, H100, RTX 4090, etc.) en la documentación.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: librería `fennecseg` (CLI `fennecseg predict`) y extensión de 3D Slicer. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa de la categoría (segmentación 3D de CT), existirían propuestas como TotalSegmentator o nnU-Net entrenados para CT, pero no se aportan datos de comparación en la información disponible y no se inventan cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FennecSeg limbs28 | no disponible | no aplica (volumen CT) | Apache-2.0 | Hugging Face (repo legado) + repo principal `amine0110/fennecseg` |
| Alternativas de segmentación 3D CT | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio legado: el modelo activo se ha movido a `amine0110/fennecseg` (carpeta `limbs28/`, tag `limbs28-v0.1.0`). Este repositorio solo se mantiene por compatibilidad con versiones antiguas de la librería y con la extensión de 3D Slicer; para nuevos desarrollos debe usarse el repositorio principal.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, tool calling ni capacidades multilingües.
- Sin datos de rendimiento: no hay benchmarks publicados en la información disponible, por lo que no se puede evaluar su precisión (Dice, HD95, etc.) frente a alternativas.
- Sin detalles de entrenamiento: se desconoce la distribución de datos, la resolución de los CT de entrenamiento y la robustez ante artefactos, metales, contraste o anatomías atípicas.
- Uso clínico: al tratarse de un modelo de investigación sin validación clínica documentada en la información disponible, no debe usarse como único criterio en decisiones diagnósticas o terapéuticas; se recomienda revisión por personal cualificado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero no se especifican restricciones adicionales ni cláusulas de responsabilidad clínica en la información disponible.
- Idiomas y sesgos: no aplica en el sentido lingüístico; no se documentan sesgos demográficos ni de adquisición de imagen.

## Enlaces

- Hugging Face (repositorio legado): https://huggingface.co/amine0110/fennecseg-limbs28
- Repositorio principal FennecSeg: https://huggingface.co/amine0110/fennecseg
- Perfil del autor: https://huggingface.co/amine0110
- Librería `fennecseg` (CLI): no se proporciona URL en la información disponible
- Extensión de 3D Slicer: no se proporciona URL en la información disponible
- Paper o blog técnico: no disponible en la información proporcionada
