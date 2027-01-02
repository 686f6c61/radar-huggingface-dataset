# foliokestrel/folio-french-gazette-ocr

## Resumen

Folio French Gazette OCR es un modelo ligero de reconocimiento óptico de caracteres (OCR) especializado en líneas de periódicos franceses impresos entre 1672 y 1673. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia CC-BY-SA-4.0 en formato ONNX y safetensors, con un total de 1.315.513 parámetros. Resuelve la transcripción de texto tipográfico antiguo en francés, un dominio donde los OCR modernos fallan sistemáticamente por el uso de la «s» larga, ligaduras históricas y tipografías del siglo XVII.

El modelo deriva de foliokestrel/folio-dutch-newspaper-ocr, un lector previo entrenado con periódicos neerlandeses, y se ha adaptado mediante entrenamiento continuado sobre OCR de archivo de gacetas francesas. No es un modelo de lenguaje generativo sino un lector CTC de imagen a texto: acepta una línea recortada de 40 píxeles de alto y devuelve la cadena de caracteres. Su relevancia radica en que permite construir pipelines de digitalización de prensa histórica que corren íntegramente en CPU, con unos 38 ms por línea en un solo hilo, sin necesidad de GPU ni de modelos de lenguaje auxiliares.

La model card documenta una evaluación sobre 100 líneas muestreadas de 1673 con una tasa de error de caracteres del 5,77 % para el lector adaptado, frente al 20,15 % del OCR de archivo original. El modelo se publica junto con un lector offline en Python, 100 ejemplos y el código de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder + 2 capas BiLSTM + decodificador CTC greedy |
| Parametros totales | 1.315.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen variable en anchura, altura fija de 40 px; salida por línea) |
| Tipos de cuantizacion | no disponible; exportación ONNX para CPU |
| Idiomas soportados | francés (fr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de reconocimiento de texto en línea: un codificador convolucional que procesa la imagen de entrada, dos capas de LSTM bidireccional que modelan la secuencia temporal extraída y un decodificador CTC greedy que produce los identificadores de carácter. La altura de entrada está fijada en 40 píxeles y la anchura es variable, lo que permite alimentar líneas de longitud arbitraria. Cada exportación ONNX acepta una línea y devuelve IDs de carácter; el lector de referencia ejecuta los dos modelos disponibles (Mixed y Adapted) y compara sus salidas palabra a palabra.

El modelo base, foliokestrel/folio-dutch-newspaper-ocr, se adaptó primero con 32 líneas de Haarlem y 32 líneas de IMPACT para obtener la variante Mixed. Después se continuó el entrenamiento de todas las capas sobre OCR de archivo de 1672, que contiene numerosos errores. La ejecución seleccionada utilizó 8.321 líneas con un máximo del 30 % de discrepancia normalizada entre el texto de Mixed y el de archivo; también se entrenó con las 10.960 líneas elegibles completas. La ejecución filtrada se seleccionó a las 1.800 actualizaciones por acuerdo con 2.609 líneas de referencia. No se empleó RLHF ni DPO, y no hay corrección por diccionario ni modelo de lenguaje: el lector expande la «s» larga y ligaduras comunes, colapsa espacios y conserva la ortografía histórica.

## Capacidades

- Reconocimiento de texto impreso en francés del siglo XVII a partir de recortes de línea horizontal, con tinta oscura sobre fondo claro.
- Expansión automática de la «s» larga y de ligaduras tipográficas comunes.
- Normalización de espacios y conservación de grafías históricas; las listas de palabras pliegan mayúsculas y preservan acentos.
- Salida JSON con las lecturas de dos modelos (Mixed y Adapted) y las palabras en las que coinciden o discrepan.
- Ejecución offline en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No incluye segmentación de página, corrección por diccionario ni modelo de lenguaje.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No cubre manuscritos, tipografías ornamentadas, titulares complejos ni francés moderno.

## Casos de uso

- Digitalización de prensa histórica en bibliotecas y archivos: el modelo procesa recortes de línea de gacetas de 1672-1673 y devuelve transcripciones con una tasa de error de caracteres del 5,77 %, muy inferior al 20,15 % del OCR de archivo, lo que reduce el trabajo de corrección manual.
- Búsqueda de nombres propios y cifras en corpus históricos: al comparar las lecturas de Mixed y Adapted se obtienen candidatos adicionales de grafía; la model card documenta que buscar en cualquiera de las dos lecturas recupera 368 candidatos ausentes de las lecturas de referencia frente a 198 del lector adaptado solo.
- Pipelines de humanidades digitales en CPU: con unos 38 ms por línea en un solo hilo, se pueden transcribir miles de líneas por hora en un servidor sin GPU, integrándolo en flujos de preprocesamiento de corpus.
- Control de calidad de digitalizaciones previas: el lector sirve para contrastar el OCR de archivo existente y priorizar qué líneas revisar manualmente, usando el acuerdo entre modelos como criterio de triaje.
- Análisis filológico de ortografía del siglo XVII: al conservar grafías históricas y expandir solo la «s» larga y ligaduras, permite estudiar variantes ortográficas y de acentuación en gacetas francesas.
- Prototipado de lectores especializados: el código de evaluación y el lector de referencia (read_pair.py) permiten reutilizar los modelos cargados para adaptarlos a nuevas publicaciones históricas mediante entrenamiento continuado, como se hizo desde el modelo neerlandés.

## Benchmarks y rendimiento

Evaluación sobre 100 líneas muestreadas de gacetas de 1673, transcritas por un asistente de IA sin validación humana, con normalización de mayúsculas, Unicode NFC, expansión de «s» larga y ligaduras, y colapso de espacios.

| Lector | Ediciones / 4.665 caracteres | Tasa de error de caracteres | Líneas exactas / 100 |
|---|---:|---:|---:|
| Adapted | 269 | 5,77 % | 11 |
| Mixed | 296 | 6,35 % | 13 |
| Archive con guiones | 940 | 20,15 % | 4 |

La diferencia de error de caracteres agrupado entre Adapted y Mixed es de −0,58 puntos porcentuales, con intervalo bootstrap pareado del 95 % de −1,56 a +0,33 puntos (10.000 remuestreos de página, semilla 7341): la model card indica explícitamente que esta comparación no establece un ganador claro entre ambos modelos. Frente al OCR de archivo, la diferencia del lector adaptado es de −14,38 puntos (−18,49 a −10,73).

Cobertura de búsqueda de grafías sobre 846 pares palabra-línea en las lecturas de referencia por IA:

| Búsqueda | Coincidencias | Candidatos adicionales ausentes de la lectura IA | Recuperación |
|---|---:|---:|---:|
| Grafías en ambos modelos | 566 | 15 | 66,9 % |
| Mixed | 645 | 185 | 76,2 % |
| Adapted | 665 | 198 | 78,6 % |
| Grafías en cualquiera de los dos modelos | 744 | 368 | 87,9 % |
| OCR de archivo | 509 | 281 | 60,2 % |

Rendimiento en CPU: mediana de unos 38 ms por línea para la pareja de modelos en un solo hilo, sobre 100 recortes en memoria, incluyendo preprocesamiento y listas de palabras, con lectura de ficheros y arranque de sesión excluidos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está exportado a ONNX para ejecución en CPU. Con 1.315.513 parámetros, la huella en memoria es de unos pocos megabytes.
- GPU recomendadas: no aplica; cualquier CPU es suficiente. No se han publicado estimaciones de rendimiento en A100, H100 ni RTX 4090.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Despliegue: ONNX Runtime como única vía documentada, con un entorno Python 3.10 o 3.11 y el requisito `onnxruntime` del archivo requirements.txt. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CTC de imagen a texto.
- Latencia: mediana de aproximadamente 38 ms por línea para la pareja de lectores en un hilo de CPU. El throughput no se ha publicado de forma explícita, pero a esa latencia corresponde un orden de magnitud de 26 líneas por segundo y núcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-french-gazette-ocr (Adapted) | 1.315.513 | una línea, altura 40 px | 5,77 % | CC-BY-SA-4.0 | Hugging Face, ONNX y safetensors |
| folio-dutch-newspaper-ocr (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| OCR de archivo de las gacetas de 1672 | no disponible | página completa | 20,15 % | no disponible | integrado en el archivo original |
| Tesseract u otros OCR genéricos para francés histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no proporciona datos de parámetros, licencia ni CER para el modelo base ni para el OCR de archivo, y no se ha evaluado frente a OCR genéricos como Tesseract, por lo que la comparativa cuantitativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Las 100 líneas de evaluación fueron transcritas por un asistente de IA sin validación humana; los CER referenciados son, por tanto, aproximados y no representan un benchmark independiente.
- No hay un ganador claro entre Mixed y Adapted: el intervalo bootstrap de la diferencia de CER incluye el cero.
- La evaluación se limita a líneas largas de gacetas de 1672-1673; los resultados no dicen nada sobre titulares ornamentados, otras tipografías, manuscritos ni francés moderno.
- Algunas letras en los bordes, acentos y signos de puntuación son inciertos; se encontraron dos fragmentos de cabecera que repetían texto de entrenamiento.
- Las páginas pueden compartir fecha o número, por lo que los intervalos de confianza pueden subestimar la incertidumbre real.
- Los dos modelos comparten pesos por inicialización y pueden coincidir en el mismo error; el acuerdo entre ellos sirve para priorizar revisión, no como garantía de corrección.
- No incluye segmentación de página, corrección por diccionario ni modelo de lenguaje, de modo que la salida requiere revisión humana antes de citar directamente.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la adopción y el mantenimiento a medio plazo no están contrastados.
- El modelo no ha sido diseñado para idiomas distintos del francés ni para texto impreso moderno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-french-gazette-ocr
- Descarga del lector offline y 100 ejemplos: https://huggingface.co/foliokestrel/folio-french-gazette-ocr/resolve/main/gazettes-ocr.zip?download=true
- Guía en francés (GUIDE.md): https://huggingface.co/foliokestrel/folio-french-gazette-ocr/blob/main/GUIDE.md
- Explorador de las gacetas originales: https://foliokestrel-delpher-word-search.static.hf.space/gazettes/1672-1673/dispatch/index.html
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/amsterdam-gazettes-1672-1673
- Página fuente del ejemplo: https://resolver.kb.nl/resolve?urn=ddd:011014813:mpeg21:p001:image
