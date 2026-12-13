# JuicyKaraageNo1/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece (release B2.6) es un sistema de visión por computador compuesto por dos modelos ONNX de pequeño tamaño cuyo objetivo es detectar y reconocer cartas del juego de cartas coleccionables One Piece Card Game en fotogramas de vídeo de partidas. Lo desarrolla el usuario JuicyKaraageNo1 como proyecto fan no oficial, sin vinculación con Bandai ni con ningún editor, y forma parte del motor del proyecto Kenbunshoku, una extensión de Chrome con licencia Apache-2.0 que muestra el arte oficial de una carta cuando el usuario pasa el puntero sobre ella en un vídeo de YouTube o Twitch.

El sistema no es un modelo generativo de lenguaje: se compone de un detector de objetos YOLOX-Nano (3,7 MB, fp32, dos clases: cara y dorso de carta) y un reconocedor de imagen MobileNetV3-Small con proyección (4,0 MB, fp32) que convierte un recorte de carta en un vector de 128 dimensiones. La identificación se resuelve por búsqueda de similitud contra un banco de 5.781 vectores correspondientes a 5.794 cartas del catálogo, agrupadas en 2.998 identidades que unifican las distintas impresiones de una misma carta.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de detección más recuperación de imágenes ejecutable en el navegador con pesos de apenas 7,7 MB en total, entrenado con el toolkit open source cardvision (ryangswe/riftsight-vision) y con umbrales de aceptación publicados y versionados (tau 0,62, delta 0,05, reintento por rotación activado). El proyecto está en iteración activa: la release B2.6 añade 292 impresiones desde B2 en cinco pasos incrementales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: detector YOLOX-Nano (detección de objetos) y reconocedor MobileNetV3-Small con capa de proyección (extracción de características) |
| Parametros totales | No disponible (pesos de 3,7 MB el detector y 4,0 MB el reconocedor en fp32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos publicados son fp32 en formato ONNX |
| Idiomas soportados | No disponible como idioma de modelo; el catálogo incluye nombres de carta en inglés y algunas impresiones solo en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (detector.onnx, recognizer.onnx) más ficheros JSON auxiliares (bank.json, catalog.json, accept.json, release.json) |

## Arquitectura y entrenamiento

El sistema es una arquitectura en cascada de dos etapas. La primera etapa es un detector YOLOX-Nano con dos clases (cara de carta y dorso de carta) que devuelve caja, puntuación y clase sobre el fotograma completo. La segunda etapa recorta la cara detectada y la pasa por un reconocedor basado en MobileNetV3-Small con una proyección final que produce un embedding de 128 valores. La identificación final se hace por similitud contra el banco de vectores, aplicando una regla de aceptación fija: umbral tau de 0,62, margen delta de 0,05 entre el mejor candidato y el segundo, y reintento con rotación.

El entrenamiento se realizó con el toolkit cardvision (paquete de Python en PyPI y runtime TypeScript cardvision-browser). Los datos de desarrollo citados en la model card son 23 fotogramas etiquetados de entrenamiento y 400 escenas generadas sintéticamente; las comprobaciones de cada release incremental se hicieron sobre esos datos de desarrollo y sobre 200 impresiones de referencia no vistas por el reconocedor, no sobre un conjunto de test reservado. Las etiquetas están en el dataset kenbunshoku-onepiece-labels. No se documentan en la información disponible el número de tokens ni detalles de RLHF/DPO, por tratarse de modelos de visión.

## Capacidades

- Detección de cartas en fotogramas de vídeo de partidas, con caja delimitadora, puntuación de confianza y clasificación entre cara y dorso.
- Reconocimiento de la identidad de la carta a partir de un recorte de su cara, mediante embedding de 128 dimensiones y búsqueda de similitud sobre 5.781 vectores.
- Agrupación por identidad: unifica una carta con sus distintas impresiones (2.998 identidades sobre 5.794 entradas de catálogo) y trata todas las variantes de las cartas DON!! como una sola identidad.
- Reintento con rotación para cartas giradas en el fotograma.
- Ejecución en navegador mediante runtime ONNX y TypeScript, orientada a la extensión de Chrome Kenbunshoku.
- No genera imágenes ni texto: solo detecta y nombra cartas; no se incluye arte de carta en el repositorio.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Extensión de navegador para vídeos de partidas: al pasar el puntero sobre una carta en un vídeo de YouTube o Twitch, el sistema detecta la carta, la reconoce contra el banco y muestra su arte oficial; es el caso de uso para el que se diseñó el modelo y el que justifica su tamaño reducido.
- Herramienta de anotación asistida para creadores de contenido: permite generar automáticamente listas de cartas presentes en un vídeo de partida, reduciendo el trabajo manual de etiquetado de cubiertas y descripciones.
- Indexación y búsqueda de partidas por carta: al reconocer identidades de forma consistente, se puede construir un índice de qué cartas aparecen en cada vídeo y habilitar búsquedas del tipo "partidas donde aparece esta carta".
- Análisis de metajuego y estadísticas: agregando las identidades reconocidas a lo largo de un corpus de vídeos se pueden estimar frecuencias de uso de cartas, siempre que se valide la precisión sobre el conjunto concreto.
- Aplicaciones de acompañamiento en directo: integrado en un runtime de escritorio o web, puede mostrar información de la carta mientras se reproduce una partida en streaming, con la latencia propia de dos modelos de pocos megabytes.
- Prototipado de pipelines de recuperación de imágenes: el par detector más reconocedor con banco de embeddings sirve como plantilla reproducible para otros juegos de cartas, reutilizando el toolkit cardvision y sustituyendo catálogo y banco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo de visión especializado. La model card sí reporta comprobaciones internas de desarrollo, no equivalentes a un test reservado:

| Comprobacion | Resultado reportado |
|---|---|
| Repetición de B2.6 frente a B2.5 sobre fotogramas etiquetados | 408 eventos de hover, 0 cambios |
| Repetición de B2.6 frente a B2.5 sobre escenas generadas | 4.064 eventos, 0 cambios |
| Reconocimiento de las cartas nuevas en escenas generadas | 200 escenas generadas a partir de imágenes oficiales de las impresiones añadidas; la información disponible se corta en "1.865 r" y no permite leer el resultado completo |
| Medición de precisión sobre conjunto reservado para B2.6 | No realizada; las cifras de la model card corresponden a B2 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos suman 7,7 MB en fp32 (3,7 MB el detector y 4,0 MB el reconocedor), más el banco de 5.781 vectores de 128 dimensiones, que ocupa del orden de unos pocos megabytes.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con ONNX Runtime, y en GPU cualquier modelo consumer es sobradamente suficiente (RTX 3060, RTX 4090, etc.).
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluido el propio navegador mediante el runtime TypeScript del proyecto.
- Opciones de despliegue: ONNX Runtime (Python o JavaScript/TypeScript), runtime cardvision-browser para páginas web, y la extensión de Chrome Kenbunshoku como integración de referencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de detección y reconocimiento de cartas de One Piece Card Game con pesos publicados y licencia abierta. Como referencia de categoría, el sistema se sitúa frente a alternativas genéricas:

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kenbunshoku One Piece B2.6 | Detección YOLOX-Nano + reconocimiento MobileNetV3-Small | 7,7 MB (fp32, ONNX) | Apache-2.0 | Hugging Face |
| Detectores de objetos genéricos (p. ej. YOLO estándar) | Detección de objetos | Mayor, según variante | Varía según versión | Amplia |
| Modelos de recuperación de imágenes genéricos (CLIP y similares) | Embedding imagen-texto | Cientos de MB | Varía | Amplia |

La comparación directa de rendimiento con estas alternativas no está disponible, ya que no se han publicado métricas equivalentes sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Proyecto fan no oficial: no está afiliado ni respaldado por Bandai ni por ningún editor; los nombres y artes de las cartas pertenecen a sus titulares.
- No es un modelo generativo: no produce imágenes ni texto; solo detecta y nombra cartas, y no incluye arte de carta en el repositorio.
- Las cifras de precisión citadas corresponden a la release B2 y no se han vuelto a medir en B2.6 sobre el conjunto reservado; pesos y vectores idénticos no garantizan salidas idénticas tras añadir cartas o corregir grupos de identidad.
- Las comprobaciones de las releases incrementales se hicieron sobre datos de desarrollo (23 fotogramas etiquetados y 400 escenas generadas) y no establecen la precisión de la extensión sobre las cartas añadidas.
- El reconocimiento devuelve una identidad, no una impresión concreta: la imagen que muestre una aplicación puede corresponder a otra impresión de la misma carta.
- El catálogo incluye algunas impresiones solo en japonés, pero la model card aclara explícitamente que eso no constituye una declaración de soporte de cartas japonesas.
- Trece cartas del catálogo no tienen arte y están ausentes del banco, por lo que no pueden reconocerse.
- La información sobre idiomas soportados como modelo no está disponible; no hay evaluación multilingüe.
- Licencia Apache-2.0 para los pesos, sin restricciones de uso comercial documentadas en la información disponible, pero con la salvedad de que los derechos sobre nombres y artes de cartas son de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuicyKaraageNo1/kenbunshoku-onepiece
- Repositorio del proyecto Kenbunshoku (extensión de Chrome): https://github.com/ryangswe/kenbunshoku
- Toolkit de entrenamiento cardvision: https://github.com/ryangswe/riftsight-vision
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
