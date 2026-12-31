# batmanLab/Mammo-FM

## Resumen

Mammo-FM es un modelo fundacional especifico de mama desarrollado por batmanLab para diagnostico, pronostico y generacion de informes mamograficos integrados. Incluye un codificador imagen-texto junto con checkpoints especificos para tareas, distribuidos en un repositorio de 22,5 GB, y se apoya en el paquete de Python `mammofm` para unificar el acceso a preprocesado, extraccion de caracteristicas, diagnostico zero-shot, pronostico y generacion de informes fundamentados.

El modelo resuelve la falta de representaciones especializadas para mamografia: en lugar de adaptar un modelo visual generico, ofrece embeddings entrenados sobre cohortes mamograficas y tareas clinicas como cancer, densidad mamaria, masas, calcificaciones y hallazgos BI-RADS. Su relevancia actual radica en que cubre nueve conjuntos de datos fuera de su cohorte de preentrenamiento (RSNA, VinDr-Mammo, CMMD, NL-Breast, LUMINA, BreastMammo, DenseMammo, INbreast y CBIS-DDSM), abarcando clasificacion, deteccion con cajas delimitadoras y segmentacion a nivel de pixel.

No se dispone del numero de parametros ni de la longitud de contexto en la informacion proporcionada. La licencia es una licencia academica personalizada y el uso previsto es exclusivamente de investigacion, no clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador imagen-texto (detalles de arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Custom Academic License for model weights (`custom-academic-license-for-model-weights`) |
| Formato de pesos | safetensors (formato `custom`, con TensorBoard) |

## Arquitectura y entrenamiento

Mammo-FM se presenta como un modelo fundacional especifico de mama que combina un codificador imagen-texto con checkpoints orientados a tareas. La informacion disponible no detalla el tipo de transformer, el numero de capas ni la dimension de los embeddings. El modelo se construye sobre Mammo-CLIP (MICCAI 2024), una linea previa de trabajo de batmanLab para alineamiento imagen-texto en mamografia, y se cita conjuntamente con el articulo arXiv:2512.00198.

La evaluacion descrita cubre nueve conjuntos de datos externos a la cohorte de preentrenamiento, con tareas de clasificacion en siete de ellos (RSNA, VinDr-Mammo, CMMD, NL-Breast, LUMINA, BreastMammo y DenseMammo), deteccion en tres (VinDr-Mammo, INbreast y CBIS-DDSM) y segmentacion en dos (INbreast y CBIS-DDSM). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion zero-shot de imagenes mamograficas mediante el pipeline `zero-shot-classification`.
- Diagnostico con tres modos de evaluacion: zero-shot, linear-probe y fine-tuning completo (`mf.diagnosis`).
- Extraccion de caracteristicas antes y despues del pooling (`mf.features`).
- Pronostico de riesgo a 1-5 anos a partir de cuatro vistas etiquetadas de la misma exploracion (LMLO, LCC, RMLO y RCC), con probabilidades no calibradas.
- Generacion de informes fundamentados (`mf.report_gen`) con hallazgos de clasificador, a partir de las cuatro vistas.
- Preprocesado de imagenes DICOM (`mf.preprocess`).
- Deteccion de masas con cajas delimitadoras y segmentacion a nivel de pixel en conjuntos como INbreast y CBIS-DDSM.
- Clasificacion de multiples etiquetas clinicas: cancer, cancer invasivo frente a no invasivo, densidad mamaria (A-D), masa, calcificacion sospechosa, distorsion arquitectonica, asimetria, asimetria focal, asimetria global, ganglio linfatico sospechoso, retraccion del pezon, retraccion cutanea y engrosamiento cutaneo.
- Generacion de informes con modelos Qwen3.5-9B y Qwen3.8-27B para mamografia de cribado en cuatro vistas, y con Llama-3.1-8B-Instruct como generador de informes en el paquete de Python.
- No se documenta soporte de tool calling, agentes ni capacidades de audio.

## Casos de uso

- Clasificacion de densidad mamaria (A-D) en cribado: el modelo permite asignar categorias de densidad con `mf.diagnosis` en modo zero-shot o linear-probe sobre imagenes preprocesadas, lo que resulta adecuado para estudios poblacionales donde no se dispone de anotaciones especificas del dominio.
- Triaje de cancer en mamografia: la clasificacion de cancer y de cancer invasivo frente a no invasivo en RSNA, CMMD, NL-Breast y LUMINA permite priorizar casos sospechosos en flujos de lectura, siempre en contexto de investigacion.
- Pronostico de riesgo a 1-5 anos: a partir de las cuatro vistas LMLO, LCC, RMLO y RCC de una misma exploracion, `mf.prognosis` devuelve probabilidades de riesgo no calibradas utiles para estudios de estratificacion.
- Generacion de informes fundamentados: `mf.report_gen` produce un informe y los hallazgos del clasificador que lo sustentan, lo que facilita auditar la trazabilidad entre imagen y texto en proyectos de investigacion.
- Deteccion y segmentacion de masas: en INbreast y CBIS-DDSM el modelo proporciona cajas delimitadoras y mascaras a nivel de pixel, adecuadas para pipelines de analisis cuantitativo de lesiones.
- Extraccion de caracteristicas para modelos aguas abajo: `mf.features` devuelve embeddings antes y despues del pooling, que pueden alimentar clasificadores ligeros o estudios de recuperacion de casos similares.
- Evaluacion de generalizacion fuera de dominio: los nueve conjuntos OOD permiten medir el comportamiento del modelo en poblaciones y fabricantes distintos a los de preentrenamiento.
- Analisis de hallazgos BI-RADS en VinDr-Mammo: el modelo cubre once etiquetas de clasificacion y dos de deteccion, lo que permite construir informes estructurados de hallazgos en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los nueve conjuntos de datos OOD y las tareas evaluadas, pero no incluye cifras de metricas como AUC, F1, mAP o Dice.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 22,5 GB, lo que da una cota inferior del espacio en disco necesario, pero no se detalla el reparto por checkpoint ni la VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete de Python `mammofm` (instalacion con `pip install "mammofm[report,dicom]"`, Python 3.10 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La generacion de informes con Llama-3.1-8B-Instruct requiere acceso aprobado a `meta-llama/Llama-3.1-8B-Instruct` y una sesion autenticada de Hugging Face, o bien un directorio local del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mammo-FM (batmanLab) | no disponible | no disponible | no disponible | Custom Academic License | Hugging Face, PyPI (`mammofm`), GitHub |
| Mammo-CLIP (MICCAI 2024) | no disponible | no disponible | no disponible | no disponible | arXiv:2405.12255; linea previa de batmanLab |
| Modelos visuales genericos (p. ej. CLIP) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a Mammo-CLIP, del mismo grupo y citado como base del trabajo, y a modelos visuales genericos sin especializacion mamografica. No hay datos suficientes en la informacion disponible para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: los modelos no estan aprobados para uso clinico ni para toma de decisiones medicas.
- Licencia academica personalizada: el uso comercial de los pesos requiere revisar el archivo `LICENSE` del repositorio.
- Las probabilidades de pronostico a 1-5 anos son no calibradas.
- La generacion de informes requiere exactamente cuatro vistas etiquetadas de la misma exploracion (LMLO, LCC, RMLO y RCC), lo que restringe su aplicacion a examenes completos.
- El generador de informes basado en Llama-3.1-8B-Instruct exige acceso aprobado al modelo base de Meta y autenticacion en Hugging Face, o una copia local.
- El idioma soportado es ingles (`en`); no se documentan otros idiomas.
- Riesgo de alucinacion en la generacion de informes: el modelo emite hallazgos y texto clinico, por lo que cualquier salida debe revisarse por personal cualificado.
- Sesgos conocidos no documentados en la informacion disponible.
- La evaluacion OOD cubre nueve conjuntos de datos, pero no se publican metricas que permitan estimar el rendimiento real en produccion.
- Requiere Python 3.10 o superior y la dependencia opcional de DICOM para el preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/batmanLab/Mammo-FM
- Articulo principal: https://arxiv.org/abs/2512.00198
- Articulo Mammo-CLIP (MICCAI 2024): https://arxiv.org/abs/2405.12255
- Repositorio GitHub: https://github.com/batmanlab/Mammo-FM
- Documentacion del paquete de Python: https://github.com/batmanlab/Mammo-FM/blob/main/docs/python-package.md
- Paquete PyPI: https://pypi.org/project/mammofm/
- Licencia: https://huggingface.co/batmanLab/Mammo-FM/blob/main/LICENSE
- Modelo base para generacion de informes: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
