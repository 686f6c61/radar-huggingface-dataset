# ajoshimlmodels/strokefill3d-hierarchical-rf-v1

## Resumen

StrokeFill3D Hierarchical Rectified Flow es un modelo de generación de imagen a imagen en 3D desarrollado por el usuario ajoshimlmodels, orientado a la investigación en el relleno (inpainting) de tejido cerebral ausente en resonancias magnéticas cerebrales ponderadas en T1. El modelo emplea una arquitectura de flujo rectificado (rectified flow) jerárquica a tres escalas: primero construye una guía anatómica amplia a 4 mm, después la refina a 2 mm y, finalmente, genera un relleno a 1 mm condicionado por esa guía y por el contexto de la imagen circundante.

El modelo se distribuye como un paquete de tres checkpoints independientes (coarse, stage2 y stage3) empaquetados con la librería MONAI y pensados para ejecutarse mediante la herramienta `strokefill-inpaint` del proyecto StrokeFill3D. No se trata de un modelo de lenguaje, sino de un modelo generativo de difusión/flujo para volúmenes médicos, por lo que sus especificaciones y capacidades difieren sustancialmente de las de los LLM.

Su relevancia es acotada y estrictamente investigadora: el propio autor advierte que produce una estimación anatómica plausible, no una reconstrucción de la anatomía real del paciente, y que no está validado para diagnóstico ni para decisiones de tratamiento. La licencia Apache-2.0 facilita su reutilización, pero el modelo no cuenta con descargas ni validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo rectificado (rectified flow) jerárquico a tres escalas sobre MONAI; etapas a 4 mm, 2 mm y 1 mm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch `.pt` (`coarse/best.pt`, `stage2/best.pt`, `stage3/best.pt`) |
| Libreria | MONAI |
| Tarea (pipeline) | image-to-image |
| Modalidad | Imagen volumetrica 3D (MRI cerebral T1) |
| Resoluciones de trabajo | 4 mm (etapa gruesa), 2 mm (refinamiento), 1 mm (relleno guiado) |
| Actualizaciones de entrenamiento | 12.000 (coarse), 12.000 (stage2), 17.000 (stage3) |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura se basa en rectified flow, una familia de modelos generativos continuos que aprenden una trayectoria recta entre una distribucion de ruido y la distribucion de datos, lo que en la practica permite una generacion mas eficiente que los procesos de difusion clasicos. En este caso el diseno es jerarquico: la etapa `coarse` opera a 4 mm de resolucion y produce una guia anatomica global; la etapa `stage2` refina esa guia a 2 mm; y la etapa `stage3` genera el relleno final a 1 mm condicionado por la guia refinada y por el contexto de la imagen de entrada. El paquete se apoya en MONAI, el framework de imagen medica de NVIDIA.

En cuanto al entrenamiento, la model card solo indica el numero de actualizaciones por etapa (12.000, 12.000 y 17.000) y que el bundle excluye registros de entrenamiento, estado del optimizador, identificadores de sujetos y rutas especificas de maquina. No se especifica el numero de tokens ni el volumen del dataset, la composicion de los datos, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Relleno (inpainting) de tejido cerebral ausente en resonancias magneticas T1 en 3D, a resolucion final de 1 mm.
- Generacion jerarquica multiescala: guia anatomica gruesa a 4 mm, refinamiento a 2 mm y relleno guiado a 1 mm.
- Generacion condicionada por contexto: el relleno final depende de la guia refinada y de la imagen circundante.
- Procesamiento de volumenes 3D completos mediante la libreria MONAI.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), vision 2D general, audio ni otras modalidades.

## Casos de uso

- Investigacion en inpainting de lesiones: el modelo permite estimar tejido plausible en regiones cerebrales con ausencia de tejido, util para estudiar como afecta la lesion a la anatomia circundante en cohortes de investigacion.
- Preprocesamiento de pipelines de neuroimagen: integrado mediante `strokefill-inpaint`, puede rellenar regiones faltantes antes de pasos posteriores de registro o segmentacion, siempre con inspeccion manual de las mascaras.
- Analisis de robustez de algoritmos: sirve para generar variantes sinteticas de volumenes con tejido relleno y evaluar como responden herramientas de segmentacion o registro ante dichas variaciones.
- Docencia y visualizacion anatomica: permite ilustrar la continuidad de estructuras cerebrales en material educativo, dejando claro que la salida es una estimacion plausible y no anatomia real.
- Desarrollo de metodos de evaluacion: util como linea base para comparar tecnicas de inpainting volumetrico en investigacion metodologica.
- Experimentacion con modelos generativos medicos: su licencia Apache-2.0 y su empaquetado con MONAI facilitan reproducir y extender el pipeline jerarquico en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible. Por el caracter volumetrico 3D y las tres etapas a 4 mm, 2 mm y 1 mm, se requiere previsiblemente una GPU con memoria suficiente para volumenes 3D, pero el autor no publica cifras.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete StrokeFill3D con la herramienta `strokefill-inpaint` y la libreria MONAI; el paquete descarga los checkpoints automaticamente desde el repositorio cuando no encuentra un bundle local completo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de inpainting volumetrico 3D ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo produce una estimacion anatomica plausible, no una reconstruccion de la anatomia real del paciente antes de la lesion.
- Es software de investigacion y no esta validado para diagnostico ni para decisiones de tratamiento.
- Es imprescindible inspeccionar cuidadosamente el registro, las mascaras y las salidas antes de cualquier uso.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos no especificados, su generalizacion a poblaciones o equipos distintos es incierta.
- Riesgo de alucinacion anatomica: el relleno puede generar estructuras verosimiles pero incorrectas.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- La licencia Apache-2.0 permite uso comercial, pero la falta de validacion clinica desaconseja cualquier aplicacion medica sin evaluacion adicional.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ajoshimlmodels/strokefill3d-hierarchical-rf-v1
