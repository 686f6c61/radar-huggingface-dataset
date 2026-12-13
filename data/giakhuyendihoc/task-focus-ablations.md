# giakhuyendihoc/task-focus-ablations

## Resumen

Task-focus-ablations es una coleccion de checkpoints de ablacion del modelo vision-lenguaje-accion pi0.5 (implementacion openpi en PyTorch), afinado sobre el benchmark de manipulacion robotica LIBERO con una tecnica denominada TaskFocus. Esta tecnica anade tokens de prefijo aprendidos que se supervisan para predecir la posicion del gripper, del objeto manipulado y del objetivo (en el instante actual y 10 fotogramas hacia delante), ademas de relaciones gripper-objeto, contacto y fase de la tarea. El modelo lo publica el usuario giakhuyendihoc como material de investigacion reproducible, no como un modelo listo para produccion.

El proposito es medir el efecto de distintas variantes de supervision auxiliar sobre el rendimiento del policy pi0.5 en tareas de manipulacion con instrucciones en lenguaje natural. Cada carpeta del repositorio corresponde a una configuracion y semilla concretas, con pesos en safetensors, metadatos y estadisticas de normalizacion. El repositorio ocupa 579,3 GB, lo que refleja que contiene varios checkpoints completos de un modelo de gran tamano.

Es relevante ahora porque cuantifica, con numeros concretos, cuanto aporta la supervision espacial explicita en un VLA: las variantes con TaskFocus superan al fine-tune plano de pi0.5 en LIBERO-10 (hasta 88,0 frente a 82,4), en el layout de LIBERO-Plus (hasta 79,3 frente a 72,7) y en robustez ante instrucciones intercambiadas (hasta 54,4 frente a 31,8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) pi0.5, implementacion openpi en PyTorch, con tokens de prefijo TaskFocus supervisados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadata.pt y assets/ de estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 en su implementacion openpi para PyTorch, un policy vision-lenguaje-accion que recibe observaciones visuales (camaras de muneca incluidas) e instrucciones en lenguaje natural y produce acciones de robot. Sobre esa base, TaskFocus introduce tokens de prefijo aprendidos cuya representacion se supervisa para predecir la ubicacion del gripper, del objeto y del objetivo, tanto en el instante actual como 10 fotogramas hacia delante, ademas de relaciones gripper-objeto, regiones de contacto y fase de la tarea. El gradiente de la perdida de foco hacia el backbone se escala por 0,1.

El entrenamiento se realizo sobre las 40 tareas de LIBERO con 8 demostraciones por tarea, 30.000 pasos, tamano de lote 16 y scheduler coseno con tasa de aprendizaje de 5e-5 a 5e-6. Las etiquetas de las variantes completas provienen de un profesor basado en SAM2 y eventos del gripper, incluidas mascaras de la camara de muneca. Cada checkpoint se identifica por configuracion (`pi05_libero_tf_*` en el fork de openpi con TaskFocus) y semilla (42 o 43), y se acompana de metadatos y estadisticas de normalizacion.

## Capacidades

- Control robotico de manipulacion a partir de instrucciones en lenguaje natural, con observaciones visuales multimodales (camaras externas y de muneca).
- Prediccion de acciones de gripper y brazo en tareas de LIBERO (40 tareas de manipulacion).
- Razonamiento espacial auxiliar mediante tokens de foco: localizacion de gripper, objeto y objetivo, relaciones gripper-objeto, contacto y fase de la tarea.
- Prediccion anticipada a 10 fotogramas de la posicion de gripper, objeto y objetivo.
- Generalizacion a variaciones de layout (evaluada en LIBERO-Plus, 150 tareas).
- Robustez ante instrucciones intercambiadas (swapped-instruction), evaluada como metrica de seguimiento de instrucciones.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode.

## Casos de uso

- Investigacion en aprendizaje por imitacion con pocas demostraciones: usar los checkpoints para reproducir el efecto de la supervision espacial con solo 8 demostraciones por tarea, comparando variantes y semillas.
- Ablacion de disenos de supervision auxiliar: emplear las cinco configuraciones publicadas para aislar la contribucion de la supervision de objeto, gripper, contacto o mascaras de muneca.
- Evaluacion de robustez ante cambios de layout: desplegar los checkpoints en el conjunto LIBERO-Plus para medir la degradacion al alterar la disposicion de escenas.
- Estudio de seguimiento de instrucciones: utilizar la metrica de instrucciones intercambiadas para analizar si el policy ejecuta la tarea solicitada o la asociada al objeto visible.
- Desarrollo de policies con representaciones espaciales interpretables: inspeccionar los tokens de foco para analizar que informacion espacial codifica el backbone.
- Base para fine-tuning en nuevos dominios roboticos: partir de una variante con buen equilibrio entre LIBERO-10 y LIBERO-Plus (por ejemplo, `pi05_libero_tf_gs01_l1w_low`) y reentrenar con datos propios.
- Referencia para pipelines de evaluacion en simulacion: integrar los checkpoints en el fork de openpi con TaskFocus para pruebas automatizadas de manipulacion.

## Benchmarks y rendimiento

Resultados publicados en la model card. LIBERO-10 con 50 ensayos; LIBERO-Plus layout con 150 tareas; exito con instrucciones intercambiadas como porcentaje.

| Configuracion | Variante | Semilla | LIBERO-10 | LIBERO-Plus layout | Instrucciones intercambiadas |
|---|---|---|---|---|---|
| `pi05_libero_tf_focus_obj_low` | supervision de objeto y objetivo | 43 | 86,4 | 77,3 | 48,0 |
| `pi05_libero_tf_focus_objgrip_low` | objeto, objetivo y gripper | 43 | 85,6 | 75,3 | 38,8 |
| `pi05_libero_tf_focus_gs01_nowrist_low` | supervision completa sin etiquetas de objeto en camara de muneca | 42 | 83,4 | 73,3 | no disponible |
| `pi05_libero_tf_focus_gs01_contact_low` | supervision completa con cabeza de region de contacto | 42 | 86,2 | 76,0 | 54,4 |
| `pi05_libero_tf_focus_gs01_l1w_low` | supervision completa con etiquetas del profesor (SAM2 y eventos del gripper), incluidas mascaras de muneca | 42 | 88,0 | 79,3 | 46,8 |
| Referencia: fine-tune plano de pi0.5 (no incluido en el repo) | sin TaskFocus | no disponible | 82,4 | 72,7 | 31,8 |
| Referencia: TaskFocus completo (media de 2 semillas) | supervision completa | no disponible | 87,0 | 79,3 | 46,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 579,3 GB con varios checkpoints completos, lo que sugiere pesos de gran tamano por checkpoint; no se publican cifras de memoria ni de cuantizacion.
- GPU recomendadas: no disponible. Por el perfil de un VLA de gran tamano, se espera necesidad de GPU de centro de datos (A100, H100) para inferencia sin cuantizar, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ninguna cuantizacion que permita ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el autor remite al fork de openpi con TaskFocus (configuraciones `pi05_libero_tf_*`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un policy de robot de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | LIBERO-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Task-focus-ablations (esta ficha) | VLA pi0.5 con TaskFocus | no disponible | no disponible | 83,4-88,0 | Apache 2.0 | Hugging Face |
| pi0.5 fine-tune plano (referencia del autor) | VLA pi0.5 sin TaskFocus | no disponible | no disponible | 82,4 | no disponible | no disponible en este repo |
| pi0.5 base (openpi) | VLA | no disponible | no disponible | no disponible | no disponible | openpi |
| Otros VLA de manipulacion (por ejemplo, OpenVLA, RT-2) | VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de comparacion con OpenVLA, RT-2 u otros VLA no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Son checkpoints de investigacion y ablacion, proporcionados tal cual; no estan pensados para produccion ni para uso directo en robots reales sin validacion adicional.
- Entrenados solo sobre LIBERO (40 tareas) con 8 demostraciones por tarea; la generalizacion fuera de ese dominio no esta evaluada.
- Las instrucciones de LIBERO estan en ingles; no se documenta soporte multilingue.
- El rendimiento con instrucciones intercambiadas es bajo en todas las variantes (38,8-54,4), lo que indica riesgo de ejecutar la tarea asociada al objeto visible en lugar de la solicitada.
- Variabilidad entre semillas y configuraciones: diferencias de varios puntos en LIBERO-10 y LIBERO-Plus segun la variante, por lo que conviene evaluar varias semillas.
- No se publican datos de sesgos, alucinacion en el sentido de generacion de texto, ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El gran tamano del repositorio (579,3 GB) dificulta su descarga y almacenamiento; no se ofrecen versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giakhuyendihoc/task-focus-ablations
- Repositorio openpi (implementacion base de pi0.5): no disponible en la informacion proporcionada
- Fork de openpi con TaskFocus (configuraciones `pi05_libero_tf_*`): no disponible en la informacion proporcionada
- Benchmark LIBERO: no disponible en la informacion proporcionada
- Benchmark LIBERO-Plus: no disponible en la informacion proporcionada
- Paper o blog de pi0.5: no disponible en la informacion proporcionada
- Paper de SAM2 (profesor de etiquetas): no disponible en la informacion proporcionada
