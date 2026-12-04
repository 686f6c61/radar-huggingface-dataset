# leochl/areals-geometry

## Resumen

AREALS geometry prior es un autoencoder de superficie enmascarado (masked surface autoencoder) desarrollado por Hassana Labs, diseñado para aprender una representación de geometría 3D sin ningún dato de simulación ni de campos físicos. El modelo codifica una superficie 3D en 256 tokens areales (areal tokens) y predice, en cualquier punto alrededor de la forma, la distancia sin signo a la superficie (unsigned distance field) y la línea normal de la superficie, incluso sobre partes que no se le han mostrado. Es el prior geométrico del proyecto AREALS (Large Geometry Models Are Priors For Fast Physics Pretraining).

Con solo 3.214.927 parámetros y un repositorio de 0,1 GB, es un modelo extremadamente compacto pensado como base de inicialización para modelos de campos superficiales (por ejemplo, presión sobre superficies de coches en dinámica de fluidos computacional). Su relevancia radica en que demuestra que un prior geométrico ligero, entrenado únicamente con mallas de Objaverse-XL, permite acelerar el preentrenamiento en dominios físicos donde los datos son escasos y caros.

La arquitectura es un transformer autoencoder sobre muestras de superficie, con un encoder de atención sobre 4.096 muestras y un decoder que combina lecturas de surfels y simetrías rígidas. La licencia es Apache-2.0 para los pesos y MIT para el código, lo que facilita su uso comercial e integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder sobre muestras de superficie (encoder con cross-attention + self-attention; decoder con atención a tokens y cabezas de distancia y normal) |
| Parametros totales | 3.214.927 entrenables (3.215.279 elementos en el state dict, incluyendo 352 buffers fijos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de texto; el encoder procesa 4.096 muestras de superficie y genera 256 tokens de ancho 192; el decoder atiende consultas arbitrarias |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo geométrico, no lingüístico) |
| Licencia | Apache-2.0 para los pesos; MIT para el código; las mallas de entrenamiento provienen de Objaverse-XL con sus licencias individuales |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El encoder recibe una superficie como muestras ponderadas por área (posición, normal unitaria y área). En cada pasada trabaja en el marco definido por el centroide ponderado por área y el radio RMS de la entrada, y extrae 4.096 muestras proporcionales al área. Un muestreo de puntos más lejanos (farthest-point sampling) selecciona 256 anclas, y cada ancla inicia un token de ancho 192 a partir de su posición y normal. Un bloque de cross-attention lee todas las muestras hacia los tokens y cuatro bloques de self-attention mezclan los tokens. La atención tiene 4 cabezas, codifica posiciones 3D con embeddings rotatorios y pondera cada clave por su área. Cada token conserva la posición, normal y área de celda de su ancla, de modo que el conjunto de tokens es también una regla de cuadratura sobre la superficie.

El decoder embebe un punto de consulta mediante características de Fourier de su posición en el marco de la forma y atiende a los tokens a través de dos bloques; las consultas nunca se atienden entre sí. Una cabeza produce la distancia (softplus) y otra produce la normal como matriz simétrica 3×3 n nᵀ, leída como su autovector principal, de modo que la normal es una línea sin signo. Compuertas aprendidas por consulta combinan estas cabezas con dos lecturas del conjunto de tokens: una lectura de surfels (trata 2.048 muestras de entrada como pequeños discos y es casi exacta donde la superficie fue vista) y una lectura de simetría (propaga la lectura de surfels a través de hasta 16 simetrías rígidas encontradas en la entrada visible). Un flag por forma indica al decoder si su entrada es la superficie completa.

El entrenamiento usó exclusivamente geometría: mallas de Objaverse-XL (subconjunto Sketchfab, primeros 76.000 objetos por sha256), con 75.211 mallas convertidas y 789 fallidas. Cada malla aporta 16.384 muestras de superficie uniformes por área y 32.768 puntos de consulta con su distancia sin signo exacta punto-triángulo y la normal de la cara más cercana. El split es 90/5/5 por hash. Se ocultaron 19 de 32 parches farthest-point de cada superficie (configuración del 60%) y se mostró el 10% de los ejemplos completos. Las consultas de entrenamiento fueron 70% cerca de la superficie (desplazamiento a lo largo de la normal con desviación estándar de 0,04 radios RMS) y 30% uniformes en la caja envolvente ampliada en 0,2 radios RMS. Cada forma de entrenamiento se giró con una rotación 3D uniformemente aleatoria y se invirtió el signo de cada normal de entrada con probabilidad 0,5.

## Capacidades

- Codificación de superficies 3D en 256 tokens areales de ancho 192, con posición, normal y peso de área por token.
- Predicción de distancia sin signo (UDF) a la superficie en cualquier punto del espacio alrededor de la forma.
- Predicción de la línea normal de la superficie (sin signo) en cualquier punto de consulta.
- Predicción sobre superficies parcialmente ocultas: los resultados describen la forma completa aunque se oculte el 60% de la superficie.
- Detección y explotación de simetrías rígidas (reflexiones, rotaciones y traslaciones entre partes repetidas) hasta 16 simetrías.
- Invariancia a unidades, posición, escala y orientación: el modelo trabaja en el marco propio de la entrada.
- Salida de distancia normalizada por el radio RMS de la entrada.
- Salida del tensor proyector n nᵀ de la normal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente geométrico.

## Casos de uso

- Inicialización de modelos de campos superficiales para CFD: se fine-tunea añadiendo columnas de entrada de valores de campo y una cabeza de campo (paquete `areal_tokens.field`), como demuestra el modelo derivado leochl/areals-drivaerml sobre presión en superficies de coches; el prior geométrico reduce los datos de simulación necesarios.
- Reconstrucción de superficies a partir de nubes de puntos parciales: dado un escaneo incompleto, el modelo predice distancias y normales sobre la forma completa gracias a su entrenamiento con el 60% de la superficie oculta.
- Extracción de características geométricas para modelos downstream: los 256 tokens areales sirven como entrada compacta a clasificadores, segmentadores o modelos de campo.
- Detección de simetrías en mallas 3D: la lectura de simetría identifica hasta 16 transformaciones rígidas entre partes repetidas, útil en ingeniería inversa y CAD.
- Generación de reglas de cuadratura sobre superficies: al conservar área por token, el conjunto de tokens actúa como regla de cuadratura para integrar campos sobre la superficie.
- Preprocesamiento en pipelines de simulación física: estimar normales y distancias firmes para inicializar solvers de elementos finitos o volúmenes implícitos.
- Evaluación de calidad de mallas: comparar la UDF predicha con la distancia exacta para detectar agujeros, ruido o inconsistencias en escaneos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 1.785 mallas de validación en su orientación almacenada, con el 60% de cada superficie oculta:

| Configuracion de normales | nRMSE de distancia | Error de normal |
|---|---|---|
| Signos invertidos (esperado en inferencia) | 0,0834 | 19,02° |
| Signos almacenados | 0,1208 | 21,39° |

No se han publicado resultados de benchmarks comparativos con otros modelos geométricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (3,2 M de parámetros en fp32 ocupan unos 13 MB); el consumo real depende del número de muestras de superficie (4.096 en entrenamiento) y de consultas (Q), que dominan el uso de memoria por atención.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 permiten procesar lotes grandes de consultas y mallas en paralelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM para lotes moderados; incluso CPU es viable para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el paquete `areal_tokens` 0.6.0 (preset `configs/symmetry.json`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREALS geometry prior (este) | 3,2 M | 4.096 muestras de superficie, 256 tokens | UDF y normales, superficies parciales | Apache-2.0 (pesos), MIT (código) | Hugging Face |
| leochl/areals-drivaerml | no disponible | mismo encoder, añade campo | Presión superficial en coches (CFD) | no disponible | Hugging Face |
| Otros modelos de UDF / reconstrucción implícita | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Modelo puramente geométrico: no procesa texto, no tiene capacidades lingüísticas ni de razonamiento simbólico.
- La normal predicha es una línea sin signo; para obtener orientación consistente hay que resolver el signo por otros medios.
- El rendimiento depende de la calidad y densidad de las muestras de superficie; mallas con agujeros grandes o topologías no vistas pueden degradar las predicciones.
- Entrenado con el subconjunto Sketchfab de Objaverse-XL (primeros 76.000 objetos): posible sesgo hacia las categorías y estilos de modelado presentes en esa colección.
- Las mallas de entrenamiento conservan sus licencias individuales de Objaverse-XL; la licencia Apache-2.0 cubre los pesos, no los datos de entrenamiento.
- Riesgo de alucinación geométrica: en regiones alejadas de la superficie o con simetrías ambiguas, la lectura de simetría puede imponer estructuras incorrectas.
- El flag por forma que indica si la entrada es completa debe configurarse correctamente; un valor erróneo altera las predicciones.
- No hay cuantizaciones publicadas ni soporte de despliegue en servidores de inferencia estándar; la integración requiere el código propio del proyecto.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa aún muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/leochl/areals-geometry
- Modelo derivado (presión superficial en coches): https://huggingface.co/leochl/areals-drivaerml
- Paper AREALS: https://arxiv.org/abs/2611.02066
- Paper Objaverse-XL: https://arxiv.org/abs/2307.05663
- Dataset Objaverse-XL: https://huggingface.co/datasets/allenai/objaverse-xl
- Código: https://github.com/leochlon/areals_model_experiments
- Issues: https://github.com/leochlon/areals_model_experiments/issues
