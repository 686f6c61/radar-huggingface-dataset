# dubu-stack/gemma-4-31b-it-DUBU

## Resumen

gemma-4-31b-it-DUBU es una version cuantizada del modelo google/gemma-4-31B-it publicada por el usuario dubu-stack (info de solo lectura en el repositorio). El modelo base es un transformer denso de aproximadamente 31.000 millones de parametros en su variante instruction-tuned, adaptado al formato de pesos propietario de la herramienta Dubu (archivos `.dubu`) para permitir su ejecucion local en memoria reducida mediante perfiles de cuantizacion con objetivos de memoria de 20 GB y 28 GB.

El problema que resuelve es la ejecucion local de un modelo de cerca de 31B en hardware de consumo o estaciones de trabajo con GPU de memoria limitada. La cuantizacion agresiva (perfil 20 GB con descarga de 17,27 GB; perfil 28 GB con descarga de 25,85 GB) reduce el peso de los pesos sin necesidad de transformarlos a GGUF o safetensors estandar, a costa de depender del ecosistema Dubu (`dubu pull` / `dubu serve`).

La relevancia actual es doble: por un lado, las tecnicas de cuantizacion permiten llevar modelos de 31B a un rango de 40-48 GB de VRAM total con KV cache en q8; por otro, el repositorio declara licencia Apache 2.0 sobre estas copias cuantizadas, aunque persiste la duda sobre la licencia original de Gemma. No hay resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferido del modelo base google/gemma-4-31B-it; no confirmado en la ficha) |
| Parametros totales | ~31.000 millones (segun denominacion del modelo base) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | No disponible (perfil 20gb soporta `--ctx 4096`; perfil 28gb `--ctx 8192`, segun perfil de ejecucion, no limites arquitectonicos) |
| Tipos de cuantizacion | Perfiles `20gb` (objetivo de memoria, descarga 17,27 GB) y `28gb` (descarga 25,85 GB); detalle de bits/esquema no disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (declarada para estas copias cuantizadas; licencia original del modelo base no confirmada en la ficha) |
| Formato de pesos | `.dubu` (formato propietario de Dubu), archivos `weights/<perfil>/model.dubu` |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura del modelo cuantizado mas alla de indicar que se ha derivado de google/gemma-4-31B-it (revision fijada 842da3794eaa0b77d5f08bae87a17459d91ff475) y que el proceso de cuantizacion se realizo contra la revision `b6299df6` de Dubu. No se documenta el esquema de cuantizacion exacto (escalas por canal, cuantizacion de la KV cache, bit-width de los pesos), ni la composicion del dataset de entrenamiento, ni si existio RLHF/DPO/RL. El modelo base (Gemma 4 31B IT) no es descrito en la informacion proporcionada.

Lo unico verificable es que los ficheros `.dubu` se acompanan de sumas SHA-256 y que el autor recomienda ejecutar con `--kv-dtype q8` para la cache de atencion, lo que reduce el coste por token de la ventana de contexto. Para ambos perfiles existen dos verificaciones independientes de integridad.

## Capacidades

La ficha del autor no detalla las capacidades funcionales del modelo; cualquier afirmacion seria una extrapolacion del modelo base. A partir de las etiquetas y del nombre del modelo (variante `-it`, instruction-tuned) es razonable asumir generacion de texto instructiva, pero no esta documentado en la ficha. La ficha catalogada por el autor no incluye vision, audio, tool calling, agentes, ni modo de pensamiento (etiquetas think) de forma explicita.

- Generacion de texto instructiva (inferida de `-it`, no confirmada en la ficha).
- Capacidades de razonamiento, codigo, matematicas y multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades especiales (vision, audio, modo reflexivo): no disponibles.

## Casos de uso

Dado que las capacidades concretas del modelo base no estan documentadas en la ficha, los casos de uso se plantean a nivel de perfil de despliegue mas que de tarea. Son aplicaciones realistas para un modelo denso de 31B cuantizado a 20-28 GB con ventanas de 4-8K tokens:

- Despliegue en una workstation con una unica RTX 4090 (24 GB): el perfil `20gb` con `--ctx 4096 --kv-dtype q8` entra en 24 GB de VRAM, permitiendo inferencia local de un modelo de 31B sin cuantizacion adicional.
- Servidor de desarrollo/inferencia de un solo modelo en una A6000 o RTX 6000 Ada (48 GB): el perfil `28gb` con `--ctx 8192` aprovecha la VRAM disponible y ofrece mayor fidelidad de pesos.
- Asistentes tecnicos de documentacion o codigo en entornos con requisitos de privacidad: al ejecutarse localmente con pesos en disco, evita enviar prompts a APIs externas.
- Generacion de resumenes y analisis de documentos largos (hasta 4-8K tokens en los perfiles documentados): util para informes extensos si se acepta truncamiento preliminar.
- Prototipado de agentes conversacionales multi-turno: el perfil `20gb` sostiene ventanas de 4K tokens con KV cache en q8, suficiente para dialogos medios y pipelines RAG de trozos pequenos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio permite medir perdida de calidad frente al modelo base comparando los perfiles 20gb y 28gb con las mismas semillas y prompts.
- Demos academicas o de investigacion en equipos sin clúster: permite reproducir resultados de un modelo de 31B en un unico nodo con dos GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas como MMLU, HumanEval o GSM8K en la ficha del repositorio, ni resultados de evaluacion respecto al modelo base original. El tag `eval-results` aparece en el listado de etiquetas del repositorio, pero no viene acompanado de cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada (perfil 20gb, ctx 4096, kv q8): aproximadamente 20-22 GB incluyendo pesos y cache.
- VRAM estimada (perfil 28gb, ctx 8192, kv q8): aproximadamente 28-30 GB.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090, A6000, RTX 6000 Ada, A100 40/80 GB) para el perfil 20gb; para el perfil 28gb conviene 40 GB o mas o un segundo dispositivo.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con el perfil `20gb` y `--kv-dtype q8`; el perfil `28gb` no cabe en una sola GPU consumer.
- Opciones de despliegue: el repositorio solo documenta el servidor propietario Dubu (`dubu pull` + `dubu serve`). No se ha publicado soporte para vLLM, llama.cpp, Ollama, TGI u otros motores en la informacion disponible.
- Latencia y throughput estimados: no disponibles (dependen del backend Dubu y del hardware; no documentados en la ficha).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| google/gemma-4-31B-it (base) | ~31.000 millones | No disponible | No confirmada en la ficha (historico de Gemma: no apache-2.0) | Hugging Face |
| dubu-stack/gemma-4-31b-it-DUBU (perfil 20gb) | ~31.000 millones | 4096 (ctx documentado en lanzamiento) | Apache 2.0 declarada por el autor | Hugging Face, formato Dubu |
| dubu-stack/gemma-4-31b-it-DUBU (perfil 28gb) | ~31.000 millones | 8192 (ctx documentado en lanzamiento) | Apache 2.0 declarada por el autor | Hugging Face, formato Dubu |

No se dispone de otros modelos comparables de 31B cuantizados en formato Dubu para contrastar en la informacion disponible. La comparativa con modelos cuantizados a GGUF o AWQ de la misma familia no puede completarse con los datos aportados.

## Limitaciones y advertencias

- La ficha del autor no describe el esquema de cuantizacion (bits reales, uso de escalas, tratamiento de la atencion). El etiquetado `20gb`/`28gb` se refiere a un objetivo de memoria, no a precision de pesos garantizada.
- La licencia Apache 2.0 se declara sobre estas copias cuantizadas, no sobre el modelo base. Si el modelo base original tiene licencia distinta, la redistribucion podria estar sujeta a terminos adicionales; consultar la licencia de google/gemma-4-31B-it antes de usar comercialmente.
- No hay informacion publicada sobre sesgos, calidad tras la cuantizacion, tasa de alucinacion ni degradacion con ventanas de contexto largas.
- No se documenta soporte multilingue; si el modelo base es multilingual, es una inferencia no confirmada en la ficha.
- El modelo solo es utilizable a traves del servidor Dubu, un runtime propietario; no hay conversiones oficiales a safetensors, GGUF ni formatos abiertos.
- La visibilidad publica del repositorio es muy reciente (0 descargas, 0 likes al momento de la ficha, creado el 19 de diciembre de 2026), por lo que no existe validacion comunitaria de calidad o estabilidad.
- La ventana de contexto documentada en los comandos de ejemplo (4096 y 8192) es menor que la de modelos comparables modernos; puede limitar casos de uso con documentos extensos sin estrategias extras de truncamiento o RAG.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revision fijada del modelo base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Repositorio de Dubu (referencia de proveencia `b6299df6`): no disponible en la informacion proporcionada
- Web Dubu: https://www.dubu.co/ (segun resultados de busqueda; no verificado como sitio oficial del formato de pesos)
- Otros resultados de busqueda (Liquipedia, YouTube, dubuphoto.fr, duburestaurant.com): entidades distintas no relacionadas con el modelo, no relevantes para esta ficha
