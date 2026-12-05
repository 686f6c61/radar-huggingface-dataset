# iaac-maai/2627-t1-aim1-g02-ifc-check-graph-autoencoder

## Resumen

El modelo `2627-t1-aim1-g02-ifc-check-graph-autoencoder` es un autoencoder de grafos (GCN) desarrollado por el equipo 2 del hackathon de la asignatura AI Methods I del Master in AI for Architecture (MaAI) del IAAC Barcelona, en noviembre de 2026. Resuelve un problema concreto del sector AEC (arquitectura, ingeniería y construcción): detectar elementos IFC (Industry Foundation Classes) atípicos en modelos BIM y encontrar elementos geométricamente similares dentro de un proyecto.

La entrada es directamente la geometría 3D del elemento IFC, convertida en una nube de 1.024 puntos y un grafo kNN de 16 vecinos, sin usar clase IFC, nombre ni propiedades. El modelo reconstruye la forma y mide el error de reconstrucción (Chamfer cuadrado) como puntuación de anomalía, además de producir un vector latente de 32 dimensiones para búsqueda de similitud.

Es relevante como ejemplo de aplicación de aprendizaje profundo sobre geometría nativa BIM en lugar de renders 2D, aunque sus resultados de detección de anomalías son limitados (ROC AUC 0,534), inferiores a una línea base CNN sobre renders 2D. El modelo tiene 1.745.184 parámetros y se distribuye en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph autoencoder con 3 capas GCNConv en el encoder y MLP en el decoder |
| Parametros totales | 1.745.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | academic-coursework-only (license: other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El encoder está compuesto por tres capas de convolución de grafos (`GCNConv`) con dimensiones 3 → 64 → 128 → 128 y activación ReLU, seguidas de un pooling global de media y una capa lineal que proyecta a un vector latente de 32 dimensiones. El decoder es un MLP con capas 32 → 256 → 512 → 1.024 × 3 que genera la nube de 1.024 puntos reconstruida. La función de pérdida es la distancia de Chamfer simétrica al cuadrado, calculada sobre un subconjunto fijo de 256 puntos para limitar el uso de memoria en CPU.

El entrenamiento se realizó en CPU con el optimizador Adam (learning rate 1e-3, weight decay 1e-5), batch size 4 y 30 épocas, sobre 4.434 grafos de entrenamiento y 833 de validación, todos pertenecientes a 18 clases IFC normales. El checkpoint exportado corresponde a la época 29, con la menor distancia de Chamfer de validación (0,0158). El preprocesado convierte cada elemento IFC en una malla triangular con IfcOpenShell, muestrea 1.024 puntos en la superficie (ponderado por área, semilla 42), centra y escala la nube a la esfera unitaria y construye un grafo kNN con 16 vecinos por punto (16.384 aristas). Los datos provienen de IFCNetCore (Emunds et al. 2021, arXiv 2106.09712), con 7.930 archivos IFC de una sola clase en 20 categorías; se convirtieron 7.927 (99,96 %).

## Capacidades

- Extracción de características geométricas de elementos IFC en forma de vector latente de 32 dimensiones.
- Detección de anomalías geométricas mediante error de reconstrucción (Chamfer cuadrado).
- Búsqueda de similitud entre elementos comparando vectores latentes (P@5 de 0,386 frente a 0,06 aleatorio).
- Reconstrucción de nubes de puntos de 1.024 puntos a partir del vector latente.
- Funcionamiento exclusivo sobre geometría: no utiliza clase IFC, nombre ni propiedades como entrada.
- Inferencia en CPU y exportación a ONNX, con un servidor de demo desplegado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Control de calidad de modelos BIM: procesar los elementos de un proyecto IFC y marcar los que superan el umbral de anomalía (0,039336) para revisión manual por parte del equipo de modelado.
- Detección de errores de modelado: elementos reconstruidos como formas genéricas (por ejemplo, escaleras que vuelven como blobs) señalan geometrías que no encajan en los patrones aprendidos de las 18 clases normales.
- Búsqueda de elementos similares: usar el vector latente de 32 dimensiones para localizar elementos con proporciones parecidas (alto y estrecho, plano, curvado) dentro de una biblioteca BIM, útil para reutilizar familias o detectar duplicados.
- Clasificación asistida por similitud geométrica: como paso previo a un etiquetado manual, ordenar candidatos por cercanía en el espacio latente y reducir el número de revisiones.
- Filtrado previo en pipelines de conversión IFC: integrar el modelo ONNX en un servicio que reciba la malla del elemento y devuelva puntuación y vector latente, con un coste de cómputo bajo en CPU.
- Docencia e investigación en geometría BIM: servir de base reproducible para experimentos de autoencoders sobre grafos con IFCNetCore, ya que el código de preprocesado y entrenamiento está publicado.
- Demo interactiva: el endpoint público permite probar la puntuación y la búsqueda de similitud sobre elementos concretos, con un arranque de unos 50 s en la instancia gratuita.

## Benchmarks y rendimiento

| Entrada | Modelo | ROC AUC | Precision | Recall | P@5 (similitud) |
|---|---|---|---|---|---|
| Renders 2D | conv_64 (CNN) | 0,891 | 0,467 | 0,627 | 0,534 |
| Nube de puntos 3D | PointNet AE (pn_64) | 0,586 (kNN 0,739) | 0,268 | 0,308 | 0,465 |
| Grafo IFC | GCN AE (este modelo) | 0,534 | 0,231 | 0,217 | 0,386 |

- kNN: puntuación alternativa de anomalía basada en la distancia coseno media del vector latente a sus 5 elementos normales de entrenamiento más cercanos.
- P@5: proporción de los 5 elementos más similares (por vector latente) que comparten la misma clase IFC. Línea base aleatoria: 0,06; coordenadas de puntos en bruto: 0,380.
- En el umbral, el modelo marca el 22 % de los elementos inusuales y el 5 % de los normales.
- Conjunto de test: 2.377 elementos, de los cuales 143 son anomalías.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1,7 M de parámetros y se entrenó y ejecutó en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU consumer como RTX 4090 o RTX 3060 solo aportaría mejoras marginales de latencia.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), servidor propio según el código del repositorio (`02_model_server/`), o integración en un servicio Python con IfcOpenShell para el preprocesado.
- Latencia y throughput: no disponibles de forma cuantificada; el autor indica que el entrenamiento de 30 épocas se completó en un portátil con CPU y que la demo gratuita tarda unos 50 s en la primera petición por el arranque en frío de la instancia.

## Comparativa con modelos similares

| Modelo | Entrada | Parámetros | ROC AUC | P@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GCN AE (este modelo) | Grafo IFC (1.024 puntos, kNN 16) | 1.745.184 | 0,534 | 0,386 | academic-coursework-only | ONNX en Hugging Face, código en GitHub |
| conv_64 (CNN) | Renders 2D | no disponible | 0,891 | 0,534 | no disponible (línea base del mismo trabajo) | no disponible |
| PointNet AE (pn_64) | Nube de puntos 3D | no disponible | 0,586 (kNN 0,739) | 0,465 | no disponible (línea base del mismo trabajo) | no disponible |

No se dispone de datos de otros modelos públicos de detección de anomalías sobre IFC para una comparación externa.

## Limitaciones y advertencias

- Rendimiento de detección de anomalías bajo: ROC AUC de 0,534, cercano a la diagonal, e inferior a las líneas base CNN sobre renders 2D (0,891) y PointNet sobre nubes de puntos (0,586).
- Recall bajo (0,217): los elementos inusuales de forma simple, como barandillas delgadas, puntúan por debajo del umbral y no se detectan.
- La búsqueda de similitud agrupa por proporciones geométricas más que por clase IFC (P@5 de 0,386), por lo que no debe usarse como clasificador.
- El modelo solo ve geometría; ignora semántica, propiedades y metadatos del elemento, lo que limita su utilidad en tareas que dependan de ellos.
- Entrenado únicamente con 18 clases normales de IFCNetCore; su comportamiento fuera de esa distribución no está caracterizado.
- El conjunto de datos IFCNet no declara licencia y se usó solo para trabajo académico no comercial; el modelo no se re-sube con los datos.
- Licencia `academic-coursework-only`: restringe el uso a trabajos de curso académico y no permite uso comercial en producción.
- Entrenamiento corto (30 épocas, CPU) con la curva de pérdida aún descendente; el autor reconoce que un entrenamiento más largo podría mejorar los resultados.
- Preprocesado dependiente de IfcOpenShell y de los ajustes exactos de `config.json`; usar otra configuración invalida las puntuaciones y los umbrales.
- Riesgo de falsos positivos y negativos en producción: en el umbral se marcan el 5 % de los elementos normales como anómalos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g02-ifc-check-graph-autoencoder
- Demo / API: https://hackathon-team2-ifcnet.onrender.com
- Código en GitHub: https://github.com/iaac-maai/hackathon-team2-ifcnet
- Paper de IFCNetCore (Emunds et al. 2021): https://arxiv.org/abs/2106.09712
