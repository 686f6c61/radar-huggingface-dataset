# Lokeihi/rsna-augmentation-dual-code

## Resumen

NV-Reason-CT es un modelo generativo de vision-lenguaje desarrollado por NVIDIA Medtech para la interpretación nativa de tomografías computarizadas (TC) tridimensionales de tórax y abdomen. Combina un backbone de lenguaje Qwen3.5-4B con un codificador visual 3D basado en un Vision Transformer llamado Primus, inicializado con pesos de COLIPRI. El modelo procesa volúmenes NIfTI en crudo y es capaz de generar informes estructurados, clasificar anomalías, responder preguntas visuales y razonar de forma interactiva sobre el estudio.

La relevancia del modelo reside en su enfoque nativo 3D: en lugar de tratar la TC como una pila de cortes 2D, emplea un parcheado volumétrico de 8 x 8 x 8 vóxeles que produce una rejilla de 24 x 24 x 24 y proyecta los 13.824 tokens visuales resultantes al modelo de lenguaje sin fusión espacial. El preprocesamiento es determinista (orientación LPS, remuestreo isótropo a 2 mm y recorte anatómico de 192 x 192 x 192 vóxeles), lo que facilita la reproducibilidad en pipelines clínicos de investigación.

El repositorio asociado incluye ejemplos de inferencia, ajuste supervisado (SFT) y optimización por política relativa de grupo (GRPO) con recompensas verificables regionales, lo que permite adaptar el modelo a dominios concretos. Se distribuye bajo licencia OpenMDW-1.1 y está explícitamente restringido a investigación y desarrollo, no a uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal: Vision Transformer 3D (Primus, inicializado desde COLIPRI) + LLM Qwen3.5-4B |
| Parámetros totales | no disponible (el backbone de lenguaje es de 4B; el total no se especifica) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | no disponible (repo de 1.0 GB; se carga con `AutoModelForImageTextToText` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura acopla un codificador visual 3D y un modelo de lenguaje. El codificador es un Vision Transformer denominado Primus, inicializado con pesos de COLIPRI, que recibe un volumen de un canal en formato `.nii` o `.nii.gz`. El preprocesamiento aplica orientación LPS, remuestreo isótropo a 2 mm y un recorte anatómico consciente de la región (tórax o abdomen) de 192 x 192 x 192 vóxeles. A partir de parches no solapados de 8 x 8 x 8 se genera una rejilla de 24 x 24 x 24, y los 13.824 tokens visuales proyectados se pasan íntegros al modelo de lenguaje sin fusión espacial. La codificación posicional emplea 3D MRoPE, representando profundidad, altura y anchura.

El backbone de lenguaje es Qwen3.5-4B. El repositorio proporciona código y configuraciones para SFT y para GRPO, este último con un entrenador adaptado a 3D y recompensas verificables sensibles a la región anatómica. El número de tokens de entrenamiento, la composición del dataset y los detalles de RLHF/DPO no se detallan en la información disponible. Las versiones de las dependencias están fijadas (Transformers 5.6.2, TRL 1.2.0, Accelerate 1.13.0) porque el entrenador GRPO personalizado depende de internals de TRL.

## Capacidades

- Interpretación de TC 3D nativa de tórax y abdomen a partir de volúmenes NIfTI.
- Clasificación de anomalías en estudios de TC.
- Generación de informes estructurados (por ejemplo, informe de tórax o de abdomen).
- Respuesta a preguntas visuales (VQA) sobre el volumen.
- Razonamiento interactivo y análisis multi-paso sobre el estudio.
- Ajuste fino supervisado (SFT) y optimización con GRPO mediante recompensas verificables regionales.
- Procesamiento determinista con recorte anatómico seleccionable (`chest` o `abdomen`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de informes radiológicos estructurados: el modelo recibe un volumen de TC y produce un informe de tórax o abdomen con secciones predefinidas, útil como borrador para revisión por radiólogos en entornos de investigación.
- Triaje de anomalías: clasificación de estudios para priorizar la revisión de casos con hallazgos, aprovechando la entrada 3D completa sin pérdida de continuidad entre cortes.
- Sistemas de pregunta-respuesta clínica: un investigador puede consultar aspectos concretos del volumen (por ejemplo, presencia de hallazgos en una región) mediante VQA sobre la TC.
- Asistencia al razonamiento diagnóstico: el modo de razonamiento interactivo permite descomponer el análisis en pasos y justificar conclusiones sobre el estudio.
- Investigación en modelos médicos multimodales: el código de SFT y GRPO permite adaptar el modelo a cohortes o tareas específicas con recompensas verificables.
- Docencia y formación: generación de descripciones estructuradas de casos de ejemplo para material educativo, siempre con supervisión de profesionales cualificados.
- Evaluación comparativa de pipelines 3D: el preprocesamiento determinista y los volúmenes de ejemplo facilitan la reproducibilidad en experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El backbone de lenguaje es de 4B parámetros y el codificador procesa 13.824 tokens visuales, pero no se especifican requisitos de memoria.
- GPU recomendadas: no disponible. El entorno de referencia requiere Python 3.11 y PyTorch con CUDA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `AutoModelForImageTextToText` y `AutoProcessor` de Transformers con `trust_remote_code=True`; el repositorio incluye `inference.py` para inferencia por línea de comandos y scripts de entrenamiento con FlashAttention 2.8.3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NV-Reason-CT | no disponible (LLM de 4B) | no disponible | TC 3D nativa (NIfTI) | OpenMDW-1.1 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a investigación y desarrollo; no es un dispositivo médico y no debe sustituir el juicio clínico profesional.
- Las salidas pueden ser incorrectas y deben ser revisadas por profesionales médicos cualificados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: el aviso del autor indica explícitamente que las salidas pueden ser erróneas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia OpenMDW-1.1 debe consultarse; el aviso del autor limita el uso a investigación y desarrollo.
- El recorte anatómico es determinista y requiere seleccionar `chest` o `abdomen`; un volumen que no contenga la anatomía solicitada puede producir resultados no válidos.
- La entrada debe contener valores válidos en unidades Hounsfield.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Las versiones de dependencias están fijadas para el entrenamiento (Transformers 5.6.2, TRL 1.2.0, Accelerate 1.13.0), lo que puede complicar la integración en entornos existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lokeihi/rsna-augmentation-dual-code
- Modelo de referencia: https://huggingface.co/nvidia/NV-Reason-CT
- Repositorio GitHub: https://github.com/NVIDIA-Medtech/NV-Reason-CT
- Demo en Gradio: https://huggingface.co/spaces/nvidia/nv-reason-ct
- Paper arXiv: https://arxiv.org/abs/2609.27511
- Paper arXiv adicional: https://arxiv.org/abs/2510.15042
- Backbone de lenguaje: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos de inicialización COLIPRI: https://huggingface.co/microsoft/colipri
