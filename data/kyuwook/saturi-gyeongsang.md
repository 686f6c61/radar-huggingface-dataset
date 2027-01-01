# kyuwook/saturi-gyeongsang

## Resumen

Saturi Gyeongsang es una tabla de reglas y pares de palabras (14.344 entradas, archivo de 0,4 MB) que reescribe texto en dialecto de Gyeongsang (saturi) hacia coreano casi estándar. Lo publica el usuario kyuwook en Hugging Face como release temprano de investigación, sin modelo de lenguaje, sin GPU y sin dependencias externas: solo un script de Python (`saturi.py`) y un fichero `rules.json`.

El problema que aborda es la normalización de texto dialectal coreano para tareas posteriores de procesamiento. Es relevante por su enfoque minimalista y auditable: en lugar de un transformer, expone explícitamente las reglas y los recuentos de pares de palabras, lo que permite inspeccionar cada sustitución. El precio de esa simplicidad es una cobertura limitada: según la propia model card, acierta aproximadamente la mitad de las palabras dialectales y solo el 27 % de las frases quedan idénticas a la referencia estándar.

No es un modelo neuronal, por lo que muchas especificaciones habituales (parámetros, contexto, cuantización) no aplican o no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de reglas y pares de palabras (sin modelo de lenguaje neuronal) |
| Parametros totales | No aplica: 14.344 pares de palabras y reglas; fichero de 0,4 MB |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento a nivel de palabra y regla, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Coreano (ko), variante dialectal de Gyeongsang |
| Licencia | CC BY 4.0 |
| Formato de pesos | Python (`saturi.py`, Python 3.9 o superior) y `rules.json` |

## Arquitectura y entrenamiento

El sistema no emplea red neuronal ni pesos entrenados por gradiente. Consiste en una tabla de pares de palabras dialecto-estándar y reglas adicionales (por ejemplo, el tratamiento de la partícula «와/왜» y conteos de palabras vecinas) que se aplican para reescribir la entrada. El requisito de ejecución es Python 3.9 o superior, sin dependencias externas, sin conexión a internet y sin GPU.

Los datos proceden del corpus «중·노년층 한국어 방언 데이터(강원도, 경상도)» de AI-Hub (NIA, Corea del Sur), en concreto conversaciones de dos hablantes de Gyeongsang. Para proteger la privacidad, la versión pública solo conserva palabras que aparecen en cinco o más bloques de hablantes no solapados; no se incluyen frases originales, audio ni información de hablantes. La evaluación se realizó sobre 21.518 frases de dos hablantes no vistos durante el desarrollo.

## Capacidades

- Normalización de palabras y expresiones dialectales de Gyeongsang a coreano casi estándar (por ejemplo, «묵었나» → «먹었나», «어데» → «어디»).
- Aplicación de reglas contextuales sencillas sobre partículas y palabras vecinas.
- Ejecución local sin GPU, sin red y sin dependencias, con un único comando de Python o llamada `Saturi().translate(texto)`.
- Uso como preprocesado determinista y auditable previo a otros sistemas de PLN.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: no es un modelo generativo.
- No es multilingüe: solo cubre coreano dialectal de Gyeongsang frente a coreano estándar.
- No disponible: gestión de contexto largo o coherencia discursiva más allá del ámbito de palabra y regla.

## Casos de uso

- Preprocesado de corpus dialectales: aplicar la tabla antes de entrenar o evaluar modelos de PLN en coreano, para reducir la variabilidad léxica del dialecto sin depender de un LLM.
- Normalización de transcripciones en pipelines de investigación: combinado con un sistema de ASR dialectal (la model card recomienda `whisper-gyeongsang`), convertir la salida a una forma más cercana al estándar antes de análisis posteriores.
- Etiquetado y análisis lingüístico: obtener candidatos de correspondencia dialecto-estándar para estudios de variación léxica, revisando siempre el texto original junto al normalizado.
- Prototipado rápido sin infraestructura: integrar la normalización en scripts locales o entornos sin GPU y sin acceso a internet, donde un modelo neuronal sería inviable.
- Filtrado de datos para anotación humana: marcar palabras dialectales detectadas para que un anotador revise solo los segmentos afectados, dado el bajo coste computacional.
- Demostraciones educativas: ilustrar reglas de correspondencia dialectal con un sistema transparente cuyas sustituciones pueden inspeccionarse en `rules.json`.
- Advertencia: no es adecuado para dominios sensibles (medicación, diagnóstico, banca, denuncias), según indica expresamente la model card.

## Benchmarks y rendimiento

Evaluación sobre 21.518 frases de dos hablantes no vistos en el desarrollo (comparación de caracteres sin espacios; sin juicio humano de significado):

| Metrica | Resultado |
|---|---:|
| Palabras dialectales sustituidas correctamente | 49 % (13.948 / 28.322) |
| Frases dialectales idénticas a la referencia | 27 % (3.172 / 11.744) |
| Reducción de caracteres distintos respecto a la referencia | 38 % (49.767 → 30.649) |
| Frases dialectales que se alejan más de la referencia | 5,4 % (640 / 11.744) |
| Frases ya estándar modificadas incorrectamente | 4,6 % (454 / 9.774) |
| Frases con distinto número de marcadores de negación («안/못») | 0,9 % (187 / 21.518) |

| Misma evaluación (21.518 frases) | Tabla completa | Versión pública |
|---|---:|---:|
| Palabras dialectales correctas | 16.185 (57 %) | 13.948 (49 %) |
| Caracteres distintos respecto a la referencia | 28.058 | 31.532 |
| Frases con distinto número de negaciones | 166 | 187 |
| Frases estándar mal modificadas | 528 | 454 |

No se han publicado resultados frente a modelos comparables (por ejemplo, modelos neuronales de traducción dialecto-estándar) en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB; el sistema no usa GPU.
- GPU recomendadas: ninguna; funciona en CPU.
- Cabe en cualquier equipo con Python 3.9 o superior, incluido hardware de gama muy baja.
- Despliegue: ejecución directa con `python3 saturi.py "texto"` o importando `Saturi` desde `saturi.py`; no hay integración oficial con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles de forma publicada; el fichero de reglas ocupa 0,4 MB y la operación es una búsqueda de tabla, por lo que el coste es despreciable frente a cualquier modelo neuronal.
- Dependencias: ninguna declarada aparte de Python 3.9 o superior; requiere colocar `saturi.py` y `rules.json` en el mismo directorio.

## Comparativa con modelos similares

No hay modelos comparables directos (traductores o normalizadores de dialecto de Gyeongsang) en la información disponible. Como referencias del mismo autor y ámbito:

| Sistema | Tipo | Tamaño | Licencia | Estado |
|---|---|---|---|---|
| Saturi Gyeongsang | Tabla de reglas (14.344 pares) | 0,4 MB, sin GPU | CC BY 4.0 | Publicado (release temprano) |
| whisper-gyeongsang | Modelo de reconocimiento de voz | No disponible | No disponible | Publicado por el mismo autor; se propone combinarlo con este sistema |
| Modelos neuronales de traducción dialecto-estándar | Transformers | No disponible | No disponible | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Cobertura parcial: solo acierta aproximadamente la mitad de las palabras dialectales y el 27 % de las frases quedan idénticas a la referencia estándar.
- Riesgo de invertir el significado: la model card advierte de que «고양이 아이가» (sentido de «es un gato») puede convertirse en «고양이 아니야» («no es un gato»). Debe mostrarse siempre el texto original junto al normalizado.
- Omisiones: hay expresiones que no detecta, como «와» (por «왜») en «니는 와 약을 안 묵었노?».
- Modificación de texto ya estándar: el 4,6 % de las frases estándar se alteran incorrectamente.
- Errores en negación: el 0,9 % de las frases cambian el número de marcadores «안/못», lo que puede alterar el sentido.
- Evaluación limitada: se compara carácter a carácter contra la referencia sin juicio humano de significado; además, los hablantes de evaluación ya se habían usado en una fase previa de desarrollo, por lo que el rendimiento con datos nuevos puede ser inferior.
- Reglas verificadas solo parcialmente: las reglas de «아이가» → «~잖아» y «얼라» → «어린아이» se comprobaron únicamente con frases escritas a mano y reducen ligeramente las métricas publicadas.
- Usos prohibidos según el autor: medicación, diagnóstico, finanzas, denuncias y cualquier ámbito donde un error pueda ser grave.
- Sesgos y cobertura demográfica: el corpus de origen se limita a conversaciones de dos hablantes de Gyeongsang del corpus de dialectos de AI-Hub orientado a población de mediana y avanzada edad; la distribución de hablantes y temas no está documentada.
- Atribución obligatoria: los resultados obtenidos con la tabla deben citar la fuente AI-Hub («중·노년층 한국어 방언 데이터(강원도, 경상도)», NIA).
- Licencia CC BY 4.0: permite uso comercial con atribución; no se indica ninguna restricción adicional.
- Estado del proyecto: release temprano de investigación, sin pipeline declarado en Hugging Face y sin descargas registradas en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/kyuwook/saturi-gyeongsang
- Modelo relacionado (ASR dialectal): https://huggingface.co/kyuwook/whisper-gyeongsang
- Corpus de origen (AI-Hub): https://www.aihub.or.kr
