# Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full

## Resumen

DexJoCo-X_XL-VLA_space_combined_right_full es un espacio (space) de latentes de mano perteneciente a la familia DexJoCo-X, una linea de modelos de vision-lenguaje-accion (VLA) orientada a manipulacion diestra con un unico policy entrenado para tareas de un solo brazo y bimanuales. Lo publica la organizacion Dexverse-CSI en Hugging Face con el pipeline `robotics` y las etiquetas `robotics`, `dexterous-manipulation` y `cross-embodiment`.

El artefacto concreto corresponde a la mano derecha del policy combinado: codifica la configuracion de la mano en un espacio latente de 32 dimensiones (denominado XL-VLA hand latent) entrenado sobre 42 celdas de entrenamiento, sin celdas retenidas (held-out) para validacion. El error de codificacion-decodificacion reportado es de 0,52 grados de media y 1,17 grados en el peor caso sobre las celdas de entrenamiento.

Su relevancia radica en el enfoque de representacion latente compartida entre morfologias (cross-embodiment) para manipulacion diestra: en lugar de predecir articulaciones de forma directa, el policy opera en un espacio latente de 32 dimensiones que se decodifica a la cinematica de la mano. El repositorio tiene un tamano de 0,0 GB y 0 descargas en el momento de la consulta, por lo que se trata de un artefacto recien publicado (creado el 24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con espacio latente de mano XL-VLA de 32 dimensiones; backbone no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio indica 0,0 GB; contiene `settings.json` y la descripcion del space) |
| Mano | derecha (right hand) |
| Benchmark | DexJoCo-X (un policy para tareas de un brazo y bimanuales) |
| Celdas de entrenamiento | 42 |
| Celdas held-out | ninguna |
| Error encode-decode (media) | 0,52 grados |
| Error encode-decode (peor caso) | 1,17 grados |

## Arquitectura y entrenamiento

La informacion disponible describe un space de latentes para la mano derecha dentro de un policy VLA combinado. El policy se entrena sobre demostraciones de tareas de un solo brazo y bimanuales, usando demostraciones de mano derecha, y mapea la observacion a un latente de mano de 32 dimensiones (XL-VLA hand latent). Ese latente se decodifica a la configuracion articular de la mano con un error de reconstruccion de 0,52 grados de media y 1,17 grados en el peor caso sobre las 42 celdas de entrenamiento.

No se detalla en la informacion proporcionada el backbone visual-lenguaje, el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se especifica si el space contiene pesos del policy o unicamente los parametros del codificador/decodificador latente; el campo "space" y la referencia a `settings.json` sugieren que el repositorio almacena la configuracion y los artefactos del espacio latente mas que un checkpoint completo de pesos.

Un detalle metodologico relevante es que no existen celdas held-out: todas las celdas (42) se usaron para entrenamiento, por lo que las metricas de encode-decode reportadas son de ajuste en entrenamiento y no miden generalizacion a configuraciones no vistas.

## Capacidades

- Control de manipulacion diestra para la mano derecha mediante un latente de 32 dimensiones decodificable a cinematica articular.
- Soporte de tareas de un solo brazo y bimanuales con un unico policy combinado (segun la model card).
- Enfoque cross-embodiment: representacion latente pensada para compartirse entre morfologias de mano.
- Integracion con el space complementario de mano izquierda (`DexJoCo-X_XL-VLA_space_combined_left_full`) para ejecucion bimanual.
- Evaluacion dentro del benchmark DexJoCo-X.
- Generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes multi-paso y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual en simulacion: combinando este space con el de mano izquierda se obtiene la configuracion completa de ambas manos para tareas que requieren coordinacion, como sujetar y ensamblar piezas.
- Politica unica para tareas de un brazo y bimanuales: el policy combinado evita mantener modelos separados por configuracion de brazo, lo que simplifica el despliegue en bancos de trabajo roboticos con distintas configuraciones.
- Transferencia entre morfologias (cross-embodiment): al operar en un latente de 32 dimensiones en lugar de articulaciones especificas, el mismo space puede reutilizarse con manos de distinta cinematica siempre que exista un decodificador adecuado.
- Evaluacion reproducible en DexJoCo-X: el artefacto sirve como referencia para comparar policies en el benchmark DexJoCo-X con las metricas de error de encode-decode reportadas (0,52 grados de media).
- Generacion de trayectorias articulares para planificacion: el decodificador del latente produce configuraciones de mano con error subgrado (peor caso 1,17 grados), adecuado para planificacion de agarre en simulacion.
- Investigacion en representaciones latentes de mano: las 42 celdas de entrenamiento y el error de reconstruccion documentado permiten estudiar el compromiso entre dimension del latente (32-D) y fidelidad cinematica.
- Reentrenamiento o ajuste fino del decodificador: al publicarse `settings.json` con los ajustes de entrenamiento, el space puede reproducirse o adaptarse a otra mano diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el error de encode-decode del space latente sobre las celdas de entrenamiento:

| Metrica | Valor | Ambito |
|---|---|---|
| Error encode-decode (media) | 0,52 grados | 42 celdas de entrenamiento |
| Error encode-decode (peor caso) | 1,17 grados | 42 celdas de entrenamiento |
| Celdas held-out | ninguna | no hay evaluacion de generalizacion |

No hay datos de MMLU, HumanEval, GSM8K ni de tasas de exito en tareas de manipulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se especifica el tamano del backbone del policy.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el pipeline declarado es `robotics`, lo que sugiere ejecucion en un entorno de simulacion robotica antes que en un servidor de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Mano | Latente | Celdas de entrenamiento | Error encode-decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_combined_right_full | derecha | 32-D (XL-VLA) | 42 (sin held-out) | 0,52 grados media / 1,17 peor caso | no disponible | Hugging Face, 0 descargas |
| DexJoCo-X_XL-VLA_space_combined_left_full | izquierda | 32-D (XL-VLA) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (spaces latentes de mano para VLA) en la informacion proporcionada.

## Limitaciones y advertencias

- El space solo es valido para la mano derecha; la mano izquierda requiere el space `DexJoCo-X_XL-VLA_space_combined_left_full`.
- No existen celdas held-out: las metricas de 0,52 y 1,17 grados son de entrenamiento y no garantizan generalizacion a configuraciones de mano no vistas.
- No se especifica la licencia, por lo que no puede asumirse uso comercial permitido.
- El repositorio pesa 0,0 GB y no se detalla el formato de pesos ni si contiene un checkpoint ejecutable; puede requerir el codigo y los ajustes de `settings.json` para su uso.
- No hay informacion sobre sesgos, idiomas, riesgo de alucinacion ni sobre el backbone que genera las representaciones de vision y lenguaje.
- Al tratarse de un artefacto con 0 descargas y 0 likes, no existe evidencia de uso en produccion ni validacion por terceros.
- El error de 1,17 grados en el peor caso se mide en angulos articulares; su impacto real en tasa de exito de agarre no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full
- Space de mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
