# kyuwook/saturi-gyeongsang

## Resumen

Saturi Gyeongsang es una herramienta de normalización de texto para coreano dialectal de Gyeongsang (saturi), que reescribe expresiones dialectales hacia coreano estándar. No es un modelo de lenguaje: es una tabla de reglas con 14.344 pares de palabras y una pequeña tabla de conteos contextuales, distribuida en dos ficheros (`saturi.py` y `rules.json`) con un peso conjunto de unos 0,4 MB. La desarrolla el usuario de Hugging Face kyuwook y se publica bajo licencia CC BY 4.0 como versión temprana de investigación.

Su relevancia radica precisamente en su naturaleza no neuronal: no requiere GPU, ni conexión a internet, ni dependencias externas, y funciona con Python 3.9 o superior. Esto lo hace útil como preprocesado ligero en pipelines de normalización de transcripciones o de datos dialectales, donde un modelo generativo añadiría coste y riesgo de alucinación. El autor lo plantea como complemento de `whisper-gyeongsang`, un modelo de reconocimiento de voz que transcribe habla de personas mayores de Gyeongsang a texto estándar.

El rendimiento declarado es limitado y el propio autor lo advierte: sobre 21.518 frases de dos hablantes excluidos del entrenamiento, corrige correctamente el 49 % de las palabras dialectales y produce coincidencia exacta con la referencia en el 27 % de las frases. Es, por tanto, una herramienta experimental, no apta para dominios donde un error de sentido sea crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ninguna (tabla de reglas y pares de palabras, sin red neuronal) |
| Parametros totales | No disponible (no es un modelo de parametros; 14.344 pares de palabras y conteos contextuales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica; procesamiento por reglas sobre la cadena de entrada) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Coreano (`ko`), con foco en el dialecto de Gyeongsang |
| Licencia | CC BY 4.0 |
| Formato de pesos | Python (`saturi.py`) y JSON (`rules.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal. El sistema combina una tabla de 14.344 pares de palabras dialecto-estándar con reglas de reescritura y conteos de frecuencias para palabras situadas alrededor de «와/왜». Los datos proceden del corpus de diálogo de dos personas de Gyeongsang del conjunto «중·노년층 한국어 방언 데이터(강원도, 경상도)» de AI-Hub (NIA, Corea del Sur). El fichero publicado no contiene frases originales, audio ni información de hablantes: solo los pares y los conteos derivados.

Para la publicación se aplicó una reducción orientada a privacidad, conservando únicamente términos presentes en al menos cinco grupos disjuntos de hablantes. Esto degradó las métricas respecto a la tabla completa: la corrección de palabras dialectales cayó del 57 % (16.206 aciertos) al 49 % (13.967), y la diferencia de caracteres frente a la referencia subió de 28.011 a 31.489 en el mismo conjunto de 21.518 frases. El autor documenta que los umbrales de 3, 5 y 10 grupos se compararon y ninguno cumplió los criterios fijados de antemano, aplicándose el de 5 por decisión preestablecida.

## Capacidades

- Reescritura de texto dialectal de Gyeongsang hacia coreano estándar.
- Corrección de formas verbales y vocativos dialectales (por ejemplo, «밥 묵었나?» → «밥 먹었나?»).
- Reglas para partículas y terminaciones interrogativas («할매는 어데 갔노?» → «할머니는 어디 갔니?»).
- Regla específica para la construcción «~다 아이가» y su equivalente «~잖아» (validada solo con frases escritas por el autor).
- Distinción contextual de «와» frente a «왜» mediante conteos de palabras vecinas.
- Conservación de entradas que ya son estándar en la mayoría de los casos.
- Funcionamiento sin GPU, sin internet y sin dependencias externas.

## Casos de uso

- Preprocesado de transcripciones de voz: encadenado a un ASR previo (como `whisper-gyeongsang`), normaliza las salidas dialectales antes de alimentar un buscador o un sistema de análisis.
- Limpieza de corpus dialectales para investigación: reduce la variabilidad ortográfica del saturi antes de entrenar o evaluar modelos de procesamiento de lenguaje en coreano.
- Subsistemas de dictado en campos de formularios: corrige transcripciones cortas de hablantes mayores cuando el campo espera texto estándar.
- Normalización en herramientas de accesibilidad: convierte texto dialectal en pantalla a una variante más cercana al estándar para lectores que no dominan el saturi.
- Preetiquetado asistido de datos durante la anotación: los pares y reglas generan una propuesta inicial que el anotador humano revisa.
- Procesos en entornos sin red ni aceleradores: el tamaño de 0,4 MB y la ausencia de dependencias permiten ejecutarlo en sistemas embebidos o entornos restringidos de validación.
- Normalización de formularios de atención pública: como apoyo en interfaces donde el usuario escribe dialecto, siempre mostrando el original junto a la transformación.

## Benchmarks y rendimiento

Evaluación realizada sobre 21.518 frases de dos hablantes excluidos del entrenamiento. La referencia es el texto estándar anotado en el dataset, comparado por caracteres y sin espacios; no hubo evaluación humana del significado.

| Metrica | Resultado |
|---|---|
| Palabras dialectales cambiadas correctamente | 49 % (13.967 / 28.356) |
| Frases dialectales idénticas a la referencia | 27 % (3.180 / 11.744) |
| Reducción de la diferencia de caracteres | 39 % (49.767 → 30.607) |
| Frases dialectales que se alejan de la referencia | 5,4 % (630 / 11.744) |
| Frases ya estándar que se modifican indebidamente | 4,6 % (454 / 9.774) |
| Diferencia en el número de negaciones («안·못») | 0,8 % (171 / 21.518) |

| Efecto de la reducción por privacidad | Tabla completa | Versión publicada |
|---|---:|---:|
| Palabras dialectales corregidas | 16.206 (57 %) | 13.967 (49 %) |
| Diferencia de caracteres frente a la referencia | 28.011 | 31.489 |
| Frases con número distinto de negaciones | 150 | 171 |
| Frases estándar modificadas indebidamente | 528 | 454 |

## Requisitos de hardware

- VRAM: no aplica; es un fichero Python con una tabla JSON, sin inferencia neuronal.
- GPU: ninguna necesaria. Funciona íntegramente en CPU con Python 3.9 o superior.
- Memoria y disco: unos 0,4 MB de ficheros; sin dependencias externas que instalar.
- Despliegue: ejecución directa en línea de comandos (`python3 saturi.py "texto"`) o importación desde Python (`from saturi import Saturi`). No aplican servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible de forma explícita; al tratarse de búsquedas de pares de palabras y reglas en memoria, el coste por frase es despreciable frente a cualquier modelo neuronal.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyuwook/saturi-gyeongsang | Tabla de reglas + pares de palabras | No aplica | No aplica | CC BY 4.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| kyuwook/whisper-gyeongsang | Reconocimiento de voz específico de Gyeongsang | No disponible | No disponible | No disponible | Hugging Face; complementario, no compa

## Limitaciones y advertencias

- Solo corrige aproximadamente la mitad de las palabras dialectales (49 % de aciertos en la evaluación), con coincidencia exacta de frase en el 27 % de los casos.
- Puede invertir el significado: el autor documenta que «친구 아이가» (equivale a «친구잖아») se transforma en «친구 아니야».
- Omite marcas como «와» con valor de «por qué» en «니는 와 약을 안 묵었노?».
- Modifica indebidamente el 4,6 % de las frases que ya eran estándar.
- El 5,4 % de las frases dialectales queda peor respecto a la referencia tras la transformación.
- Los cuatro hablantes evaluados provienen de un reparto ya usado en desarrollos anteriores, de modo que el rendimiento sobre datos nuevos puede ser inferior.
- La regla de «~다 아이가» solo se validó con frases redactadas por el propio autor.
- La reducción por privacidad eliminó términos raros y degradó las métricas respecto a la tabla interna.
- No debe utilizarse en contextos de medicación, atención médica, financieros o de denuncia, según advertencia explícita del autor.
- Se recomienda mostrar siempre el texto original junto a la salida normalizada.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución al autor y a la fuente de datos AI-Hub (NIA, Corea del Sur).
- Versión temprana de investigación; los datos de descargas y likes en el repositorio eran de 0 en la fecha de consulta.

## Enlaces

- https://huggingface.co/kyuwook/saturi-gyeongsang
- https://huggingface.co/kyuwook/whisper-gyeongsang
- https://www.aihub.or.kr
