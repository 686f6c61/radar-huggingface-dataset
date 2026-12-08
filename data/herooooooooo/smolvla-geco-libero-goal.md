# herooooooooo/smolvla-geco-libero-goal

## Resumen

SmolVLA + GeCO on LIBERO-Goal es un checkpoint de politica vision-language-action (VLA) para robótica de manipulacion, publicado por el usuario herooooooooo como reproduccion publica del metodo GeCO (Generative Control as Optimization, arXiv 2603.17834) sobre el modelo base lerobot/smolvla_base. El modelo parte de SmolVLA, un VLA de 450 millones de parametros compuesto por un backbone vision-language SmolVLM2 congelado y un experto de acciones de 100 millones de parametros entrenado con flow matching, y lo reentrena sobre las 428 demostraciones del conjunto LIBERO-Goal.

La innovacion principal no es la politica en si, sino el objetivo de entrenamiento: en lugar del flow matching estandar, se entrena al experto de acciones con el flow matching incondicional en tiempo de GeCO, de forma que las acciones expertas son ceros del campo vectorial aprendido. Esto permite obtener, de forma gratuita en cada llamada de planificacion, la norma del campo en el punto de parada de la optimizacion, que actua como puntuacion de novedad y, por tanto, como alarma de fuera de distribucion (OOD) sin red auxiliar, ensemble ni muestreo repetido.

El checkpoint es relevante porque demuestra que un VLA pequeno (450 M de parametros) puede alcanzar un 97 % de exito en LIBERO-Goal y, a la vez, reportar cuando la escena es desconocida (AUROC 0,917 en LIBERO-Spatial), una capacidad critica para despliegues roboticos reales donde la seguridad depende de detectar situaciones no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone SmolVLM2 (congelado) + experto de acciones flow matching (100 M, entrenado) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SmolVLA: un backbone vision-language SmolVLM2 congelado que procesa las observaciones visuales y el estado del robot, y un experto de acciones de 100 M de parametros que genera chunks de 50 acciones mediante flow matching. En este checkpoint, el experto se entrena con el objetivo GeCO en lugar del flow matching estandar: recibe un chunk ruidoso x = gamma * a + (1 - gamma) * epsilon con un tiempo fijo t = 0, y se le entrena para que las acciones expertas sean ceros de su campo vectorial. Las 25 dimensiones de accion de relleno se mantienen a cero tanto en entrenamiento como en inferencia para evitar que el padding filtre el nivel de ruido.

El entrenamiento se realizo durante 10.000 pasos con batch de 16 (aproximadamente 3 epocas de LIBERO-Goal), semilla 1000, optimizador AdamW con tasa de aprendizaje 1e-4 y los valores por defecto de SmolVLA en LeRobot, en una unica RTX 4090 de 16 GB. La normalizacion de estado y accion usa exclusivamente las estadisticas de las 428 episodios de entrenamiento de LIBERO-Goal, evitando la fuga de la suite OOD (LIBERO-Spatial) que ocurre con la normalizacion por defecto de LeRobot. En inferencia se aplican 10 pasos de optimizacion a <- a - eta_k * f(a) con los tamanos de paso del paper (0,25 decayendo geometricamente hasta 0,02), ejecutando 10 de las 50 acciones predichas por llamada. La puntuacion OOD es la norma del campo sobre las 7 dimensiones reales de accion del chunk completo, calculada una vez por llamada de planificacion.

## Capacidades

- Generacion de chunks de accion para control robotico de manipulacion (50 acciones predichas, 10 ejecutadas por llamada).
- Percepcion visual mediante el backbone SmolVLM2 (procesa imagenes de camara del entorno).
- Deteccion de fuera de distribucion (OOD) integrada: cada llamada de planificacion devuelve una puntuacion de novedad sin coste adicional.
- Razonamiento multi-paso implicito a traves de la optimizacion iterativa del campo de acciones (10 pasos de refinamiento).
- Ejecucion de tareas de LIBERO-Goal (manipulacion con objetivos especificos) con un 97 % de exito en evaluacion cerrada.
- No soporta tool calling, function calling ni capacidades de texto general; es un modelo de accion, no un asistente conversacional.
- Capacidades multilingues: no aplicables (no procesa lenguaje natural como salida).

## Casos de uso

- Deteccion de escenas desconocidas en produccion robotica: la norma del campo actua como alarma OOD; con un umbral de 4,40 se conservan el 90 % de las llamadas en distribucion, permitiendo parar o derivar a un supervisor cuando el robot encuentra layouts no vistos.
- Manipulacion de objetos con objetivos concretos en entornos tipo mesa: el modelo ejecuta tareas de LIBERO-Goal (por ejemplo, colocar objetos en posiciones objetivo) con un 97 % de exito, adecuado para prototipos de laboratorio.
- Investigacion en reproduccion de metodos: sirve como referencia reproducible del metodo GeCO sobre un VLA, con codigo, trazas de agente y logs de entrenamiento publicados.
- Evaluacion comparativa de objetivos de entrenamiento: permite comparar GeCO frente a flow matching estandar en la misma receta (AUROC 0,917 frente a 0,854; exito 97 % frente a 87 %).
- Sistemas de seguridad robotica: la puntuacion OOD por llamada puede integrarse en un bucle de control que frene o solicite intervencion humana ante escenas novedosas.
- Docencia y formacion en VLA: el modelo, de solo 450 M de parametros y entrenable en una RTX 4090, es adecuado para cursos y talleres sobre vision-language-action y flow matching.
- Prototipado rapido de politicas de manipulacion: al partir de smolvla_base y requerir solo 10.000 pasos de ajuste fino, permite iterar sobre nuevas tareas con recursos modestos.

## Benchmarks y rendimiento

Resultados en LIBERO en bucle cerrado, 100 episodios por suite. Entrenado en LIBERO-Goal (en distribucion); LIBERO-Spatial es fuera de distribucion. AUROC sobre llamadas de planificacion, 20 llamadas muestreadas por episodio, intervalo bootstrap del 95 % sobre episodios.

| Metrica | Este modelo (GeCO) | Flow matching estandar | Paper, tabla 5 |
|---|---|---|---|
| AUROC OOD (puntuacion cruda por llamada) | 0,917 [0,894; 0,934] | 0,854 [0,822; 0,882] | 0,93 (GeCO) frente a 0,53 (baseline) |
| Llamadas OOD marcadas conservando el 90 % de llamadas ID | 69,9 % | 53,8 % | 82,4-84,0 % |
| Exito en LIBERO-Goal | 97 % | 87 % | no disponible |
| Exito en LIBERO-Spatial | 0 % | 0 % | no disponible |

La diferencia de AUROC pareada sobre las mismas escenas iniciales es de +0,063 [+0,033; +0,095] para esta semilla. Con los filtros en linea del paper (media movil o leaky bucket sobre los 10 pasos de refinamiento, umbrales calibrados para conservar el 90 % de llamadas ID), el AUROC por llamada alcanza 0,98-0,99 y se marcan el 95-97 % de llamadas OOD, pero en ese punto de operacion aproximadamente el 40 % de los episodios ID se detendrian al menos una vez. En LIBERO-Goal la puntuacion mediana fue de 2,65 por llamada y en LIBERO-Spatial de 5,33; el umbral de 4,40 conservo el 90 % de llamadas de LIBERO-Goal en la evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento cupo en una RTX 4090 de 16 GB con batch 16; la inferencia en precision completa requiere aproximadamente 2-3 GB para los 450 M de parametros, mas el estado del entorno y las imagenes de 256x256.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento), A100 y H100 para despliegues de mayor throughput; cualquier GPU consumer con al menos 8 GB deberia bastar para inferencia.
- Cabe en GPU consumer: si, incluida la RTX 4090 y previsiblemente GPUs de gama media con 8 GB o mas.
- Opciones de despliegue: LeRobot 0.7.0 con el parche GeCO del repositorio de reproduccion (el sampler no es el estandar, por lo que no funciona con el pipeline de SmolVLA sin parchear); torch 2.11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito LIBERO-Goal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA + GeCO) | 450 M | no disponible | 97 % | Apache 2.0 | Hugging Face (lerobot) |
| SmolVLA base (lerobot/smolvla_base) | 450 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Flow matching estandar (misma receta) | 450 M | no disponible | 87 % | Apache 2.0 | no disponible (variante de reproduccion) |

No se dispone de datos de otros VLA comparables (por ejemplo, OpenVLA o pi0) en la informacion proporcionada; la comparacion se limita a las variantes de la misma receta evaluadas en la model card.

## Limitaciones y advertencias

- Un unico seed de entrenamiento para este modelo con estadisticas solo de Goal; la variabilidad entre semillas no esta caracterizada en la informacion disponible.
- El exito en LIBERO-Spatial es del 0 %: el modelo no generaliza a layouts e instrucciones no vistos, aunque si los detecta como OOD.
- El umbral OOD de 4,40 es una recomendacion del autor; la escala de la puntuacion depende del tamano del chunk y de la escena, por lo que debe recalibrarse sobre datos en distribucion propios.
- En el punto de operacion con filtros en linea (AUROC 0,98-0,99), aproximadamente el 40 % de los episodios ID se detendrian al menos una vez, lo que puede degradar la disponibilidad en produccion.
- Requiere el codigo de reproduccion y un parche sobre LeRobot 0.7.0; no es compatible con el pipeline estandar de SmolVLA sin modificaciones.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el modelo puede generar acciones incorrectas en escenas novedosas sin que la puntuacion OOD las marque siempre.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base smolvla_base y las dependencias deben verificarse por separado.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/herooooooooo/smolvla-geco-libero-goal
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper GeCO: https://arxiv.org/abs/2603.17834
- Space de reproduccion: https://huggingface.co/spaces/herooooooooo/repro-generative-control-as-optimization
- Traza del agente: https://huggingface.co/datasets/herooooooooo/repro-generative-control-as-optimization-trace
- Codigo: https://github.com/KevorkSulahian/behavior-vla-from-first-principles
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
