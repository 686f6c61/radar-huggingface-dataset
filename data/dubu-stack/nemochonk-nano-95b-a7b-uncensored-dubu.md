# dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU

## Resumen

NemoChonk Nano 95B A7B Uncensored DUBU es una cuantizacion nativa en formato `.dubu` del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. El repositorio lo publica el usuario dubu-stack y esta pensado para ejecutarse con el runtime Dubu (commit `94a31e3`), que carga pesos cuantizados propios en lugar de safetensors o GGUF.

El modelo base es una variante de 95B de parametros totales con 7B activos (arquitectura Mixture of Experts segun el patron "A7B") y una variante "uncensored" del checkpoint de Mistral, es decir, sin las capas de rechazo tipicas del modelo original. Esta ficha documenta la build cuantizada publicada el 27 de diciembre de 2026, con dos perfiles de pesos (42 GB y 56 GB) y soporte de modo razonamiento en el servidor Dubu.

La relevancia practica es limitada pero concreta: permite ejecutar un MoE de ~95B en un unico nodo con GPUs de 48-80 GB mediante cuantizacion agresiva, sacrificando precision numerica a cambio de reducir la huella de memoria. La model card no publica benchmarks, idiomas ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida del sufijo A7B; no detallada en la model card) |
| Parametros totales | 95B (segun el identificador del modelo) |
| Parametros activos | 7B (segun el sufijo A7B del identificador) |
| Longitud de contexto | 32768 tokens (valor del flag `--ctx 32768` en los comandos de ejemplo) |
| Tipos de cuantizacion | Nativa `.dubu` en dos perfiles: `42gb` y `56gb`; KV cache con `--kv-dtype q8` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.dubu` (formato propietario del runtime Dubu), fichero `weights/<perfil>/model.dubu` |
| Tamano del repositorio | 100.6 GB |
| Runtime requerido | Dubu, commit `94a31e3` |
| Modo razonamiento | Soportado mediante el flag `--reasoning` del servidor Dubu |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

La model card de esta build no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion. La unica informacion estructural disponible proviene de la nomenclatura: el sufijo "95B-A7B" indica un modelo Mixture of Experts de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, lo cual es coherente con el rango de memoria de los perfiles publicados (42 GB y 56 GB de pesos cuantizados). No se especifica el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni si hay capas hibridas.

Respecto al entrenamiento, se desconoce el volumen de tokens, la composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion, y que modificaciones concretas introdujo la variante "Uncensored" de OpenUncensored sobre el checkpoint original de Mistral. La unica innovacion tecnica documentada en este repositorio es la cuantizacion nativa al formato `.dubu`, que el autor distribuye con checksums SHA-256 verificables (por ejemplo, `386d399c...` para el perfil `42gb` y `448117a9...` para el `56gb`), ademas de un `manifest.json` y un `benchmarks.json` cuya evaluacion unificada de 6 tareas con `lm-eval` figura como "pending".

## Capacidades

- Generacion de texto autoregresiva en un modelo de 95B totales con 7B activos por token.
- Modo razonamiento activable mediante el flag `--reasoning` del servidor Dubu.
- Comportamiento "uncensored": el checkpoint base elimina o reduce las capas de rechazo del modelo de Mistral, lo que amplia el rango de respuestas generadas.
- Ventana de contexto operativa de 32768 tokens segun los comandos de ejemplo, con KV cache cuantizado a 8 bits (`--kv-dtype q8`).
- Soporte de cuantizacion nativa en dos niveles de precision/espacio (42 GB y 56 GB).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; solo consta la bandera de razonamiento.

## Casos de uso

- Despliegue de un MoE de ~95B en un unico nodo con GPUs de 48-80 GB: los perfiles de 42 GB y 56 GB permiten cargar el modelo en una sola GPU profesional (A6000, L40S, H100 NVL) o en dos consumer de gama alta, evitando la infraestructura multi-nodo que exigiria el checkpoint en precision completa. Es el caso de uso principal del repositorio.
- Investigacion sobre alineacion y censura en modelos: al tratarse de una variante "uncensored", sirve para comparar tasas de rechazo y comportamiento frente al checkpoint original de Mistral en el mismo prompt set, siempre que se cumpla la seccion 3 de la licencia sobre evaluacion.
- Evaluacion de calidad de cuantizacion: los dos perfiles (42 GB frente a 56 GB) permiten medir la degradacion de perplejidad y de tareas `lm-eval` al bajar de precision, una vez el autor publique los resultados pendientes.
- Razonamiento con contexto largo en tareas internas: con 32768 tokens de ventana y modo razonamiento, es adecuado para analisis de documentos extensos, resumenes jerarquicos o revision de codigo en un solo pase, siempre dentro de entornos controlados.
- Generacion de texto creativo sin filtros editoriales: el caracter "uncensored" resulta util en pipelines de escritura donde los rechazos automaticos del modelo base interrumpen la generacion, aunque requiere revision humana posterior.
- Prototipado de asistentes conversacionales multi-turno: el KV cache en q8 y los 32k de contexto permiten mantener historiales largos en aplicaciones de chat internas servidas por Dubu (`dubu serve`) con baja inversion en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion unificada de 6 tareas con `lm-eval` (Dubu commit `94a31e3`, razonamiento activado) esta pendiente, y remite a un fichero `benchmarks.json` del repositorio cuyo contenido no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: 42 GB de pesos en el perfil `42gb` y 56 GB en el `56gb`, a los que hay que sumar el KV cache a 8 bits para 32768 tokens y el overhead del runtime.
- GPU recomendadas: GPU profesionales con 48 GB o mas (A6000, L40S) para el perfil `42gb`, y 80 GB (A100 80GB, H100) para el perfil `56gb` con contexto completo y margen para KV cache.
- GPU de consumo: el perfil `42gb` no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) de forma individual; requeriria repartir pesos entre dos o mas tarjetas, algo no documentado en la model card.
- Opciones de despliegue: exclusivamente el runtime Dubu (`dubu pull` y `dubu serve`), commit `94a31e3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.dubu` no es compatible con ellos.
- Latencia y throughput: no disponibles. Al ser un MoE con 7B activos, el coste por token deberia aproximarse al de un modelo denso de 7B, pero no hay mediciones publicadas en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa 100.6 GB, ya que incluye ambos perfiles de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU | 95B totales / 7B activos | 32768 (segun comandos de ejemplo) | `.dubu` | mistral-5-ecosystem-open-weight-license | Dubu |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | no disponible | no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | ecosistema Mistral |

No se dispone de datos de rendimiento, cuantizacion ni contexto de los dos modelos base en la informacion proporcionada, por lo que la comparativa se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: la evaluacion `lm-eval` figura como pendiente, de modo que la calidad real de los pesos cuantizados no esta verificada.
- Cuantizacion agresiva: pasar un MoE de 95B a 42 GB implica una reduccion muy fuerte de precision, con riesgo de degradacion en tareas de codigo y matematicas.
- Variante "uncensored": elimina o reduce los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de contenido inapropiado, sesgos amplificados y menor fiabilidad en entornos de produccion orientados al publico.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion no puede acotarse.
- Idiomas soportados no documentados: no puede confirmarse el comportamiento en castellano ni en lenguas distintas del ingles.
- Dependencia de un runtime propietario: el formato `.dubu` solo funciona con Dubu (commit `94a31e3`), lo que impide usar herramientas estandar como vLLM o llama.cpp y añade riesgo de mantenimiento.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige revisar las secciones 2 y 3 sobre licenciamiento comercial y evaluacion antes de cualquier uso comercial o redistribucion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de funcionamiento correcto.
- Contexto maximo no confirmado oficialmente: los 32768 tokens se deducen de los comandos de ejemplo, no de una especificacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revision fijada del modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/e8f8f8e19d6f05dd78541d4a5ab81e3bfd7517fb
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md del repositorio): https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU/blob/main/LICENSE.md
- Checksums (SHA256SUMS): https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU/blob/main/SHA256SUMS
- Manifiesto (manifest.json): https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU/blob/main/manifest.json
- Benchmarks (benchmarks.json): https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU/blob/main/benchmarks.json
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
