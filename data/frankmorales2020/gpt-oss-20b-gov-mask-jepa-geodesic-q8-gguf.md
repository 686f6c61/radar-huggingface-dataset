# frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf

## Resumen

`gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf` es una publicacion de `frankmorales2020` sobre el modelo base `openai/gpt-oss-20b` con un banco de adaptadores especificos por tarea. El modelo base permanece congelado y se anaden adaptadores pequenos en sus ultimas cuatro bloques que responden tres preguntas de si/no sobre rutas aereas de circulo maximo (distancia geodesica). Los adaptadores se montan sobre un checkpoint previo con tres tareas de AG News, de modo que un mismo banco cubre seis tareas.

La propuesta tecnica se enmarca en aprendizaje continuo con bajo olvido catastrofico: tras entrenar cada tarea, las unidades de esa tarea se congelan, y el autor reporta un olvido (FGT) de 0,00 medido durante el entrenamiento. El repositorio incluye el modelo base en GGUF (expertos en MXFP4, resto de tensores en Q8_0) junto con el checkpoint como tensores `govmask.*`, ademas del checkpoint original en safetensors.

Su relevancia practica es limitada a un caso muy concreto: clasificacion binaria de propiedades geometricas de rutas aereas, con resultados cercanos al 88,5 % de precision media y por debajo de un modelo de arboles potenciados entrenado sobre las cuatro coordenadas (96,4 %). No es un modelo apto para planificacion de vuelo ni navegacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer de tipo gpt-oss (expertos MXFP4) con adaptadores adicionales en los bloques 20-23: LayerNorm sin afinidad, proyeccion down, GELU, mascara de tarea, proyeccion up y suma al flujo residual; despues, LayerNorm sin parametros y cabeza de la tarea elegida |
| Parametros totales | No disponible de forma verificada (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con expertos MXFP4 y resto de tensores Q8_0; checkpoint de adaptadores en f16 (`gov_mask_jepa_geodesic-f16.gguf`); checkpoint original en bf16 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base cuantizada y checkpoint de adaptadores) y safetensors (checkpoint original) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` congelado. Sobre las salidas de las capas 20 a 23 se insertan adaptadores por tarea: normalizacion LayerNorm sin afinidad, proyeccion hacia abajo, activacion GELU, mascara especifica de tarea, proyeccion hacia arriba y suma al flujo residual. El estado oculto del ultimo token pasa por una LayerNorm sin parametros y por la cabeza de la tarea seleccionada, que emite una respuesta binaria. El autor indica que el entrenamiento de los adaptadores sigue un enfoque JEPA con `gov_mask`, aunque la contribucion de JEPA no se midio de forma separada.

Las tres tareas nuevas evaluan propiedades de la ruta mas corta entre aeropuertos: si cruza el circulo polar artico (tarea D), si es al menos un 5 % mas corta que la ruta de rumbo constante (tarea E) y si sale del origen con rumbo al norte del eje este-oeste (tarea F). Las etiquetas se calculan sobre una esfera de radio 6.371 km a partir de coordenadas de aeropuertos de OpenFlights; los casos proximos a la frontera si/no se excluyen de entrenamiento y prueba. Se anaden a un checkpoint anterior con tres tareas de AG News, formando un banco de seis tareas.

El repositorio incluye dos GGUF: uno con el modelo base mas el checkpoint como tensores `govmask.*` y otro solo con el checkpoint (adaptadores, seis cabezas y mascaras de tarea). Llama.cpp y Ollama no pueden cargar estos ficheros porque no disponen de grafo para los adaptadores; la ejecucion se hace con `gguf-xla`.

## Capacidades

- Clasificacion binaria (si/no) de propiedades geometricas de rutas aereas de circulo maximo: cruce del circulo polar artico, ganancia de distancia respecto a la ruta de rumbo constante y rumbo inicial respecto al eje este-oeste.
- Clasificacion de tareas de AG News heredadas del checkpoint anterior (el autor no las volvio a probar en este GGUF).
- Seleccion de tarea en tiempo de inferencia: la identidad de la tarea se proporciona al modelo.
- Formato de prompt con coordenadas de origen y destino y pregunta explicita seguida de "Answer yes or no:".
- No genera explicaciones ni calcula distancias: solo clasifica.
- No dispone de tool calling, modo de razonamiento, vision ni audio documentados.
- Las etiquetas de razonamiento tipo think no se mencionan en la model card.

## Casos de uso

- Filtrado previo de consultas sobre rutas aereas: el modelo responde si una ruta entre dos coordenadas cruza el circulo polar artico, util como primera criba en un catalogo de rutas con contexto geografico.
- Etiquetado rapido de pares origen-destino en conjuntos de datos de aviacion: clasificacion booleana de propiedades geodesicas sin ejecutar calculo esferico por cada par, aunque precisara revision en casos frontera.
- Deteccion de rutas con desviacion significativa respecto al rumbo constante: la tarea E identifica si la ruta mas corta ahorra al menos un 5 % frente a la ruta de rumbo fijo, util en analisis comparativos de eficiencia.
- Estudio de aprendizaje continuo y olvido catastrofico: el repositorio sirve como caso reproducible de adaptadores congelados por tarea, con FGT reportado de 0,00 y predicciones de AG News sin cambios.
- Prototipado de bancos de adaptadores multi-tarea sobre gpt-oss-20b: el diseno de seis cabezas y mascaras de tarea permite anadir tareas nuevas sin tocar el modelo base.
- Evaluacion comparativa de cuantizacion GGUF: el autor compara bf16 frente a Q8 GGUF en gguf-xla, util para quien estudie el impacto de la cuantizacion en tareas de clasificacion.
- No es adecuado como sistema de planificacion de vuelo ni de navegacion.

## Benchmarks y rendimiento

Resultados reportados por el autor con semilla 123, 2.000 preguntas de prueba por tarea, identidad de tarea conocida en prueba y sin aeropuertos de prueba en entrenamiento ni validacion.

| Metodo | D | E | F (ultima) | Media |
|---|---|---|---|---|
| Sonda lineal sobre el modelo congelado | 81,20 | 77,55 | 85,95 | 81,57 |
| Checkpoint original (bf16) | 86,95 | 87,95 | 89,55 | 88,15 |
| Q8 GGUF de este repositorio en gguf-xla | 87,65 | 88,30 | 89,50 | 88,48 |
| Arboles potenciados sobre las cuatro coordenadas | 96,30 | 96,35 | 96,60 | 96,42 |

El autor senala que el resultado esta certificado (ultima tarea >= 85 y olvido <= 10), que el olvido (FGT) es 0,00 porque las unidades de cada tarea se congelan tras su entrenamiento, y que las 6.000 predicciones de prueba de AG News se mantuvieron identicas tras el entrenamiento geodesico en el checkpoint original.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 12,2 GB e incluye el GGUF con el modelo base mas el checkpoint; no se debe inferir el tamano del modelo ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la ejecucion documentada es con `gguf-xla`, no con llama.cpp ni Ollama.
- Opciones de despliegue: `gguf-xla` (unico runtime indicado por el autor). Llama.cpp y Ollama no pueden cargar los ficheros por falta de grafo para los adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf` | No disponible (recuento sin verificar) | No disponible | Media 88,48 en D/E/F (Q8 GGUF) | Apache-2.0 | Hugging Face, runtime gguf-xla |
| `openai/gpt-oss-20b` (base) | No disponible en la informacion | No disponible | No disponible de forma autonoma; sonda lineal 81,57 de media | Apache-2.0 (del repositorio derivado) | Hugging Face |
| Arboles potenciados sobre cuatro coordenadas | No aplica | No aplica | Media 96,42 en D/E/F | No disponible | Referencia interna del autor |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un unico seed en los experimentos; la linea base es una sonda lineal y la contribucion de JEPA no se midio de forma separada.
- Las diferencias entre el GGUF y el checkpoint original estan dentro del ruido.
- Las tareas de AG News no se volvieron a probar en este GGUF.
- Debil en rutas del hemisferio sur: el entrenamiento apenas contenia casos con respuesta afirmativa; el autor cita Sidney-Santiago como error de alta confianza en la tarea E.
- Debil en rutas que pasan cerca del circulo polar artico: Nueva York-Tokio se responde mal en la tarea D.
- Solo clasifica: no calcula distancias ni explica el razonamiento. Para precision numerica conviene la formula exacta o el modelo de arboles.
- No debe usarse para planificacion de vuelo ni navegacion.
- Licencia Apache-2.0 en el repositorio derivado; el uso comercial queda sujeto a esa licencia, aunque no se detallan restricciones adicionales en la model card.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinacion mas alla de las limitaciones descritas; la tarea es de clasificacion binaria cerrada.
- La carga requiere un runtime especifico (`gguf-xla`); no es desplegable directamente con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Runtime gguf-xla: https://github.com/frank-morales2020/gguf-xla
- Datos de aeropuertos OpenFlights: https://github.com/jpatokal/openflights
- Ficheros citados en la model card: `gpt-oss-20b-mxfp4-q8-gov_mask_jepa_geodesic.gguf`, `gov_mask_jepa_geodesic-f16.gguf`, `checkpoint/`, `eval_results.json`
