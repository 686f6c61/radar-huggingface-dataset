# maxpagels/axiom-discovery

## Resumen

Axiom Discovery es un modelo de descubrimiento causal para datos tabulares desarrollado por maxpagels (proyecto Liminal Planes). A diferencia de un LLM, no genera texto: recibe una tabla completa (filas x variables) en una única pasada forward y etiqueta cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo acíclico. Resuelve el problema de inferir estructura causal a partir de datos observacionales y experimentales sin tener que ejecutar algoritmos de búsqueda sobre el espacio de grafos.

Con 9,1 millones de parámetros en fp32 (36 MB de pesos), es un modelo lo suficientemente pequeño como para ejecutarse en CPU, pero con un consumo de memoria que crece rápido con el número de variables (~1 GB a 100 variables, ~3 GB a 200). Soporta valores ausentes y filas procedentes de experimentos conocidos (intervenciones), lo que permite combinar datos observacionales con datos de intervención en una sola inferencia. Su relevancia actual radica en que plantea el descubrimiento causal como una tarea de predicción supervisada con salida probabilística calibrada, en lugar de un problema combinatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de descubrimiento causal tabular, libreria `axiom`, pytorch) |
| Parametros totales | 9.090.635 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre tablas; subconjuntos de 2048 filas por defecto, 2-50 variables en entrenamiento) |
| Tipos de cuantizacion | fp32 (safetensors, 36 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, tipo de atención o mecanismo de codificacion de pares); solo indica que el modelo se distribuye como safetensors en fp32 con 9,1 M de parámetros y que se ejecuta mediante la librería `axiom` sobre PyTorch. El modelo procesa la tabla completa en una pasada forward y emite, para cada par de variables, una distribucion de probabilidad sobre cinco clases relacionales: `causes`, `caused_by`, `undirected`, `confounded` y `none`. La decodificacion del grafo se realiza en dos pasos: primero decide si existe arista (por defecto con umbral Bayes-optimo de F1 sobre P(causes) + P(caused_by) + P(undirected), segun Lipton et al., 2014, con guarda para grafos vacios, combinado con MAP grueso de tres clases `none`/`linked`/`confounded`), y despues orienta la arista si una direccion supera 0,5 de la probabilidad de enlace y mantiene el grafo aciclico; en caso contrario la etiqueta como `undirected`.

El entrenamiento cubre tablas de 2 a 50 variables, con un minimo recomendado de 256 filas (usable desde ~100, poco fiable por debajo). En datos simulados mantuvo precision hasta 100 variables, aunque en datos reales por encima de 50 no esta probado. Para tablas de mas de 2048 filas, `discover` promedia predicciones sobre subconjuntos aleatorios de 2048 filas (ajustable con `n_subsets`). Soporta explicitamente filas de experimentos etiquetadas como intervenciones (lista por fila o mascara booleana `(n, d)`); las filas experimentales sin etiquetar se comportan como causas ocultas y pueden producir aristas erroneas o invertidas. No se documentan detalles sobre el dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO (no aplica a un modelo tabular).

## Capacidades

- Descubrimiento causal sobre datos tabulares en una sola pasada forward, con salida probabilistica por par de variables.
- Clasificacion de relaciones en cinco categorias: `causes`, `caused_by`, `undirected`, `confounded` y `none`.
- Manejo de valores ausentes (NaN) en la tabla de entrada.
- Soporte de intervenciones: incorpora filas de experimentos conocidos mediante lista de objetivos por fila o mascara booleana.
- Ensamblaje del resultado en un grafo aciclico dirigido, con decodificacion configurable (`thresh="f1"` por defecto o umbral numerico).
- Salida estructurada: objetos `Relation` con `kind`, `p` y vector `probs` de cinco clases; exportacion a DataFrame (`to_frame`, `to_frame(all_pairs=True)`).
- Analisis de estabilidad por subconjuntos cuando la tabla supera 2048 filas.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; no dispone de tool calling ni capacidades multimodales.

## Casos de uso

- Priorizacion de experimentos en laboratorio: el modelo devuelve un ranking de pares con probabilidad de enlace y direccion; los pares con `p` intermedia o etiqueta `undirected` son candidatos directos a validacion experimental, mientras que los de alta confianza pueden usarse para identificar y estimar efectos causales.
- Analisis de datos genomicos o de proteomica: con tablas de 2 a 50 variables (p. ej. senales de PKC/PKA/PIP3 en la documentacion) y cientos o miles de filas, se obtiene un grafo candidato de relaciones directas que orienta hipotesis antes de disenar intervenciones.
- Deteccion de variables de confusion en estudios observacionales: filtrar `r.kind == "confounded"` identifica pares que probablemente comparten una causa oculta (p. ej. ventas de helado y ahogamientos), lo que permite decidir que variables adicionales medir.
- Combinacion de datos observacionales y ensayos controlados: si parte de las filas provienen de experimentos con variables objetivo conocidas, se pasan como `interventions` para que el modelo no las trate como causas ocultas y corrija orientaciones que de otro modo saldrian invertidas.
- Ingenieria de features y seleccion de variables: el grafo de aristas directas permite descartar variables que solo actuan como mediadores (en a -> b -> c, el par a, c es `none`) y decidir que columnas incluir en un modelo predictivo downstream.
- Analisis de datos industriales o de negocio en CPU: al pesar 36 MB en fp32 y ejecutarse en CPU (~1 GB a 100 variables), puede integrarse en pipelines de analisis batch nocturno sin GPU, por ejemplo para monitorizar cambios de estructura entre lotes de datos.
- Control de calidad de datos tabulares: comparar grafos descubiertos sobre subconjuntos distintos de una tabla grande (>2048 filas) y revisar la estabilidad de cada arista para detectar regimenes heterogeneos o problemas de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pesos fp32 de 36 MB; el consumo dominante es la memoria de la tabla. La model card indica ~1 GB en CPU con 100 variables y ~3 GB con 200 variables, con crecimiento rapido respecto al numero de variables.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU, por lo que cualquier GPU consumer (p. ej. RTX 4090) es mas que suficiente en memoria si se quiere acelerar.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 9,1 M de parametros.
- Opciones de despliegue: libreria `axiom` instalada desde `git+https://huggingface.co/liminalplanes/axiom-discovery` (version >= 0.3.0, que carga los pesos de su propia release); sobre PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Se incluyen alternativas de la misma categoria (descubrimiento causal tabular) con datos basicos conocidos, sin comparacion numerica de rendimiento:

| Modelo | Enfoque | Parametros | Contexto / filas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom Discovery | Prediccion supervisada por pares, una pasada forward | 9,1 M | Subconjuntos de 2048 filas; 2-50 variables (hasta 100 en simulacion) | Apache-2.0 | Hugging Face (maxpagels/axiom-discovery) |
| NOTEARS | Optimizacion continua con restriccion de aciclicidad | sin parametros entrenados | Depende de la implementacion | codigo abierto (MIT, segun repo original; no verificado aqui) | Repositorio de investigacion |
| PC / GES | Algoritmos de busqueda basados en tests de independencia o score | sin parametros entrenados | Escalan peor con numero de variables | codigo abierto (varias implementaciones) | Librerias como causal-learn, pgmpy |
| GraN-DAG | Red neuronal con restriccion de acyclicidad | variable | Depende de la implementacion | codigo abierto | Repositorio de investigacion |

La diferencia estructural de Axiom Discovery es que sustituye la busqueda sobre grafos por una inferencia directa con probabilidades por par, a cambio de fijar en entrenamiento el rango de variables (2-50) y el tamano de subconjunto (2048 filas).

## Limitaciones y advertencias

- Las aristas, y especialmente las direcciones, deben tratarse como hipotesis ordenadas por confianza, no como veredictos; el propio autor lo advierte en la model card.
- Por debajo de ~100 filas los resultados son poco fiables; 256 filas o mas es el rango recomendado.
- Entrenado para 2-50 variables: por encima de 50 en datos reales no esta probado, y la memoria crece rapidamente (~1 GB a 100 variables, ~3 GB a 200 en CPU).
- Las filas de experimentos sin etiquetar se comportan como causas ocultas y pueden producir aristas erroneas o invertidas; hay que marcar todas las filas experimentales.
- Solo se detectan enlaces directos: en a -> b -> c, el par a, c se etiqueta como `none`; lo que cuenta como directo depende de que variables se incluyan en la tabla.
- Los datos lineales-gaussianos tienden a producir pares `undirected`, porque ambas direcciones encajan igual de bien; no es un fallo, sino una limitacion de identificabilidad de los datos.
- Riesgo de sesgo y de alucinacion: no aplica en el sentido de un LLM, pero existe riesgo de falsos positivos y de orientaciones erroneas que deben validarse contra conocimiento de dominio.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveat de versiones: instalaciones anteriores a 0.3.0 cargan los pesos de `main` y pueden dar resultados incorrectos sin error; hasta 1.0.0 el paquete se llamaba `axiom-causal` y debe desinstalarse antes de instalar el actual para evitar conflictos en la carpeta `axiom`.
- Llama a `discover` con datos sin estandarizar solo si se usa `axiom.preprocess`; el modelo estandariza cada columna como en entrenamiento.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/maxpagels/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Instalacion del paquete: https://huggingface.co/liminalplanes/axiom-discovery
- Paper referenciado en tags: arxiv:2609.11897 (https://arxiv.org/abs/2609.11897)
- Referencia metodologica citada en la model card: Lipton et al., 2014 (umbral Bayes-optimo de F1)
