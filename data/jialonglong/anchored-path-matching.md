# JIAlonglong/Anchored-Path-Matching

## Resumen

Anchored Path Matching (APM) es un conjunto de pesos para un modelo de mundo-acción (world-action model) orientado a manipulacion bimanual robotica, desarrollado por JIAlonglong. El repositorio no contiene un modelo de lenguaje ni un modelo generativo de texto, sino los pesos de inferencia del estudiante destilado descritos en el articulo *Distilling World Action Models for Efficient Bimanual Manipulation via Anchored Path Matching*. El objetivo tecnico es destilar un profesor congelado (LingBot-VA, no redistribuido) en un estudiante capaz de operar en tan solo 1, 2 o 4 pasos de integracion, reduciendo el coste computacional de la generacion de trayectorias de accion.

La innovacion central es el emparejamiento de los campos de direccion instantanea entre profesor y estudiante en el mismo estado alcanzado por el estudiante y en el mismo instante temporal, combinado con un ancla de punto final reiniciado y una proyeccion de gradiente con prioridad de ancla. El repositorio se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamano total de 27,1 GB.

El estado de publicacion es explicitamente incompleto: el autor marca el repositorio como "uploading / incomplete" y deja fuera de la distribucion los pesos online, estados de optimizador y scheduler, datasets, assets de simulador y el profesor LingBot-VA. Esto condiciona su uso: es material de investigacion reproducible, no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mundo-accion para manipulacion bimanual; detalles del backbone no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por texto; idiomas no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Pipeline declarado | robotics |
| Etiquetas | robotics, world-action-model, model-distillation, anchored-path-matching |
| Tamano del repositorio | 27,1 GB |
| Presupuestos de pasos soportados (estudiante) | 1, 2 y 4 |
| Dropout de condicion de texto | 0,1 |
| CFG profesor (video / accion) | 5 / 1 |
| CFG despliegue (video / accion) | 5 / 1 |
| Modo de guiado | compuesto en inferencia |
| Profesor | LingBot-VA (no redistribuido) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone (tipo de transformer, atencion, resolucion de video o dimensionalidad de las acciones). Lo que si se describe es el procedimiento de destilacion: un profesor congelado y un estudiante se comparan mediante el emparejamiento de sus campos de direccion instantanea en el mismo estado alcanzado por el estudiante (estado detach) y en el mismo tiempo. A esto se anaden un ancla de punto final con reinicio y una proyeccion de gradiente con prioridad de ancla, que en conjunto definen el metodo APM.

El repositorio organiza los artefactos en una jerarquia de etapas y variantes auditadas: `shared` (Stage I compartido), `continued` (base Stage I mas variante), `original-no-field` (base Stage II sin campo), `original-field-projected` (base Stage II mas adaptador de matching), `restart-no-field` (base Stage II mas adaptador) y `apm` (base Stage II mas adaptador). Una septima variante, `restart-field-no-projection`, no se publica por no existir un checkpoint EMA inmutable que satisfaga el predicado formal de campo instantaneo, solo Clean y topologia enrutada; el autor la clasifica como auxiliar y no la reetiqueta como checkpoint del articulo.

Cada variante publicada se materializo con su base declarada y se verifico contra el EMA fuente inmutable mediante un digest logico sobre nombres de tensor, dtypes, formas y bytes crudos. El repositorio incluye `manifest.json`, `audit.json`, `checksums.sha256` y el directorio `verification/` para reproducir esa auditoria. La materializacion se realiza con `tools/materialize.py`, que combina una base y un artefacto de variante.

## Capacidades

- Generacion de trayectorias de accion para manipulacion bimanual robotica, condicionada por texto.
- Destilacion de un profesor de mundo-accion en un estudiante con presupuestos reducidos de pasos (1, 2 y 4).
- Guiado compuesto en inferencia con escalas CFG fijas de 5 para video y 1 para accion.
- Soporte de dropout de condicion de texto (0,1) para entrenamiento e inferencia condicional.
- Verificacion criptografica de pesos mediante checksums y digest logico por tensor.
- No se declaran capacidades de tool calling, agentes, vision general, audio ni razonamiento multi-paso en lenguaje natural.

## Casos de uso

- Investigacion en destilacion de modelos de mundo-accion: el repositorio permite reproducir las variantes auditadas del articulo y comparar el efecto del ancla de punto final y la proyeccion de gradiente con prioridad de ancla.
- Manipulacion bimanual en simulacion: los pesos del estudiante con 1, 2 o 4 pasos permiten evaluar el compromiso entre fidelidad de trayectoria y coste de inferencia en entornos simulados, siempre que se aporten los assets del simulador, que no se redistribuyen.
- Despliegue de bajo presupuesto computacional: al reducir la integracion a 1-4 pasos, el estudiante es adecuado para escenarios con latencia estricta donde el profesor completo no cabe en el presupuesto de control.
- Estudio de metodos de matching de campos de direccion: la variante `apm` frente a `original-no-field` y `restart-no-field` sirve como ablacion controlada para medir la contribucion de cada componente.
- Auditoria de artefactos de investigacion: el uso de `manifest.json`, `audit.json` y `checksums.sha256` permite validar la integridad de los pesos antes de integrarlos en un pipeline experimental.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, los pesos pueden adaptarse a nuevas tareas de manipulacion, aunque el autor no distribuye el estado de entrenamiento necesario para reanudar el proceso original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 27,1 GB en safetensors, lo que da una cota inferior aproximada de memoria para cargar los pesos en precision nativa; el pico real depende del backbone y de la resolucion de video, no documentados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; con 27,1 GB de pesos, la carga completa no cabe en GPUs de 24 GB sin cuantizacion o sharding, pero no se documentan opciones de cuantizacion.
- Opciones de despliegue: el autor indica materializacion con `tools/materialize.py` y el codigo del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; el unico dato de coste es el numero de pasos de integracion del estudiante (1, 2 o 4).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con parametros, contexto o resultados de benchmarks verificables.

## Limitaciones y advertencias

- El repositorio esta marcado como "uploading / incomplete"; no debe tratarse como un artefacto estable ni listo para produccion.
- La variante `restart-field-no-projection` no se publica por no existir un checkpoint EMA que cumpla el predicado formal; no debe sustituirse por el checkpoint auxiliar Clean/Random.
- No se redistribuyen los pesos online, estados de optimizador y scheduler, estado de recuperacion del entrenador, datasets, assets de simulador ni el profesor LingBot-VA, lo que impide reproducir el entrenamiento completo solo con este repositorio.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma; al ser un modelo de accion robotica, el riesgo relevante es de seguridad fisica en el entorno de despliegue, no de generacion de texto.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el backbone y los datos de entrenamiento limita la evaluacion de riesgos para produccion.
- El dropout de condicion de texto (0,1) no es una escala de guiado; confundirlos altera el comportamiento de inferencia.
- No hay informacion sobre cuantizacion, por lo que el despliegue en hardware limitado requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JIAlonglong/Anchored-Path-Matching
- Articulo: https://huggingface.co/papers/2611.22592
- Pagina del proyecto: https://jialonglong.github.io/Anchored-Path-Matching/
- Codigo: https://github.com/JIAlonglong/Anchored-Path-Matching
