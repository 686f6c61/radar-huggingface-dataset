# botnick/paired-eval

## Resumen

`paired-eval` no es un modelo de lenguaje, sino un conjunto de herramientas y resultados de evaluación publicados en Hugging Face por el autor `botnick` (vinculado al proyecto Srida.ai). Su propósito es comparar dos modelos o endpoints de chat completions de forma emparejada: se envían las mismas preguntas con la misma semilla a ambos sistemas, se puntúan las respuestas con un verificador Python (coincidencia exacta con `gold` o una función `score(item, answer) -> bool` definida por el usuario) y se aplica una prueba de McNemar exacta de dos colas sobre los pares discordantes (aciertos solo en A o solo en B).

El repositorio incluye un modo de calidad (comparación estadística) y un modo de velocidad que mide TTFT y tokens por segundo mediante streaming alternando el orden AB/BA para reducir sesgos de orden. La relevancia actual radica en que la evaluación emparejada con McNemar es más sensible que comparar tasas agregadas cuando las diferencias entre modelos son pequeñas, y el autor lo demuestra con la comparación publicada entre Srida v1 y su modelo base UH sobre 500 preguntas y 11 semillas (5.500 respuestas por modelo).

El repositorio ocupa 0,0 GB y se distribuye bajo licencia Apache-2.0, con documentación en tailandés e inglés. Requiere Python 3.10 o superior y, para el runner y la demo, solo la biblioteca estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de evaluación, no modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio de código y resultados, no de pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado: `paired-eval` es un harness de evaluación escrito en Python 3.10+ que depende únicamente de la biblioteca estándar. Su diseño se apoya en tres componentes: un cliente que envía peticiones a dos endpoints compatibles con la API de chat completions de OpenAI (pueden ser el mismo servidor), un verificador de respuestas (comparación exacta con `gold` por defecto o función de puntuación personalizada) y un módulo estadístico que aplica la prueba de McNemar exacta de dos colas sobre los pares discordantes, tanto por ítem como por semilla.

El modo de velocidad realiza un calentamiento previo, envía las peticiones en streaming alternando el orden AB/BA y mide TTFT y tokens por segundo. Si el endpoint no informa del uso de tokens, la opción `--no-stream-usage` mantiene las métricas temporales pero deja la tasa de tokens como nula. La reproducibilidad depende del soporte del campo `seed` por parte de cada servidor; las opciones de muestreo se fijan con `--options '{"temperature":0,"top_p":1}'`. Si la API o el verificador fallan, la comparación se detiene de inmediato.

## Capacidades

- Comparación emparejada A/B de dos endpoints de chat completions con las mismas preguntas y semillas.
- Clasificación de cada par en cuatro categorías: aciertan ambos, acierta solo A, acierta solo B, fallan ambos.
- Prueba de McNemar exacta de dos colas, agregada por ítem y por semilla.
- Verificación de respuestas mediante coincidencia exacta con `gold` o función `score(item, answer) -> bool` definida por el usuario.
- Modo de velocidad con streaming: calentamiento, alternancia AB/BA, medición de TTFT y tokens por segundo.
- Demo autocontenida en CPU (`python3 demo.py`) que levanta un API HTTP simulado y ejecuta ambos modos sin red ni dependencias externas.
- Soporte de autenticación mediante variables de entorno `KEY_A` y `KEY_B`, y configuración de bases `BASE_A` y `BASE_B`.
- Salida en JSON con respuestas crudas y opciones de muestreo incluidas, para trazabilidad.

## Casos de uso

- Validación de una mejora concreta tras fine-tuning (por ejemplo, LoRA): el modo de calidad permite comprobar si una reducción de defectos en un idioma es estadísticamente significativa y no producto del azar, como en la comparación publicada entre Srida v1 y UH con p = 6,4e-41 en palabras finales duplicadas.
- Comparación de proveedores o versiones de API: al aceptar dos endpoints distintos (o el mismo), permite decidir entre dos modelos desplegados midiendo solo los pares discordantes, lo que reduce el número de muestras necesario frente a comparar medias agregadas.
- Evaluación de regresiones en CI: el runner devuelve códigos de salida y JSON por ejecución, por lo que puede integrarse en un pipeline que compare el modelo candidato con el de producción sobre un conjunto fijo de ítems y semillas.
- Benchmarking de latencia justo: el modo de velocidad con calentamiento y alternancia AB/BA sirve para comparar TTFT y tokens por segundo de dos despliegues sin el sesgo de orden que introduce medir siempre primero el mismo sistema.
- Auditoría de calidad lingüística en tailandés: la función de puntuación personalizada permite codificar detectores de defectos (palabras finales duplicadas, caracteres corruptos, truncamientos) y cuantificar su frecuencia con significación estadística.
- Investigación reproducible: al fijar `temperature=0` y `top_p=1` y registrar las opciones y las respuestas crudas, los resultados pueden auditarse y reproducirse, siempre que el servidor respete el campo `seed`.

## Benchmarks y rendimiento

El repositorio no evalúa un modelo propio, pero publica resultados de la comparación entre Srida v1 y UH (modelo base) sobre 500 preguntas con 11 semillas (5.500 respuestas por modelo):

| Defecto | UH | Srida v1 | b (solo UH) | c (solo Srida v1) | McNemar exacto |
|---|---:|---:|---:|---:|---|
| Palabras finales duplicadas | 3,51 | 0,45 | 178 | 10 | p = 6,4e-41 |
| Caracteres corruptos | 0,51 | 0,05 | 28 | 3 | p = 4,6e-06 |
| Truncamientos | 2,85 | 1,45 | 111 | 34 | p = 9,9e-11 |
| Repeticiones (revisión humana) | 1,36 | 0,73 | 75 | 40 | p = 0,0014 |
| Letras latinas pegadas a tailandés (revisión humana) | 0,53 | 0,18 | 28 | 9 | p = 0,0026 |
| Texto en bucle | 0,02 | 0,11 | 1 | 6 | p = 0,12 (no significativo) |

En capacidad general, sobre 400 preguntas (100 de MMLU, ThaiExam, GSM8K y MBPP cada una), UH obtuvo 333/400 y Srida v1 332/400 con p = 1, es decir, sin diferencia significativa. El autor no publica los conjuntos de preguntas usados para medir defectos para evitar que se utilicen en entrenamientos futuros.

## Requisitos de hardware

- No requiere GPU: el runner y la demo funcionan en CPU con Python 3.10+ y solo la biblioteca estándar.
- El consumo de recursos depende de los endpoints remotos que se comparen, no del repositorio.
- Despliegue: ejecución directa con `python3 paired.py eval` y `python3 paired.py speed`; la demo se lanza con `python3 demo.py`.
- Latencia y throughput: no aplican al repositorio; el modo de velocidad mide TTFT y tokens por segundo de los endpoints comparados.
- Almacenamiento: el repositorio ocupa 0,0 GB; los resultados se guardan en la carpeta `runs/`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada herramientas comparables de evaluación emparejada con McNemar exacta para chat completions.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para inferencia.
- La reproducibilidad depende de que el servidor respete el campo `seed`; el autor advierte que esto varía según el servidor.
- El modo de velocidad exige soporte de streaming; sin informe de uso de tokens, la tasa de tokens queda como nula.
- Las opciones de muestreo deben ser las mismas en ambos endpoints; si se usan opciones específicas de un sistema, ambos deben soportarlas.
- Cualquier fallo de la API o del verificador detiene la comparación de inmediato.
- Los informes guardan respuestas crudas y opciones de muestreo, por lo que conviene revisar el contenido antes de publicarlos.
- Se recomienda usar un archivo de salida nuevo en cada experimento para no mezclar ejecuciones.
- La documentación principal está en tailandés; existe versión en inglés (`README.en.md`).
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el software.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/paired-eval
- README en inglés: https://huggingface.co/botnick/paired-eval/blob/main/README.en.md
- Licencia: https://huggingface.co/botnick/paired-eval/blob/main/LICENSE
- Ejemplo de salida de calidad: https://huggingface.co/botnick/paired-eval/blob/main/examples/paired-output.json
- Ejemplo de salida de velocidad: https://huggingface.co/botnick/paired-eval/blob/main/examples/speed-output.json
- Modelo relacionado (Srida v1): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
