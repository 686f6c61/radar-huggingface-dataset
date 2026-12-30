# hypneum-lab/micro-kiki-router-v4-minilm

## Resumen

Micro-Kiki Router v4 · MiniLM es una cabeza de clasificación multiclase (routing) publicada por hypneum-lab sobre el encoder `sentence-transformers/all-MiniLM-L6-v2`. El modelo recibe un embedding normalizado de 384 dimensiones (procedente de las frases pasadas por all-MiniLM-L6-v2) y devuelve 35 puntuaciones independientes, una por cada dominio de una taxonomía propia de la que no se publica el listado completo. La head se implementa como un MLP de dos capas (384 → 512 → 35) con activación GELU y sigmoide por salida, de modo que el modelo no produce una probabilidad conjunta que sume 1, sino una puntuación independiente por dominio.

Forma parte del proyecto Micro-Kiki, un router experimental que decide a qué dominio de conocimiento pertenece una consulta (los ejemplos de la model card muestran dominios como `iot`, `chat-fr`, `emc`, `spice`, `spice-sim` o `lua-upy`). El modelo es un clasificador pequeño, pensado para ser usado como filtro o router previo en un pipeline de recuperación y enrutado de consultas. La model card lo clasifica explícitamente como "routeur expérimental, contrôle exploratoire" y advierte que el informe con 46,42 % de precisión corresponde a una variante de 34 salidas y no a este modelo de 35 salidas, por lo que el rendimiento de este export no está medido con un conjunto de validación completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas (384 → 512 → 35) con GELU y sigmoide por salida, sobre embeddings de all-MiniLM-L6-v2 |
| Parametros totales | No disponible en la información proporcionada (orden de ~200.000 según las dimensiones de las capas) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el encoder base all-MiniLM-L6-v2 trabaja con secuencias cortas, pero no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés e inglés (`fr`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `router.safetensors` (safetensors) |
| Libreria / tags | pytorch, routing, sentence-transformers, text-classification |
| Dependencias en inferencia | torch, sentence-transformers, safetensors |
| Tamaño del repositorio | 0,0 GB según la plataforma |

## Arquitectura y entrenamiento

La pieza clasificadora es un MLP que toma un vector de 384 valores normalizados (el embedding generado por la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` de `all-MiniLM-L6-v2`), lo proyecta a una capa oculta de 512 unidades con activación GELU y produce 35 salidas, cada una pasada por una función sigmoide. En inferencia el dropout está desactivado. El autor indica que, al ser salidas sigmoides independientes, las puntuaciones pueden sumar más de 1; no hay softmax y por tanto no hay una distribución de probabilidad normalizada sobre las 35 clases.

El entrenamiento se describe en el repositorio fuente Micro-Kiki como 30 épocas sobre consultas muestreadas por dominio. El proyecto no publica el corpus de entrenamiento. Ha existido además una variante de 31 salidas (que espera 768 dimensiones y no está incluida en este export) y otra de 34 salidas a la que corresponde el informe de 46,42 % sobre 5.377 ejemplos; el autor aclara que ese informe no es asimilable a este modelo de 35 clases y que el batch completo de validación a 35 salidas no se ha recuperado. La verificación realizada se limita a seis consultas de control sobre CPU: coincidencia de scores entre el script `route.py` y una reconstrucción PyTorch del código original, y coincidencia de los tres primeros dominios.

## Capacidades

- Clasificación de una consulta de texto en una de 35 etiquetas de dominio (routing), con puntuaciones por clase.
- Uso como router previo para enrutar peticiones a herramientas, dominios de conocimiento o sub-agentes.
- Salida de top-k dominios mediante `route.rank(matriz, k=3)` si los embeddings ya se han calculado (matriz N × 384).
- Soporte multilingüe limitado a francés e inglés según las etiquetas declaradas.
- No genera texto: solo puntúa los embeddings que recibe.
- No realiza llamadas a herramientas, búsqueda web ni ejecución de código (la model card lo subraya explícitamente: "Il ne lance aucune simulation").
- No hay capacidad de razonamiento, herramientas, agentes ni visión.
- No hay modo de "thinking" ni etiquetas de razonamiento.

## Casos de uso

- Router previo en pipeline de RAG: pasar la consulta por all-MiniLM-L6-v2 y por este MLP para decidir qué sub-base de conocimiento consultar, reduciendo el número de recuperaciones a ejecutar.
- Despacho de consultas a herramientas: usar la etiqueta de mayor score (por ejemplo `spice` o `spice-sim`) para seleccionar el simulador o backend correspondiente antes de invocar scripts de simulación.
- Clasificación en entornos con recursos muy limitados: por el tamaño reducido de la head y de un MiniLM base, es viable ejecutarlo en CPU para filtros iniciales en entornos de desarrollo o edge con embeddings ya disponibles.
- A/B testing de taxonomía de dominios: analizar qué grupo de los 35 recibe cada consulta real en un corpus propio y detectar dominios ausentes o solapados antes de rediseñar la taxonomía.
- Filtrado de consultas irrelevantes: descartar peticiones que caigan por debajo de un umbral en las puntuaciones sigmoides (por ejemplo, top-1 score bajo) antes de pasar a un modelo grande más costoso.
- Trazabilidad y auditabilidad del enrutado: guardar el vector de puntuaciones a 35 dimensiones de cada petición como registro de decisión, útil para depurar errores de asignación en producción.
- Demostración y prototipado del enfoque de router con sentence-transformers: dado que no se publica el corpus de entrenamiento, encaja más en experimentación que en un despliegue estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un informe de 46,42 % sobre 5.377 ejemplos que corresponde a la variante de 34 salidas, no a este modelo de 35 salidas, y declara explícitamente que no hay validación completa recuperada para el export actual.

## Requisitos de hardware

- VRAM para inferencia: la head (384 → 512 → 35) ocupa un espacio despreciable; el encoder MiniLM L6 (~22,7 millones de parámetros en versión float32) ocupa alrededor de 90 MB, más el overhead de runtime (no medido en la información proporcionada).
- GPU recomendadas: cualquier GPU consumer es suficiente; también es ejecutable en CPU, como se describe en la verificación con `route.py`.
- Ejecución en GPU consumer: sí, el conjunto encoder + head cabe ampliamente en tarjetas con 4 GB de VRAM o menos.
- Opciones de despliegue: inferencia con `torch` y `sentence-transformers` según el script `route.py`; también es posible cargar `router.safetensors` desde Python con `safetensors` y hacer el forward en PyTorch. No se documentan integraciones con vLLM, TGI, Ollama o llama.cpp (este último es para modelos generativos, no aplica aquí).
- Latencia y throughput: no disponible. La model card no reporta medidas de latencia ni de throughput; se indica solo que la verificación se hizo en CPU con seis consultas.

## Comparativa con modelos similares

| Modelo | Tipo | Salidas / contexto | Licencia | Estado |
|---|---|---|---|---|
| Micro-Kiki Router v4 · MiniLM (este) | Head MLP sobre all-MiniLM-L6-v2 | 35 salidas (dominios), 384 dimensiones por entrada | Apache 2.0 | Pesos publicados en HF; sin validación completa del export |
| Micro-Kiki Router v4 (variante 34 salidas) | Head MLP sobre all-MiniLM-L6-v2 | 34 salidas | Apache 2.0 (proyecto fuente) | No es este export; cuenta con informe 46,42 % sobre 5.377 ejemplos |
| Micro-Kiki Router v4 (variante 31 salidas) | Head MLP sobre MiniLM | 31 salidas, entrada 768 dimensiones | Apache 2.0 (proyecto fuente) | No incluida en este export |
| all-MiniLM-L6-v2 (`sentence-transformers`) | Encoder de frases (base de este router) | Embeddings 384 d, secuencias cortas | Apache 2.0 | En Hugging Face; usado como encoder por este modelo |

No se han inspeccionado otros routers comparables en la información disponible; la comparativa se limita a las variantes del propio proyecto y al encoder sobre el que se apoya.

## Limitaciones y advertencias

- El propio autor lo califica como router experimental con control exploratorio; no hay validación completa del export a 35 salidas.
- El 46,42 % de precisión de la model card pertenece a la variante de 34 salidas y no debe citarse como resultado de este modelo de 35 salidas.
- Las salidas son sigmoides independientes, no un softmax: las puntuaciones no suman 1 y la etiqueta top-1 no implica una probabilidad calibrada.
- No se ha publicado el corpus de entrenamiento ni la taxonomía de las 35 etiquetas más allá de los ejemplos de la model card (`iot`, `chat-fr`, `emc`, `spice`, `spice-sim`, `lua-upy`, ...).
- En el ejemplo de la model card, la consulta sobre un condensador de desacoplamiento devuelve `electronics` fuera del top-3, lo que debe tenerse en cuenta para casos donde la asignación de dominio sea crítica.
- Idiomas limitados a francés e inglés según los metadatos; no hay garantía explícita de rendimiento en castellano.
- La licencia Apache 2.0 del proyecto fuente permite uso comercial, pero los pesos concretos de MiniLM proceden de un tercero (override de la revisión indicada) y las dependencias de runtime (torch, sentence-transformers) tienen sus propias licencias.
- El repositorio tiene tamaño 0,0 GB según la plataforma, lo que de facto indica que el contenido es fundamentalmente la head, no el encoder; la primera ejecución descarga MiniLM de internet.
- No se ha medido el rendimiento del export en datos nuevos; únicamente se ha comparado la salida con una reconstrucción PyTorch del código original sobre seis consultas.

## Enlaces

- Hugging Face: https://huggingface.co/hypneum-lab/micro-kiki-router-v4-minilm
- Repositorio fuente Micro-Kiki: https://github.com/hypneum-lab/micro-kiki
- Revisión de los archivos del export: https://github.com/hypneum-lab/micro-kiki/tree/7f2278bdf770574357a59287c41c6f4574600680/output/router-v4
- Script de entrenamiento original: https://github.com/hypneum-lab/micro-kiki/blob/7f2278bdf770574357a59287c41c6f4574600680/scripts/train_router_v4.py
- Informe de evaluación de la variante 34 dominios: https://github.com/hypneum-lab/micro-kiki/blob/0f425d5bd5a96937ddcf3f8a5b25bf3a15d3fc8b/results/router-v4-eval.json
- Encoder base, revisión indicada: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Encoder base, ficha general: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
