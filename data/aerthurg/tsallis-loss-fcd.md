# aerthurg/tsallis-loss-fcd

## Resumen

`aerthurg/tsallis-loss-fcd` es un paquete de pesos entrenados de nnU-Net v2 para segmentacion automatica de displasia cortical focal (DCF) tipo II en resonancia magnetica cerebral (MRI), desarrollado por el autor `aerthurg` en el contexto del estudio "nnU-Net detects focal cortical dysplasia type II with high specificity but limited sensitivity in internal and external validation". El repositorio no contiene un modelo de lenguaje, sino checkpoints de segmentacion medica 3D y predicciones asociadas.

La arquitectura es nnU-Net v2 en configuracion `3d_fullres`, con dos canales de entrada (T1w y FLAIR) y cinco pliegues de validacion cruzada (`fold_0` a `fold_4`). El repositorio incluye ademas variantes de ablacion con funcion de perdida Tsallis y ejecuciones post hoc descritas en la Tabla Suplementaria S3 del estudio.

Su relevancia radica en que aborda una tarea clinica dificil (deteccion de DCF tipo II, causa frecuente de epilepsia focal farmacorresistente) con validacion interna y externa, y publica tanto los pesos como las predicciones por sujeto para permitir reproducibilidad. El tamano del repositorio es de 10,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuracion `3d_fullres` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints de nnU-Net (carpetas `nnUNetTrainer__nnUNetPlans__3d_fullres/fold_0..4`) |

## Arquitectura y entrenamiento

El modelo principal es nnU-Net v2 en modo `3d_fullres`, entrenado con dos canales de entrada: T1w en el canal `0000` y FLAIR en el canal `0001`. Se entrenan cinco modelos independientes, uno por pliegue de validacion cruzada (`fold_0` a `fold_4`), y las predicciones del conjunto de cinco pliegues se agregan como ensamble (`nnunet/pred_ideas_baseline5f`).

El preprocesado obligatorio de las entradas, segun el repositorio, incluye reorientacion a RAS+, correccion de inhomogeneidad N4, registro rigido de FLAIR a T1w y mascara cerebral mediante HD-BET. Los datos de entrenamiento provienen de OpenNeuro ds004199 (licencia CC0) y los datos externos de OpenNeuro ds005602 (tambien CC0). Ademas del entrenamiento base, el repositorio incluye una ablacion con funcion de perdida Tsallis y ejecuciones post hoc correspondientes a la Tabla Suplementaria S3 del estudio. No se dispone de informacion sobre numero de tokens, composicion detallada del dataset ni hiperparametros de entrenamiento en la informacion proporcionada.

## Capacidades

- Segmentacion 3D de lesiones de displasia cortical focal tipo II en MRI cerebral.
- Procesamiento multimodal con dos canales (T1w y FLAIR) preprocesados de forma especifica.
- Validacion cruzada de cinco pliegues con posibilidad de inferencia en ensamble.
- Predicciones por sujeto publicadas para la cohorte externa IDEAS.
- Ablacion con funcion de perdida Tsallis para evaluar el efecto de la funcion de perdida.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en epilepsia focal: el modelo permite segmentar automaticamente lesiones de DCF tipo II en cohortes de MRI para estudios de prevalencia y caracterizacion, usando los cinco pliegues como ensamble.
- Validacion externa de pipelines de segmentacion: las predicciones publicadas sobre la cohorte IDEAS permiten comparar resultados con otros metodos sin reentrenar.
- Reproduccion de resultados academicos: los pesos y el codigo del repositorio permiten reproducir las cifras del estudio en OpenNeuro ds004199 y ds005602.
- Desarrollo de herramientas de apoyo a la lectura radiologica: el modelo puede integrarse como paso de preprocesado y segmentacion en flujos de investigacion que requieran localizacion de lesiones sutiles.
- Ablacion de funciones de perdida: la variante Tsallis permite estudiar el impacto de funciones de perdida alternativas en segmentacion de lesiones pequenas.
- Evaluacion de especificidad y sensibilidad: el modelo esta orientado a medir el equilibrio entre alta especificidad y sensibilidad limitada, util en diseno de estudios de cribado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El titulo del estudio indica "high specificity but limited sensitivity in internal and external validation", pero no se proporcionan cifras numericas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante nnU-Net v2 (el repositorio indica codigo e instrucciones en https://github.com/aerthurg/tsallis-loss-fcd). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion de DCF tipo II en la informacion proporcionada. La comparativa interna posible es entre el modelo base nnU-Net v2 y la ablacion con perdida Tsallis, pero no se publican metricas numericas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aerthurg/tsallis-loss-fcd (nnU-Net v2, 3d_fullres) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Ablacion Tsallis (mismo repo) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otros modelos de segmentacion de DCF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica "Research use only; not a medical device".
- Sensibilidad limitada segun el propio titulo del estudio, con alta especificidad pero capacidad de deteccion incompleta.
- Requiere preprocesado estricto (RAS+, N4, registro rigido FLAIR-to-T1w, mascara HD-BET) y orden de canales fijo (0000 = T1w, 0001 = FLAIR); entradas fuera de esa especificacion pueden producir resultados invalidos.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la model card restringe el uso a investigacion y advierte que no es un dispositivo medico.
- Riesgo de sesgo por los datos de entrenamiento (OpenNeuro ds004199 y ds005602, ambos CC0); no se documenta la composicion demografica ni la variabilidad de escaneres.
- No apto para uso clinico directo sin validacion adicional y sin cumplimiento regulatorio.
- No se dispone de informacion sobre cuantizacion, latencia ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/aerthurg/tsallis-loss-fcd
- Codigo e instrucciones: https://github.com/aerthurg/tsallis-loss-fcd
- Datos de entrenamiento: OpenNeuro ds004199 (CC0)
- Datos externos: OpenNeuro ds005602 (CC0)
