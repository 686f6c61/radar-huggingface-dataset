# dubu-stack/gemma-4-31b-it-DUBU

## Resumen

`dubu-stack/gemma-4-31b-it-DUBU` es una cuantizacion nativa en formato `.dubu` del modelo `google/gemma-4-31B-it`, publicada por el usuario `dubu-stack` el 19 de diciembre de 2026. Su proposito es ofrecer los pesos del modelo de 31.000 millones de parametros de Google en dos perfiles de cuantizacion (20 GB y 28 GB) listos para ejecutarse con la herramienta de inferencia `dubu`, reduciendo los requisitos de memoria respecto a los pesos originales en precision completa.

El modelo hereda la arquitectura y las capacidades del modelo base de Google (Gemma 4, 31B, variante instruction-tuned), pero el repositorio no documenta detalles propios de arquitectura, datos de entrenamiento ni evaluaciones: unicamente las instrucciones de descarga, los hashes SHA-256 de cada perfil y la licencia. El repositorio ocupa 43,1 GB y no registra descargas ni "likes" en el momento de la consulta, lo que indica que se trata de una publicacion reciente y poco difundida.

Es relevante para desarrolladores que ya utilicen el runtime `dubu` y necesiten desplegar en local un modelo de 31B con ventana de contexto configurable (hasta 32.768 tokens segun los comandos de ejemplo) y modo de razonamiento activable mediante el flag `--reasoning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (hereda la del modelo base `google/gemma-4-31B-it`) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de `dubu serve --ctx 32768`); maximo oficial no disponible |
| Tipos de cuantizacion | Dos perfiles nativos `.dubu`: `20gb` y `28gb` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu; no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion especifica sobre la arquitectura de esta version cuantizada. El modelo es una conversion de pesos de `google/gemma-4-31B-it` (commit fijado `842da3794eaa0b77d5f08bae87a17459d91ff475`), por lo que su arquitectura subyacente corresponde a la del modelo base Gemma 4 de 31B en su variante instruction-tuned. El autor no detalla el esquema de cuantizacion (por ejemplo, bits por peso, granularidad de grupo o si se cuantiza la KV cache), mas alla de que existen dos perfiles de tamano distinto y de que la KV cache se puede almacenar en `q8` mediante el flag `--kv-dtype q8`.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO). La unica informacion tecnica adicional en el repositorio son los hashes SHA-256 de los ficheros `weights/20gb/model.dubu` y `weights/28gb/model.dubu`, junto con los ficheros `SHA256SUMS`, `manifest.json` y `benchmarks.json`.

## Capacidades

- Generacion de texto y conversacion en modo instruction-tuned, heredadas del modelo base `google/gemma-4-31B-it`.
- Modo de razonamiento activable con el flag `--reasoning` en `dubu serve`.
- Ventana de contexto de 32.768 tokens segun la configuracion de ejemplo.
- KV cache cuantizada en `q8` para reducir el consumo de memoria durante la inferencia.
- Capacidades de codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 31B en equipos con 20-28 GB de VRAM o memoria unificada: los dos perfiles `.dubu` permiten elegir el equilibrio entre huella de memoria y calidad, usando el perfil `20gb` cuando el hardware es limitado y `28gb` cuando hay margen.
- Asistentes conversacionales de contexto medio: con 32.768 tokens de ventana se pueden gestionar sesiones multi-turno con historial extenso y documentos de referencia largos.
- Razonamiento asistido en tareas complejas: el flag `--reasoning` permite activar el modo de razonamiento del modelo base para problemas de varios pasos, a costa de mayor latencia y consumo de tokens.
- Integracion en pipelines internos del runtime Dubu: los comandos `dubu pull` y `dubu serve` con identificadores de perfil permiten versionar y desplegar el modelo de forma reproducible.
- Verificacion de integridad en entornos regulados: los hashes SHA-256 publicados para cada perfil permiten auditar los pesos antes de usarlos en produccion.
- Prototipado de aplicaciones sobre un modelo de 31B sin depender de infraestructura en la nube, siempre que el equipo cuente con la memoria necesaria para el perfil elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones unificadas de 6 tareas con `lm-eval` (commit de `dubu` `c47a49e`, con razonamiento activado) estan en progreso y se publicaran en el repositorio cuando terminen. Existe un fichero `benchmarks.json` referenciado, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- Perfil `20gb`: requiere aproximadamente 20 GB para los pesos; con KV cache en `q8` y contexto de 32.768 tokens hay que sumar la memoria adicional de la cache, que no se cuantifica en la informacion disponible.
- Perfil `28gb`: requiere aproximadamente 28 GB para los pesos, mas el espacio de la KV cache.
- GPU consumer: el perfil `20gb` encaja en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) dejando margen reducido para KV cache; el perfil `28gb` no cabe en una GPU consumer de 24 GB y requiere hardware con al menos 32 GB, como RTX 5090, A6000 o GPUs de centro de datos (A100 40/80 GB, H100).
- Despliegue: el unico runtime documentado es `dubu` (`dubu pull` y `dubu serve`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato `.dubu` es propietario del runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| `dubu-stack/gemma-4-31b-it-DUBU` | 31B | 32.768 (configuracion de ejemplo) | `.dubu` 20 GB y 28 GB | Apache 2.0 | Benchmarks en progreso |
| `google/gemma-4-31B-it` (modelo base) | 31B | No disponible | Pesos originales (formato no disponible en la informacion) | No disponible en la informacion | No disponible |
| GGUF de un modelo de 31B equivalente (por ejemplo, cuantizaciones Q4/Q5 de Gemma) | 31B | No disponible | GGUF | Depende del modelo base | No disponible |

La comparativa con cuantizaciones GGUF de terceros no se puede completar con datos concretos porque la informacion proporcionada no incluye cifras de rendimiento ni de calidad para ninguno de los formatos.

## Limitaciones y advertencias

- La model card no documenta la tecnica exacta de cuantizacion; por tanto, no se puede estimar la perdida de calidad frente al modelo base sin ejecutar evaluaciones propias.
- Los benchmarks estan pendientes de publicacion; no hay evidencia numerica de que el modelo cuantizado mantenga el rendimiento del original.
- No se especifican los idiomas soportados ni la ventana de contexto maxima oficial; el valor de 32.768 tokens proviene solo del comando de ejemplo.
- El formato `.dubu` es nativo del runtime Dubu; el modelo no es directamente utilizable con ecosistemas estandar como llama.cpp, vLLM, Transformers o Ollama sin una conversion previa no documentada.
- El repositorio no registra descargas ni "likes" y fue creado el 19 de diciembre de 2026, por lo que su grado de validacion por la comunidad es minimo.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google; conviene revisar los terminos y avisos de atribucion del modelo original antes de redistribuir o usar en produccion.
- Como todo modelo de lenguaje, existe riesgo de alucinacion; no se han publicado tasas de error ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Commit fijado del modelo base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Ficheros referenciados en el repositorio: `SHA256SUMS`, `manifest.json`, `benchmarks.json`, `LICENSE` (rutas relativas dentro del repositorio)
