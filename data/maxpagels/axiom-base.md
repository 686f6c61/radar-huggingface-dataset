# maxpagels/axiom-base

## Resumen

Axiom Discovery (publicado en Hugging Face como `maxpagels/axiom-base`) es un modelo de descubrimiento causal para datos tabulares desarrollado por maxpagels (proyecto Liminal Planes). No es un modelo de lenguaje: recibe una tabla completa (filas x variables) y, en un unico pase forward, etiqueta cada par de variables con una relacion causal (`causes`, `caused_by`, `undirected`, `confounded` o `none`), acompanada de probabilidades, y ensambla el resultado en un grafo aciclico dirigido.

El modelo es muy compacto: 11.933.003 parametros en safetensors fp32 (unos 48 MB de pesos, 0,2 GB de repositorio). Su interes radica en que sustituye el analisis causal clasico (basado en tests de independencia condicional y busquedas combinatorias sobre DAGs) por una prediccion neuronal directa sobre la tabla, con soporte explicito de valores faltantes (NaN) y de filas procedentes de experimentos conocidos (intervenciones).

Es relevante ahora porque el descubrimiento causal es una pieza clave en analisis de datos cientificos, epidemiologia, biologia de sistemas y analitica empresarial, y este modelo ofrece una via practica y ligera (CPU incluida) para generar hipotesis causales revisables, aun con las cautelas que el propio autor senala sobre la fiabilidad de las direcciones de las aristas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propietaria de la libreria `axiom` (no disponible el detalle interno en la informacion proporcionada) |
| Parametros totales | 11.933.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; opera sobre tablas de 2 a 50 variables (probado hasta 100 en datos simulados) y 256 filas o mas recomendadas (usable desde ~100; por encima de 2048 se promedian subconjuntos aleatorios) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32 safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de red, capas, mecanismo de atencion o agregacion). Lo que si se documenta es su funcionamiento a nivel de interfaz: el modelo procesa una matriz completa de datos tabulares y produce, para cada par de variables, una distribucion de probabilidad sobre cinco tipos de relacion causal (`none`, `causes`, `caused_by`, `undirected`, `confounded`). La decodificacion del grafo es en dos etapas: primero decide si existe arista (por defecto con umbral Bayes-optimo de F1 sobre P(causes)+P(caused_by)+P(undirected), con guarda para grafo vacio, segun Lipton et al., 2014; o bien MAP de 3 vias `none`/`linked`/`confounded` escalado por un umbral numerico), y despues decide la direccion solo si una direccion supera 0,5 de la probabilidad de enlace y mantiene el grafo aciclico; en caso contrario, la arista queda como `undirected`.

El entrenamiento se realizo sobre datos tabulares con variables entre 2 y 50, con soporte de valores faltantes y de filas intervenidas (procedentes de experimentos). No se especifican en la informacion proporcionada el numero de tokens/ejemplos, la composicion del dataset ni si hubo RLHF/DPO (no aplicable en el sentido habitual). El preprocesado estandariza cada columna como en entrenamiento y expone la funcion `axiom.preprocess` para no pasar entradas en crudo. El modelo referencia el paper arXiv:2609.11897.

## Capacidades

- Descubrimiento causal sobre datos tabulares en un unico pase forward sobre la tabla completa.
- Clasificacion de cada par de variables en cinco categorias con probabilidades calibradas (`probs` suman 1).
- Deteccion de relaciones confundidas (sin arista directa pero con causa comun oculta).
- Manejo de valores faltantes (NaN) de forma nativa.
- Soporte de intervenciones: etiquetado de filas procedentes de experimentos mediante lista por fila o mascara booleana (n, d).
- Construccion de un grafo aciclico dirigido a partir de las relaciones decodificadas.
- Gestion de tablas grandes: division en subconjuntos aleatorios de 2048 filas y promedio de predicciones, con conservacion de predicciones por subconjunto para analisis de estabilidad.
- Escalado a un mayor numero de variables en datos simulados (hasta 100 sin perdida de precision reportada).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni agentes: es una herramienta estadistica especializada.

## Casos de uso

- Analisis exploratorio en biomedicina: dada una tabla de expresion de proteinas o marcadores (por ejemplo, PKA, PKC, PIP3), el modelo propone un grafo de relaciones causales directas que el investigador puede contrastar con la literatura y priorizar para experimentos de validacion.
- Epidemiologia observacional: con datos de exposiciones y desenlaces (tabaquismo, alquitran en pulmones), el modelo distingue aristas directas de pares confundidos (ventas de helado y ahogamientos, con la temperatura como causa oculta), lo que ayuda a decidir que covariables incluir en un modelo de ajuste.
- Diseno de experimentos: las parejas marcadas como `undirected` o con baja probabilidad se usan como candidatas para intervenciones dirigidas, aprovechando el soporte de filas experimentales etiquetadas para refinar el grafo.
- Identificacion de efectos causales: las aristas con alta confianza (`g.edges`) alimentan pipelines de identificacion y estimacion de efectos causales (por ejemplo, ajuste por backdoor) en analitica de negocio o ciencias sociales.
- Analitica industrial y de procesos: sobre tablas de sensores y variables de proceso, el modelo genera hipotesis de dependencia directa entre variables para diagnostico de fallos y optimizacion, con coste computacional minimo (ejecutable en CPU).
- Investigacion metodologica: como baseline neuronal ligero para comparar con algoritmos clasicos de descubrimiento causal (PC, GES, LiNGAM) en conjuntos tabulares simulados y reales, gracias a su licencia Apache 2.0 y su reducido tamano.
- Analisis de estabilidad: el modo de subconjuntos multiples permite estudiar la robustez de las aristas en tablas grandes, comparando predicciones entre subconjuntos de 2048 filas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta indicaciones cualitativas: buen comportamiento con 256 filas o mas (usable desde ~100, poco fiable por debajo), entrenamiento con 2-50 variables y mantenimiento de precision hasta 100 variables en datos simulados, sin pruebas en datos reales por encima de 50 variables.

## Requisitos de hardware

- Pesos en fp32 de aproximadamente 48 MB; el modelo completo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- VRAM estimada para inferencia: inferior a 1 GB para los pesos; el consumo real depende del numero de variables y filas. La model card indica ~1 GB de RAM en CPU con 100 variables y ~3 GB con 200 variables.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de memoria libre es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: paquete Python `axiom` instalable desde el repositorio de Hugging Face (`pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"`), con API `Axiom.from_pretrained(...)` y `model.discover(df)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom Discovery (axiom-base) | Descubrimiento causal tabular neuronal | 11,9 M | Tablas de 2-50 variables (hasta 100 en simulacion), desde ~100 filas | Apache 2.0 | Hugging Face + paquete pip |
| Algoritmos clasicos (PC, GES, LiNGAM) | Descubrimiento causal estadistico | no aplica | Depende de tests de independencia y del numero de variables | Variada (implementaciones libres) | Bibliotecas como causal-learn, lingam |
| Modelos de lenguaje de proposito general | Generacion de texto y codigo | Miles de millones | Ventanas de contexto de miles de tokens | Variada | Amplia |

No se dispone de comparaciones cuantitativas publicadas entre Axiom Discovery y estos metodos en la informacion proporcionada; la comparativa es, por tanto, cualitativa y basada en la naturaleza del modelo.

## Limitaciones y advertencias

- Las aristas, y especialmente sus direcciones, deben tratarse como hipotesis ordenadas que hay que contrastar, no como un veredicto; el propio autor lo advierte.
- Los pares claramente enlazados pero con direccion ambigua se devuelven como `undirected`; en datos lineal-gaussianos ambas direcciones encajan igual de bien.
- Solo se detectan enlaces directos: en una cadena a -> b -> c, el par (a, c) se marca como `none` aunque exista efecto indirecto; el resultado depende de que variables se incluyan en la tabla.
- Las filas procedentes de experimentos deben etiquetarse todas; las no etiquetadas actuan como causas ocultas y pueden producir aristas erroneas o invertidas.
- Por debajo de ~100 filas los resultados son poco fiables; por encima de 2048 filas se promedian subconjuntos aleatorios, lo que puede ocultar heterogeneidad.
- No se ha probado en datos reales con mas de 50 variables; el consumo de memoria crece rapidamente con el numero de variables (~1 GB en CPU con 100, ~3 GB con 200).
- Riesgo de alucinacion en el sentido de proponer relaciones espurias: la salida es probabilistica y debe validarse con conocimiento de dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datos tabulares, puede heredar sesgos de la distribucion de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del paquete `axiom` y del repositorio de pesos.
- Caveat de versiones: en versiones anteriores a 0.3.0 los pesos se cargaban siempre de `main`, lo que podia dar resultados incorrectos sin error; se recomienda actualizar o fijar la version. Hasta la 1.0.0 el paquete se llamaba `axiom-causal` y ambos no deben coexistir instalados.
- No es un modelo linguistico: no soporta generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-base
- Repositorio del paquete (instalacion): https://huggingface.co/liminalplanes/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Paper referenciado: arXiv:2609.11897 (https://arxiv.org/abs/2609.11897)
- Referencia metodologica citada en la model card: Lipton et al., 2014 (umbral Bayes-optimo de F1)
