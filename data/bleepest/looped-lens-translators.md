# Bleepest/looped-lens-translators

## Resumen

Looped Lens Translators es un conjunto de lentes traductoras (translator lenses) para el modelo base thinkingmachines/Inkling-2-Mini, publicadas por el usuario Bleepest en Hugging Face. No es un modelo generativo en si mismo, sino un artefacto de interpretabilidad mecanistica: un conjunto de matrices lineales y de bajo rango que proyectan el estado oculto de una visita concreta de capa hacia una estimacion del estado final del modelo, de forma que la capa de salida (lm_head) del propio Inkling-2-Mini puede leer esa proyeccion como logits, al estilo de un logit lens.

El interes tecnico reside en que Inkling-2-Mini es un modelo con capas repetidas: ejecuta 12 de sus 24 capas tres veces, de modo que un forward pass produce 48 visitas de capa. Las lentes permiten inspeccionar que "prediccion intermedia" contiene el modelo en visitas concretas (por ejemplo, las visitas 23, 24, 33-36, 43-47) sin necesidad de ejecutar el resto de la red. El repositorio ocupa 0,5 GB e incluye varias versiones (v1 a v4) con tensores en safetensors a media precision.

Se trata de un recurso para investigadores en interpretabilidad, no de un modelo para despliegue en produccion. Su relevancia actual viene del Looped Lens Challenge de NDIF, un reto abierto sobre lentes en modelos con capas en bucle, y de la creciente atencion a tecnicas de lectura de estados internos en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales y de bajo rango (translator lenses) sobre el modelo base thinkingmachines/Inkling-2-Mini; no es un modelo de lenguaje completo |
| Parametros totales | No disponible como modelo; los tensores v1 son matrices de 2304 x 2304 y vectores de 2304 por visita. El modelo base no reporta parametros en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible; los tensores se publican en media precision (half precision) |
| Idiomas soportados | No disponible en la ficha; las lentes v3 se entrenaron con prompts en siete idiomas en total (ingles mas seis adicionales) |
| Licencia | MIT |
| Formato de pesos | safetensors (translators-v1.safetensors, translators-v2.safetensors, translators-v3.safetensors, translators-v4.safetensors) |

## Arquitectura y entrenamiento

Las lentes son transformaciones del estado oculto que se aplican antes de la capa de normalizacion y de lm_head del modelo base. La version v1 usa transformaciones afines completas (weight de 2304 x 2304 y bias de 2304) para las visitas 23, 24, 33, 34, 35 y 36, ajustadas por regresion ridge sobre unas 3.000 peticiones sinteticas cortas: la entrada es el estado en el ultimo token del prompt y el objetivo es el estado final del modelo un token despues, sin usar etiquetas de respuesta.

Las versiones v2 y v3 introducen lentes residuales de bajo rango (rank 64 o 256) entrenadas por descenso de gradiente a traves de la norm y el unembedding congelados del modelo, con entropia cruzada hacia el token que nombra el intermedio de la pregunta. v2 cubre las visitas 36, 43, 44, 45, 46 y 47 con unas 34.000 peticiones; v3 cubre diez visitas (15, 29, 23, 27, 35, 39, 41, 43, 44, 46) con unas 85.000 peticiones en siete idiomas, incluyendo preguntas de dos saltos y cadenas de pasos. En v3, siete de las diez lentes son "coda lens": ejecutan las capas 18-23 y el mix final del propio modelo sobre el estado posterior a la visita, sin gradientes, y leen el resultado en una posicion de token. La version v4 usa lentes enrutadas con seis regimenes (SwiGLU rank 128 y lineal rank 256) para nueve visitas mas una lectura logit-lens plana en la visita 43.

Una innovacion destacable es el uso de estados recogidos ejecutando los pesos abiertos en una GPU alquilada, verificados contra los estados de NDIF antes de su uso, y la seleccion de las diez visitas de v3 mediante la regla de votacion del propio reto sobre preguntas held-out propias. No se entrenaron items de benchmark.

## Capacidades

- Lectura interpretativa de estados intermedios del modelo base Inkling-2-Mini en visitas de capa concretas.
- Proyeccion de estados ocultos a logits mediante la lm_head del modelo, equivalente a un logit lens pero entrenado para anticipar el estado final.
- Soporte de lentes lineales completas (v1) y residuales de bajo rango (v2 y v3) con distintos rangos (64 y 256).
- Lentes "coda" que ejecutan las capas finales del modelo sobre el estado posterior a una visita.
- Lentes enrutadas con seis regimenes (v4) que combinan componentes SwiGLU y lineales.
- Entrenamiento multilingue en v3 (siete idiomas) para tareas de pregunta-respuesta corta, aritmetica de un paso y dos pasos, y preguntas de dos saltos.
- No es un modelo de generacion: no produce texto por si mismo ni soporta tool calling, agentes ni vision.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: analizar que informacion intermedia codifica Inkling-2-Mini en visitas concretas de sus capas en bucle, aplicando la lente y leyendo los logits con la lm_head del modelo.
- Evaluacion de modelos con capas repetidas: comparar la calidad de la prediccion intermedia entre las tres ejecuciones de una misma capa (por ejemplo, visitas 23, 24 y 33-36) para estudiar como evoluciona la representacion a lo largo del bucle.
- Auditoria de sesgos y conocimiento factual: usar las lentes v3 entrenadas con TwoHopFact para inspeccionar si el modelo representa el puente no explicitado en preguntas de dos saltos antes de responder.
- Docencia y divulgacion: mostrar en un curso o taller como funciona un logit lens y como se entrena una lente traductora sobre un modelo abierto, con codigo de uso de pocas lineas.
- Desarrollo de nuevas lentes: reutilizar los tensores y el procedimiento de ajuste (regresion ridge o descenso de gradiente a traves de norm y unembedding congelados) como linea base para experimentos propios en el Looped Lens Challenge.
- Validacion de infraestructura de interpretabilidad: verificar que los estados recogidos localmente coinciden con los de NDIF antes de lanzar experimentos a mayor escala.
- Analisis multilingue de representaciones: con v3, comprobar si el modelo codifica el intermedio de una pregunta en el mismo espacio de estados en siete idiomas distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el repositorio ocupa 0,5 GB en disco y los tensores son de media precision, por lo que la carga de las lentes requiere muy poca memoria adicional.
- El coste real depende del modelo base Inkling-2-Mini: para ejecutar el forward pass completo y extraer los estados ocultos hace falta cargar el modelo base, cuyo tamano no se detalla en la informacion disponible.
- Para las lentes coda de v3, que ejecutan las capas 18-23 del modelo base, se necesita el modelo completo cargado.
- GPU recomendadas: no disponible. El autor menciona haber recogido estados en una GPU alquilada, sin especificar modelo.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso documentado es mediante PyTorch con los tensores safetensors y el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros conjuntos de lentes traductoras comparables para Inkling-2-Mini ni para modelos con capas en bucle similares.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe desplegarse como tal. Es un artefacto de interpretabilidad que requiere el modelo base Inkling-2-Mini.
- Las lentes se entrenaron sobre peticiones sinteticas cortas (3.000 en v1, 34.000 en v2, 85.000 en v3) y su validez fuera de ese dominio (prompts largos, conversaciones multi-turno, codigo) no esta garantizada.
- La lectura se realiza en una unica posicion de token (el ultimo signo de interrogacion del prompt o el ultimo token si no lo hay), lo que limita el analisis a ese punto.
- Algunas peticiones de aritmetica de dos pasos siguen formas y redaccion de la familia aritmetica de WorkspaceBench, aunque se excluyeron los prompts que aparecen en el benchmark; existe riesgo residual de solapamiento.
- Riesgo de alucinacion: no aplica al artefacto en si, pero las lecturas de la lente son estimaciones del estado final y pueden no reflejar fielmente el calculo real del modelo en visitas tempranas.
- La licencia MIT permite uso comercial, pero el uso responsable depende tambien de la licencia y condiciones del modelo base Inkling-2-Mini, no detalladas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.
- Los idiomas soportados no se listan en la ficha; solo se indica que v3 se entreno con prompts en siete idiomas en total.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bleepest/looped-lens-translators
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- TwoHopFact (Yang et al., CC BY 4.0): referencia citada en la model card, sin URL en la informacion disponible
- WorkspaceBench: referencia citada en la model card, sin URL en la informacion disponible
