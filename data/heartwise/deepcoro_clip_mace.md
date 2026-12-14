# heartwise/deepcoro_clip_mace

## Resumen

`heartwise/deepcoro_clip_mace` es un clasificador de vídeo médico desarrollado por el proyecto heartwise, disenado para predecir eventos cardiovasculares adversos mayores (MACE, por sus siglas en ingles) a partir de estudios de angiografia coronaria. El modelo pertenece a la familia DeepCORO-CLIP y se publica en Hugging Face como un pipeline de `video-classification` con acceso restringido (gated), lo que exige aceptar condiciones adicionales antes de la descarga.

Se trata de un modelo especializado de vision por computador aplicada a imagen médica, no de un modelo de lenguaje generativo: no genera texto, no soporta tool calling ni razonamiento multi-paso, y su salida es una prediccion de riesgo clinico. Su relevancia radica en que aborda una tarea de pronostico cardiovascular directamente sobre video de angiografia, un dominio donde los modelos generalistas no rinden bien por la naturaleza secuencial y las particularidades de la modalidad.

El repositorio ocupa aproximadamente 0,4 GB y se distribuye bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial. No se dispone de informacion publica sobre arquitectura interna, numero de parametros, contexto o datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia DeepCORO-CLIP; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje natural) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | No disponible (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El nombre y las etiquetas indican que pertenece a la familia DeepCORO-CLIP, orientada a clasificacion de video de angiografia coronaria para pronostico de MACE. Por la nomenclatura "CLIP" se infiere una arquitectura de tipo contrastivo con codificadores de imagen/video y texto, pero este extremo no se confirma en los datos proporcionados.

Tampoco se publican en la informacion disponible el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino supervisado, RLHF o DPO. El pipeline declarado en Hugging Face es `video-classification`, lo que confirma que la tarea principal es clasificacion de secuencias de video.

## Capacidades

- Clasificacion de video medico: prediccion de MACE a partir de estudios de angiografia coronaria.
- Procesamiento de imagen médica en el dominio cardiovascular (etiquetas: coronary-angiography, prognosis, medical-imaging).
- Salida de pronostico/riesgo clinico, no generacion de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues en sentido estricto (no procesa lenguaje natural).
- No dispone de modo "thinking", vision generativa, audio ni otras capacidades multimodales mas alla del video de entrada.

## Casos de uso

- **Triaje de riesgo cardiovascular en entornos hospitalarios**: el modelo puede aplicarse sobre angiografias coronarias almacenadas para estimar la probabilidad de MACE y priorizar la revision de casos de mayor riesgo por parte del cardiologo.
- **Apoyo a la decision clinica en cardiologia intervencionista**: integrado en el flujo de revision post-procedimiento, el clasificador aporta una senal cuantitativa de pronostico que complementa la lectura manual del estudio angiografico.
- **Investigacion retrospectiva en cohortes**: sobre bases de datos de angiografias etiquetadas con seguimiento de eventos, el modelo permite generar puntuaciones de riesgo reproducibles para estudios epidemiologicos.
- **Seleccion de pacientes para estudios clinicos**: la prediccion de MACE puede usarse para enriquecer la seleccion de candidatos en ensayos que requieran poblacion de alto riesgo cardiovascular.
- **Evaluacion comparativa de modelos de pronostico**: como referencia dentro de la familia DeepCORO-CLIP para comparar variantes de clasificacion de video cardiaco en benchmarks internos.
- **Auditoria y control de calidad de lectura angiografica**: el modelo puede senalar estudios donde la prediccion de riesgo discrepa de la evaluacion clinica registrada, ayudando a detectar casos que requieren segunda lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB, lo que sugiere que el modelo cabe con holgura en GPUs de consumo, aunque no se confirma el pico de memoria en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probable por el tamano del repositorio (0,4 GB), pero no confirmado.
- Opciones de despliegue: no disponibles; al ser un pipeline de `video-classification`, seria desplegable mediante frameworks de vision (por ejemplo PyTorch/Transformers), aunque no se detalla en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- **Licencia no comercial**: CC BY-NC 4.0 impide el uso comercial sin autorizacion adicional; cualquier despliegue en producto o servicio con animo de lucro requiere permiso del titular.
- **Acceso restringido (gated)**: la descarga exige aceptar condiciones en Hugging Face, lo que anade friccion para su integracion automatica en pipelines.
- **Dominio muy especifico**: el modelo esta entrenado para angiografia coronaria y pronostico de MACE; no es extrapolable a otras modalidades de imagen ni a otras tareas clinicas.
- **Riesgo de alucinacion en sentido clinico**: como clasificador, puede producir predicciones erroneas; no debe usarse como unico criterio de decision clinica y requiere validacion prospectiva.
- **Sesgos desconocidos**: no se documentan en la informacion disponible datos sobre sesgos por poblacion, centro hospitalario o equipamiento.
- **Falta de transparencia tecnica**: no se publican parametros, arquitectura detallada ni datos de entrenamiento en la informacion disponible, lo que dificulta la reproducibilidad y la auditoria.
- **Idiomas**: no aplica en sentido estricto; no se documenta soporte linguistico porque el modelo no procesa texto.
- **Uso en produccion**: requiere supervision clinica, validacion local y cumplimiento normativo de dispositivos medicos segun jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/heartwise/deepcoro_clip_mace
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
