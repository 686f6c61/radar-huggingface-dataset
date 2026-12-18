# ChristianWang/qvgm-libero

## Resumen

Q-VGM LIBERO es un conjunto de checkpoints base publicados por el usuario ChristianWang para Q-VGM, un metodo de aprendizaje por refuerzo visual aplicado a tareas de manipulacion robotica en el benchmark LIBERO. El repositorio no contiene un modelo de lenguaje, sino los pesos de un modelo de vision-lenguaje-accion (VLA) basado en la arquitectura pi05 (pi-0.5), junto con un codificador de tokens de RL visual (RLT) y cuatro criticos Q entrenados de forma independiente para cada una de las suites de LIBERO: `libero_spatial`, `libero_object`, `libero_goal` y `libero_10`.

El paquete esta pensado para inicializar o reproducir experimentos de RL sobre politicas VLA preentrenadas, no para inferencia de proposito general. Su relevancia radica en que publica de forma abierta los artefactos intermedios (checkpoint SFT, codificador RLT y criticos Q) que normalmente no se liberan en trabajos de robotica, lo que facilita la comparacion y la reproduccion de resultados en LIBERO.

El repositorio ocupa 12,8 GB, tiene licencia MIT, 0 descargas y 2 likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026 y actualizado el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi05 (vision-lenguaje-accion) con codificador visual RLT y criticos Q |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints propietarios de pi05 (carpeta `pi05_libero_sft1500/`), `.npz` para el codificador RLT, `.pt` para los criticos Q |

## Arquitectura y entrenamiento

La model card describe un checkpoint base de ajuste supervisado (SFT) de pi05 entrenado sobre LIBERO con 1500 pasos o iteraciones (`pi05_libero_sft1500/`), que incluye pesos y estadisticas de normalizacion. Sobre esa politica se anaden dos componentes propios de Q-VGM: un codificador de tokens de RL visual (`rlt/rlt_4suite_s1500.npz`) entrenado conjuntamente sobre las cuatro suites, y cuatro criticos Q (`critic_libero_spatial.pt`, `critic_libero_object.pt`, `critic_libero_goal.pt`, `critic_libero_10.pt`) entrenados por separado para cada suite.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas mas alla de la combinacion de un VLA preentrenado con un codificador de representaciones visuales para RL y criticos Q por tarea. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Control robotico de manipulacion en entornos simulados LIBERO (tareas de alcance, objetos, metas y tareas largas de 10 pasos).
- Politica VLA que combina observaciones visuales e instrucciones en lenguaje para generar acciones.
- Codificador visual RLT para representaciones de estado utilizadas en aprendizaje por refuerzo.
- Criticos Q por suite para estimar valor de estado-accion en RL.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al tratarse de un modelo de robotica.

## Casos de uso

- Reproduccion de experimentos Q-VGM en LIBERO: cargar `pi05_libero_sft1500/` como politica inicial y los criticos Q correspondientes para replicar el pipeline de RL en cada suite.
- Investigacion en aprendizaje por refuerzo visual: usar `rlt/rlt_4suite_s1500.npz` como codificador de representaciones para entrenar nuevas politicas o criticos sobre LIBERO.
- Evaluacion comparativa de metodos VLA: servir como linea base SFT de pi05 frente a metodos de RL posteriores en las cuatro suites de LIBERO.
- Fine-tuning especifico por tarea: partir del checkpoint SFT y ajustar con los criticos Q de la suite concreta (`spatial`, `object`, `goal` o `10`) para tareas de manipulacion acotadas.
- Desarrollo de recompensas y criticos: reutilizar los criticos Q publicados como inicializacion para nuevos experimentos de RL con funciones de recompensa distintas.
- Docencia y formacion en robotica: estudiar la estructura de un pipeline VLA + RL visual con artefactos abiertos y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,8 GB en disco, lo que da una cota inferior del espacio necesario para cargar los checkpoints, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el unico procedimiento indicado es la descarga mediante `huggingface-cli download ChristianWang/qvgm-libero --local-dir ./assets`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-VGM LIBERO | no disponible | no disponible | no disponible | MIT | Hugging Face (ChristianWang/qvgm-libero) |
| pi05 base | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otros VLA para LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio contiene checkpoints de investigacion, no un modelo listo para produccion; no hay documentacion de inferencia ni de integracion.
- Los criticos Q estan entrenados por suite; usar un critico de una suite en otra tarea invalidaria las estimaciones de valor.
- No se especifican sesgos, tasas de alucinacion ni limitaciones de contexto o idioma porque el modelo no es de lenguaje.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales derivadas de las dependencias de pi05 o de los datos de LIBERO.
- El numero de descargas es 0 y el modelo es muy reciente (creado el 9 de diciembre de 2026), por lo que no existe validacion comunitaria ni resultados reproducidos publicamente.
- No se documentan requisitos de versiones de librerias, formato de observaciones ni protocolo de evaluacion, lo que puede dificultar la reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/ChristianWang/qvgm-libero
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
