# azadbilik/diacritics-restorer

## Resumen

El modelo `azadbilik/diacritics-restorer` es un restaurador de diacríticos para azerbaiyano desarrollado por Azad Bilik como parte de su corpus abierto `azadbilik/korpus`. Su tarea es concreta: dado un texto en azerbaiyano escrito sin las marcas diacríticas propias del alfabeto latino azerbaiyano (ə, ı, ö, ü, ş, ç, ğ), el modelo decide para cada letra candidata si debe llevar su forma marcada, sin modificar nada más del texto (longitud, espacios, puntuación y palabras se preservan).

Es un transformer a nivel de carácter muy pequeño: 3,2 millones de parámetros, 13 MB de pesos, con encoder de 4 capas, dimensión 256 y 4 cabezas de atención. Está implementado con MLX, la librería de Apple para Apple Silicon, y se ejecuta en un portátil. Su relevancia radica en que resuelve un problema real de normalización lingüística para el azerbaiyano, un idioma con recursos limitados, superando en palabras ambiguas a modelos generalistas mucho más grandes en la tarea específica.

El modelo se entrenó sobre 317 millones de caracteres del split de entrenamiento del corpus (literatura, parlamento y leyes) y se evaluó sobre conjuntos de prueba no vistos, con resultados de 98,7 % de acierto en palabras y 86,7 % en frases completas en el primer conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder a nivel de carácter (4 capas, 256 dimensiones, 4 cabezas, posiciones sinusoidales) |
| Parametros totales | 3,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres (procesa en fragmentos de 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (az), script latino |
| Licencia | MIT (código y pesos); texto de entrenamiento CC0 |
| Formato de pesos | pesos MLX (librería `mlx`) |
| Pipeline | token-classification |
| Tamano del repositorio | 13 MB (0,0 GB reportado en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con dimensión oculta de 256, 4 cabezas de atención y codificación posicional sinusoidal. Opera a nivel de carácter: para cada letra candidata (e, i, o, u, s, c, g y sus mayúsculas) predice si debe llevar su marca diacrítica (e→ə, i→ı, o→ö, u→ü, s→ş, c→ç, g→ğ, y las mayúsculas correspondientes). La entrada es el texto con todas las marcas eliminadas y la pérdida es entropía cruzada binaria sobre las letras que podrían llevarla.

Se entrenó el 22 de diciembre de 2026 durante 12.000 pasos (batch 64, AdamW, learning rate 1e-3 con decaimiento coseno) en aproximadamente hora y media sobre un chip M4 Pro, usando 317 millones de caracteres del split de entrenamiento de `azadbilik/korpus`: literatura (repetida cuatro veces, al ser la parte más pequeña), parlamento y leyes muestreadas al tamaño del parlamento. En fragmentos reservados acierta el 99,6 % de las letras que podrían llevar marca. El código de entrenamiento está en `tools/restorer/` del repositorio `azadbilik/korpus`.

## Capacidades

- Restauración de diacríticos en azerbaiyano para las siete letras del alfabeto latino azerbaiyano (ə, ı, ö, ü, ş, ç, ğ) y sus mayúsculas.
- Preservación exacta de la longitud del texto, palabras, espacios y puntuación: solo modifica las letras candidatas.
- Procesamiento de textos largos mediante fragmentación en piezas de 512 caracteres.
- Ejecución en local sobre Apple Silicon con MLX, sin dependencia de GPU externa.
- No realiza otras tareas: no traduce, no corrige ortografía general ni deshace hábitos de escritura como `sh` por ş o `ch` por ç.

## Casos de uso

- Normalización de corpus para entrenamiento de modelos en azerbaiyano: textos recopilados de fuentes que omiten diacríticos (teclados sin soporte, foros, redes) se pueden restaurar antes de incorporarlos a un dataset, gracias a que la salida mantiene la longitud y estructura exactas del original.
- Edición y publicación de textos oficiales: documentos parlamentarios y legales escritos sin diacríticos se pueden pasar por el modelo para obtener la ortografía correcta, donde el modelo alcanza el 97,4 % de frases completas en el conjunto de parlamento.
- Corrección en pipelines de OCR: si un OCR sobre documentos azerbaiyanos pierde las marcas diacríticas, el modelo puede restaurarlas en la fase de post-procesado sin alterar el resto del texto.
- Limpieza de bases de datos y formularios: normalizar nombres, direcciones y campos de texto introducidos por usuarios con teclados sin las letras azerbaiyanas, manteniendo la integridad de los campos.
- Herramienta de escritorio en macOS: al ejecutarse con MLX en Apple Silicon y ocupar 13 MB, se puede integrar en utilidades locales de corrección de texto o en un servicio de línea de comandos para escritores y traductores.
- Enriquecimiento de diccionarios y listas de palabras: generar variantes con diacríticos a partir de listas sin marcas, usando la decisión del modelo para palabras ambiguas como `seher` (səhər o şəhər) cuando no hay contexto suficiente.

## Benchmarks y rendimiento

Resultados del benchmark de diacríticos del corpus `azadbilik/korpus`, construido a partir de su split de prueba no visto por el modelo:

| Conjunto | Palabras ambiguas | Todas las palabras | Frases completas |
|---|---:|---:|---:|
| Primer conjunto, todo (626 frases) | 93,4 % | 98,7 % | 86,7 % |
| Primer conjunto, parlamento | 98,4 % | 99,8 % | 97,4 % |
| Primer conjunto, literatura | 88,0 % | 96,1 % | 65,2 % |
| Conjunto difícil (304 frases) | 58,8 % | 92,5 % | 25,3 % |

Comparativa en palabras ambiguas del primer conjunto: Claude Opus 5.5 obtiene 97,1 %, el mejor modelo abierto probado (gemma3:27b) 69,8 %, y tomar siempre la grafía más común acierta el 83,1 %. El modelo alcanza 93,4 % en esa métrica con 3,2 M de parámetros. En letras candidatas de fragmentos reservados acierta el 99,6 %.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan 13 MB y el modelo se ejecuta con MLX en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max). El entrenamiento se hizo en un M4 Pro.
- Cabe en cualquier Mac con chip Apple Silicon; no requiere GPU dedicada NVIDIA.
- Despliegue: librería `mlx` de Apple (`pip install mlx huggingface_hub`), descarga con `hf download azadbilik/diacritics-restorer --local-dir diacritics-restorer` y ejecución con `restore.py`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que se ejecuta en un portátil y que textos de más de 512 caracteres se procesan por fragmentos de 512.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Palabras ambiguas (primer conjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azadbilik/diacritics-restorer | 3,2 M | Restauración de diacríticos en azerbaiyano | 93,4 % | MIT | Hugging Face, MLX (Apple Silicon) |
| Claude Opus 5.5 | no disponible | Modelo generalista (referencia del autor) | 97,1 % | propietaria | API |
| gemma3:27b | 27 B | Modelo generalista abierto (mejor probado por el autor) | 69,8 % | no disponible en la ficha | Ollama / GGUF |
| Grafía más común (línea base) | no aplica | Regla heurística | 83,1 % | no aplica | no aplica |

El modelo supera en la tarea específica a modelos generalistas mucho mayores en palabras ambiguas y a la línea base de grafía más común, con una huella de 13 MB y ejecución local.

## Limitaciones y advertencias

- Solo restaura las siete letras azerbaiyanas y solo desde su forma plana: no deshace hábitos de escritura como `sh` por ş, `ch` por ç o `a` por ə (`ushaqlar` permanece `ushaqlar`).
- Sesgo hacia la grafía más común: en el conjunto difícil, con frases donde la grafía menos frecuente es la correcta, solo acierta el 58,8 % de las palabras ambiguas.
- La literatura es más difícil que el texto oficial, especialmente grafías antiguas y poesía (65,2 % de frases completas frente al 97,4 % en parlamento).
- Solo script latino: el azerbaiyano en cirílico o árabe pasa sin cambios.
- Procesa textos de más de 512 caracteres en fragmentos, lo que puede afectar a decisiones que dependen de contexto más allá del fragmento.
- Licencia MIT para código y pesos, con texto de entrenamiento CC0; el uso comercial está permitido por la licencia, aunque el modelo no debe usarse como corrector ortográfico general.
- Riesgo de alucinación en el sentido de elegir una grafía incorrecta en palabras ambiguas sin contexto suficiente, especialmente en textos literarios o antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azadbilik/diacritics-restorer
- Dataset del corpus: https://huggingface.co/datasets/azadbilik/korpus
- Proyecto Azad Bilik: https://azadbilik.org
- Código de entrenamiento (repositorio del corpus): https://github.com/azadbilik/korpus/tree/main/tools/restorer
- Librería MLX: https://github.com/ml-explore/mlx
