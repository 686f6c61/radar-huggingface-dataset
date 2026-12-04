# Cudecnik/Inkling-2-Mini-steering-matrix

## Resumen

Inkling-2-Mini-steering-matrix es una colección de vectores de control (steering vectors) para el modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario Cudecnik. No contiene pesos del modelo: son ficheros de aproximadamente 0,4-0,5 MiB por eje que se suman a las señales internas del modelo en tiempo de inferencia para modular su comportamiento en seis ejes distintos (longitud de respuesta, idioma, registro, entre otros). El repositorio incluye checksums y un `config.json` legible por máquina, y la escala cero es bit a bit idéntica a no cargar ningún vector.

El modelo base, Inkling-2-Mini, es un modelo con arquitectura en bucle (looped) de 26.400 millones de parámetros totales, de los cuales 3.400 millones están activos por token, según la model card. Los vectores se construyen como la diferencia entre las señales internas medias del modelo ante respuestas de dos estilos opuestos (por ejemplo, "corta" frente a "detallada", o "en inglés" frente a "en alemán"), y se aplican con un coeficiente pequeño para desplazar el comportamiento en la dirección deseada.

La relevancia de esta publicación es práctica: ofrece una alternativa ligera al fine-tuning para ajustar el comportamiento del modelo (tono, longitud, idioma) sin modificar los pesos, con un coste declarado de entre el 1,4 % y el 3,3 % de la velocidad de decodificación y sin ocupar espacio en el contexto. La licencia es CC-BY-4.0 y el idioma declarado del repositorio es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre modelo base en bucle (looped); el modelo base es Inkling-2-Mini |
| Parámetros totales | No disponible para los vectores; el modelo base tiene 26.400 millones |
| Parámetros activos | No disponible para los vectores; el modelo base tiene 3.400 millones activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible para los vectores; el modelo base se probó en cuantización SQ-20 |
| Idiomas soportados | Inglés (declarado en el repositorio); un eje permite desplazar la respuesta hacia alemán |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Ficheros de vectores de aproximadamente 0,4-0,5 MiB por eje, con checksums y `config.json`; no hay pesos del modelo |

## Arquitectura y entrenamiento

Los vectores se generan mediante activation steering: se registran las señales internas del modelo base ante respuestas de dos estilos opuestos y se calcula la diferencia de sus medias. Esa diferencia constituye el vector, que se suma a las activaciones en tiempo de ejecución con una dosis relativa (fracción del tamaño típico de las señales internas) y un signo que selecciona el lado del eje. El método no es original de los autores; lo propio es la verificación práctica y la combinación de varios ejes, con preregistro, vectores de control y evaluación a ciegas.

El modelo base es un modelo en bucle: la model card indica 48 visitas y que el vector se indexa por ejecución de capa, con visitas 4-43 en la variante publicada. El modo de aplicación es "add". La dosis se expresa como fracción relativa y se acompaña del coeficiente c para el fichero en crudo (c = dosis / divisor). Se documentan resultados negativos como "sin mejora en nuestras condiciones" o "sin diferencia", y se advierte de que los experimentos son pequeños y de que el modelo y las dosis fueron elegidos por los autores.

## Capacidades

- Modulación de la longitud de la respuesta: con una dosis del 3 % del tamaño de las señales internas (c = ∓0,357) la respuesta a "What is a banana?" pasa de 225 a 93 caracteres, o se estira hasta 578.
- Cambio de idioma: el vector de idioma a +0,03 (c = 0,583) convierte una respuesta en inglés en una en alemán en 24 de 25 casos; a +0,015 (c = 0,292), en 1 de 25.
- Ajuste del registro y del tono de la respuesta mediante vectores de comportamiento.
- Combinación de varios vectores y dosis para obtener efectos propios de un fine-tuning, por ejemplo razonamiento más corto.
- Reutilización del mismo fichero en distintos escenarios y a distintas dosis.
- Desactivación total con escala cero, bit a bit idéntica a no cargar el vector.
- Verificación del fichero mediante checksum y comprobación de forma.
- No incluye tool calling, visión, audio ni modo de razonamiento propios: son capacidades del modelo base, no de los vectores.

## Casos de uso

- Control de verbosidad en producción: aplicar el eje de longitud con una dosis negativa para acortar respuestas en interfaces conversacionales donde el espacio es limitado, sin tocar los pesos ni el prompt de sistema.
- Localización rápida de respuestas: usar el eje de idioma para desplazar la salida hacia alemán en flujos multilingües, con la advertencia de que la calibración de dosis depende del modelo, la cuantización y el motor.
- Ajuste de tono en atención al cliente: combinar vectores de registro para que las respuestas adopten un tono más formal o más cercano según el canal, reutilizando el mismo fichero entre escenarios.
- Role-play y personajes: fijar la manera y el carácter de una persona con un vector de comportamiento, ajustando la dosis por escena sin reentrenar.
- Investigación en interpretabilidad: usar los vectores y las grabaciones de activaciones publicadas como material de estudio de las direcciones internas del modelo y de su efecto sobre la salida.
- Evaluación comparativa de métodos de control: contrastar el efecto de un vector frente a un prompt de sistema en la misma tarea, dado que la model card indica que en tareas amplias un prompt holístico supera al vector en aproximadamente un orden de magnitud en la puntuación de rúbrica.
- Despliegue con conmutación en caliente: activar o desactivar el vector mediante la escala de la petición, sin recargar el modelo, en servicios que necesiten perfiles de comportamiento distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta las demostraciones cualitativas y cuantitativas descritas: la variación de longitud de la respuesta a "What is a banana?" (225 a 93 o 578 caracteres) y la tasa de cambio de idioma (24 de 25 casos a dosis +0,03; 1 de 25 a +0,015). También se declara un coste de velocidad de decodificación de entre el 1,4 % y el 3,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los vectores; depende del modelo base Inkling-2-Mini (26.400 millones de parámetros totales, 3.400 millones activos), que se probó en cuantización SQ-20.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: se requiere soporte a nivel de motor para la suma de vectores sobre las activaciones; no se especifican motores concretos en la información disponible.
- Latencia y throughput: el vector añade un coste declarado de entre el 1,4 % y el 3,3 % de la velocidad de decodificación; no se aportan cifras absolutas.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-steering-matrix | Fine-tuning "para un comportamiento" | Prompt de sistema |
|---|---|---|---|
| Qué es | Fichero de vectores de aproximadamente 0,4-0,5 MiB por eje | Pesos del modelo distintos | Texto en el contexto |
| Activación y desactivación | Escala en la petición; 0 equivale a no cargar vector | Requiere pesos distintos | Se elimina del contexto |
| Ajuste | Dosis, en ambos sentidos | Ninguno | Reformulación del prompt |
| Verificación | Checksum, forma, dosis en cabecera de respuesta | Difícil | Difícil |
| Efecto comparado | Menor que un prompt holístico en tareas amplias, según la model card | No disponible | Aproximadamente un orden de magnitud más en puntuación de rúbrica, según la model card |
| Licencia | CC-BY-4.0 | No disponible | No aplica |

No se dispone de datos de benchmarks que permitan comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Donde se comparó directamente un vector con un prompt, el prompt no fue más débil: en tareas amplias, un prompt de sistema del polo holístico eleva la puntuación de rúbrica aproximadamente un orden de magnitud más que el vector.
- Los ejes del mismo nombre se comportan de forma distinta en modelos diferentes, y la calibración de la dosis depende del modelo, la cuantización y el motor.
- Se necesita soporte a nivel de motor para aplicar los vectores.
- El efecto del vector puede ser sutil y difícil de observar.
- Algunos ejes pueden reducir la precisión en ciertos benchmarks, porque el modelo piensa y responde de forma distinta.
- Los experimentos son pequeños y el modelo y las dosis fueron elegidos por los autores; los resultados negativos se registran como "sin mejora en nuestras condiciones" o "sin diferencia", no como prueba de ausencia de efecto.
- El repositorio declara `inference: false`; no contiene pesos del modelo.
- El idioma declarado es únicamente el inglés, aunque un eje permite desplazar la salida hacia alemán.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones del modelo base Inkling-2-Mini, que pueden ser distintas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible para los vectores; son los del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio paraguas (paper, análisis, pares de calibración, `AGENTS.md`, demostración "banana"): https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Grabaciones de activaciones: https://huggingface.co/datasets/Cudecnik/Inkling-2-Mini-steering-activations
- Matriz para Qwen3.8-Flash-Next: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Matriz para Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Matriz para Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Referencia arXiv 2308.10248: https://arxiv.org/abs/2308.10248
- Referencia arXiv 2312.06681: https://arxiv.org/abs/2312.06681
