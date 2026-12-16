# eigami/misaki-lexicons

## Resumen

`eigami/misaki-lexicons` no es un modelo de inteligencia artificial, sino un repositorio de datos publicado en Hugging Face que contiene una copia de los lexicones de pronunciación en inglés del proyecto misaki de hexgrad (variantes US y UK, en calidad "gold" y "silver"). Se trata de los mismos diccionarios con los que se entrenó el modelo de síntesis de voz Kokoro, redistribuidos sin modificar para que la aplicación Eigami video editor pueda descargarlos sin depender de la cuenta de otro usuario.

El repositorio incluye cuatro ficheros JSON: `gb_gold.json`, `gb_silver.json`, `us_gold.json` y `us_silver.json`. La aplicación que los consume verifica el SHA-256 de cada fichero antes de usarlo, lo que aporta integridad en la descarga. No contiene pesos de red neuronal, tokenizador ni pipeline de inferencia: su función es exclusivamente servir de diccionario fonético (IPA) para conversión de texto a fonemas en inglés.

Su relevancia es práctica y acotada: para desarrolladores que integren Kokoro o misaki en un pipeline de TTS en inglés, estos lexicones permiten mapear grafemas a fonemas IPA sin depender de diccionarios externos. Al estar bajo licencia Apache-2.0 y publicados como copia literal, resultan útiles como dependencia reproducible con verificación criptográfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de datos; lexicones JSON de pronunciación IPA) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (variantes US y UK) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`gb_gold.json`, `gb_silver.json`, `us_gold.json`, `us_silver.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal. El repositorio contiene diccionarios de pronunciación en formato JSON que asocian palabras en inglés con su transcripción en IPA. Según la atribución del autor original (hexgrad, issue 51 del repositorio misaki), los diccionarios "gold" se sembraron a partir de datasets locales de etiquetas IPA y se mapearon y filtraron con heurísticas propias; los "silver" se generaron a partir de los fonemas de espeak-ng 1.52 aplicados a la lista de palabras de dwyl/english-words, y se transformaron y filtraron contra los "gold". Los datasets subyacentes de los "gold" no se nombran en el repositorio original.

El repositorio no documenta proceso de entrenamiento, número de entradas por fichero, cobertura léxica ni métricas de calidad. La única garantía técnica indicada es que Eigami verifica el SHA-256 de cada fichero antes de usarlo en su aplicación.

## Capacidades

- Proporcionar transcripciones fonéticas IPA para palabras en inglés americano (US) y británico (UK).
- Servir de diccionario de pronunciación para pipelines de texto a voz (TTS) basados en misaki/Kokoro.
- Ofrecer dos niveles de calidad: "gold" (curado) y "silver" (generado con espeak-ng y filtrado).
- Descarga reproducible con verificación de integridad SHA-256 por parte de la aplicación consumidora.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües más allá del inglés.

## Casos de uso

- Síntesis de voz en inglés con Kokoro: el pipeline de TTS carga estos JSON como diccionario de grafema a fonema antes de pasar los fonemas al modelo acústico, evitando depender de la cuenta de hexgrad en Hugging Face.
- Editor de vídeo Eigami: la aplicación descarga los cuatro ficheros y verifica su SHA-256 para generar narración en inglés con pronunciación consistente entre variantes US y UK.
- Doblaje y locución automatizada: al disponer de variantes US y UK separadas, se puede seleccionar el acento británico o americano según el público objetivo del contenido.
- Evaluación de calidad de pronunciación: comparar las entradas "gold" frente a las "silver" permite medir la deriva de espeak-ng respecto a un diccionario curado en un conjunto de palabras concreto.
- Reproducibilidad de experimentos TTS: fijar una copia versionada de los lexicones con verificación de hash asegura que dos ejecuciones del mismo pipeline usen exactamente los mismos datos.
- Base para conversión grafema-fonema en herramientas educativas de inglés: los JSON pueden alimentar ejercicios de pronunciación o validadores de transcripción IPA en aplicaciones de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un repositorio de diccionarios y no de un modelo, no aplican métricas como MMLU, HumanEval o GSM8K; tampoco se documentan métricas de cobertura léxica ni de precisión fonética.

## Requisitos de hardware

- VRAM: no aplica; son ficheros JSON de texto que se cargan en memoria RAM.
- GPU: no requiere GPU. El consumo de RAM depende del tamaño de los cuatro JSON, que no se detalla en la información disponible.
- Cabe en cualquier equipo, incluidos portátiles y dispositivos embebidos, siempre que el pipeline TTS que los consume tenga recursos suficientes.
- Despliegue: descarga directa desde Hugging Face o inclusión como assets en la aplicación; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste relevante es el tiempo de carga y de búsqueda en el diccionario, no documentado.

## Comparativa con modelos similares

| Repositorio | Tipo | Idiomas | Licencia | Contenido |
|---|---|---|---|---|
| eigami/misaki-lexicons | Lexicones IPA (copia) | Inglés US/UK | Apache-2.0 | 4 JSON (gold/silver, US/UK) |
| hexgrad/misaki (GitHub) | Proyecto original de G2P | Inglés y otros | Apache-2.0 | Código y lexicones originales |
| espeak-ng 1.52 | Motor TTS/G2P | Multilingüe | GPL-3.0 | Motor y datos fonéticos |
| dwyl/english-words | Lista de palabras | Inglés | No disponible | Lista léxica sin IPA |

La diferencia principal frente al proyecto misaki original es que este repositorio es una copia literal sin código, pensada para consumo por parte de una aplicación concreta. Frente a espeak-ng, no incluye motor de reglas, solo datos derivados de sus fonemas en la variante "silver".

## Limitaciones y advertencias

- No es un modelo: no puede usarse para generación de texto, razonamiento ni ninguna tarea de inferencia lingüística más allá de consultar pronunciaciones.
- Cobertura léxica no documentada: no se indica cuántas palabras contiene cada fichero ni qué proporción del inglés cubre.
- Los diccionarios "silver" provienen de espeak-ng y pueden contener errores de pronunciación que el filtrado contra "gold" no elimina por completo.
- Los datasets de origen de los diccionarios "gold" no se identifican en el repositorio original, lo que limita la trazabilidad de su procedencia.
- Solo inglés (US y UK); no hay soporte para otros idiomas.
- Aunque la licencia es Apache-2.0, los derechos de los datos originales permanecen con sus autores; conviene revisar la licencia del proyecto misaki y de dwyl/english-words antes de redistribuir en productos comerciales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de mantenimiento continuado.
- La fecha de creación indicada (2026-11-22) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio antes de confiar en él en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eigami/misaki-lexicons
- Proyecto misaki original: https://github.com/hexgrad/misaki
- Issue de atribución de los lexicones: https://github.com/hexgrad/misaki/issues/51
- Lista de palabras de origen de los "silver": https://github.com/dwyl/english-words
