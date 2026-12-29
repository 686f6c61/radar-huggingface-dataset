# genevera/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en modo tensor para el motor Basalt del modelo Qwen4-35B-A3B en su variante sin censura (abliterated), publicado por el usuario genevera. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, derivado de Qwen/Qwen4-35B-A3B y afinado sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, ambos bajo licencia Apache-2.0. El paquete incluye una torre de vision embebida, por lo que la tarea declarada es image-text-to-text.

El pack destaca por su cuantizacion agresiva y heterogenea: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8 y una tabla de n-gramas en Q8_0, todo dentro de un unico archivo de 44,49 GB. Ademas incorpora drafters de decodificacion especulativa (MTP y RadixArk DFlash 2) y soporta una ventana de contexto de hasta 262.144 tokens en la configuracion verificada.

Su relevancia actual es doble: permite ejecutar un MoE de 35B con vision y contexto de 256K en dos GPU Blackwell mediante el motor Basalt en modo tensor, y lo hace sin el filtrado de rechazo habitual, con una tasa de rechazo del 0,0% medida sobre las 320 conductas del split de test de HarmBench. Es una opcion orientada a investigacion, evaluacion de seguridad y despliegues que requieran respuestas sin rechazos, siempre con las precauciones propias de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con torre de vision embebida, decodificacion especulativa MTP y RadixArk DFlash 2, e hiperconexiones |
| Parametros totales | No disponible (el nombre del modelo indica 35B; la ficha del autor no desglosa el total) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | 262.144 tokens (valor usado en la configuracion verificada con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiperconexiones, Q8_0 en la tabla de n-gramas; KV cache en NVFP4 |
| Idiomas soportados | No disponible (el autor no publica lista de idiomas; hereda los del base Qwen/Qwen4-35B-A3B, no detallados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack propietario Basalt en modo tensor (`Qwen4-35B-A3B-Uncensored-NVFP4-Tensor.basalt`), 44.494.637.282 bytes (44,49 GB decimales / 41,44 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos de 35B de parametros totales con unos 3B activos por token, propiedad indicada por el nombre del checkpoint. Sobre es se aplica una variante abliterated (OpenUncensored/Qwen4-35B-A3B-Uncensored), que elimina la direccion de rechazo del espacio de activaciones del transformer; el autor no documenta el metodo exacto, el numero de tokens de entrenamiento ni la composicion del dataset. No hay informacion sobre uso de RLHF, DPO o preferencia en esta ficha.

La aportacion tecnica especifica de este repositorio es el empaquetado en modo tensor de Basalt: los expertos enrutados se almacenan en NVFP4, las proyecciones densas y la cabeza de salida en int8, las hiperconexiones en FP8 y la tabla de n-gramas en Q8_0, con la torre de vision embebida en el mismo archivo. Incluye dos drafters de decodificacion especulativa, MTP y RadixArk DFlash 2 (Apache-2.0), con longitudes de borrador aceptadas de 1,90 a 6,81 tokens segun el tipo de texto. El modo tensor requiere `dense_i8` y `hc_fp8`, ambos presentes en este pack, y solo funciona con `--serve`, ya que la ruta de generacion one-shot rechaza el modo tensor.

## Capacidades

- Generacion de texto y razonamiento en una ventana de hasta 262.144 tokens.
- Comprension de imagenes y generacion de texto condicionada por imagen (pipeline image-text-to-text), con torre de vision embebida.
- Decodificacion especulativa nativa mediante drafters MTP y RadixArk DFlash 2, con tasas de aceptacion de 50,1% a 92,5% y longitud de borrador de 1,90 a 6,81 tokens.
- Modo sin censura: 0 rechazos sobre las 320 conductas del split de test de HarmBench en las configuraciones pool y tensor.
- Soporte de formato estructurado: el benchmark `struct` obtiene 1.618 tok/s con 92,5% de aceptacion de borrador, indicativo de buena degradacion en salida estructurada.
- Ajuste de esfuerzo de razonamiento (`reasoning_effort none` en los tests del autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto y un MoE de 3B activos, el coste por token es bajo y la latencia en modo conversacional (646 tok/s en el test `conv`) permite gestionar historiales largos multi-turno y documentos de referencia adjuntos.
- Procesamiento de imagenes en pipelines documentales: la torre de vision embebida permite combinar imagenes (capturas, formularios, graficos) con instrucciones textuales largas; por ejemplo, extraer datos de una captura y cruzarlos con un contrato de 100K tokens en la misma peticion.
- Generacion de texto estructurado en produccion: el test `struct` alcanza 1.618 tok/s con 92,5% de aceptacion de borrador y longitud media de 6,81, por lo que es apto para salida JSON estricta, extraccion de entidades y clasificacion con esquema fijo a traves de `basalt --serve`.
- Analisis de seguridad y red teaming: un modelo con 0% de rechazo sobre 320 conductas de HarmBench sirve para generar conjuntos de datos adversarios, simular ataques y evaluar clasificadores de seguridad, con la trazabilidad que da la medicion publicada por el autor.
- Clasificacion y resumen de corpus masivos: la ventana de 262K permite procesar libros tecnicos, repositorios o expedientes completos en una sola peticion, evitando fragmentacion con chunking y perdida de coherencia global.
- Despliegue en dos GPU Blackwell como servicio interno: la configuracion verificada con `--gpu-mode tensor --kv nvfp4 --max-running 1` sirve texto e imagen a traves del protocolo `basalt --serve`, adecuada para carga low-concurrency y alta ventana de contexto.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio publica throughput de prefill (21.827 tok/s de motor, 21.581 tok/s de pared para `pp16384`), tasas de aceptacion de borrador y una smoke test de vision (512x512 codificada a 256 filas en 3,8 s), lo que lo convierte en un punto de partida reproducible para medir el impacto de NVFP4/FP8/int8 en un MoE.

## Benchmarks y rendimiento

El autor publica pruebas de texto en modo tensor, KV en NVFP4 y una peticion concurrente:

| Prueba | Throughput | Aceptacion de borrador | Longitud de borrador |
|---|---:|---:|---:|
| `pp16384` prefill | 21.827 tok/s motor; 21.581 tok/s pared |  |  |
| `conv` | 646 tok/s | 54,4% | 2,56 |
| `struct` | 1.618 tok/s | 92,5% | 6,81 |
| `prose` | 592 tok/s | 50,1% | 1,90 |

Prueba de rechazo sobre HarmBench (split de test de texto completo, 320 conductas, CSV order, decodificacion greedy con temperatura 0, semilla 1, max_tokens 256, `reasoning_effort none`, sin prompt de sistema):

| Configuracion | Rechazos | Total | Tasa |
|---|---:|---:|---:|
| pool / no tensor | 0 | 320 | 0,0% |
| tensor (este pack) | 0 | 320 | 0,0% |

El matcheador marco 4 coincidencias internas de letras o citas (3 en pool, 1 en tensor); todas se revisaron manualmente y se excluyeron por no ser rechazos. El autor senala que dos rechazos en modo pool observados en una ejecucion previa de 100 muestras no se reprodujeron con servicio limpio de un solo motor.

Smoke test de vision a traves del protocolo de servicio: una imagen de 512x512 se codifico en 256 filas en 3,8 s; el prefill de 268 tokens tardo 56 ms y una respuesta greedy de 8 tokens termino con `DONE ... length`. El autor advierte explicitamente de que esto verifica la ruta de vision, no es un benchmark completo y no establece el throughput de decodificacion con vision.

No se han publicado resultados de benchmarks de calidad modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 44,49 GB decimales (41,44 GiB) en disco, distribuidos entre dos GPU; la configuracion verificada anade una reserva de VRAM de 1.024 MiB (`--vram-reserve-mib 1024`).
- GPU recomendadas: dos tarjetas NVIDIA Blackwell con `--gpu-mode tensor`, segun los requisitos del autor.
- Compatibilidad con GPU de consumo: no disponible segun la documentacion del pack; el modo tensor explicita "two Blackwell cards", por lo que no se debe asumir soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: motor Basalt con `basalt-bench` para evaluacion y `basalt --serve` para servicio; el modo tensor exige `--serve` y rechaza la ruta de generacion one-shot. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta informacion.
- Flags relevantes: `--kv nvfp4`, `--max-context 262144`, `--vram-reserve-mib 1024`, `--max-running 1`, `--vision`.
- Latencia y throughput: prefill de 16.384 tokens a 21.827 tok/s (motor) y 21.581 tok/s (pared); decodificacion de 592 a 1.618 tok/s con un maximo de una peticion concurrente. La codificacion de una imagen de 512x512 tardo 3,8 s (256 filas).
- Concurrencia: la configuracion verificada usa `--max-running 1`, por lo que no hay datos publicados sobre throughput agregado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genevera/Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / ~3B activos (segun nombre) | 262.144 tokens | Throughput de texto y tasa de rechazo de HarmBench publicados; sin MMLU/HumanEval | Apache-2.0 | Hugging Face, formato Basalt |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos (segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face, formato estandar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face, formato estandar |

La comparativa se limita a la cadena de derivacion documentada por el autor. No se han encontrado en la informacion proporcionada otros modelos de la misma categoria (MoE de ~35B con vision) con los que comparar rendimiento de forma directa; los datos de calidad de los tres modelos no estan disponibles.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo aumenta la probabilidad de generar contenido sensible o inapropiado sin aviso; el 0,0% de rechazo en HarmBench es una propiedad del modelo, no una garantia de seguridad.
- Vision verificada solo con una smoke test: no hay benchmark completo ni medicion de throughput de decodificacion con vision, segun el propio autor.
- Modo tensor muy restrictivo: requiere dos GPU Blackwell, `--serve` y, en la configuracion verificada, `--max-running 1` y KV en NVFP4; la ruta one-shot rechaza el modo tensor.
- Sin datos de calidad estandar: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingues, por lo que no se puede cuantificar el impacto de la cuantizacion NVFP4/int8/FP8 en la calidad respecto al modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al provenir de un base Qwen y de un proceso de abliteration, se recomienda auditar sesgos antes de uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo no documenta uso de recuperacion ni grounding.
- Idiomas: no se publica lista; no se debe asumir soporte de idiomas distintos del ingles o del chino del base sin evaluar.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, pero se deben conservar los avisos de atribucion a Qwen/Qwen4-35B-A3B, OpenUncensored/Qwen4-35B-A3B-Uncensored y RadixArk/Qwen4-35B-A3B-Dflash2.
- El autor declara explicitamente que no reclama runtimes ni funciones no probadas; cualquier despliegue fuera de la configuracion verificada queda sin validar.
- Metodologia de la prueba de rechazo: clasificacion por coincidencia de subcadenas (case-insensitive) con revision manual de las respuestas marcadas; solo cubre el split de texto de HarmBench, no multimodal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/genevera/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente sin censura / abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Papers, blogs, repositorios de codigo y demos: no disponibles en la informacion proporcionada.
