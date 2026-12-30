# liminalplanes/axiom-discovery

## Resumen

Axiom Discovery es un modelo de 9,1 millones de parametros desarrollado por liminalplanes para descubrimiento causal sobre datos tabulares. Su tarea no es generar texto, sino recibir una tabla de n filas por d variables y, en una sola pasada hacia delante, clasificar cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensamblar el resultado en un grafo aciclico dirigido.

El modelo resuelve un problema clasico de estadistica y aprendizaje automatico: inferir la estructura causal de un conjunto de variables observacionales, normalmente abordado con metodos como PC, GES o NOTEARS, que requieren busquedas combinatorias o supuestos parametricos. Axiom Discovery lo plantea como un problema de prediccion aprendida sobre pares, lo que reduce el coste de inferencia a un unico forward pass y permite manejar valores ausentes y filas procedentes de experimentos conocidos (intervenciones).

Es relevante ahora porque propone una aproximacion neuronal al descubrimiento causal con un modelo pequeno (36 MB en fp32, safetensors), desplegable en CPU, con licencia Apache 2.0 y con un paquete Python propio para carga e inferencia. Su caracter experimental queda patente en la propia model card, que recomienda tratar las aristas y sobre todo sus direcciones como hipotesis ordenadas que deben contrastarse con conocimiento de dominio, no como veredictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal para descubrimiento causal tabular; no se especifica si es transformer ni sus capas) |
| Parametros totales | 9.090.635 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; opera sobre tablas de 2 a 50 variables (hasta 100 en datos simulados) y subconjuntos de 2048 filas |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (modelo no linguistico, trabaja con datos tabulares numericos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 36 MB) |

## Arquitectura y entrenamiento

La model card no desvela la arquitectura interna: no se indica si se trata de un transformer, una red de mensajes entre pares, un modelo de atencion sobre variables u otra familia. Lo que si describe es el contrato de entrada y salida. La entrada es una tabla estandarizada (n filas, d variables) con valores ausentes codificados como NaN y, opcionalmente, una etiqueta por fila con la columna o columnas objetivo de cada experimento intervenido. La salida son probabilidades por par de variables sobre cinco clases: `causes`, `caused_by`, `undirected`, `confounded` y `none`, leidas siempre desde la primera variable del par.

La decodificacion del grafo consta de dos pasos controlados por el parametro `thresh` (por defecto `"f1"`). Primero se decide si existe arista entre el par, usando por defecto el umbral exacto de F1 optimo en Bayes sobre P(causes) + P(caused_by) + P(undirected) (Lipton et al., 2014, con proteccion para grafo vacio) junto a un MAP grueso de tres clases (`none`, `linked`, `confounded`); si se pasa un `thresh` numerico, se usa un MAP de tres clases escalado por thresh/(1 - thresh). Despues se decide la direccion: un par vinculado recibe direccion solo si esa direccion concentra mas de 0,5 (o el umbral numerico) de la probabilidad de vinculo y el grafo resultante sigue siendo aciclico; en caso contrario se etiqueta como `undirected`.

El entrenamiento se realiza sobre datos simulados y tablas estandarizadas, segun se deduce de las recomendaciones de uso, pero no se especifican el numero de tokens o ejemplos, la composicion del dataset, ni si hubo ajuste por refuerzo, DPO o similares. Tampoco se documenta la innovacion tecnica concreta mas alla del planteamiento de una pasada hacia delante sobre la tabla completa. Existe una referencia a un articulo, `arxiv:2609.11897`, que no se ha podido consultar en la informacion proporcionada.

## Capacidades

- Descubrimiento causal sobre datos tabulares: clasifica cada par de variables en cinco categorias con probabilidades normalizadas.
- Inferencia en una sola pasada hacia delante sobre la tabla completa, sin busqueda combinatoria por pares.
- Manejo de valores ausentes mediante codificacion NaN.
- Soporte de intervenciones experimentales: filas etiquetadas indicando que columna fue objeto de manipulacion, o mascara booleana de dimensiones (n, d).
- Ensamblado de un grafo aciclico dirigido a partir de las predicciones por par, con control de umbral configurable.
- Diferenciacion entre encadenamiento causal (`a -> b -> c` deja `a, c` como `none`) y confusion por causa comun oculta (clase `confounded`).
- Generacion de subconjuntos aleatorios de 2048 filas para tablas grandes, con promedio de predicciones y registro de estabilidad entre subconjuntos.
- Sin capacidades de generacion de texto, codigo, vision, audio ni tool calling: es un modelo especializado en datos tabulares.

## Casos de uso

- Analisis exploratorio en epidemiologia: con una tabla de pacientes (habitos, biomarkers, resultados), el modelo prioriza pares candidatos a relacion causal para orientar estudios posteriores, gracias a la clasificacion por probabilidades y al umbral F1 por defecto.
- Diseno de experimentos A/B y de intervencion: el modelo marca pares `confounded` como candidatos a compartir una causa oculta, lo que ayuda a justificar nuevas intervenciones para romper la confusion.
- Control de calidad en procesos industriales: sobre tablas de sensores, las clases `causes` y `caused_by` sugieren cadenas de propagacion de fallos; el paso de intervenciones permite etiquetar experimentos de planta ya realizados.
- Genomica y biologia computacional: con tablas de niveles de expresion o de senalizacion celular donde se han realizado knockouts (intervenciones conocidas), el modelo puede proponer aristas dirigidas con probabilidad asociada.
- Seleccion de variables para modelos predictivos: las aristas `confounded` y `none` permiten descartar variables cuya asociacion se explica por una tercera variable no medida o por confusores ocultos.
- Analisis de economics y ciencias sociales: deteccion de relaciones espurias, como series correlacionadas por una estacion o un factor de mercado no incluido, etiquetadas como `confounded`.
- Integracion en pipelines de datos: la API devuelve un grafo con `edges`, `relations` y un `DataFrame` via `to_frame(all_pairs=True)`, lo que facilita el almacenamiento y su contraste posterior con conocimiento de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta indicaciones cualitativas de uso: funciona mejor con 256 filas o mas, es usable desde unas 100, y por debajo de esa cifra los resultados dejan de ser fiables; sobre datos simulados mantuvo precision hasta 100 variables, aunque mas de 50 variables en datos reales no ha sido probado.

## Requisitos de hardware

- VRAM inferior a 1 GB para el modelo en si: 9,1 millones de parametros en fp32 equivalen a unos 36 MB de pesos.
- En CPU, el consumo de memoria crece con el numero de variables, del orden de 1 GB para 100 variables y 3 GB para 200, segun la model card.
- No requiere GPU: el propio autor documenta uso en CPU; no se han publicado requisitos ni recomendaciones de tarjeta grafica concretas.
- Cabe en cualquier GPU consumer, desde una iGPU hasta una RTX 4090 o modelos superiores como A100 o H100, aunque no se necesita ninguna de estas.
- Opciones de despliegue: el modo documentado es la libreria Python `axiom` instalada directamente desde el repositorio de Hugging Face (`pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"`), con la llamada `Axiom.from_pretrained("liminalplanes/axiom-discovery")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; el forward pass es unico, pero el coste depende de filas y variables y se repite en subconjuntos de 2048 filas para tablas mayores.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Axiom Discovery comparte tarea con metodos estadisticos de descubrimiento causal como PC, GES o NOTEARS, pero no se han publicado en la model card mediciones de precision o recall de Axiom frente a ellos. Se indica "no disponible" para la comparativa.

## Limitaciones y advertencias

- Las aristas y, muy especialmente, las direcciones deben tratarse como hipotesis ordenadas que contrastar con conocimiento de dominio, no como veredictos.
- Rendimiento poco fiable con menos de ~100 filas; optimo a partir de 256.
- Entrenado con 2 a 50 variables; mas de 50 variables en datos reales no ha sido probado y la memoria crece rapidamente.
- Las filas procedentes de experimentos que no sean etiquetadas como intervenciones se comportan como causas ocultas y pueden producir aristas erroneas o invertidas.
- En datos lineal-gaussianos, donde ambas direcciones encajan igual de bien, el modelo devuelve `undirected` en lugar de forzar una direccion.
- Solo detecta relaciones directas: un efecto mediado por una variable intermedia no aparece como arista, y el resultado cambia segun que variables se incluyan en la tabla.
- Riesgo de confusion no resuelta en presencia de causas comunes no medidas: la clase `confounded` la detecta, pero no identifica la causa oculta.
- No se documentan sesgos especificos; al ser un modelo entrenado sobre datos simulados, suTransferencia a dominios reales concretos no esta cuantificada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat de versionado: hasta la version 1.0.0 el paquete se llamo `axiom-causal` y ambas versiones coexisten en la carpeta `axiom`, de modo que desinstalar una rompe la otra. Antes de 0.3.0 los pesos se descargaban siempre de `main`, por lo que una instalacion 0.2.0 carga pesos nuevos sin aviso y produce resultados incorrectos; se recomienda actualizar o fijar la version del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminalplanes/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Articulo referenciado en los tags (no verificado): arXiv:2609.11897
- Repositorio de instalacion del paquete: git+https://huggingface.co/liminalplanes/axiom-discovery
