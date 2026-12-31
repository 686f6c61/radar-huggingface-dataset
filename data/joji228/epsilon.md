# Joji228/Epsilon

## Resumen

Epsilon es una familia de cuatro modelos de lenguaje ligeros de nivel carácter, especializados en corrección de teclado, ortografía y errores tipográficos en griego e inglés. Los desarrolla Joji228 bajo el paraguas del proyecto Greek AI Flow, una aplicación gratuita para Windows que corrige el texto mientras se escribe y funciona sin conexión. El problema que resuelve es muy concreto: teclear en el diseño equivocado (US frente a griego de Windows), escribir griego con letras latinas, omitir tildes o cometer errores de mecanografía, con una latencia compatible con la escritura interactiva.

La familia se compone de dos modelos de teclado (Epsilon 1 y Epsilon 1.1, GRU de 1,92 M y 3,34 M de parámetros) y dos correctores ortográficos bidireccionales (Epsilon 1.1 Spellcheck y Epsilon 2 Spellcheck, GRU de dos direcciones con 3,74 M y 4,00 M de parámetros). El repositorio ocupa 0,1 GB y los pesos individuales oscilan entre 8 MB y 16 MB en formato `.gafm`, lo que permite ejecutarlos en un único núcleo de CPU a unos 3-7 ms por palabra.

Su relevancia actual radica en el enfoque: en lugar de desplegar un transformer grande, combinan reglas deterministas de generación de candidatos con un modelo neuronal diminuto que puntúa lecturas alternativas, destilado de profesores más grandes (hasta 19,3 M de parámetros en el caso del profesor de teclado). El resultado es un corrector en tiempo real que cabe en cualquier portátil o equipo modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU a nivel de carácter (unidireccional en los modelos de teclado, bidireccional en los de ortografía) |
| Parámetros totales | 1,92 M (Epsilon 1), 3,34 M (Epsilon 1.1), 3,74 M (Epsilon 1.1 Spellcheck), 4,00 M (Epsilon 2 Spellcheck) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por palabra y por frase; sin ventana de contexto publicada) |
| Tipos de cuantización | No disponible (pesos en formato propietario `.gafm`; el autor no documenta cuantización) |
| Idiomas soportados | Griego (el) e inglés (en) |
| Licencia | CC BY-SA 4.0 para los modelos; GPL-3.0 para el código `epsilon.py` |
| Formato de pesos | `.gafm` (formato propio del proyecto; el repositorio usa PyTorch como librería) |

Desglose por variante:

| Modelo | Función | Red | Parámetros | Tamaño | Fichero |
|---|---|---|---|---|---|
| Epsilon 1.1 | Teclado incorrecto, griego mezclado con inglés | GRU, 2 × 512 | 3,34 M | 13 MB | `epsilon-1.1.gafm` |
| Epsilon 2 Spellcheck | Tildes, ortografía, erratas | GRU bidireccional, 2 × 384 | 4,00 M | 16 MB | `epsilon-2-spellcheck.gafm` |
| Epsilon 1.1 Spellcheck | Tildes, ortografía | GRU bidireccional, 2 × 384 | 3,74 M | 15 MB | `epsilon-1.1-spellcheck.gafm` |
| Epsilon 1 | Modelo de teclado inicial | GRU, 2 × 384 | 1,92 M | 8 MB | `epsilon-1.gafm` |

## Arquitectura y entrenamiento

Los modelos de teclado leen el texto carácter a carácter sobre un vocabulario de 184 caracteres que cubre griego e inglés, y estiman la probabilidad de cada lectura. El flujo de decisión tiene tres etapas: primero, reglas deterministas proponen lecturas alternativas (las mismas teclas en la otra distribución, griego escrito en letras latinas, tildes alternativas y grafías homófonas); después, el modelo puntúa cada candidato condicionado al texto previo; finalmente, una palabra solo se sustituye si la nueva lectura gana por un margen claro. Los correctores ortográficos operan de forma distinta: leen la frase en ambas direcciones y etiquetan cada letra con una acción (mantener, borrar, reemplazar y, en Epsilon 2, insertar). La búsqueda de erratas es una segunda capa que prueba palabras a un solo error de distancia y emplea un selector auxiliar apoyado en un diccionario de 620 000 palabras griegas.

El entrenamiento se realizó íntegramente en hardware modesto: Epsilon 1 se entrenó sin GPU; el resto, con dos Tesla T4 gratuitas. El profesor de teclado (19,3 M de parámetros) leyó 3600 millones de caracteres y sirvió para destilar a Epsilon 1.1 mediante knowledge distillation, que pasó del 73,9 % al 79,1 % en frases que mezclan ambos idiomas. Para los correctores, el texto limpio se corrompe sintéticamente (eliminación o desplazamiento de tildes, intercambio de vocales homófonas) y el modelo aprende a revertirlo; en el caso de las erratas se emplean tanto un generador de deslizamientos tipográficos realistas como erratas corregidas por personas en Wikipedia griega, con un profesor grande procesando frases completas. Las fuentes de datos incluyen Wikipedia griega e inglesa, OpenSubtitles vía OPUS (P. Lison y J. Tiedemann, 2016), FineWeb-2, FineWeb, `kpittos/news-articles`, y colecciones públicas de tuits y reseñas griegas (`minatzana/279k-greek-tweets`, `nikosfragkis/greek-movies-dataset`, `nikosfragkis/skroutz-shop-reviews-sentiment-analysis`).

Del apartado de experimentos fallidos documentado por el autor: un único modelo para ambas tareas rindió notablemente peor en ortografía que dos modelos pequeños separados; los profesores grandes no caben en un ciclo de tecla, de modo que solo se despliegan los estudiantes; y un profesor de erratas muy grande se estancó en torno al 65 % de erratas reales sin mejorar con más entrenamiento del mismo tipo.

## Capacidades

- Generación de texto a nivel de carácter: puntuación de lecturas alternativas de una palabra condicionada al contexto previo.
- Corrección de distribución de teclado: convierte texto escrito en el diseño US al griego de Windows y viceversa.
- Transcripción de griego escrito con letras latinas (transliteración de facto).
- Restauración de tildes y acentos omitidos o mal colocados en griego.
- Corrección ortográfica y detección de errores tipográficos con etiquetado por carácter.
- Búsqueda de erratas a un carácter de distancia: asume un error de deslizamiento o de dedo en una palabra.
- Soporte bilingüe griego-inglés con detección de cambios de idioma dentro de una misma frase.
- Ejecución en CPU sin conexión, pensada para integrarse en una aplicación de escritorio en tiempo real.
- No incorpora tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Corrección en vivo dentro de un editor de texto o app de escritorio: el modelo puntúa cada palabra en 3-7 ms en un núcleo a 2,1 GHz, por lo que puede invocarse tras cada pulsación sin bloquear la interfaz. Es el caso principal para el que se diseñó Greek AI Flow.
- Normalización de textos griegos escritos con teclado US: útil en formularios web, sistemas de tickets o bases de conocimiento donde el usuario teclea griego sin cambiar de distribución y el sistema debe almacenar la forma correcta.
- Búsqueda y recuperación de documentos: aplicar corrección de tildes y distribución antes de indexar o consultar permite que búsquedas escritas «a lo bruto» encuentren el documento relevante, frente a un índice literal.
- Limpieza de corpus para investigación: los modelos de ortografía pueden procesar textos de redes sociales o reseñas con ruido antes de usarlos en un pipeline de anotación o en el entrenamiento de un modelo mayor, retirando tildes y erratas con un coste mínimo.
- Accesibilidad y equipos de baja gama: al ejecutarse en CPU sin GPU y pesar menos de 50 MB en total, son viables en entornos educativos, equipos antiguos o instalaciones con hardware restringido donde no cabe un modelo de lenguaje convencional.
- Telemetría o registro de contactos de soporte en griego: corregir los mensajes entrantes antes de pasarlos a un analizador de sentimiento o a un clasificador de incidencias reduce la variabilidad léxica y mejora la precisión de las etapas posteriores.
- Integración en motores de teclado o IME personalizados: el pipeline de reglas más puntuación es determinista y transparente, lo que facilita integrarlo en un servidor de composición de texto propio con comportamiento predecible.

## Benchmarks y rendimiento

Evaluación de la familia frente a GreekReFlow, herramienta basada en diccionarios y reglas, sobre 2000 frases por test no vistas en entrenamiento y tecleadas tecla a tecla. Los resultados numéricos publicados para los dos correctores son:

| Métrica | Epsilon 1.1 Spellcheck | Epsilon 2 Spellcheck |
|---|---|---|
| Erratas reales corregidas | 14 % | 43 % |
| Erratas reales corregidas con búsqueda de erratas activada | 58 % | 67 % |
| Palabras a las que se le añadió la tilde que faltaba | 94,6 % | 95,7 % |
| Frases con un error ortográfico, corregidas | 80,8 % | 79,8 % |
| Frases correctas modificadas por error, por cada 1000 (menor es mejor) | 11 | 10 |

Resultado adicional publicado: en frases que mezclan griego e inglés, el modelo de teclado pasó de un 73,9 % de acierto en Epsilon 1 a un 79,1 % en Epsilon 1.1 tras la destilación de conocimiento.

No se han publicado resultados comparativos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tablas numéricas completas de la comparación con GreekReFlow, que solo se presenta como gráfico de imagen.

## Requisitos de hardware

- VRAM para inferencia en GPU: no aplica. Los modelos corren en CPU; el conjunto completo de pesos ocupa menos de 55 MB (8-16 MB por variante).
- GPU recomendadas: no se requieren. El entrenamiento se hizo con dos Tesla T4 (una de las fases en CPU), pero la inferencia se ejecuta en cualquier procesador.
- Cabe en cualquier GPU de consumo: sí, trivialmente, y también en equipos sin GPU dedicada. El peso en memoria es inferior a la memoria caché L2 de muchos procesadores.
- Opciones de despliegue: PyTorch (requisito documentado) con el módulo `epsilon.py` para los modelos de teclado; los correctores ortográficos requieren el código del repositorio Greek AI Flow en GitHub. Los pesos se descargan con `hf download Joji228/Epsilon --local-dir epsilon`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, algo coherente con el formato de pesos propio y la ausencia de tokens de tokenizador BPE.
- Latencia y throughput estimados según el autor: unos 3 ms por palabra con Epsilon 1.1 en un núcleo a 2,1 GHz, y unos 7 ms cuando se acompaña de Epsilon 2 Spellcheck. No se ha publicado throughput agregado ni rendimiento por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Epsilon 1.1 / Epsilon 2 Spellcheck | GRU carácter, corrección griego-inglés | 3,34 M (teclado) / 4,00 M (ortografía) | No disponible | 79,1 % en frases mixtas; 95,7 % de tildes; 43-67 % de erratas | CC BY-SA 4.0 (modelos), GPL-3.0 (código) | Hugging Face, 13-16 MB por fichero |
| GreekReFlow | Reglas y diccionarios | Sin red neuronal | No aplica | Superado por Epsilon en la comparación del autor (solo gráfico) | No disponible | GitHub del mismo autor |
| Profesor de destilación (teclado) | Red neuronal mayor | 19,3 M | No disponible | Se usó solo en entrenamiento; demasiado lento para escritura | No disponible | No se distribuye |
| Modelos griegos de tamaño medio o grande | Transformers BPE | Miles de millones de parámetros | Miles de tokens | No disponible en esta ficha | Variable | Hugging Face |

La conclusión relevante de la comparativa es que Epsilon no compite con modelos de lenguaje generalistas: su categoría real es la de correctores de teclado y ortografía, y su adversario declarado es una herramienta basada en reglas. No hay en la información proporcionada cifras para comparar con modelos como Llama, Mistral o MELINA griego, de modo que esaComparación queda marcada como no disponible.

## Limitaciones y advertencias

- Cobertura lingüística restringida a griego e inglés. Cualquier otro idioma queda fuera del alcance del modelo.
- Las correcciones de teclado asumen específicamente las distribuciones US y griego de Windows; distribuciones alternativas (por ejemplo, griego politónico o teclados de otras plataformas) no están garantizadas.
- Alrededor de un tercio de las erratas reales no se corrigen ni con la capa de búsqueda de erratas activada (67 % de corrección como mejor resultado). Los nombres raros son un punto débil reconocido por el autor.
- Riesgo de falsos positivos: con búsqueda de erratas activada se corrige el 58-67 % de las erratas, pero la modificación errónea de frases correctas se sitúa en 10-11 de cada 1000; en producción conviene ajustar el margen de decisión según la tolerancia del usuario.
- Dependencia de heurísticas y reglas: la generación de candidatos es determinista y basada en reglas, por lo que erratas que no encajan en los patrones predefinidos (transposiciones, omisiones, inserciones atípicas) no se proponen como candidatas.
- Sesgos de datos: parte del material de entrenamiento procede de subtítulos de películas y texto web, con sus hábitos, jerga y sesgos. También hay tuits y reseñas públicas, con la variabilidad propia de esos dominios.
- El modelo de teclado no es un generador de texto: solo puntúa lecturas de una palabra en un contexto inmediato y no debe usarse para completado o generación libre.
- Licencia CC BY-SA 4.0 con obligación de atribución a Greek AI Flow y condición de compartir igual (copyleft débil): cualquier obra derivada debe mantener la misma licencia. El código `epsilon.py` es GPL-3.0, lo que impone obligaciones adicionales si se integra en un producto comercial.
- Formatos propietarios: los pesos son `.gafm` y la carga requiere el código del autor; no hay compatibilidad declarada con runtimes estándar de inferencia, lo que reduce las opciones de despliegue y aumenta el riesgo de mantenimiento.
- Sin benchmarks estándar: la evaluación se limita al escenario específico de corrección de griego e inglés frente a GreekReFlow, sin comparaciones independientes.
- Modelos en desarrollo temprano: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, con creado y actualizado el mismo día; no existe trayectoria de uso en producción ni auditoría externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joji228/Epsilon
- Aplicación Greek AI Flow (GitHub): https://github.com/Joji228/GreekAIFlow
- Herramienta GreekReFlow (comparativa de reglas y diccionarios): https://github.com/Joji228/GreekReFlow
- Pesos de Epsilon 1.1: https://huggingface.co/Joji228/Epsilon/blob/main/epsilon-1.1.gafm
- Pesos de Epsilon 2 Spellcheck: https://huggingface.co/Joji228/Epsilon/blob/main/epsilon-2-spellcheck.gafm
- Pesos de Epsilon 1.1 Spellcheck: https://huggingface.co/Joji228/Epsilon/blob/main/epsilon-1.1-spellcheck.gafm
- Pesos de Epsilon 1: https://huggingface.co/Joji228/Epsilon/blob/main/epsilon-1.gafm
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/HuggingFaceFW/fineweb, https://huggingface.co/datasets/kpittos/news-articles
- Volcados de Wikipedia: https://dumps.wikimedia.org/
- OpenSubtitles vía OPUS: https://www.opentosubtitles.org/ y https://opus.nlpl.eu/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- PyTorch: https://pytorch.org/
