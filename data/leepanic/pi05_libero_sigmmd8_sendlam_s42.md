# leepanic/pi05_libero_sigmmd8_sendlam_s42

## Resumen

pi05_libero_sigmmd8_sendlam_s42 es un conjunto de checkpoints agregados de un entrenamiento federado del modelo de robotica pi0.5 (familia openpi, implementacion en JAX) sobre el benchmark LIBERO. Lo publica el usuario leepanic en Hugging Face y se enmarca en una linea de investigacion sobre aprendizaje federado con correccion de deriva entre clientes. El modelo resuelve el problema de entrenar politicas visuomotoras de manipulacion robotica en escenarios donde los datos estan distribuidos entre varios clientes y no se pueden centralizar.

El repositorio contiene diez checkpoints del servidor (rondas 10 a 100) obtenidos con un fine-tune completo desde pi05_base, ocho clientes, 100 rondas de 250 pasos y un lote de 32 muestras propias mas 16 ventanas del "banco" compartido. La variante corresponde al brazo "method B sender lambda" del articulo de referencia, gemelo del brazo "Ours" del paper, donde el coeficiente de la perdida del banco de cada fragmento liberado es el lambda del cliente que lo publico (media 0,691).

Es relevante para investigadores en robotica y aprendizaje federado que quieran reproducir o comparar el efecto de la ponderacion por emisor en la agregacion de modelos de politica. No es un modelo de lenguaje general: es una politica de accion para tareas de manipulacion del benchmark LIBERO, con licencia MIT y un tamano de repositorio de 134,1 GB por la acumulacion de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi, backend JAX); politica visuomotora con experto de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas declaradas) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.pt` (tensores entrenables) cargables con decent-vla, backend openpi |

## Arquitectura y entrenamiento

El modelo parte de pi05_base y se somete a un fine-tune completo dentro de un esquema federado con ocho clientes. Cada ronda consta de 250 pasos con lote de 32 muestras propias del cliente mas 16 ventanas del banco compartido, y el gradiente del banco se aplica unicamente sobre el experto de accion. Se ejecutaron 100 rondas; el servidor guardo un checkpoint cada cinco rondas y el repositorio incluye uno de cada diez (rondas 10 a 100, diez ficheros).

La innovacion metodologica es la variante "sender lambda": el coeficiente de la perdida del banco para cada fragmento liberado se fija al lambda del cliente emisor (`fl.accord.cotrain.weight: 1.0` mas `sender_weights`, con media 0,691), en lugar de una ponderacion uniforme. El repositorio tambien incluye ficheros `accord_cotrain_c*.jsonl` con estadisticas por cliente y ronda del banco, y directorios `eval_r50/` y `eval_r100/` con evaluaciones de las ocho tareas LIBERO entrenadas (50 episodios por tarea, semilla 42, replan 5).

## Capacidades

- Generacion de acciones de manipulacion robotica para las ocho tareas del benchmark LIBERO.
- Control visuomotor a partir de observaciones (politica de imitacion entrenada con datos de demostracion).
- Replanificacion cada 5 pasos en la evaluacion, lo que permite ejecutar secuencias de accion con correccion periodica.
- Entrenamiento federado reproducible mediante el backend openpi de decent-vla.
- Sin soporte declarado de tool calling, agentes conversacionales, vision general, audio ni capacidades multilingues.
- Sin modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de aprendizaje federado: cargar los checkpoints de cada ronda con decent-vla y comparar la curva de rendimiento frente al brazo "Ours" del paper para validar la variante sender lambda.
- Investigacion sobre ponderacion por emisor: usar los ficheros `accord_cotrain_c*.jsonl` para analizar como evoluciona el banco compartido y el efecto del lambda de cada cliente en la agregacion.
- Baseline para nuevas tecnicas de agregacion federada: los diez checkpoints intermedios permiten estudiar la estabilidad del entrenamiento ronda a ronda sin repetir el coste computacional.
- Evaluacion estandarizada en LIBERO: emplear los directorios `eval_r50/` y `eval_r100/` como referencia de exito por tarea con semilla 42 y replan 5.
- Transferencia a un simulador o banco de pruebas propio: partir del checkpoint de la ronda 100 como inicializacion para un fine-tune posterior en tareas de manipulacion relacionadas.
- Docencia y divulgacion: ilustrar un pipeline completo de aprendizaje federado en robotica, desde el fine-tune hasta la evaluacion por tareas, con artefactos publicos y licencia permisiva.

## Benchmarks y rendimiento

La model card indica la existencia de evaluaciones en `eval_r50/` y `eval_r100/` (ocho tareas LIBERO, 50 episodios por tarea, semilla 42, replan 5), pero no se incluyen las cifras de tasa de exito en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de pi0.5, que no se especifica en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento federado con fine-tune completo y lotes de 48 muestras sugiere requisitos de memoria elevados.
- Despliegue: decent-vla con backend openpi (JAX), usando el `config.json` de la ejecucion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 134,1 GB, por lo que conviene descargar solo los checkpoints necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_sigmmd8_sendlam_s42 | no disponible | no disponible | evaluacion en LIBERO sin cifras publicadas | MIT | Hugging Face (21 descargas) |
| Brazo "Ours" del paper (openpi_pi05_libero_fl_sigmmd8_accord_cotrain_w1_expert_local) | no disponible | no disponible | referencia del articulo, sin cifras en la informacion | no disponible | no disponible |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de robotica especializado: no es utilizable para generacion de texto, codigo ni tareas generales de lenguaje.
- Rendimiento acotado a las ocho tareas LIBERO entrenadas; la generalizacion a otros entornos o morfologias no esta documentada.
- Sin cifras de benchmark publicadas en la informacion, lo que impide verificar la calidad de los checkpoints.
- Los checkpoints contienen solo los tensores entrenables y requieren decent-vla con el `config.json` de la ejecucion; no son cargables directamente en frameworks estandar.
- Riesgo de sobreajuste al banco compartido y a la configuracion federada concreta (ocho clientes, semilla 42); los resultados pueden no replicarse con otra particion de datos.
- Licencia MIT permite uso comercial, pero el modelo base pi05_base y sus dependencias pueden tener condiciones propias que deben revisarse.
- Repositorio de 134,1 GB: coste de almacenamiento y descarga significativo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje natural de forma general.

## Enlaces

- Hugging Face: https://huggingface.co/leepanic/pi05_libero_sigmmd8_sendlam_s42
- Codigo de decent-vla: https://github.com/kevinDuan1/decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`)
- Paper de referencia: no disponible en la informacion proporcionada
- Demo: no disponible
