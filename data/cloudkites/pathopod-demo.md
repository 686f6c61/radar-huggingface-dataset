# cloudkites/pathopod-demo

## Resumen

PathoPod y PathoEdge son dos componentes de un sistema de patología digital desarrollado por CloudKites AI Lab, presentados en este repositorio de Hugging Face mediante una serie de vídeos demostrativos en vietnamita. No se trata de un modelo de lenguaje ni de un modelo de pesos abiertos al uso: el repositorio contiene material audiovisual y documentación de un producto de software de laboratorio, no un checkpoint descargable. El tamaño del repositorio (0,1 GB) es coherente con un conjunto de vídeos MP4 y no con pesos de red neuronal.

El sistema aborda el flujo de trabajo completo de un departamento de anatomía patológica: recepción de muestras, procesado, tinción H&E e inmunohistoquímica (ER, PR, HER2, Ki-67), escaneo de portaobjetos completos (WSI), conversión a DICOM, archivo en un PACS propio, asignación de casos, lectura asistida por IA y firma del informe. PathoPod se ejecuta en un servidor local (pod1) con integración HL7 con el hospital, mientras que PathoEdge actúa junto al escáner, convirtiendo imágenes WSI a DICOM y verificando su integridad mediante SHA-256.

La relevancia de este recurso es limitada para la comunidad de modelos abiertos: se publica bajo etiqueta `license:other` y con la advertencia explícita de uso exclusivamente en investigación, sin validación clínica. No se documentan arquitecturas, parámetros, contexto ni datos de entrenamiento de los componentes de IA, por lo que la ficha refleja esa ausencia de información técnica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (interfaz, subtítulos y voz sintetizada); idioma de los componentes de IA no disponible |
| Licencia | other (uso exclusivo en investigación, sin validación clínica) |
| Formato de pesos | no disponible (el repositorio contiene vídeos MP4 y documentación, no checkpoints) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura de los modelos de IA integrados en PathoPod. La model card describe dos funciones de IA: cuantificación de ER, PR, HER2 y Ki-67 mediante conteo nuclear sobre imágenes de portaobjetos completo, y predicción del estado HER2 a partir de tinción H&E. No se especifica si se trata de redes convolucionales, transformers de visión, modelos híbridos ni qué estrategia de segmentación o clasificación emplean.

Tampoco se detallan los datos de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si hubo ajuste fino supervisado o aprendizaje por refuerzo. La única referencia a datos es el uso de imágenes de un paciente del conjunto público ACROBAT (CC BY 4.0) escaneadas con Hamamatsu a 10× para la demostración, y de datos de pacientes simulados (nombres con la palabra "Demo"). La voz sintetizada de los vídeos emplea Piper con la voz vi_VN-vais1000, entrenada sobre VAIS-1000 bajo CC BY 4.0. No hay innovaciones técnicas documentadas más allá de la integración DICOMweb, HL7 y la verificación de integridad SHA-256 en el pipeline de ingesta.

## Capacidades

- Cuantificación de biomarcadores por inmunohistoquímica: conteo nuclear de ER, PR, HER2 y Ki-67 sobre regiones de interés dibujadas por el patólogo.
- Predicción del estado HER2 a partir de tinción H&E, marcada explícitamente como solo para investigación.
- Gestión de flujo de trabajo de patología con control de acceso basado en roles (matriz de 12 roles documentada, desde recepción hasta auditoría).
- Ingesta de imágenes WSI desde el escáner, verificación SHA-256, conversión a DICOM WSI y almacenamiento en PACS.
- Integración HL7 con el sistema de información del hospital y actualización automática del LIS.
- Generación de informes con vista previa, PDF borrador, firma y PDF firmado.
- Interfaz, subtítulos y locución en vietnamita; no se documentan capacidades multilingües adicionales.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en agentes.

## Casos de uso

- Cuantificación asistida de Ki-67 en cáncer de mama: el patólogo delimita una región de interés sobre la imagen WSI y el sistema cuenta núcleos teñidos, ofreciendo un índice que el especialista revisa antes de incorporarlo al informe. Es adecuado porque reduce la variabilidad interobservador en un biomarcador con alta subjetividad visual.
- Predicción exploratoria de HER2 desde H&E en proyectos de investigación: permite priorizar casos candidatos a confirmación por inmunohistoquímica, siempre fuera de decisiones clínicas y con validación local previa.
- Digitalización y archivo DICOM de portaobjetos: PathoEdge convierte las imágenes del escáner a DICOM WSI, verifica integridad y las deposita en el PACS, lo que facilita el visionado remoto y la conservación a largo plazo.
- Trazabilidad y auditoría de laboratorio: el registro de acciones por rol y el panel de auditoría permiten reconstruir quién hizo qué en cada caso, útil en acreditaciones y revisiones internas.
- Gestión de carga de trabajo y tiempos de respuesta (TAT): el panel del jefe de servicio muestra volumen y tiempos por caso, lo que ayuda a redistribuir asignaciones en picos de demanda.
- Control de calidad de tinciones: la ficha de inmunohistoquímica registra anticuerpo, lote, caducidad, equipo y controles, lo que permite detectar desviaciones antes de liberar el caso.
- Formación y demostración de flujos completos: los vídeos sirven para capacitar personal en el circuito recepción-procesado-tinción-escaneo-lectura-firma sin necesidad de un entorno clínico real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no documentarse arquitectura ni tamaño de los modelos de IA.
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el sistema se describe como ejecución local en un servidor propio (pod1), con PACS DICOMweb y LIS integrados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los vídeos se graban en tiempo real sin aceleración, pero no se ofrecen cifras de rendimiento del cómputo de IA.
- Almacenamiento: el repositorio ocupa 0,1 GB, correspondiente a vídeos; el almacenamiento necesario para el PACS y los modelos no se especifica.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, y al no tratarse de un modelo de pesos abiertos con arquitectura documentada, la comparación con alternativas de la misma categoría no puede establecerse con rigor.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente que PathoPod, PathoEdge y las herramientas de IA no son dispositivos médicos ni han sido validados para uso clínico.
- Licencia `other` sin texto completo en la información disponible: es necesario revisar los términos exactos antes de cualquier uso comercial o redistribución.
- Ausencia total de especificaciones técnicas: sin arquitectura, parámetros, contexto ni datos de entrenamiento, no es posible evaluar el rendimiento ni la reproducibilidad de los componentes de IA.
- Riesgo de alucinación o error de cuantificación no cuantificado: no se publican métricas de sensibilidad, especificidad ni concordancia con patólogos, por lo que el error del conteo nuclear y de la predicción HER2 es desconocido.
- Sesgos potenciales no evaluados: al no documentarse la composición del dataset de entrenamiento, no puede descartarse sesgo por tipo de escáner, tinción, población o institución.
- Dependencia de infraestructura local: el sistema asume un servidor propio, integración HL7 y PACS DICOMweb, lo que limita su adopción fuera de entornos hospitalarios preparados.
- Idioma: la documentación y la interfaz están en vietnamita; no se garantiza soporte de otros idiomas.
- Datos de demostración: los casos usan pacientes simulados y un paciente del conjunto público ACROBAT, por lo que no reflejan necesariamente la distribución de la práctica clínica real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cloudkites/pathopod-demo
- Vídeo 1, recepción: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/01-tiep-nhan.mp4
- Vídeo 2, procesado de muestras: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/02-pha-benh-pham.mp4
- Vídeo 3, técnico de histología: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/03-ky-thuat-vien-mo-benh-hoc.mp4
- Vídeo 4, técnico de inmunohistoquímica e ISH: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/04-ky-thuat-vien-hmmd.mp4
- Vídeo 5, PathoEdge del escáner al PACS: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/06-pathoedge-may-quet-den-pacs.mp4
- Vídeo 6, operador del escáner: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/05-van-hanh-may-quet.mp4
- Vídeo 7, jefe de servicio: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/09-truong-khoa.mp4
- Vídeo 8, IA de cuantificación ER, PR, HER2 y Ki-67: https://huggingface.co/cloudkites/pathopod-demo/resolve/main/video/15-ai-dinh-luong-hmmd-ung-thu-vu.mp4
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
