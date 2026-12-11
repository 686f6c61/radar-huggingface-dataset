# MouthCare/intraoral-voting-classifier

## Resumen

MouthCare intraoral-voting-classifier es un modelo de segmentación semántica de imágenes desarrollado por MouthCare, una empresa francesa centrada en salud bucodental. Su función es analizar fotografías intraorales y delimitar seis zonas clínicas: diente, encía, cálculo dental, caries, gingivitis y corona. El modelo se entrenó con 18.000 imágenes procedentes de 3.000 pacientes, según indica la model card.

El modelo se publica bajo una licencia propietaria y no distribuye pesos ni código: la inferencia se ejecuta exclusivamente en los servidores de MouthCare. El repositorio de Hugging Face actúa como página de presentación y punto de acceso a un entorno de evaluación con código personal, que permite diez análisis por solicitud. Esta restricción lo diferencia de la mayoría de modelos open source y condiciona por completo su evaluación y despliegue.

La relevancia del modelo reside en su aplicación clínica: la segmentación automática de hallazgos en fotografía intraoral puede asistir en triaje, documentación de historiales y seguimiento de patologías. No obstante, la ausencia de pesos, de benchmarks publicados y de licencia comercial abierta limita su uso a evaluación y a acuerdos directos con el proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (segmentación semántica de imágenes, librería PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | propietaria (license: other, license_name: proprietary) |
| Formato de pesos | no disponible (pesos no distribuidos; inferencia solo en servidores del proveedor) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si se trata de un transformer de visión, una U-Net, un modelo basado en segmentación tipo SAM o una combinación. La etiqueta de pipeline es image-segmentation y la librería declarada es PyTorch, pero no se aportan datos sobre el backbone, el número de parámetros ni la resolución de trabajo.

Sobre el entrenamiento, la información disponible indica 18.000 imágenes intraorales procedentes de 3.000 pacientes, lo que supone una media de seis imágenes por paciente. El conjunto de datos de muestra es MouthCare/intraoral-sample. No se documenta el número de épocas, la composición exacta del dataset, el balance entre clases ni si se aplicaron técnicas de aumento de datos, validación clínica o ajuste fino con supervisión odontológica. El nombre del repositorio (voting-classifier) sugiere un mecanismo de votación o ensamblado, pero la model card no lo confirma ni lo describe.

## Capacidades

- Segmentación semántica de fotografías intraorales en seis clases: diente, encía, cálculo dental, caries, gingivitis y corona.
- Generación de máscaras por zona sobre imágenes clínicas de la cavidad oral.
- Procesamiento de imágenes subidas por el usuario a través del entorno de evaluación alojado por el proveedor.
- Análisis en memoria sin almacenamiento de las fotografías, según declara la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá de la imagen (sin audio, vídeo ni texto generativo).
- Idioma de la documentación y del entorno: inglés.

## Casos de uso

- Triaje odontológico asistido: el modelo puede marcar zonas de caries o gingivitis en una fotografía intraoral para priorizar la revisión de un dentista, siempre con interpretación clínica posterior.
- Documentación de historiales clínicos: la segmentación por zonas permite adjuntar máscaras anotadas a la ficha del paciente como registro visual objetivo de la exploración.
- Seguimiento de patologías: comparar segmentaciones de una misma zona en distintas visitas para observar la evolución de cálculo o gingivitis, aunque la falta de acceso a los pesos obliga a usar el entorno del proveedor.
- Educación y formación: usar las seis clases segmentadas como material didáctico para estudiantes de odontología en la identificación de estructuras y hallazgos.
- Investigación en imagen clínica: evaluar la calidad de la segmentación sobre el conjunto de muestra MouthCare/intraoral-sample antes de negociar acceso al dataset completo.
- Validación de pipelines de adquisición de imagen: comprobar si las fotografías capturadas con un dispositivo concreto producen segmentaciones coherentes antes de integrar el análisis en un flujo de trabajo.
- Prototipado de productos de salud bucodental: solicitar un código de evaluación para medir la utilidad del modelo en una aplicación antes de plantear una licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de segmentación (IoU, Dice, precisión por clase), comparaciones con otros modelos ni resultados de validación clínica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos no se distribuyen y la inferencia se ejecuta en servidores del proveedor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no es posible ejecutar el modelo localmente.
- Opciones de despliegue: únicamente el entorno de evaluación alojado por MouthCare (Google Cloud, Bélgica), accesible vía web o mediante la aplicación descargable para Mac y Windows que se ejecuta en el navegador. No se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,5 GB, correspondiente a artefactos de presentación y evaluación, no necesariamente a los pesos del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| MouthCare intraoral-voting-classifier | Segmentación semántica intraoral | no disponible | imagen intraoral | propietaria | no |
| SAM 2 (Meta) | Segmentación de imágenes y vídeo | no disponible en la información | imagen / vídeo | Apache 2.0 (versiones abiertas) | sí |
| MedSAM | Segmentación médica | no disponible en la información | imagen médica | no disponible en la información | sí |

No se dispone de datos de rendimiento del modelo MouthCare que permitan una comparación cuantitativa con alternativas. La comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- Uso exclusivo para evaluación: la model card indica explícitamente que no debe emplearse para decisiones clínicas; cualquier salida debe ser interpretada por un dentista.
- Pesos y código no distribuidos: toda inferencia pasa por los servidores de MouthCare, lo que impide auditoría técnica, despliegue local y uso offline.
- Entorno de evaluación no certificado HDS: el entorno está alojado en Google Cloud (Bélgica) y no cumple la certificación de datos de salud francesa, lo que restringe su uso con datos reales de pacientes.
- Límite de diez análisis por código personal, ampliable solo previa solicitud por correo al proveedor.
- Riesgo de alucinación o falsos positivos/negativos en la segmentación: sin benchmarks publicados ni validación clínica documentada, la fiabilidad por clase es desconocida.
- Sesgos potenciales no documentados: no se detalla la distribución demográfica, geográfica ni clínica de los 3.000 pacientes del dataset de entrenamiento.
- Idioma: documentación y etiquetas en inglés; no se declara soporte multilingüe.
- Restricciones de licencia: licencia propietaria; el uso comercial requiere acuerdo expreso con MouthCare.
- Privacidad: solo deben subirse imágenes para las que se tenga autorización y sin datos identificativos; las fotografías se analizan en memoria y no se almacenan, según el proveedor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouthCare/intraoral-voting-classifier
- Dataset de muestra: https://huggingface.co/datasets/MouthCare/intraoral-sample
- Demo de evaluación online: https://huggingface.co/spaces/MouthCare/intraoral-analysis
- Descarga de la aplicación de evaluación (Mac y Windows): https://huggingface.co/spaces/MouthCare/intraoral-analysis/resolve/main/MouthCare-Evaluation.zip
- Contacto para códigos de acceso y licencia comercial: romain.lateur@mouthcare.fr
