# ahmedbassuni61/Dental-AI-3D-Simulator

## Resumen

Dental AI 3D Simulator es un repositorio de pesos de Hugging Face publicado por el usuario ahmedbassuni61 que agrupa los checkpoints de un proyecto de visión por computador aplicado a odontología. El paquete incluye varios modelos especializados: un detector de dientes FDI de 32 clases basado en YOLO26m con MoLoRA, un segmentador de instancias dentales MobileSAM, un detector de caries basado en DINOv3-Base con LoRA y Faster R-CNN, un segmentador 3D de mallas intraorales 3DTeethSAM (arquitectura PEGnet), un detector de puntos de referencia 3D 3DTeethLand y 96 plantillas anatómicas de tres capas (esmalte, dentina y pulpa) de ToothFairy3.

El problema que resuelve es la construcción de un gemelo digital dental 3D a partir de imagen intraoral 2D y mallas 3D, cubriendo detección de dientes, segmentación, detección de caries y reconstrucción de anatomía. El repositorio tiene un tamaño total de 0,7 GB según los metadatos de Hugging Face, aunque las sumas de los ficheros listados en la model card superan los 3 GB, lo que sugiere que no todos los checkpoints están alojados en el repositorio.

Es relevante porque combina modelos fundacionales recientes (SAM, SAM 2.1, DINOv3) con arquitecturas específicas de dominio odontológico en un pipeline reproducible con licencia MIT. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no dispone de benchmarks publicados en la información disponible y su documentación remite al repositorio de GitHub para la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de visión: YOLO26m con MoLoRA (detección), MobileSAM (segmentación de instancias), DINOv3-Base + LoRA con Faster R-CNN (detección de caries), PEGnet/3DTeethSAM (segmentación 3D de mallas) y 3DTeethLand (landmarks 3D) |
| Parametros totales | No disponible (repositorio de múltiples checkpoints; no se indica el recuento por componente) |
| Parametros activos | No disponible (el componente YOLO26m usa MoLoRA, pero no se especifican parámetros activos) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas FDI son numéricas) |
| Licencia | MIT |
| Formato de pesos | PyTorch: `.pt`, `.pth` y `.ckpt`, más plantillas y metadatos en `teethsam_3d/` y `toothfairy3_templates/` (`templates_meta.json`) |

## Arquitectura y entrenamiento

El repositorio no es un modelo único sino una colección de checkpoints que forman un pipeline de diagnóstico y reconstrucción dental. El componente de detección es un YOLO26m unificado de 32 clases con adaptadores MoLoRA para la notación FDI de dientes, con un valor declarado de 94,62 % Mean DSC. La segmentación de instancias dentales se realiza con MobileSAM a resolución 1024x1024 mediante prompts de caja. La detección de caries emplea DINOv3-Base con adaptadores LoRA sobre una cabeza Faster R-CNN. Para la reconstrucción 3D, el pipeline utiliza 3DTeethSAM (arquitectura PEGnet) con el backbone SAM 2.1 Hiera Large, complementado por 3DTeethLand para la detección de puntos de referencia 3D en seis clases. Las plantillas de ToothFairy3 aportan 96 modelos anatómicos de tres capas (exterior, dentina y pulpa).

No se proporciona información sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en visión, pero tampoco se documenta el proceso de anotación o aumento de datos). Tampoco se detallan innovaciones técnicas más allá del uso de MoLoRA y LoRA sobre modelos fundacionales. La model card remite al repositorio de GitHub para los detalles de instalación y evaluación.

## Capacidades

- Detección de dientes en imágenes intraorales 2D con clasificación FDI de 32 clases mediante YOLO26m con MoLoRA.
- Segmentación de instancias dentales individuales con MobileSAM a partir de prompts de caja a 1024x1024.
- Detección de caries dental con DINOv3-Base ajustado con LoRA y cabeza Faster R-CNN.
- Segmentación 3D de mallas intraorales con 3DTeethSAM (PEGnet) y backbone SAM 2.1 Hiera Large.
- Detección de puntos de referencia 3D en dientes con 3DTeethLand, en seis clases.
- Reconstrucción de anatomía dental en tres capas (exterior, dentina y pulpa) mediante 96 plantillas de ToothFairy3.
- Integración en un simulador con interfaz Gradio según la documentación del proyecto en GitHub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Planificación de tratamientos odontológicos: el pipeline permite segmentar dientes individuales y reconstruir su anatomía en 3D para simular preparaciones y valorar la viabilidad de prótesis o implantes antes de la intervención.
- Detección asistida de caries en radiografías y fotografías intraorales: el detector DINOv3-Base + LoRA Faster R-CNN puede señalizar lesiones cariosas para priorizar la revisión del odontólogo.
- Documentación clínica automatizada: la clasificación FDI de 32 clases permite etiquetar automáticamente piezas dentales en imágenes para historiales y seguimiento longitudinal.
- Gemelo digital del paciente: combinando la segmentación 3D con las plantillas de tres capas de ToothFairy3 se puede generar una representación anatómica completa para simulación preoperative.
- Educación y formación odontológica: el simulador con Gradio permite a estudiantes practicar la identificación de piezas y lesiones sobre casos reales o sintéticos.
- Investigación en imagen médica dental: los checkpoints sirven como línea base reproducible para experimentos de segmentación 3D, detección de caries y detección de landmarks en mallas intraorales.
- Integración en pipelines de laboratorio dental: la detección de landmarks 3D con 3DTeethLand facilita la alineación automática de modelos escaneados con plantillas anatómicas.

## Benchmarks y rendimiento

| Componente | Metrica | Valor |
|---|---|---|
| YOLO26m MoLoRA (detección FDI 32 clases) | Mean DSC | 94,62 % |

No se han publicado resultados de benchmarks adicionales (mAP, IoU, F1, precisión de caries, error de landmarks 3D) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa por tamaño de fichero, el componente más pesado es 3DTeethSAM (`best.pth`, ~1,6 GB) seguido de SAM 2.1 Hiera Large (~857 MB) y DINOv3-Base + LoRA (~624 MB). El pipeline completo requiere cargar varios modelos simultáneamente si se ejecuta de extremo a extremo.
- GPU recomendadas: no especificadas en la documentación. Por tamaño de los checkpoints, un pipeline completo es viable en GPU con 16-24 GB de VRAM (A100, H100, RTX 4090); los componentes individuales (MobileSAM ~39 MB, YOLO26m ~43 MB) pueden ejecutarse en GPU de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, para los componentes 2D; el componente 3D completo puede requerir GPUs de gama alta o ejecución por etapas.
- Opciones de despliegue: PyTorch (librería declarada), con interfaz Gradio según el repositorio de GitHub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de visión de este tipo, salvo exportación a ONNX no documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de la categoría (visión odontológica), no se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas como ToothFairy3 o 3DTeethSeg en la información proporcionada.

| Aspecto | Dental AI 3D Simulator | Alternativas de la categoría |
|---|---|---|
| Parametros totales | No disponible | No disponible |
| Longitud de contexto | No aplica | No aplica |
| Rendimiento | Mean DSC 94,62 % en el detector FDI | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Hugging Face y GitHub (0 descargas, 0 likes) | No disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks completos (mAP, IoU, F1, precisión de caries) ni evaluación clínica, por lo que el rendimiento real fuera del conjunto de entrenamiento es desconocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso o validación independiente.
- El tamaño declarado en Hugging Face (0,7 GB) no coincide con la suma de los ficheros listados en la model card (más de 3 GB), lo que sugiere que algunos checkpoints pueden no estar alojados en el repositorio y requieren descarga separada o no están disponibles.
- Al ser modelos de visión médica, existe riesgo de falsos positivos y falsos negativos en detección de caries y segmentación, con implicaciones clínicas si se emplean sin supervisión profesional.
- Sesgos conocidos: no disponibles en la documentación. Al tratarse de imágenes intraorales reales, es probable que el rendimiento dependa de la demografía, el equipo de adquisición y la calidad de la iluminación, pero no se documenta.
- Licencia MIT: permisiva para uso comercial, pero la ausencia de avisos clínicos y de conformidad regulatoria (por ejemplo, marcado CE o clasificación de dispositivo médico) supone un caveat importante para uso clínico en producción.
- No hay información sobre el proceso de entrenamiento, composición de datos ni validación cruzada, lo que dificulta la reproducibilidad y la auditoría.
- El idioma no aplica (modelos de visión), pero las etiquetas FDI y los landmarks asumen convenciones clínicas que deben verificarse en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedbassuni61/Dental-AI-3D-Simulator
- Repositorio de GitHub del proyecto: https://github.com/ahmedbassuni61/Dental-AI-3D-Simulator
- No se han encontrado en la información proporcionada papers, blogs, demos adicionales ni enlaces a los modelos base (YOLO26m, MobileSAM, SAM 2.1, DINOv3, ToothFairy3).
