# Mistletoedw98dee/sourubi-lite

## Resumen
sourubi-lite es un modelo ligero de asignación de furigana (lecturas en hiragana) para texto japonés con kanji, desarrollado por el usuario Mistletoedw98dee. No es una red neuronal: es un modelo de lattice basado en diccionario con pesos entrenados mediante un campo aleatorio condicional (CRF), que combina un léxico de aproximadamente 389.000 palabras con pesos de transición y de contexto para elegir la segmentación y la lectura más probable. Su objetivo es resolver la conversión de kanji a hiragana (G2P japonés) en entornos sin servidor de inferencia.

Su relevancia radica en el despliegue: se distribuye como un único archivo binario propio (`.srb`) de 3,9 MB sin comprimir o 1,59 MB en gzip, y se ejecuta mediante la librería JavaScript `sourubi-lite` en navegador, Node.js y Cloudflare Workers, sin dependencias de Python ni de Transformers. El modelo se anuncia con tasas de acierto del 96,73 % en texto de lectura en voz alta (ROHAN4600), 99,60 % en texto general y 99,57 % en resúmenes de artículos técnicos, aunque el autor advierte que parte de las referencias de evaluación y de los datos de entrenamiento fueron generadas por IA y no revisadas por personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lattice de diccionario con pesos entrenados por CRF; no es una red neuronal |
| Parametros totales | No disponible (no es un modelo de parámetros; el tamaño del artefacto es de 3.895.753 bytes sin comprimir y 1.586.892 bytes en gzip) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de lattice por frase, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (el formato propio `.srb` no admite cuantización) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | `sourubi-lite-model-terms`; el archivo del modelo hereda las condiciones de IPADIC (términos de NAIST) y SudachiDict (Apache 2.0, con partes de UniDic bajo BSD 3-Clause); las partes no derivadas del diccionario y la librería JavaScript son MIT |
| Formato de pesos | `.srb` (formato binario propio, no pickle; no ejecuta código al cargarse); distribución en `sourubi-lite.srb` y `sourubi-lite.srb.gz` |

## Arquitectura y entrenamiento
El modelo genera candidatos de lectura a partir de un diccionario de unas 389.000 palabras extraído de IPADIC y SudachiDict (con lecturas y categorías gramaticales), y selecciona la combinación óptima sumando pesos de conexión entre palabras y de contexto de caracteres, entrenados como un campo aleatorio condicional. Los números y contadores se leen mediante reglas. No emplea redes neuronales ni el formato de Transformers.

Los datos de entrenamiento combinan tres fuentes: el diccionario mencionado; aproximadamente 56.000 frases públicas por ronda (wikinews en japonés, documentación técnica de PHP, Ruby, Kubernetes y React, y frases de Common Voice en japonés), con pesos promediados sobre cuatro entrenamientos con selecciones distintas de frases —las lecturas de referencia se asignaron automáticamente solo donde Sudachi y UniDic coincidían—; y 4.376 frases escritas y anotadas por IA (Claude) sin revisión humana. ROHAN4600 no se utilizó en entrenamiento.

## Capacidades
- Generación de lecturas en hiragana (ruby) para los kanjis de frases en japonés, devolviendo una secuencia de segmentos con texto y lectura.
- Segmentación consistente: al concatenar el campo `text` se recupera siempre la frase original.
- Salida opcional de puntuación de confianza por segmento (`confidence: true`) y filtrado por umbral mínimo (`minConfidence`).
- Ejecución sin servidor: navegador (requiere `DecompressionStream`: Chrome 80+, Safari 16.4+, Firefox 113+), Node.js (`loadSync`) y Cloudflare Workers.
- Descompresión de gzip delegada al navegador; carga síncrona de archivo en Node.js.
- No ofrece: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, multilingüismo (solo japonés) ni salida de pronunciación o acento para síntesis de voz.

## Casos de uso
- Anotación de furigana en sitios web japoneses: el modelo se carga como archivo estático de 1,59 MB y se invoca en el cliente para añadir ruby a artículos o entradas de blog sin enviar texto a un servidor, lo que evita costes de inferencia y problemas de privacidad.
- Aplicaciones educativas de aprendizaje de japonés: lectura asistida de frases para estudiantes, con la opción de mostrar u ocultar lecturas según el nivel y filtrar por confianza para marcar solo los segmentos dudosos.
- Procesamiento en el borde (Cloudflare Workers): generación de páginas o feeds con furigana en el edge, donde no es viable ejecutar un modelo neuronal y el tiempo de conversión medido es de 2,2–4,8 ms para 450 caracteres (95 percentil).
- Canalización en Node.js para preparar corpus: conversión por lotes de textos japoneses a hiragana para indexación, búsqueda fonética o construcción de datasets de lectura, aprovechando la carga síncrona del archivo `.srb`.
- Accesibilidad y lectura asistida: generación de texto con ruby para lectores con dificultades de lectura de kanji, siempre que se trate de contenido no crítico y se revise la salida.
- Herramientas de edición editorial: previsualización de lecturas en correctores o CMS para revisar nombres y términos técnicos antes de publicar, usando las puntuaciones de confianza para señalar lo que requiere revisión humana.

## Benchmarks y rendimiento

Métrica: coincidencia exacta de lectura por bloque de kanjis consecutivos (en ITA Corpus, proporción de frases con toda la lectura correcta).

| Método | Texto para lectura en voz alta | Texto general | Resúmenes técnicos | ITA Corpus |
|---|---:|---:|---:|---:|
| sourubi-lite | 96,73 % | 99,60 % (ajustado; 99,31 % antes) | 99,57 % (ajustado; 98,93 % antes) | 388/424 |
| Sudachi core | 95,90 % | 97,65 % | 97,69 % | 359/424 |
| UniDic-lite | 95,41 % | 96,79 % | 98,28 % (valor de referencia) | 347/424 |
| kuromoji.js | 94,41 % | 97,02 % | 96,13 % | 359/424 |

Notas del autor: el intervalo del 95 % de sourubi-lite en ROHAN4600 es 96,34–97,09 %; las referencias de texto general y de resúmenes técnicos fueron producidas por IA sin revisión humana y los valores se midieron después de corregir errores en esos mismos conjuntos, por lo que están inflados; la mayor parte de la diferencia en textos técnicos procede de lecturas tras cifras («2人», «10日»), y excluyendo esos casos tanto sourubi-lite como Sudachi alcanzan 99,52 %. Solo se compara con analizadores morfológicos de diccionario, no con modelos neuronales de predicción de lectura.

Rendimiento medido en Chromium con la CPU ralentizada 4 veces: arranque de 86–258 ms (100 ejecuciones), conversión de 60 caracteres en 0,8–1,1 ms (95 percentil), de 450 caracteres en 2,2–4,8 ms, e incremento de memoria V8 de aproximadamente 9,3 MB. Con salida de confianza, la conversión de 60 caracteres sube a 4,3–6,4 ms (95 percentil).

## Requisitos de hardware
- VRAM: no aplica; el model no usa GPU. Requiere aproximadamente 9,3 MB adicionales de heap V8 durante la conversión.
- CPU: cualquier dispositivo capaz de ejecutar JavaScript; el autor publica medidas con CPU ralentizada 4 veces (86–258 ms de arranque, 0,8–1,1 ms por 60 caracteres).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: navegador con `DecompressionStream` (Chrome 80+, Safari 16.4+, Firefox 113+; no verificado en Safari de producción), Node.js mediante `loadSync`, y Cloudflare Workers. No funciona con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Ancho de banda: 1,59 MB en gzip o 3,9 MB sin comprimir; el autor desaconseja leer el archivo directamente desde sitios con mucho tráfico por los límites de descargas y transferencia de Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Diccionario | Texto general | Resúmenes técnicos | ITA Corpus | Licencia | Ejecución en navegador |
|---|---|---:|---:|---:|---:|---|---|
| sourubi-lite | Lattice + CRF | ~389.000 palabras | 99,60 % | 99,57 % | 388/424 | Términos del modelo + IPADIC/SudachiDict | Sí, vía librería JS |
| Sudachi core | Analizador morfológico | No disponible | 97,65 % | 97,69 % | 359/424 | Apache 2.0 | No (requiere runtime JVM/Python) |
| UniDic-lite | Analizador morfológico | No disponible | 96,79 % | 98,28 % (referencia) | 347/424 | BSD 3-Clause | No (requiere diccionario y runtime) |
| kuromoji.js | Analizador morfológico | No disponible | 97,02 % | 96,13 % | 359/424 | Apache 2.0 | Sí |

No se comparó con modelos neuronales de predicción de lectura; el autor indica que la comparativa se limita a analizadores basados en diccionario.

## Limitaciones y advertencias
- Errores en casos léxicos ambiguos: el autor documenta fallos como «最中» leído como さいちゅう en lugar de もなか, «一行» como いっこう en lugar de いちぎょう, «心中» como しんじゅう en lugar de しんちゅう y el apellido «小鳥遊» como ことりゆう en lugar de たかなし.
- Nombres propios y topónimos poco frecuentes se leen a menudo de forma incorrecta, potencialmente distinta de la lectura de la persona o lugar real.
- No es adecuado para japonés antiguo ni para ortografía kana histórica.
- En aplicaciones médicas o legales, o en cualquier contexto donde un error de lectura sea inaceptable, es obligatoria la revisión humana.
- Riesgo de sobreajuste en las métricas: parte de los datos de entrenamiento y las referencias de evaluación fueron generados por IA sin verificación humana, y los resultados de texto general y resúmenes técnicos se midieron tras corregir los errores encontrados en esos mismos conjuntos.
- La puntuación de confianza es orientativa: no está calibrada respecto a la probabilidad de acierto y un error puede recibir un valor alto.
- No incluye pronunciación para lectura en voz alta ni acento léxico, por lo que no sustituye a herramientas de síntesis de voz.
- Licencia restrictiva en la práctica: el archivo del modelo está sujeto a las condiciones de IPADIC (NAIST) y SudachiDict (Apache 2.0, con UniDic bajo BSD 3-Clause); redistribuirlo o alojarlo exige incluir `LICENSE`, `NOTICE.md` y `licenses/` y enlazar a ellos. Las partes no derivadas de los diccionarios y la librería JS son MIT.
- Solo japonés; no está pensado para otros idiomas ni para mezclar texto en distintas lenguas.
- En Safari de producción no se verificó el funcionamiento.
- El formato `.srb` es propio de la librería `sourubi-lite` y no es compatible con ecosistemas de Transformers ni de inferencia convencional.

## Enlaces
- Hugging Face: https://huggingface.co/Mistletoedw98dee/sourubi-lite
- Demo: https://huggingface.co/spaces/Mistletoedw98dee/sourubi-lite
- Repositorio JavaScript y README: https://github.com/theMistletoe/sourubi-lite
- Issues: https://github.com/theMistletoe/sourubi-lite/issues
- Procedimiento de evaluación: https://github.com/theMistletoe/sourubi-lite/blob/main/results/progress.md
- ROHAN4600 (conjunto de evaluación): https://github.com/mmorise/rohan4600
