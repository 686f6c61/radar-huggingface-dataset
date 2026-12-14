# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-round-joint27-50k` es una politica robotica de una sola tarea publicada por el usuario `learner1119` en Hugging Face. El nombre indica que se apoya en la familia GR00T N1.7 (el modelo fundacional de robotica humanoide de NVIDIA) y que ha sido especializada para una tarea industrial concreta del entorno POSCO v6: trasladar con el brazo y la mano izquierdos un "saggar" redondo (un recipiente metalurgico) hasta la bandeja izquierda. El sufijo describe el pipeline de datos y entrenamiento: variante GRP con banda gaussiana de trayectoria (sigma 0.15 rad, longitud de escala 1.0 s), 10 layouts reales retenidos, renderizado con domain randomization en Isaac Lab y 50.000 pasos de entrenamiento.

El modelo resuelve un problema de manipulacion robotica de precision en un contexto de fabricacion: convertir una politica generalista en un controlador especifico de tarea que ejecuta una secuencia pick-and-place con el brazo izquierdo sobre layouts fisicos predefinidos. La relevancia practica esta en que ejemplifica el flujo actual de especializacion de modelos fundacionales roboticos mediante datos sinteticos aumentados (Isaac Lab) y datos reales (MuJoCo v6), y en que se entrena en una sola GPU NVIDIA B200.

La informacion publicada es muy escasa: la model card solo describe los datos y el esquema de entrenamiento, sin especificar arquitectura de red, numero de parametros ni contexto. El repositorio ocupa 12,6 GB en formato safetensors, lo que sugiere pesos de un modelo de vision-lenguaje-accion de tamano medio, pero no se dispone de datos confirmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere politica vision-lenguaje-accion basada en GR00T N1.7, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Por el nombre y por el ecosistema GR00T se trata de una politica de robotica de tipo vision-lenguaje-accion, pero no se confirma el backbone, el numero de parametros ni el mecanismo de atencion. La informacion disponible se centra en el pipeline de datos y el procedimiento de entrenamiento.

El entrenamiento se realizo sobre el dataset MP_Isaac_DR_GRP v6: episodios de la variante MP v6 ejecutados con una banda gaussiana de trayectoria alrededor de la ruta planificada (sigma 0.15 rad, longitud de escala 1.0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando efectivamente ejecutado. Los layouts corresponden a `layout_real_v6.json` (sha256 961b7a1b...), con bandejas y el saggar recogido en el marco del brazo. Las imagenes se re-renderizaron en Isaac Lab con domain randomization, manteniendo estados y acciones identicos a los datos MuJoCo v6. Se incluyen los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl` real_episode) y se reservan 10 layouts reales por tarea como conjunto de evaluacion. Las camaras son la de cabeza y la de la muneca activa (render Isaac DR). El entrenamiento duro 50.000 pasos con checkpoint cada 10.000, en una unica NVIDIA B200, con semilla indicada en la model card.

## Capacidades

- Ejecucion de una politica de manipulacion de una sola tarea: pick-and-place de un saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Control de brazo y mano a partir de observaciones de dos camaras (cabeza y muneca activa) y del estado del robot.
- Generalizacion a los 10 layouts reales retenidos por tarea, segun el diseno del experimento.
- Robustez ante variaciones visuales gracias al domain randomization aplicado en el re-renderizado con Isaac Lab.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento; es una politica motora especializada, no un asistente conversacional.

## Casos de uso

- Automatizacion de pick-and-place industrial: el modelo ejecuta el traslado del saggar redondo a la bandeja izquierda en los layouts POSCO v6, adecuado para ciclos repetitivos en linea de fabricacion.
- Sustitucion de secuencias programadas por demostracion: al haberse entrenado con comandos ejecutados y bandas de trayectoria, puede desplegarse donde una secuencia fija de movimiento resulte fragil ante pequenas variaciones de posicion.
- Evaluacion de pipelines de datos sinteticos: sirve como referencia para medir cuanto del rendimiento en layouts reales se transfiere desde el re-renderizado Isaac DR con estados y acciones de MuJoCo.
- Base para fine-tuning de tareas cercanas: al partir de GR00T N1.7, puede reutilizarse como inicializacion para otras tareas de manipulacion con el mismo esquema de estado/accion.
- Pruebas de robustez visual en laboratorio: el domain randomization permite estudiar la sensibilidad a cambios de iluminacion, textura y camara antes de un despliegue real.
- Benchmark interno de especializacion: con 10 layouts retenidos por tarea, es util para comparar variantes de datos (MP frente a GRP) y de aumentacion de trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,6 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en precision original; con cuantizacion a 8 o 4 bits el requisito se reduciria, pero no se documentan variantes.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se desconoce la GPU minima. Por el tamano de pesos, una GPU de 24 GB (RTX 4090) podria ser suficiente en precision original, sin confirmacion del autor.
- Cabe en GPU de consumo: probablemente si en RTX 4090 o superiores por capacidad de memoria, aunque no esta verificado ni se indica latencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser una politica robotica, el despliegue habitual seria un runtime de robotica compatible con el esquema de estado/accion de GR00T, sin confirmar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-round-joint27-50k | no disponible | no disponible | Politica de una tarea (saggar redondo, brazo izquierdo) | no disponible | Hugging Face, 0 descargas |
| GR00T N1.7 (modelo base de NVIDIA) | no disponible en la informacion | no disponible | Politica fundacional humanoide generalista | no disponible en la informacion | Referencia por nombre, sin datos verificados aqui |
| Otras variantes POSCO v6 del mismo autor | no disponible | no disponible | Variantes de datos (MP, GRP) y layouts | no disponible | No disponibles en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la comparacion se limita a la categoria y al origen.

## Limitaciones y advertencias

- Es una politica de una sola tarea: no generaliza a otras tareas, objetos ni brazos sin reentrenamiento.
- El rendimiento solo esta validado, segun la model card, sobre los layouts POSCO v6 y 10 layouts reales retenidos por tarea; fuera de ese dominio no hay garantias.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion; al ser un modelo motor, el riesgo principal es la ejecucion de acciones incorrectas en el robot.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- No se especifican requisitos de seguridad para operar con un robot real; debe validarse en entorno simulado y con limites de par y velocidad antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la redaccion habitual de fichas, lo que conviene verificar.
- El nombre del modelo incluye referencias a configuraciones concretas (joint27, round, 50k) que no se detallan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-round-joint27-50k
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
