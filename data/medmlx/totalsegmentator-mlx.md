# MedMLX/totalsegmentator-mlx

## Resumen

TotalSegmentator v2 en formato MLX es un paquete de modelos de segmentacion de imagenes medicas (TC y RM) redistribuido por MedMLX para ejecutarse en Apple Silicon. Los modelos originales fueron desarrollados por Jakob Wasserthal, Tugba Akinci D'Antonoli y colegas del University Hospital Basel, y esta version reempaqueta las 27 tareas abiertas bajo licencia Apache-2.0 de TotalSegmentator v2 como pesos SafeTensors compatibles con el framework MLX de Apple.

El paquete cubre segmentacion de cuerpo completo en TC (`total`, 117 estructuras) y RM (`total_mr`, 50 estructuras), ademas de 25 subtareas clinicas y anatomicas como vasos pulmonares, nodulos pulmonares, segmentos hepaticos de Couinaud, lesiones hepaticas, quistes renales, vertebras, hemorragia cerebral, musculos de cabeza y cuello, y estructuras dentales. Cada tarea incluye planes de nnU-Net, metadatos del dataset, metadatos de conversion y pesos del fold 0 verificados con paridad exacta en float32 frente a la inferencia PyTorch CPU original.

La relevancia de este repositorio radica en que permite ejecutar segmentacion medica de alta calidad localmente en equipos Apple Silicon sin depender de PyTorch ni de infraestructura GPU dedicada, lo que facilita prototipado, investigacion y despliegue en entornos clinicos con requisitos de privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (redes convolucionales 3D con preprocesamiento y planes auto-configurados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos SafeTensors en float32 verificados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (MLX) |

## Arquitectura y entrenamiento

Cada tarea del paquete es un modelo nnU-Net independiente, la arquitectura de referencia para segmentacion medica que auto-configura preprocesamiento, parches, augmentacion y arquitectura convolucional 3D segun las propiedades del dataset. El repositorio incluye los planes de nnU-Net, los metadatos del dataset y los pesos del fold 0 convertidos a SafeTensors para MLX, con verificacion de paridad numerica exacta en float32 frente a la inferencia original en PyTorch CPU.

Los modelos originales fueron entrenados por el equipo del University Hospital Basel y publicados en sucesivas versiones (v2.0.0, v2.3.0, v2.4.0 y v2.5.0) bajo licencia Apache-2.0. La version de cuerpo completo en TC cubre 117 estructuras con resoluciones de 1.5 mm (standard), 3 mm (fast) y 6 mm (coarse), mientras que la version de RM cubre 50 estructuras con las mismas tres resoluciones. Las subtareas clinicas emplean recortes (cropping) sobre las salidas de los modelos de cuerpo completo para focalizar la segmentacion en regiones anatomicas concretas, como el higado, los pulmones o la cabeza.

## Capacidades

- Segmentacion de cuerpo completo en TC con 117 estructuras anatomicas en tres resoluciones (1.5 mm, 3 mm y 6 mm).
- Segmentacion de cuerpo completo en RM con 50 estructuras anatomicas en tres resoluciones.
- Segmentacion de tronco y extremidades en TC y RM.
- Segmentacion de vasos pulmonares, nodulos pulmonares y derrame pleural/pericardico.
- Segmentacion de 8 segmentos hepaticos de Couinaud y lesiones hepaticas en TC y RM.
- Segmentacion de quistes renales, cavidades del tronco y 22 musculos abdominales y toracicos.
- Segmentacion de implantes de cadera, cuerpos vertebrales, discos intervertebrales y 25 vertebras individuales (C1-L5) mas sacro en RM.
- Segmentacion de hemorragia intracerebral y 12 subpartes del sistema ventricular cerebral.
- Segmentacion de 19 glandulas, cavidades, ojos y nervios opticos de cabeza.
- Segmentacion de 11 musculos masticatorios, 12 cartilagos, huesos y vasos de cabeza y cuello, 23 musculos cervicales y faringeos, 19 musculos orbitarios y extraoculares, 7 estructuras craneofaciales y 77 estructuras maxilofaciales y dentales (FDI) en CBCT/TC.
- Descarga selectiva por tarea: MedMLX descarga solo las carpetas necesarias para la tarea seleccionada.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Planificacion quirurgica asistida: la segmentacion de 117 estructuras en TC de cuerpo completo permite generar modelos 3D de organos y vasos para planificar intervenciones, con la ventaja de ejecutarse localmente en un Mac con Apple Silicon sin enviar datos clinicos a la nube.
- Dosimetria en radioterapia: la segmentacion de organos de riesgo (pulmones, higado, corazon, medula) a partir de TC permite calcular dosis absorbidas y optimizar planes de tratamiento, usando la resolucion standard de 1.5 mm para mayor precision.
- Analisis de nodulos pulmonares: la tarea `lung_nodules` segmenta pulmones y nodulos en TC, util para seguimiento de pacientes onco logicos y cuantificacion volumetrica de lesiones a lo largo del tiempo.
- Evaluacion hepatica: las tareas `liver_segments` y `liver_lesions` (en TC y RM) permiten cuantificar el volumen de cada segmento de Couinaud y localizar lesiones, relevante para cirugia de reseccion hepatica y seguimiento de metastasis.
- Neurorradiologia: la tarea `cerebral_bleed` detecta y segmenta hemorragias intracerebrales en TC, y `ventricle_parts` segmenta 12 subpartes del sistema ventricular, util para triaje y cuantificacion de hemorragias y hidrocefalia.
- Odontologia y cirugia maxilofacial: la tarea `teeth` segmenta 77 estructuras dentales individuales (FDI) y pulpa dental en CBCT/TC, aplicable a planificacion de implantes y ortodoncia.
- Investigacion en imagen medica: la disponibilidad de pesos Apache-2.0 en SafeTensors con paridad float32 frente a PyTorch facilita la reproducibilidad de estudios y la integracion en pipelines de investigacion en Apple Silicon.
- Segmentacion de RM de cuerpo completo: la tarea `total_mr` con 50 estructuras permite analisis de composicion corporal y organos en RM, util en estudios de obesidad, sarcopenia y oncologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona verificacion de paridad exacta en float32 frente a la inferencia PyTorch CPU original, pero no incluye metricas de Dice, Hausdorff ni comparativas numericas.

## Requisitos de hardware

- El repositorio completo ocupa 4.7 GB, pero MedMLX descarga solo las carpetas necesarias para la tarea seleccionada, por lo que el espacio en disco depende de la tarea.
- Disenado para Apple Silicon (MLX), por lo que requiere un Mac con chip M1, M2, M3 o M4 (o posteriores) y memoria unificada suficiente.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano del volumen de entrada, la resolucion (standard 1.5 mm, fast 3 mm, coarse 6 mm) y la tarea.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta empaquetado para MLX y Apple Silicon, no para CUDA. No se indica compatibilidad con A100, H100 ni RTX 4090 en esta distribucion.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada; no se especifica el minimo de memoria.
- Opciones de despliegue: MLX (libreria nativa del repositorio), con descarga selectiva de tareas via MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator v2 (MLX, este repo) | no disponible | no aplica | paridad float32 con PyTorch CPU | Apache-2.0 | Hugging Face, MLX |
| TotalSegmentator v2 (PyTorch original) | no disponible | no aplica | referencia original | Apache-2.0 | GitHub wasserth/TotalSegmentator |
| Otros modelos de segmentacion medica (p. ej. MONAI, nnU-Net generico) | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos numericos comparativos en la informacion proporcionada. La principal diferencia frente al TotalSegmentator original es el empaquetado en SafeTensors para MLX y la verificacion de paridad float32, no una mejora de rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo etiqueta como `research`; no se indica validacion clinica regulatoria (CE, FDA) para uso diagnostico.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado con datasets clinicos del University Hospital Basel, puede presentar sesgos poblacionales y de equipamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la segmentacion puede producir falsos positivos o negativos en estructuras pequenas o con contraste atipico.
- Limitaciones de contexto o idioma: no aplica (no es modelo de lenguaje); la precision depende de la resolucion del volumen (1.5 mm, 3 mm o 6 mm) y de la calidad de la imagen de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los modelos originales pertenecen a sus creadores (University Hospital Basel) y las imagenes de ejemplo de la model card estan bajo CC BY-NC 4.0, lo que restringe su uso comercial.
- Caveat para produccion: el paquete esta orientado a Apple Silicon via MLX; no hay soporte CUDA en esta distribucion. La verificacion de paridad es solo para fold 0 y float32, no para cuantizaciones ni otros folds.
- El repositorio tiene 153 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/totalsegmentator-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/totalsegmentator-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del repositorio: https://github.com/MedMLX/totalsegmentator-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/totalsegmentator-mlx/tree/main
- Paper de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Paper de TotalSegmentator CT (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Paper de TotalSegmentator MRI (Radiology, 2025): https://doi.org/10.1148/radiol.241613
- Releases de pesos originales: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.0.0-weights, https://github.com/wasserth/TotalSegmentator/releases/tag/v2.3.0-weights, https://github.com/wasserth/TotalSegmentator/releases/tag/v2.4.0-weights, https://github.com/wasserth/TotalSegmentator/releases/tag/v2.5.0-weights
- Dataset de ejemplo autoPET-III-Lite: https://huggingface.co/datasets/YongchengYAO/autoPET-III-Lite
