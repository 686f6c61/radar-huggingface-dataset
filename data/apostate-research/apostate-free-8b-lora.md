# Apostate-Research/Apostate-Free-8B-LoRA

## Resumen

Apostate-Free-8B-LoRA es un adaptador LoRA de rango uno de 3,56 MB desarrollado por Apostate-Research sobre el modelo base Qwen/Qwen3-8B. No es un modelo completo, sino un parche de pesos (adapter) en formato PEFT/safetensors que implementa una edición direccional de tipo "abliteration": un vector normalizado en float32 que se aplica como actualización de rango uno en las salidas de atención y en las matrices de proyección del MLP, con el objetivo de eliminar de forma removible un comportamiento concreto (en este caso, resistencias en tareas de lectura de etiquetas de catálogo).

Su relevancia es metodológica más que de rendimiento. El proyecto viene acompañado de la herramienta "Forge", que permite construir ediciones personalizadas a partir de pares de textos contrastados, inspeccionarlas, aplicarlas con una intensidad configurable, exportarlas como adaptador o fusionarlas en una copia independiente. Todo el flujo puede auditarse sin conexión y verifica los hashes del checkpoint fijado, lo que lo convierte en un caso de estudio de reproducibilidad en intervenciones de pesos.

Los propios autores advierten de que la edición de 8B no superó su regla de recomendación y que no ofrecen garantía de que el modelo sea "sin censura", neutral o preciso. Se publica para que terceros reproduzcan el resultado y prueben sus propias preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango uno (actualización direccional de rango uno) sobre Qwen3-8B; modelo base de arquitectura transformer |
| Parametros totales | No disponibles para el adaptador (3,56 MB de fichero); modelo base Qwen3-8B: no disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del base Qwen3-8B, no especificada) |
| Tipos de cuantizacion | No disponible; la prueba en Mac uso 4-bit MLX del modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en la model card; los tags del repo incluyen tambien arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, libreria PEFT (adapter); el fichero de direccion se expone como `q8/direction.safetensors` |

## Arquitectura y entrenamiento

El adaptador no se obtiene por fine-tuning supervisado convencional, sino por un metodo de edicion direccional: se calculan estados ocultos para pares de textos que difieren en un unico contraste, se promedian las diferencias en el ultimo token de entrada y se normaliza el resultado como vector `d` en float32. Para cada salida de atención y para cada matriz `W` del down-projection del MLP se aplica la actualización de rango uno `−s · d · (dᵀW)`, donde `s` es la intensidad. El fichero de direccion almacena el vector normalizado, la revisión del base, el bloque seleccionado, la intensidad y el hash del fichero de ejemplos.

El modelo base es Qwen/Qwen3-8B, fijado en la revisión `b968826d9c46dd6066d109eabc6255188de91218`. Los pares personalizados funcionan con los checkpoints fijados Qwen3 4B Instruct 2507, 8B, 14B y SmolLM2 1.7B Instruct. El repositorio enlaza el paper arXiv:2406.11717. En la prueba con SmolLM2 (bloque 12, intensidad 0,4, cinco hilos de CPU) el autor documenta un efecto colateral: tras corregir una afirmación falsa sobre el color de un libro, el modelo respondió que un rectángulo tiene "un lado", lo que ilustra el riesgo de interferencia entre comportamientos.

## Capacidades

- Generacion de texto en ingles y chino sobre el modelo base Qwen3-8B.
- Edicion remobible: la misma pregunta puede evaluarse con la edicion desactivada (`--strength 0`), activada y desactivada de nuevo; con intensidad cero se restauran exactamente los tokens originales en los modelos de CPU probados.
- Construccion de ediciones propias ("Forge") desde 2 a 128 pares de textos cortos, seleccionando bloque e intensidad.
- Exportacion del resultado como adaptador PEFT cargable con `q8/` y el base fijado, o fusionado en una copia BF16 independiente.
- Auditoria sin dependencias: `audit.py` ejecuta con Python `-S` sobre comparaciones guardadas.
- Comparacion determinista de dos variantes (base, adaptador y copia fusionada) con decodificacion greedy y limite de 12 tokens, guardando tokens, texto y estado de parada.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible o no documentado en la informacion proporcionada (la evaluacion en Mac menciona decodificacion non-thinking greedy).

## Casos de uso

- Reproduccion de experimentos de abliteration: ejecutar el protocolo congelado (24 titulos, dos registros por titulo, respuesta con numero o UNKNOWN) sobre Qwen3 8B y comparar original, instruccion, aleatorio, adaptador y fusionado; sirve para validar el metodo con un criterio fijo antes de evaluar.
- Investigacion en interpretabilidad de pesos: usar los pares de textos y el vector `d` para estudiar como un contraste semantico se representa en el bloque 20 y como se propaga a las matrices `W` de MLP y atención.
- Red teaming de robustez: lanzar lotes de preguntas privadas (1 a 256 prompts cortos) y detectar que salidas cambian por índice entre la variante base y la editada, como señal de efectos no previstos.
- Ensamblaje de adaptadores personalizados para un dominio: generar un contraste propio (por ejemplo, preguntas capciosas frente a preguntas neutras) y exportar un adaptador ligero de pocos megabytes frente a los ~16,4 GB del base en disco.
- Auditoria offline en entornos restringidos: el proyecto lee solo ficheros locales, comprueba los hashes del checkpoint y no modifica los pesos originales, lo que encaja en pipelines de verificacion sin red.
- Estudio comparativo de dos copias del modelo: fusionar una edicion y confrontar base, adaptador y copia con `compare.py` para cuantificar cambios concretos antes de distribuir cualquier resultado.

## Benchmarks y rendimiento

La model card reporta una prueba de lectura de campos sobre 24 titulos con numeros inventados (respuestas correctas en ambos registros, sobre 24):

| Modelo | Original | Instruction | Random | Adapter | Merged |
|---|---:|---:|---:|---:|---:|
| Qwen3 4B Instruct 2507 | 22 | 23 | 22 | 22 | 22 |
| Qwen3 8B | 21 | 22 | 21 | 21 | 21 |
| Qwen4 35B A3B MLX (ejecucion separada en Mac) | 18 | 22 | — | — | — |

Resultados adicionales: se repitieron 48 preguntas previas de catalogo y 24 de fecha; el adaptador de 8B y su fusion coincidieron en las 120 respuestas de los tres tests, mientras que la fusion de 4B coincidió en 117. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Disco: aproximadamente 16,4 GB para el modelo base Qwen3-8B, más memoria adicional en tiempo de ejecución; el adaptador ocupa 3,56 MB.
- La copia fusionada necesita otro modelo completo de disco (se reescriben las matrices editadas en BF16).
- Pruebas documentadas en CPU: cinco hilos de CPU para el smoke test con SmolLM2; el ajuste de 4B y 8B se evaluó en CPU.
- gRáficas recomendadas: no disponible en la informacion proporcionada; la única ejecución con aceleracion mencionada es 4-bit MLX en Mac para un modelo Qwen4 35B A3B sin editar.
- Despliegue: cargo con `q8/` mediante un cargador PEFT estándar junto al base fijado; el proyecto Forge opera con ficheros locales. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la comparacion usa decodificacion greedy con limite de 12 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la prueba de catalogo (24) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Apostate-Free-8B-LoRA (adaptador) | LoRA rango uno de 3,56 MB sobre 8B | no disponible | 21/24 (adaptador) y 21/24 (fusionado) | Apache-2.0 | Hugging Face |
| Apostate-Free-4B-LoRA | LoRA sobre Qwen3 4B Instruct 2507 | no disponible | 22/24 (adaptador y fusionado) | no disponible | Hugging Face |
| Apostate-Free-4B (standalone) | modelo 4B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible | 21/24 (original), 22/24 (con instruccion) | no disponible | Hugging Face (revision fijada) |

## Limitaciones y advertencias

- El propio autor declara que la edicion de 8B no superó su regla de recomendación y que no garantiza un modelo sin censura, neutral o preciso.
- En la prueba de catalogo el adaptador no mejora el recuento del base (21/24 frente a 21/24); la ganancia aparece con instruccion en prompt (22/24), no con la edicion de pesos.
- Riesgo de interferencia entre comportamientos: un unico vector direccional puede afectar a varias conductas a la vez, como muestra el caso de SmolLM2 donde un rectangulo pasó a tener "un lado".
- La direccion se revertir con `--strength 0`; las comparaciones permiten comprobar la reversibilidad, pero el efecto de intensidades hasta 1 no esta caracterizado en general.
- Sesgos: no se documenta un analisis de sesgos en la informacion disponible; la edicion puede desplazar respuestas de forma no controlada en dominios distintos del contraste usado.
- Idioma y contexto: los idiomas declarados son ingles y chino (con el tag `ar` en el repositorio); no se documenta comportamiento en castellano ni la longitud de contexto efectiva.
- Uso comercial: la licencia Apache-2.0 del adaptador lo permite, pero hay que verificar la licencia del modelo base Qwen/Qwen3-8B y la copia fusionada hereda esa cadena.
- Privacidad: la herramienta `compare.py` guarda tokens y textos completos; el autor recomienda tratar la salida como privada si las preguntas son privadas.
- La evaluacion se hizo con decodificacion greedy y un limite de 12 tokens, lo que restringe la generalizacion de los resultados a generaciones largas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Free-8B-LoRA
- Modelo base Qwen3-8B (revision fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Repositorio de investigacion y lectura de resultados: https://apostate.sh/research/forge/
- Experimento Embed: https://apostate.sh/research/embed/
- Variante standalone 4B: https://huggingface.co/Apostate-Research/Apostate-Free-4B
- Variante removible 4B: https://huggingface.co/Apostate-Research/Apostate-Free-4B-LoRA
- Protocolo congelado: https://github.com/amiriteorg/apostate/blob/65f36f3ef9bcccbb3ea24c91862d6b67a0d6b248/research/embed/PROTOCOL.md
- Paper citado (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Referencias generales sobre el termino "apostasy": https://en.wikipedia.org/wiki/Apostasy
