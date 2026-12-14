# cardcorpus/pokemon-card-scanner

## Resumen

CardCorpus Scanner es un sistema compuesto por varios modelos especializados que, trabajando en pipeline, identifica cartas coleccionables de Pokémon en fotografías y devuelve la impresión exacta (set y número) de cada carta. Lo desarrolla el proyecto CardCorpus, que mantiene un dataset abierto con todas las cartas de Pokémon publicadas entre 1996 y 2026. El repositorio combina cinco modelos de visión por computador más un índice de referencia de 256.216 huellas visuales correspondientes a 214.178 cartas.

El sistema resuelve un problema de recuperación visual de instancia concreta: no basta con reconocer que una imagen contiene una carta de Pokémon, sino que hay que distinguir impresiones distintas que comparten ilustración (por ejemplo, Base Set, Base Set 2 y Legendary Collection reutilizan la misma pintura). Para ello encadena detección de esquinas, orientación, huella visual con DINOv3 ViT-S/16 afinado, lectura OCR del número de coleccionista, selección de impresión con PE-Core S/16 y verificación geométrica con SIFT.

Los modelos son pequeños (entre 0,1 M y 23,8 M de parámetros) y están empaquetados como safetensors en float32, con el índice en float16. El repositorio ocupa aproximadamente 572 MB según la model card, aunque la ficha de Hugging Face indica 1,1 GB. La licencia es personalizada (`cardcorpus-scanner-mixed`) y el paquete Python de referencia es `cardcorpus-scanner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision: detector tipo QuadDet con backbone MobileNetV4-small, matcher DINOv3 ViT-S/16 afinado, picker PE-Core S/16 afinado, CRNN con CTC para lectura de numeros y codigos, clasificador de idioma LCNet-050, cabeza de orientacion y prototipo de dorso |
| Parametros totales | Aproximadamente 50,1 M sumando todos los componentes (detector 1,4 M; matcher 21,8 M; heads 0,1 M; number-reader 1,1 M; picker 23,8 M; language-classifier 1,8 M; corner-reader 1,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos en float32 (safetensors) e indice en float16; clasificador de idioma en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | 16 idiomas de impresion de cartas: ingles, japones, chino simplificado y tradicional, coreano, tailandes, indonesio, frances, aleman, italiano, espanol, portugues, espanol latinoamericano, neerlandes, ruso y polaco (el clasificador de idioma cubre 12 clases, agrupando ambos espanoles y excluyendo neerlandes, ruso y polaco) |
| Licencia | `cardcorpus-scanner-mixed` (licencia personalizada, ver LICENSE.md) |
| Formato de pesos | safetensors (float32) y ONNX para el clasificador de idioma |

## Arquitectura y entrenamiento

El sistema no es un unico modelo sino un pipeline de etapas encadenadas. QuadDet detecta el centro, tamano y cuatro esquinas de cada carta sobre una rejilla de stride 4 con backbone MobileNetV4-small, a partir de fotografias con el lado largo redimensionado a 1280 px. El matcher, basado en DINOv3 ViT-S/16 afinado, genera una huella de 384 dimensiones que se proyecta linealmente a 512 para buscar en el indice; una cabeza de orientacion (512 → 256 → 4 giros) elige la orientacion correcta entre las cuatro posibles. La seleccion de impresion la realiza un PE-Core S/16 afinado sobre la carta completa a 448 × 320. La lectura del numero de coleccionista corre a cargo de una CRNN con CTC sobre 40 caracteres que procesa tiras grises de 48 × 384, y el mismo tipo de red lee los codigos de set en el pie de la carta. El clasificador de idioma es un LCNet-050 afinado que observa la barra de nombre, el pie y el texto de reglas apilados a 448 × 336.

El entrenamiento combina imagenes de catalogo de cartas con fotografias reales y aumentos que imitan condiciones de camara: perspectiva, rotacion, iluminacion, color, desenfoque, reflejos, compresion y, en el caso del clasificador de idioma, vetas de foil. El detector se entrena desde pesos de ImageNet sobre escenas compuestas y fotografias con esquinas anotadas o revisadas manualmente. El clasificador de idioma promedia tres ejecuciones de entrenamiento en un unico modelo. El indice contiene 256.216 huellas de imagenes de 214.178 cartas, mas una galeria de 67.510 huellas para el selector de impresion. La verificacion final es libre de entrenamiento: usa SIFT y una homografia para comparar la carta con las imagenes de referencia de impresiones hermanas.

## Capacidades

- Deteccion de multiples cartas en una misma fotografia (paginas de archivador, mesas, cartas en la mano) mediante QuadDet.
- Identificacion de la impresion exacta: set y numero de coleccionista, devueltos como direccion en el dataset CardCorpus (por ejemplo, `english/base-set/4`).
- Normalizacion de orientacion: reconoce las cuatro rotaciones posibles y elige la correcta.
- Recuperacion visual de instancia mediante huellas DINOv3 y busqueda de vecinos mas cercanos en un indice de 256.216 entradas.
- Lectura OCR de numeros de coleccionista y de codigos de set impresos en el pie de la carta.
- Clasificacion del idioma de impresion sin necesidad de leer palabras, a partir de la barra de nombre, el pie y el texto de reglas.
- Deteccion de variantes especiales: sello de 1st Edition mediante template matching y patron de reverse holo de la era e-Card mediante periodicidad de las tiras.
- Verificacion geometrica con SIFT y homografia para desempatar impresiones que comparten ilustracion.
- Cobertura temporal de 1996 a 2026 y 16 idiomas de impresion.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un sistema puramente visual.

## Casos de uso

- Catalogacion masiva de colecciones: escanear paginas de archivador y obtener la lista de cartas con su set y numero, usando el detector para localizar cada carta y el matcher para recuperar su identidad en el indice.
- Tasacion y comercio de cartas de segunda mano: identificar la impresion exacta de una carta fotografiada con movil, incluida la distincion entre reediciones que comparten ilustracion, gracias al selector de impresion PE-Core y a la verificacion SIFT.
- Verificacion de autenticidad y variantes: detectar el sello de 1st Edition y el patron reverse holo de la era e-Card mediante template matching y analisis de periodicidad, util en plataformas de subastas.
- Gestion de inventario para tiendas: procesar lotes de fotografias y generar entradas estructuradas con la direccion CardCorpus de cada carta, integrándose en bases de datos de stock.
- Control de calidad en grading: preclasificar cartas por impresion e idioma antes de la evaluacion humana, reduciendo el tiempo de triaje en servicios de gradacion.
- Aplicaciones moviles de coleccionismo: el tamano reducido de los modelos (decenas de millones de parametros en total) permite despliegue local en dispositivos o en servidores modestos, con el paquete `cardcorpus-scanner` como referencia.
- Investigacion en recuperacion visual de instancia: el pipeline y el indice sirven como banco de pruebas para tecnicas de retrieval fino, verificacion geometrica y clasificacion de idioma sin OCR.
- Digitalizacion de archivos historicos: cubrir cartas desde 1996 en 16 idiomas permite catalogar colecciones internacionales que mezclan ediciones japonesas, coreanas, tailandesas y europeas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto de pesos ronda los 50 M de parametros en float32, lo que supone aproximadamente 200 MB de pesos; el indice en float16 anade varios cientos de MB en memoria o disco. La VRAM real depende del framework y del tamano de lote, pero deberia mantenerse por debajo de 1-2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores pueden ejecutar el pipeline. Para procesamiento por lotes a gran escala se recomienda RTX 4090, A100 o H100 por throughput, no por memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: el paquete oficial `cardcorpus-scanner` (CLI y pagina web local) es la via de referencia; los pesos safetensors pueden cargarse con PyTorch y timm, y el clasificador de idioma con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CardCorpus Scanner | ~50 M en total | No aplica | Identificacion de cartas Pokemon en fotos | `cardcorpus-scanner-mixed` | Hugging Face y GitHub |
| CLIP ViT-B/32 (referencia generica) | ~151 M | No aplica | Embeddings imagen-texto genericos | MIT | Amplia |
| DINOv2 ViT-S/14 (referencia generica) | ~22 M | No aplica | Features visuales genericas | Apache 2.0 | Amplia |
| Modelos de deteccion genericos (YOLO) | Variable | No aplica | Deteccion de objetos genericos | AGPL o comercial | Amplia |

La comparacion es aproximada: CardCorpus Scanner es un sistema vertical especializado en cartas Pokemon, mientras que los alternativos son modelos genericos que requeririan entrenamiento adicional para igualar la tarea. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- La licencia `cardcorpus-scanner-mixed` es personalizada y puede imponer restricciones al uso comercial; es imprescindible revisar LICENSE.md antes de integrarlo en produccion.
- El rendimiento depende de la calidad de la fotografia: reflejos, desenfoque extremo, oclusiones o iluminacion muy pobre pueden degradar la deteccion de esquinas y la lectura del numero.
- El clasificador de idioma no cubre neerlandes, ruso ni polaco y agrupa ambos espanoles en una sola clase, por lo que la distincion entre espanol de Espana y latinoamericano puede requerir el lector de esquinas u OCR.
- La identificacion de impresiones que comparten ilustracion y numero depende de la galeria del selector y de la verificacion SIFT; si las imagenes de referencia son muy similares, puede haber ambiguedad residual.
- El indice esta ligado al dataset CardCorpus; cartas ausentes de ese dataset no podran identificarse.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa publica de precision o recall.
- El repositorio declara 572 MB en la model card pero la ficha de Hugging Face indica 1,1 GB; conviene verificar el tamano real antes de desplegar.
- Riesgo de alucinacion en sentido estricto no aplica, pero si puede devolver una impresion incorrecta cuando la evidencia visual es ambigua; se recomienda validar con el campo de confianza y la verificacion geometrica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cardcorpus/pokemon-card-scanner
- Repositorio del codigo: https://github.com/cardcorpus/pokemon-card-scanner
- Dataset de cartas Pokemon: https://github.com/cardcorpus/pokemon-card-dataset
- Sitio del dataset CardCorpus: https://cardcorpus.com
- Ejemplo de set en la API: https://pokemon.cardcorpus.com/v1/sets/english/base-set.json
