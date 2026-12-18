# botnick/thai-writing-lint

## Resumen

`thai-writing-lint` es una herramienta de evaluación y linting automático para texto en tailandés generado por modelos de lenguaje, desarrollada por el usuario botnick bajo el paraguas del proyecto Srida.ai. No es un modelo de lenguaje en sí, sino un conjunto de reglas de inspección (linter) empaquetado como repositorio de Hugging Face que analiza respuestas de LLM y cuantifica trece tipos de defectos de escritura en tailandés, expresados como número de respuestas afectadas por cada 100 respuestas evaluadas.

El problema que resuelve es la evaluación sistemática de la calidad del tailandés generado por LLM: errores como partículas de cortesía duplicadas (`ครับ/ค่ะ`), caracteres de reemplazo U+FFFD, caracteres latinos o chinos incrustados en palabras tailandesas, o respuestas truncadas a mitad de frase son poco frecuentes por respuesta individual y difíciles de detectar manualmente, pero determinan la naturalidad de un modelo a escala de miles de respuestas. La herramienta permite medir esos defectos de forma reproducible y comparar modelos.

Es relevante porque el tailandés está poco cubierto en las evaluaciones de LLM open source, y esta herramienta ofrece una métrica concreta y reproducible (con hashes fijados) para comparar modelos en ese idioma. Su tamaño de repositorio es de 0.0 GB, no requiere GPU ni modelo de lenguaje, solo Python 3.9+ y PyThaiNLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de linting basada en reglas, no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (repositorio de codigo Python; tamano 0.0 GB) |

## Arquitectura y entrenamiento

No se trata de una red neuronal ni de un modelo entrenado. `thai-writing-lint` es un linter determinista que combina reglas léxicas y de segmentación sobre texto tailandés. Utiliza el segmentador de palabras `newmm` de PyThaiNLP para el análisis a nivel de palabra, y aplica trece comprobaciones de defectos que el autor ha fijado mediante hashes para garantizar reproducibilidad.

El diseño incluye salvaguardas contra falsos positivos: no penaliza contenido dentro de bloques de código, texto entre comillas, paréntesis, tablas ni nombres de hablante en diálogos. Además, si el prompt del usuario solicita chino, pregunta sobre partículas de cortesía, pide una plantilla de carta o cierra la conversación, los chequeos correspondientes no cuentan como defecto. El autor indica que el conjunto de reglas no marca ningún texto correcto de su conjunto de pruebas interno como defecto.

No hay datos de entrenamiento, dataset ni proceso de RLHF/DPO porque no es un modelo entrenado. La herramienta se distribuye como código Python con dependencia de `pythainlp` (probado con PyThaiNLP 5.4.1 en Python 3.12).

## Capacidades

- Detección de trece tipos de defectos de escritura en tailandés, entre ellos: partículas de cortesía duplicadas (`ครับ/ค่ะ`), caracteres de reemplazo U+FFFD, caracteres latinos no ingleses incrustados en palabras tailandesas, caracteres chinos no solicitados, respuestas truncadas, palabras repetidas por error y palabras inglesas funcionales adheridas al tailandés.
- Análisis a nivel de palabra mediante segmentación con `newmm` de PyThaiNLP.
- Evaluación consciente del prompt: ajusta qué chequeos aplican según lo que el usuario haya pedido.
- Exclusión de código, citas, paréntesis, tablas y nombres de hablante del cómputo de defectos.
- Salida en formato de recuento de defectos por cada 100 respuestas, con resultados por respuesta individual.
- Modo CLI para ficheros JSONL de respuestas (con prompts opcionales) y para texto único mediante `--text`.
- Exportación de resultados por respuesta a JSONL con la opción `--json OUT.jsonl`.
- No requiere GPU ni modelo de lenguaje; solo Python 3.9+ y PyThaiNLP.

## Casos de uso

- Evaluación comparativa de modelos en tailandés: ejecutar el linter sobre 1.500 respuestas de varios modelos (como hace el autor con Srida v1, OpenThai 2.2.1, centillex TH y Qwen4-35B-A3B) para obtener una tabla de defectos por cada 100 respuestas y decidir qué modelo produce tailandés más natural.
- Control de calidad en pipelines de generación de contenido en tailandés: integrar el linter en un paso de post-procesado que marque respuestas con caracteres U+FFFD, truncamientos o mezcla de alfabetos antes de publicarlas.
- Detección de contaminación multilingüe en modelos: identificar cuándo un modelo inserta caracteres chinos o palabras latinas no inglesas en medio de texto tailandés, un fallo frecuente en modelos multilingües.
- Regresión en actualizaciones de modelo: fijar los resultados del linter como métrica de regresión al cambiar de checkpoint o de cuantización (el autor usa Q4_K_M sobre llama.cpp con modo de pensamiento desactivado).
- Auditoría de prompts que piden formatos concretos: gracias a la consideración del prompt, se puede verificar que un modelo no introduce partículas de cortesía duplicadas cuando el usuario pide una plantilla de carta o una conversación cerrada.
- Investigación sobre calidad lingüística del tailandés: usar los trece chequeos como taxonomía reproducible de errores para estudiar patrones de fallo en modelos de distintos tamaños y familias.
- Validación de datos sintéticos: comprobar respuestas generadas automáticamente en tailandés antes de usarlas como datos de entrenamiento o evaluación.

## Benchmarks y rendimiento

El autor publica resultados del linter aplicados a cuatro modelos, con 500 preguntas internas por modelo, 3 semillas (1.500 respuestas por modelo), modo de pensamiento desactivado y ficheros Q4_K_M sobre llama.cpp. Los números indican respuestas con defecto por cada 100 respuestas (menor es mejor); "(ns)" indica diferencia no significativa.

| Modelo | Partículas duplicadas | Carácter roto | Truncado | Latín adherido | Chino |
|---|---:|---:|---:|---:|---:|
| Srida v1 | 0.40 | 0.13 | 1.33 | 0.20 | 0.13 |
| OpenThai 2.2.1 | 3.00 | 0.53 (ns) | 2.93 | 1.93 | 0.00 (ns) |
| centillex TH (Wisp v3.3) | 4.33 | 0.87 | 3.13 | 0.53 (ns) | 0.20 (ns) |
| Qwen4-35B-A3B original | 2.80 | 0.33 (ns) | 6.73 | 28.13 | 47.13 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la herramienta no usa GPU ni modelo neuronal.
- GPU recomendadas: ninguna; funciona en CPU.
- Cabe en cualquier máquina con Python 3.9 o superior.
- Dependencias: `pythainlp` (probado con la versión 5.4.1). La primera ejecución tarda unos segundos porque PyThaiNLP carga su diccionario.
- Opciones de despliegue: uso directo como módulo Python (`python -m thai_writing_lint`), clonando el repositorio de Hugging Face; no requiere servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la ejecución inicial tarda unos segundos por la carga del diccionario.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada herramientas comparables de linting específico para tailandés generado por LLM. Los modelos que aparecen en la tabla de resultados (Srida v1, OpenThai 2.2.1, centillex TH y Qwen4-35B-A3B) son los objetos evaluados por la herramienta, no alternativas a ella.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo analiza texto existente con reglas.
- La cobertura se limita a los trece tipos de defectos definidos por el autor; otros errores de escritura en tailandés (gramática, registro, ortografía compleja) pueden no detectarse.
- Los resultados dependen de la segmentación con `newmm` de PyThaiNLP; cambios de versión de PyThaiNLP podrían alterar los recuentos.
- La evaluación consciente del prompt añade contexto, pero puede requerir prompts bien formados para no contar como defecto peticiones legítimas de otros idiomas o formatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión de los chequeos en dominios no cubiertos por su conjunto de pruebas interno.
- El número de respuestas de ejemplo incluido es pequeño (15 respuestas), insuficiente para calibrar el linter en dominios específicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/thai-writing-lint
- README en inglés: https://huggingface.co/botnick/thai-writing-lint/blob/main/README.en.md
- Licencia: https://huggingface.co/botnick/thai-writing-lint/blob/main/LICENSE
- Modelo evaluado (Srida v1): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
