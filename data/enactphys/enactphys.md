# EnactPhys/EnactPhys

## Resumen

EnactPhys es un modelo de generacion de video por difusion que controla la generacion mediante estados de objetos en evolucion e interacciones fisicas. Lo desarrolla el equipo EnactPhys (autores anonimos en la model card) y se construye como un ajuste fino de Wan-AI/Wan2.2-TI2V-5B, un modelo base de generacion de video texto-imagen-a-video de aproximadamente 5.000 millones de parametros. El repositorio publicado contiene ocho checkpoints: la variante principal EnactPhys, dos baselines (Wan text-only y Wan con ControlNet), Phantom y cuatro variantes de ablacion que eliminan componentes concretos del diseno (modelado de estado, atencion estado-tiempo todo-a-todo, atencion temporal e interaccion entre objetos).

El problema que aborda es el control fisicamente coherente de procesos que evolucionan en el tiempo: en lugar de condicionar solo con texto o con una imagen inicial, el modelo inyecta representaciones de estado de objetos mediante un codificador MLP de masas y bloques de inyeccion en las capas 10 a 17 del backbone. Esto permite especificar parametros fisicos y observar como el video resultante respeta la evolucion esperada. Es relevante ahora porque la generacion de video con difusion ha alcanzado calidad visual alta pero sigue fallando en plausibilidad fisica y control preciso; EnactPhys propone una interfaz de control explicita y publica codigo, dataset (PhysDelta) y guia de reproduccion para evaluar el fenomeno.

El modelo se distribuye en formato safetensors, con un tamano de repositorio de 6,7 GB para el conjunto de checkpoints, y esta etiquetado unicamente para ingles. La configuracion por defecto genera 49 fotogramas a 768 x 448 con 30 pasos de muestreo y CFG 1,2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video sobre backbone Wan2.2-TI2V-5B con codificador MLP de masas e inyeccion en bloques 10-17 |
| Parametros totales | no disponible (modelo base Wan2.2-TI2V-5B, aproximadamente 5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de 49 fotogramas a 768 x 448 por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible (la model card indica que no se ha asignado una licencia especifica del proyecto; los modelos base y componentes de terceros conservan sus licencias originales) |
| Formato de pesos | safetensors (`trainable_model.safetensors`, `physics.safetensors`) |

## Arquitectura y entrenamiento

EnactPhys parte de Wan2.2-TI2V-5B, un modelo de difusion para generacion de video a partir de texto o de imagen y texto. Sobre ese backbone se anaden dos mecanismos: un codificador MLP de masas que transforma los estados fisicos de los objetos en representaciones latentes, y bloques de inyeccion que insertan esas representaciones en las capas 10 a 17 del modelo. El control se ejerce, por tanto, a nivel de atencion intermedia y no mediante condicionamiento superficial como un mapa de control externo, lo que explica que las ablaciones se centren en el modelado de estado, la atencion estado-tiempo y la interaccion entre objetos.

El repositorio incluye variantes de ablacion que permiten aislar cada componente: `09_object_state_linear` (solo modelado de estado), `10_joint_object_time_attention` (atencion estado-tiempo todo-a-todo), `02_no_temporal_attention` (sin evolucion temporal) y `no_interact_motion` (sin interaccion entre objetos). Tambien se publican baselines comparativos: Wan text-only, Wan con ControlNet y Phantom. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el dataset asociado se denomina PhysDelta y se enlaza por separado.

## Capacidades

- Generacion de video condicionada por texto y por estados fisicos de objetos en evolucion.
- Control de parametros fisicos: la track `real/parameter_control` del dataset PhysDelta sugiere la capacidad de variar parametros y observar el efecto en el video generado.
- Modelado de interacciones entre objetos, segun la variante `no_interact_motion` como ablacion.
- Modelado de evolucion temporal de estados, segun la ablacion `02_no_temporal_attention`.
- Generacion de 49 fotogramas a 768 x 448 con 30 pasos de muestreo y CFG 1,2 en la configuracion por defecto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales: modo de pensamiento, vision o audio no disponibles; la modalidad principal es video.

## Casos de uso

- Simulacion fisica educativa: generar videos de procesos como caidas, colisiones o deformaciones a partir de estados iniciales y parametros fisicos, usando el codificador de masas para fijar las magnitudes y comprobando visualmente si la evolucion es plausible.
- Prototipado de escenas para animacion y VFX: producir clips de 49 fotogramas a 768 x 448 como referencia previa a una simulacion fisica completa, aprovechando el control por estados para iterar sobre trayectorias antes de renderizar.
- Investigacion en plausibilidad fisica de modelos generativos: emplear las variantes de ablacion para medir cuanto aporta cada componente (atencion temporal, interaccion entre objetos, atencion estado-tiempo) en benchmarks como Physics-IQ o MORPHEUS.
- Evaluacion comparativa de metodos de control: usar los baselines incluidos (Wan text-only, Wan ControlNet, Phantom) para contrastar el control por estados frente a condicionamiento por texto o mapas de control en el mismo pipeline.
- Generacion de datos sinteticos para entrenamiento: producir videos etiquetados con parametros fisicos conocidos a partir de PhysDelta para aumentar datasets de modelos de vision o de simulacion.
- Demostraciones interactivas de control fisico: integrar el script `generate_physdelta.py` en una interfaz que permita al usuario ajustar estados y parametros y generar el video resultante con un seed fijo para reproducibilidad.
- Reproduccion de experimentos academicos: seguir la guia de reproduccion y las mediciones registradas para validar los resultados reportados por los autores en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza documentacion de evaluacion (PhysDelta-Real parameter control, Physics-IQ, MORPHEUS video scoring y screening, calidad de video y plausibilidad fisica) y una seccion de mediciones registradas, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 6,7 GB en safetensors y el backbone Wan2.2-TI2V-5B tiene aproximadamente 5.000 millones de parametros, por lo que la inferencia en precision completa requiere del orden de 10-20 GB de VRAM sumando pesos y activaciones de difusion; es una estimacion, no un dato publicado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del backbone, cabria esperar GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) con cuantizacion, pero no hay confirmacion del autor.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion, que no se documenta.
- Opciones de despliegue: el flujo oficial es el script `scripts/generate_physdelta.py` del repositorio de codigo, con descarga de pesos via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponible. La configuracion por defecto usa 30 pasos de muestreo y CFG 1,2 para 49 fotogramas a 768 x 448.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnactPhys | backbone ~5B (Wan2.2-TI2V-5B) | 49 fotogramas a 768 x 448 por defecto | Estados fisicos via MLP de masas e inyeccion en bloques 10-17 | no disponible | Hugging Face, 8 checkpoints |
| Wan2.2-TI2V-5B (text-only) | ~5B | no disponible | Solo texto | licencia original de Wan | Hugging Face |
| Wan2.2-TI2V-5B + ControlNet | ~5B | no disponible | Mapa de control externo | licencia original de Wan | incluido como baseline |
| Phantom | no disponible | no disponible | no disponible | no disponible | incluido como baseline |

La comparativa se limita a los baselines publicados en el propio repositorio; no se dispone de datos de rendimiento ni de especificaciones detalladas de Phantom en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado solo en ingles y sobre un backbone concreto, hereda los sesgos del modelo base y del dataset PhysDelta, cuyo contenido no se detalla.
- Riesgo de alucinacion: como todo modelo de difusion de video, puede generar evoluciones visualmente plausibles pero fisicamente incorrectas; el propio proposito del modelo es reducir este fallo, pero no se reportan tasas de error en la informacion disponible.
- Limitaciones de contexto o idioma: solo ingles; la salida por defecto se limita a 49 fotogramas a 768 x 448, sin datos sobre resoluciones o duraciones mayores.
- Restricciones de licencia para uso comercial: la model card indica explicitamente que no se ha asignado una licencia especifica del proyecto y que los modelos base y componentes de terceros conservan sus licencias originales. Antes de un uso comercial hay que verificar la licencia de Wan2.2-TI2V-5B y de las implementaciones de terceros.
- Caveats para produccion: autores anonimos, 0 descargas y 0 likes en el momento de la ficha; se trata de un artefacto de investigacion con codigo y guia de reproduccion, no de un modelo con soporte de produccion. Requiere mantener `complete.json` junto a `trainable_model.safetensors` y descargar el backbone Wan2.2-TI2V-5B por separado. El repositorio incluye ocho checkpoints, por lo que hay que seleccionar el directorio correcto (`enactphys/` para la variante principal).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnactPhys/EnactPhys
- Sitio web del proyecto: https://enactphys.github.io/
- Codigo: https://github.com/EnactPhys/EnactPhys
- Dataset PhysDelta: https://huggingface.co/datasets/EnactPhys/PhysDelta
- Guia de reproduccion: https://github.com/EnactPhys/EnactPhys/blob/main/docs/reproduction.md
- Evaluacion de video (PhysDelta-Real parameter control): https://github.com/EnactPhys/EnactPhys/blob/main/docs/video_evaluation.md#single-command-real-pc-workflow
- Evaluacion Physics-IQ: https://github.com/EnactPhys/EnactPhys/blob/main/docs/physicsiq_video_reproduction.md
- Puntuacion MORPHEUS: https://github.com/EnactPhys/EnactPhys/blob/main/docs/morpheus_video_scoring.md
- Cribado MORPHEUS: https://github.com/EnactPhys/EnactPhys/blob/main/docs/morpheus_screening.md
- Calidad de video y plausibilidad fisica: https://github.com/EnactPhys/EnactPhys/blob/main/docs/video_evaluation.md
- Mediciones registradas: https://github.com/EnactPhys/EnactPhys/blob/main/docs/reproduction.md#recorded-measurements
- Datos de entrenamiento y preprocesado: https://github.com/EnactPhys/EnactPhys/blob/main/docs/training_data.md
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
