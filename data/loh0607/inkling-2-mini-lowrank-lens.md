# loh0607/inkling-2-mini-lowrank-lens

## Resumen

Inkling 2 Mini lowrank lens es un artefacto de interpretabilidad publicado por el usuario loh0607 para el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo: es una lente (lens) de tipo logit lens corregida de bajo rango que permite leer, en capas intermedias concretas, cual seria la prediccion del modelo si se aplicara el unembedding final sobre el estado oculto de esa capa. Se enmarca en la fase 2 del Looped Lens Challenge organizado por NDIF, un certamen centrado en modelos con capas repetidas (looped), donde la lectura por capas resulta mas compleja que en un transformer estandar.

La contribucion tecnica es una transformacion afín de rango 16 aplicada sobre el estado oculto normalizado en cada una de las visitas de capa 43 a 47: se normaliza con RMS, se suma una correccion de bajo rango (uA)B mas un sesgo c, y despues se aplican la normalizacion final y el unembedding propios del modelo. Los parametros A, B y c se entrenaron sobre unas 380 preguntas propias (recall, two-hop, aritmetica y calendario) con el objetivo de colocar primero el token intermedio correcto de cada pregunta.

Su relevancia es acotada pero concreta: ofrece a la comunidad de interpretabilidad mecanicista una lente ya calibrada para un modelo concreto, con una mejora medible frente a la logit lens plana (0,64 frente a 0,58 con la regla de votacion del desafio) sobre preguntas no vistas durante el entrenamiento. El repositorio es de 0 GB y contiene unicamente los tensores de la lente en fp16, no pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (transformacion afín de bajo rango sobre estados ocultos) para el modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 3 matrices por visita de capa: A [2304, 16], B [16, 2304] y c [2304]; 5 visitas de capa (43 a 47) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores se distribuyen en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (lowrank_v1.safetensors) |

## Arquitectura y entrenamiento

La lente opera sobre el estado oculto h de cada visita de capa entre la 43 y la 47 del modelo base. Para cada visita v se aplica: u = h / rms(h), seguido de u' = u + (uA_v)B_v + c_v, con rango 16, y a continuacion la normalizacion final y el unembedding originales del modelo. El resultado es una distribucion de tokens legible en esa capa intermedia, corregida para compensar la deriva de representacion que introduce el bucle de capas del modelo base.

El entrenamiento de A, B y c se realizo sobre aproximadamente 380 preguntas propias del autor, de cuatro tipos: recall, two-hop, aritmetica y calendario. El objetivo de entrenamiento es que el token intermedio de cada pregunta quede en primera posicion en la lectura de la lente. El diseno sigue la estela de la lente publicada por el ganador de la fase 1 del desafio (siansari/looped-lens-sa). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable dado que no se entrena un modelo generativo.

## Capacidades

- Lectura de predicciones intermedias: proyecta el estado oculto de las visitas de capa 43 a 47 al espacio de vocabulario mediante el unembedding del modelo base.
- Correccion de bajo rango: la transformacion afín de rango 16 corrige la desviacion entre el estado intermedio y el estado final, mejorando la legibilidad frente a la logit lens plana.
- Soporte para tareas de recall, two-hop, aritmetica y calendario: son las categorias sobre las que se entreno y evaluo la lente.
- Integracion con el ecosistema NDIF: disenada para el Looped Lens Challenge, lo que facilita su uso en pipelines de interpretabilidad de esa comunidad.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de analisis, no un modelo.
- Idiomas: no disponible; hereda el vocabulario del modelo base, pero no se documenta cobertura linguistica de la lente.

## Casos de uso

- Analisis de mecanismos internos en modelos con capas repetidas: la lente permite inspeccionar que token esta "a punto de predecir" el modelo en cada visita de capa 43 a 47, lo que ayuda a estudiar como el bucle refina la representacion.
- Investigacion en interpretabilidad mecanicista: sirve como linea base corregida frente a la logit lens plana en experimentos de probing y circuitos, con una mejora documentada de 0,06 puntos en la metrica del desafio.
- Depuracion de fallos de razonamiento multi-hop: al leer predicciones intermedias en preguntas two-hop, se puede localizar en que visita de capa el modelo pierde la entidad intermedia correcta.
- Evaluacion de tecnicas de lens: el artefacto es un punto de comparacion reproducible para nuevas lentes sobre el mismo modelo base, gracias a la licencia MIT y a los tensores publicados.
- Docencia y divulgacion: permite mostrar de forma tangible como evoluciona la prediccion a lo largo de las capas de un modelo con bucle, sin necesidad de reentrenar nada.
- Auditoria de sesgos en representaciones intermedias: al proyectar estados ocultos al vocabulario se pueden detectar asociaciones latentes que no afloran en la salida final.

## Benchmarks y rendimiento

| Metrica | Lowrank lens (v1) | Logit lens plana |
|---|---|---|
| Puntuacion con la regla de votacion del desafio (preguntas propias no vistas en entrenamiento) | 0,64 | 0,58 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta lente, ni comparaciones con otras lentes de la fase 2 del desafio.

## Requisitos de hardware

- VRAM estimada para la lente: despreciable; los tensores A, B y c suman unos 5 x (2304 x 16 + 16 x 2304 + 2304) parametros en fp16, del orden de decenas de MB.
- VRAM para el modelo base: no disponible en la informacion proporcionada; depende del tamano de thinkingmachines/Inkling-2-Mini, que no se especifica.
- GPU recomendadas: cualquiera con capacidad suficiente para ejecutar el modelo base; la lente en si no impone requisitos.
- Cabe en GPU de consumo: la lente si; el modelo base depende de su tamano, no documentado aqui.
- Opciones de despliegue: carga directa de safetensors con safetensors o PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; la operacion anadida es una multiplicacion de rango 16 por capa, de coste marginal frente al forward del modelo base.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo de lens | Licencia | Resultado documentado |
|---|---|---|---|---|
| loh0607/inkling-2-mini-lowrank-lens | thinkingmachines/Inkling-2-Mini | Logit lens corregida de rango 16 en capas 43-47 | MIT | 0,64 (regla de votacion del desafio) |
| siansari/looped-lens-sa | no disponible en la informacion | Lens del ganador de la fase 1 | no disponible | no disponible |
| Logit lens plana | thinkingmachines/Inkling-2-Mini | Proyeccion directa con el unembedding final | no aplica | 0,58 (misma evaluacion) |

No se dispone de datos de otras lentes de la fase 2 del Looped Lens Challenge para ampliar la comparativa.

## Limitaciones y advertencias

- Ambito muy restringido: solo cubre las visitas de capa 43 a 47 del modelo base; fuera de ese rango la lente no es valida.
- Entrenada sobre unas 380 preguntas propias de cuatro categorias (recall, two-hop, aritmetica, calendario); su generalizacion a otras tareas o dominios no esta documentada.
- La puntuacion de 0,64 se obtuvo con la regla de votacion del desafio sobre preguntas propias no vistas, no con benchmarks academicos estandar, por lo que no es directamente comparable con metricas publicadas de otros trabajos.
- Depende de la version exacta del modelo base thinkingmachines/Inkling-2-Mini; cambios en el checkpoint pueden invalidar los tensores de la lente.
- No es un modelo generativo: no debe usarse para produccion, atencion al cliente, generacion de codigo ni ninguna tarea de inferencia final.
- No se documentan sesgos, riesgos de alucinacion ni cobertura linguistica de la lente; al heredar el vocabulario del modelo base, las lecturas reflejan los sesgos de este.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el uso comercial de la lente carece de sentido practico al no ser un modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loh0607/inkling-2-mini-lowrank-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Lens de referencia de la fase 1: https://huggingface.co/siansari/looped-lens-sa
