# arhansuba/trtok-32k

## Resumen

trtok-32k es un tokenizador BPE (Byte Pair Encoding) nativo para turco, desarrollado por Umut Arhan Subaşı y publicado bajo el identificador `arhansuba/trtok-32k`. No es un modelo de lenguaje, sino un componente de tokenización de vocabulario cerrado (31.970 piezas, 28.638 merges) diseñado específicamente para las propiedades fonológicas y ortográficas del turco, con implementación en Python de solo biblioteca estándar (unas 700 líneas), sin dependencias externas y auditable de extremo a extremo.

El problema que aborda es la baja eficiencia de los tokenizadores multilingües genéricos sobre turco, una lengua aglutinante con armonía vocálica y reglas de casing propias (la `İ` minúscula turca). trtok-32k impone tres restricciones medibles: la armonía vocálica limita las fusiones del vocabulario, el case folding sigue la regla turca en lugar de la Unicode, y el apóstrofo se trata como separador estructural de primer nivel para separar raíz y sufijo en nombres propios.

Es relevante ahora porque documenta de forma honesta su propio resultado negativo: el diseño alternativo `trmor-24k`, basado en morfología generativa, no funciona como tokenizador (produce exactamente `d+1` tokens para `d` sufijos), y el paquete incluye tanto el paper del estudio BPE como el del resultado negativo. Además, el tokenizador no gana en fertilidad frente a TURNA ni BERTurk, y lo declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con restricciones fonologicas (armonia vocalica) y pre-tokenizador estructural |
| Parametros totales | no disponible (no es un modelo neuronal; 31.970 piezas de vocabulario, 28.638 merges) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | JSON (`trtok-32k.json`); codigo en Python de biblioteca estandar |

## Arquitectura y entrenamiento

El tokenizador es un BPE clásico con tres modificaciones específicas del turco. Primero, una fusión se rechaza si uniría un sufijo de vocal anterior a una raíz de vocal posterior (restricción de armonía vocálica); el coste medido es de +0,0746 tokens/palabra (+4,23%) con vocabulario de 8k, a cambio de 0 piezas ilegales por armonía en el vocabulario (frente a 59 cuando la restricción está desactivada, como `ion`, `ia`, `ue`, `ation`). Segundo, el case folding sigue la regla turca: `İ` pasa a un único punto de código (`i`) en lugar de los dos de Unicode (`i` + U+0307); sobre 8.000 palabras reservadas, 102 tokenizan de forma distinta y el folding Unicode cuesta 186 tokens extra, con el peor caso `İlk` en 4 tokens (Unicode) frente a 1 token (turco). Tercero, el apóstrofo es un separador de primer nivel, de modo que la división raíz/sufijo y el propio apóstrofo hacen round-trip.

El entrenamiento se realizó únicamente sobre 65 MB de texto de Wikipedia en turco. No hay datos publicados sobre número de tokens de entrenamiento más allá de ese corpus, ni sobre RLHF, DPO o cualquier etapa de alineación (no aplica a un tokenizador). La innovación destacable es la inclusión de un canal lateral morfológico en el diseño alternativo `trmor-24k`, que genera todos los alomorfos de sufijo desde la fonología turca en lugar de aprender el vocabulario (`kitabı` → `[kitab, ı]`); el 94,9% de sus alomorfos emitidos son fonológicamente legales, pero no comprime, por lo que se documenta como resultado negativo y se ofrece solo por sus funciones `analyse()`/`root_of()`.

## Capacidades

- Tokenización BPE de texto turco con round-trip exacto garantizado (100,0% en los conjuntos reservados), sin byte fallback.
- Case folding conforme a la regla turca, con manejo correcto de `İ`/`i` y de las mayúsculas/minúsculas específicas del idioma.
- Separación estructural de raíz y sufijo en nombres propios mediante el apóstrofo (`Türkiye'nin`).
- Vocabulario sin uniones ilegales por armonía vocálica (0 piezas ilegales verificadas).
- Canal lateral morfológico en `trmor-24k` mediante `analyse()` y `root_of()`, útil para análisis lingüístico aunque no como tokenizador.
- Implementación de solo biblioteca estándar de Python, sin dependencias, auditable y testeable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: no es un modelo generativo.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador ofrece round-trip exacto y un vocabulario sin fusiones ilegales por armonía, lo que facilita la reproducibilidad del pipeline y la auditoría del vocabulario.
- Integración en pipelines de NLP en producción con requisitos de auditabilidad: al ser Python de biblioteca estándar sin dependencias, se puede revisar línea a línea y desplegar sin gestión de licencias de terceros.
- Análisis morfológico exploratorio: las funciones `analyse()` y `root_of()` de `trmor-24k` permiten separar raíz y sufijos para tareas de lingüística computacional, aunque no se recomienda usar `trmor-24k` como tokenizador principal.
- Investigación sobre fertilidad y eficiencia de tokenizadores: el paquete incluye `ablation.py` y `benchmark.py` con métricas reproducibles (tokens/palabra en Wikipedia y treebank) para comparar diseños.
- Normalización de texto turco con casing correcto: útil en sistemas de búsqueda o indexación donde el folding Unicode de `İ` introduce tokens espurios y degrada la coincidencia.
- Segmentación de nombres propios y sufijos en aplicaciones de extracción de entidades: el tratamiento del apóstrofo como separador estructural permite aislar la raíz del nombre propio de su sufijo de caso.
- Docencia y experimentación sobre BPE restringido por fonología: el código y los papers permiten reproducir el estudio y el resultado negativo de `trmor-24k`.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre conjuntos reservados con los mismos cargadores que las líneas base:

| Tokenizador | Vocabulario | Wikipedia (tokens/palabra) | Treebank (tokens/palabra) | Round-trip exacto |
|---|---|---|---|---|
| trtok | 31.970 | 1,4618 | 1,5320 | 100,0% |
| TURNA | 32.100 | 1,4125 | 1,3204 | no disponible |
| BERTurk | 32.000 | 1,4275 | 1,3451 | no disponible |

Lectura honesta declarada por el autor: trtok está un 3,4% por detrás de TURNA en fertilidad sobre Wikipedia y un 16% por detrás en el treebank. El déficit en treebank es el coste esperado de la restricción de armonía, ya que las palabras del treebank son lema+flexión, exactamente las uniones que la armonía prohíbe.

Resultados de `trmor-24k` (resultado negativo):

| Métrica | trmor | trtok (BPE) | TURNA |
|---|---|---|---|
| Global | 4,60 | 1,46 | 1,41 |
| 0 sufijos | 1,0000 | 1,1124 | 1,0740 |
| 1 sufijo | 2,0000 | 1,2288 | 1,1731 |
| 2 sufijos | 3,0000 | 1,2872 | 1,2138 |

## Requisitos de hardware

- No requiere GPU: es un tokenizador en Python puro, ejecutable en CPU.
- VRAM estimada: no aplica; el fichero `trtok-32k.json` ocupa del orden de megabytes (31.970 piezas, 28.638 merges), no se ha publicado el tamaño exacto.
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en cualquier entorno, incluidos dispositivos de bajos recursos y entornos sin aceleración.
- Opciones de despliegue: importación directa del módulo Python (`from trtok import Tokenizer`) tras añadir `code/` al path; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de inferencia.
- Latencia y throughput: no disponible; no se han publicado mediciones de rendimiento en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Wikipedia (tok/palabra) | Treebank (tok/palabra) | Round-trip exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| trtok-32k | 31.970 | 1,4618 | 1,5320 | 100,0% | CC BY-SA 4.0 | Hugging Face |
| TURNA | 32.100 | 1,4125 | 1,3204 | no disponible | no disponible | no disponible |
| BERTurk | 32.000 | 1,4275 | 1,3451 | no disponible | no disponible | no disponible |
| trmor-24k | no disponible | 4,60 (global) | no disponible | no disponible | CC BY-SA 4.0 | Incluido en el mismo repo |

## Limitaciones y advertencias

- No es el mejor en fertilidad: TURNA gana en ambos conjuntos reservados, con un 3,4% de ventaja en Wikipedia y un 16% en treebank.
- La regla de armonía es descriptiva, no morfología completa: comprueba la concordancia anterior/posterior en el punto de unión, pero no modela la armonía de redondeo de cuatro vías, la mutación consonántica (p/b, t/d, k/ğ), la elisión vocálica ni consulta un léxico.
- Entrenado solo con Wikipedia (65 MB de turco): un corpus centrado en treebank o en redes sociales asignaría las piezas de forma distinta.
- Sin evaluación downstream: todas las cifras son métricas de tokenizador medidas en una tarea exclusiva de tokenización; un tokenizador puede ganar estas métricas y perder en una tarea de modelo.
- El vocabulario tiene 31.970 piezas, no 32.000: la restricción de armonía más las piezas estructurales y de byte dejan un hueco, y el entrenamiento se detiene cuando no queda ninguna fusión legal por encima del umbral de frecuencia.
- Los 256 tokens de byte están en el vocabulario como entradas ordinarias, no como tokens especiales: un modelo construido sobre este tokenizador debe reservar esos ids.
- Licencia CC BY-SA 4.0: impone obligaciones de compartir igual para obras derivadas, lo que debe evaluarse antes de un uso comercial propietario.
- Riesgo de alucinación y sesgos: no aplica directamente al no ser un modelo generativo, pero el corpus de entrenamiento (Wikipedia) puede introducir sesgos de cobertura temática y de registro.
- No hay datos publicados de benchmarks downstream ni de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/arhansuba/trtok-32k
- Paper del estudio BPE: `paper.pdf` incluido en el repositorio
- Paper del resultado negativo de trmor: `paper-morph.pdf` incluido en el repositorio
- Código del tokenizador: `code/trtok.py` en el repositorio
- Código del tokenizador morfológico: `code/morph.py`, `code/parser.py`, `code/morph_tokenizer.py` en el repositorio
