# frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf

## Resumen

`frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf` es una variante experimental de `openai/gpt-oss-20b` en la que el modelo base permanece congelado y se le acoplan conjuntos de adaptadores ligeros (bancos de adaptadores "task-owned") en los cuatro ultimos bloques (capas 20-23). Sobre esa base se han entrenado cabezas de clasificacion binaria (si/no) para tres preguntas geoespaciales sobre rutas aereas de gran circulo (tareas D, E y F), que se suman a tres tareas previas del conjunto AG News, de modo que un unico banco de adaptadores alberga seis tareas.

El objetivo declarado es estudiar aprendizaje continuo sin olvido catastrofico: los adaptadores se entrenan con una metodologia que el autor denomina `gov_mask` + `jepa`, y las unidades de cada tarea se congelan tras su entrenamiento, de forma que el olvido medido es 0.00 por diseno. El paquete publicado incluye el modelo base cuantizado en GGUF (expertos en MXFP4, resto de tensores en Q8_0) junto con los tensores `govmask.*` que contienen adaptadores, cabezas y mascaras de tarea.

Es relevante como ejemplo reproducible de adaptacion parametro-eficiente congelando pesos del modelo base, y como caso practico de evaluacion de olvido catastrofico, pero no es un modelo de proposito general: solo clasifica rutas y el propio autor advierte que no debe usarse para planificacion de vuelo ni navegacion. El repositorio ocupa 12,2 GB y acumula 919 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de openai/gpt-oss-20b (MoE) con adaptadores externos `govmask` insertados tras las capas 20-23 (LayerNorm sin afines, proyeccion down, GELU, mascara de tarea, proyeccion up sumada al flujo residual) |
| Parametros totales | No disponible (el recuento de parametros del repositorio figura sin verificar; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (tensores generales) y MXFP4 (expertos); checkpoint separado en f16 GGUF y safetensors original en `checkpoint/` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gpt-oss-20b-mxfp4-q8-gov_mask_jepa_geodesic.gguf`, base + tensores `govmask.*`; `gov_mask_jepa_geodesic-f16.gguf`, solo checkpoint) y safetensors (`checkpoint/`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, que se mantiene congelado. Sobre el estado oculto de la ultima posicion tras las capas 20-23 se aplican adaptadores especificos por tarea: una LayerNorm sin parametros afines, una proyeccion descendente (`down`), una activacion GELU, una mascara de tarea de dimension `n_layers x units` y una proyeccion ascendente (`up`) que se suma al flujo residual. A continuacion, el estado oculto del ultimo token pasa por otra LayerNorm sin parametros y por la cabeza de la tarea seleccionada, una de las seis disponibles (tres de AG News y tres geodesicas).

El entrenamiento geodesico utiliza las tres preguntas binarias: D) si el camino mas corto cruza el circulo polar artico; E) si ese camino es al menos un 5% mas corto que la ruta de rumbo constante; F) si la ruta sale del origen con rumbo al norte de la direccion este-oeste. Las etiquetas se calculan sobre una esfera de radio 6.371 km a partir de coordenadas de aeropuertos de OpenFlights, excluyendo casos proximos a la frontera si/no. La evaluacion usa semilla 123 y 2.000 preguntas de test por tarea, con identidad de tarea conocida en inferencia y sin aeropuertos de test en entrenamiento ni validacion. El olvido catastrofico (FGT) medido durante el entrenamiento es 0.00, consecuencia de congelar las unidades de cada tarea tras su entrenamiento; las 6.000 predicciones de test de AG News permanecieron identicas tras el entrenamiento geodesico en el checkpoint original. No se ha cuantificado por separado la contribucion del componente JEPA, ni se ha repetido el experimento con mas de una semilla.

## Capacidades

- Clasificacion binaria (si/no) de rutas aereas segun tres criterios geodesicos: cruce del circulo polar artico, mejora de al menos un 5% frente a la ruta de rumbo constante y rumbo inicial al norte de la direccion este-oeste.
- Clasificacion de tres tareas de AG News heredadas del checkpoint previo, compartiendo el mismo banco de adaptadores.
- Seleccion explicita de tarea en tiempo de inferencia mediante mascara por tarea.
- No genera explicaciones ni calcula distancias: su salida es unicamente una etiqueta de clase.
- No dispone de soporte documentado de tool calling ni de razonamiento multi-paso en esta configuracion.
- No dispone de soporte de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion academica de olvido catastrofico: el banco de adaptadores permite medir el impacto de entrenar nuevas tareas sobre predicciones de tareas previas, con un protocolo reproducible (semilla fija, test sin aeropuertos vistos) util para comparar metodos de aprendizaje continuo.
- Clasificacion de rutas aereas para analisis geografico masivo: dado un par de aeropuertos (formato "Flight from X (código, latitud, longitud) to Y"), el modelo devuelve rapido si la geodesica cruza el circulo polar, si supera un umbral de ahorro del 5% o si el rumbo inicial es al norte del eje este-oeste, sin coste de calculo trigonometrico por ruta.
- Filtrado preliminar en pipeline de datos: como paso previo a un calculo exacto o a un modelo de arboles, sirve para enrutar y agrupar grandes volúmenes de consultas de rutas por categoria.
- Linea base para investigacion en adaptadores congelados: al servir el checkpoint con safetensors y el GGUF por separado, se puede reentrenar o sustituir una cabeza de tarea sin tocar el modelo base, comparando contra la sonda lineal publicada.
- Replicacion en `gguf-xla`: el flujo de inferencia publicado descarga todo desde Hugging Face (sin acceso a Google Drive) y permite verificar los resultados de test en un entorno JAX/GPU, incluido el ajuste automatico a bf16, int8 o int4 segun la memoria disponible.
- Docencia sobre metodologias de adaptacion: el ejemplo de insercion de adaptadores tras las capas 20-23 y el formato de prompt con preguntas si/no constituyen una plantilla concreta para explicar adaptacion parametro-eficiente y diseno de tareas binarias verificables.

## Benchmarks y rendimiento

Resultados publicados por el autor (semilla 123, 2.000 preguntas de test por tarea, identidad de tarea conocida, sin aeropuertos de test en entrenamiento ni validacion):

| Metodo | Tarea D | Tarea E | Tarea F | Media |
|---|---|---|---|---|
| Sonda lineal sobre el modelo congelado | 81,20 | 77,55 | 85,95 | 81,57 |
| Checkpoint original (bf16) | 86,95 | 87,95 | 89,55 | 88,15 |
| GGUF Q8 de este repositorio (en gguf-xla) | 87,65 | 88,30 | 89,50 | 88,48 |
| Arboles potenciados sobre las cuatro coordenadas | 96,30 | 96,35 | 96,60 | 96,42 |

El autor indica que las diferencias entre el GGUF Q8 y el checkpoint original estan dentro del ruido y que las tareas de AG News no se han vuelto a evaluar en este GGUF. El modelo queda "certificado" segun el criterio declarado (ultima tarea >= 85 y olvido <= 10), con un olvido catastrofico de 0,00. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- No es posible estimar la VRAM exacta a partir de la informacion disponible porque el recuento de parametros figura sin verificar y no se detallan pesos por tensor.
- El ejemplo de inferencia publicado selecciona la precision segun la memoria de GPU detectada por JAX: bf16 si hay mas de 46 GB, int8 si hay mas de 27 GB e int4 si hay mas de 18 GB; por debajo de 18 GB aborta. Los resultados publicados se midieron en bf16.
- El repositorio ocupa 12,2 GB en total, incluyendo el GGUF base con adaptadores, el GGUF f16 del checkpoint, los safetensors originales y `eval_results.json`.
- GPU: cualquier dispositivo con soporte JAX/GPU; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- No se puede ejecutar en llama.cpp ni en Ollama, que no tienen grafo para los adaptadores. El autor proporciona `gguf-xla` (`pip install gguf-xla[gpu] @ git+https://github.com/frank-morales2020/gguf-xla.git`) y sugiere entornos tipo Colab con GPU; el ejemplo fija `XLA_PYTHON_CLIENT_MEM_FRACTION` a 0,92.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este conector (gpt-oss-20b + gov_mask JEPA, Q8 GGUF) | No disponible | No disponible | Media 88,48 en D/E/F | Apache 2.0 | Hugging Face (GGUF + safetensors) |
| Checkpoint original bf16 del mismo experimento | No disponible | No disponible | Media 88,15 en D/E/F | Apache 2.0 | Incluido en `checkpoint/` |
| Arboles potenciados sobre las cuatro coordenadas | No aplica (modelo tabular) | No aplica | Media 96,42 en D/E/F | No disponible | No indicado en la informacion |
| `openai/gpt-oss-20b` (base sin adaptadores) | No disponible | No disponible | Sonda lineal sobre el base congelado: 81,57 | Apache 2.0 | OpenAI / Hugging Face |

No hay informacion en la ficha proporcionada sobre modelos comparables de terceros de la misma categoria; los unicos puntos de comparacion son las lineas base del propio autor.

## Limitaciones y advertencias

- Un unico seed experimental: los resultados no estan promediados entre ejecuciones, lo que limita la significancia de las diferencias de decimas de punto.
- La linea base es una sonda lineal y no se ha medido por separado la aportacion del componente JEPA.
- Debilidad en rutas del hemisferio sur: el entrenamiento apenas contiene casos con respuesta "si"; el autor cita Sydney-Santiago como ejemplo de fallo en la tarea E con alta confianza.
- Debilidad en rutas que se acercan al circulo polar artico sin cruzarlo: el autor cita Nueva York-Tokio como fallo en la tarea D.
- El modelo solo clasifica: no calcula distancias ni produce explicaciones. Para precision numerica el autor recomienda la formula exacta o un modelo de arboles.
- No debe usarse para planificacion de vuelo ni navegacion.
- Las tareas de AG News no se han vuelto a revalidar en la version GGUF Q8.
- No es cargable en llama.cpp ni Ollama; requiere `gguf-xla` y un grafo compatible con los adaptadores, lo que reduce la portabilidad.
- El recuento de parametros del repositorio esta sin verificar; no deben inferirse requisitos de memoria a partir de ese campo.
- Riesgo de alucinacion y sesgos linguisticos no evaluados en la informacion disponible; los idiomas soportados tampoco estan detallados.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explicitamente contra el uso en planificacion de vuelo y navegacion.
- El segundo archivo GGUF (`gov_mask_jepa_geodesic-f16.gguf`) solo contiene el checkpoint, no el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/gpt-oss-20b-gov-mask-jepa-geodesic-q8-gguf
- Cuaderno con el codigo de entrenamiento: https://github.com/frank-morales2020/AST/blob/main/geodesic_gov_mask_jepa.ipynb
- Runtime `gguf-xla`: https://github.com/frank-morales2020/gguf-xla
- Dataset de coordenadas de aeropuertos: https://github.com/jpatokal/openflights
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
