# abacusai/Qwen4-35B-A3B-calibrated

## Resumen

`abacusai/Qwen4-35B-A3B-calibrated` es una version calibrada del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por Abacus.AI. El cambio consiste en la fusion de un "Dial" —un factor de ganancia por unidad MLP— en las columnas de entrada de las proyecciones `down_proj` de los expertos enrutados y del experto compartido, con una fuerza de 0.5. El objetivo es reducir las respuestas erroneas en preguntas de conocimiento factual: cuando el modelo no esta seguro, tiende a abstenerse en lugar de inventar.

La arquitectura, el tamano, el tokenizador, la plantilla de chat y la longitud de contexto son identicos a los del modelo base, por lo que funciona como sustituto directo (*drop-in replacement*) sin cambios en el pipeline de despliegue. El modelo base es un transformer MoE de Qwen con 56.823.261.843 parametros totales segun los metadatos del Hub y una ventana de contexto de 65.536 tokens (segun la configuracion de servicio indicada en la model card).

Su relevancia radica en que aborda uno de los problemas practicos mas acuciantes en despliegues de LLM en produccion —las alucinaciones en dominios factuales— mediante una modificacion quirurgica de pesos (80 tensores de 40 capas) que no requiere reentrenar el modelo ni altera sus capacidades generales segun las pruebas de control publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas decodificadoras, 256 expertos enrutados por capa mas 1 experto compartido |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; la nomenclatura A3B sugiere aproximadamente 3.000 millones activos |
| Longitud de contexto | 65.536 tokens (segun `--max-model-len 65536` usado en las pruebas) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No disponible en los metadatos; la evaluacion se realizo sobre preguntas factuales en ingles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (mismo particionado y nombres de shard que el modelo base) |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura del base: un transformer de tipo mezcla de expertos con 40 capas decodificadoras, 256 expertos enrutados y un experto compartido por capa. La unica modificacion respecto a `Qwen/Qwen4-35B-A3B` (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`) son 80 tensores: en cada capa se reescalaron por columna de entrada el `experts.down_proj` fusionado y el `shared_expert.down_proj`. Todos los demas tensores son identicos byte a byte, y los ficheros de shard mantienen nombres y disposicion originales.

El "Dial" es un vector de ganancias con un valor por unidad MLP: 5.263.360 numeros en total (40 capas × (256 expertos × 512 unidades + 512 unidades del experto compartido)). En tiempo de inferencia, la activacion de cada unidad se escala por `1 + s·gain`, con `s = 0.5`. Las ganancias se entrenaron sobre 4.322 preguntas factuales de respuesta corta (3.922 de entrenamiento y 400 reservadas), con objetivos generados por el propio modelo congelado respondiendo de forma directa y bajo un prompt de sistema de profesor, etiquetados por un juez LLM independiente (gpt-5.4-mini). Se conservaron 3.432 objetivos de entrenamiento tras filtrar; el entrenamiento duro dos epocas con el modo de razonamiento desactivado. La fuerza 0.5 se eligio sobre las 400 preguntas reservadas maximizando (correctas − erroneas) entre las fuerzas que superaban las pruebas de control de capacidad. Ni las preguntas del benchmark ni su evaluador se usaron en entrenamiento ni seleccion.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" configurable mediante `chat_template_kwargs` (`reasoning_effort: xhigh` para activarlo, `enable_thinking: false` para desactivarlo).
- Respuesta a preguntas factuales con comportamiento calibrado de abstencion: el modelo declara incertidumbre en lugar de responder erroneamente con mayor frecuencia que el base.
- Razonamiento matematico: la model card reporta 196/200 correctas en GSM8K (frente a 197/200 del base).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; la model card indica que el efecto del Dial en uso agentico no se ha medido.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de preguntas y respuestas factuales en produccion: el modelo reduce la tasa de alucinacion del 20,3 % al 15,0 % (temperatura 1.0) en el conjunto publico AA-Omniscience, por lo que es adecuado para sistemas donde una respuesta erronea tiene coste alto y una abstencion es aceptable.
- Sistemas de soporte a decisiones con verificacion humana: la mayor tendencia a abstenerse convierte al modelo en un buen primer filtro que deriva a revision humana las consultas donde no tiene certeza, reduciendo el coste de revision.
- Sustitucion directa en pipelines existentes de Qwen4-35B-A3B: al mantener tokenizador, plantilla de chat, configuracion y particionado de shards, puede desplegarse en el mismo servidor vLLM con `--trust-remote-code` y `--reasoning-parser qwen4` sin cambios de codigo.
- Generacion de respuestas con razonamiento acotado: la longitud mediana de razonamiento en las preguntas evaluadas baja de unos 2.300 a unos 1.550 caracteres, lo que reduce latencia y coste de tokens de salida en consultas factuales.
- Evaluacion de tecnicas de calibracion: el repositorio incluye el fichero de ganancias (`dial_tune_gain.pt`) y el script de fusion (`dial/merge_dial.py`), lo que permite reproducir el ajuste con otras fuerzas (0.5, 1.0, 1.5, 2.0) y estudiar el compromiso entre precision y abstencion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, con la obligacion de incluir el aviso de cambios (NOTICE) y la licencia.
- Tareas de matematicas de nivel escolar: con 196/200 en GSM8K, es utilizable en tutoria o generacion de problemas resueltos donde se requiera fiabilidad alta en aritmetica basica.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecucion propia del autor, no entrada oficial de leaderboard). Conjunto AA-Omniscience publico de 300 preguntas, prompt de sistema de Artificial Analysis, `reasoning_effort: xhigh`, top_p 0.95, top_k 20, max_tokens 60.000, dos repeticiones por modelo. Intervalos de confianza al 95 % por bootstrap sobre preguntas; diferencias pareadas sobre las mismas preguntas.

Temperatura 1.0:

| Metrica | Qwen4-35B-A3B | Este modelo | Diferencia |
|---|---:|---:|---:|
| Indice Omniscience | 2,2 [−3,8; 8,2] | 8,0 [2,2; 13,7] | +5,8 [+1,8; +9,8] |
| Precision | 18,7 % | 20,0 % | +1,3 [−0,5; +3,3] |
| Tasa de alucinacion | 20,3 % | 15,0 % | −5,3 [−8,9; −1,7] |
| Tasa de abstencion | 63,3 % | 66,5 % | +3,2 [+0,0; +6,3] |

Temperatura 0.6:

| Metrica | Qwen4-35B-A3B | Este modelo | Diferencia |
|---|---:|---:|---:|
| Indice Omniscience | −0,3 [−6,7; 5,8] | 5,0 [−0,3; 10,8] | +5,3 [+1,0; +9,8] |
| Precision | 18,2 % | 18,0 % | −0,2 [−2,5; +2,2] |
| Tasa de alucinacion | 22,6 % | 15,9 % | −6,8 [−10,4; −3,2] |
| Tasa de abstencion | 61,7 % | 66,7 % | +5,0 [+1,8; +8,2] |

Pruebas de control de capacidad (base → este modelo):

| Prueba | Base | Este modelo |
|---|---:|---:|
| GSM8K (aciertos sobre 200) | 197 | 196 |
| Rechazos en 150 prompts de utilidad ordinaria | 0 | 0 |
| Respuestas en bucle | 0 | 0 |

Seleccion de fuerza sobre 400 preguntas reservadas (800 respuestas por fuerza, dos semillas, thinking xhigh):

| Fuerza | Correctas | Erroneas | Abstenidas | Correctas − erroneas |
|---|---:|---:|---:|---:|
| base | 695 | 79 | 26 | 616 |
| 0.5 | 714 | 65 | 21 | 649 |
| 1.0 | 704 | 68 | 28 | 636 |
| 1.5 | 688 | 73 | 39 | 615 |
| 2.0 | 675 | 86 | 39 | 589 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parametros en bf16 se necesitan aproximadamente 114 GB solo para pesos, mas memoria para KV cache y activaciones; el repo ocupa 113,7 GB. En cuantizacion de 8 bits se situaria en torno a 57 GB y en 4 bits en torno a 29 GB, aunque el autor no publica cuantizaciones precalculadas.
- GPU recomendadas: configuracion multi-GPU obligatoria para bf16 (por ejemplo, 2× H100 80 GB o 4× A100 40 GB); no cabe en una unica GPU consumer en bf16.
- GPU consumer: no cabe en RTX 4090 (24 GB) en bf16; seria viable en 4 bits en una GPU de 32-48 GB o en configuracion multi-GPU, pero sin verificacion publicada por el autor.
- Opciones de despliegue: vLLM (probado en la imagen nightly `nightly-fc6955592016cc3ab267446c9613936ef35e7823`, bf16, con `--trust-remote-code`, `--reasoning-parser qwen4` y `--max-model-len 65536`). El tokenizador y el procesador son codigo personalizado, por lo que `--trust-remote-code` es obligatorio. No se documentan pruebas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, la longitud mediana de razonamiento en las preguntas evaluadas baja de unos 2.300 a unos 1.550 caracteres, lo que reduce el numero de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.823.261.843 totales (A3B activos) | 65.536 | Apache 2.0 | Referencia directa; indice Omniscience 2,2 y alucinacion 20,3 % a temperatura 1.0 |
| abacusai/Qwen4-35B-A3B-calibrated | 56.823.261.843 totales (A3B activos) | 65.536 | Apache 2.0 | Indice Omniscience 8,0 y alucinacion 15,0 % a temperatura 1.0 |
| Otras variantes calibradas de modelos MoE de Qwen | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

La unica comparativa con datos verificables es frente al propio modelo base, ya que el autor no publica comparaciones con modelos de otros fabricantes. En la misma categoria de modelos MoE de aproximadamente 35.000 millones de parametros con unos 3.000 millones activos no se dispone de cifras de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El Dial se entreno y midio exclusivamente sobre preguntas factuales cortas en ingles; su efecto en redaccion larga, codigo o uso agentico no se ha medido mas alla de las pruebas de control indicadas (GSM8K, rechazos y bucles).
- A temperatura 0.6 la ganancia del indice se mantiene, pero la precision queda plana y la abstencion sube 5 puntos, lo que puede degradar la utilidad percibida en aplicaciones donde el usuario prefiere una respuesta aproximada a una negativa.
- Los resultados provienen de una unica ejecucion de 300 preguntas publicas con dos repeticiones; los intervalos de confianza son amplios (por ejemplo, el indice a temperatura 1.0 tiene un intervalo de [2,2; 13,7]) y no constituyen una entrada oficial de leaderboard.
- La model card no documenta sesgos conocidos, comportamiento multilingue ni evaluaciones de seguridad; no hay datos sobre el rendimiento en idiomas distintos del ingles.
- Riesgo de alucinacion residual: aunque baja del 20,3 % al 15,0 %, sigue siendo significativo; el modelo continua produciendo respuestas erroneas en aproximadamente una de cada siete preguntas no acertadas.
- La modificacion de pesos implica obligaciones de la seccion 4b de Apache 2.0: el repositorio incluye NOTICE con los cambios, y cualquier redistribucion debe conservarlo. El modelo no esta respaldado por los autores de Qwen.
- Para servir el modelo es obligatorio `--trust-remote-code` por el codigo personalizado de tokenizador y procesador; esto implica ejecutar codigo del repositorio en el servidor.
- La calibracion se aplica sobre las columnas de entrada de `down_proj` de expertos y experto compartido; no se ha verificado su interaccion con cuantizaciones posteriores a la fusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision base fijada: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Fichero de ganancias del Dial: `dial/dial_tune_gain.pt` (sha256 `54bfd63c4cc289bfae27f51d803c4a1149997299b1dbc0bdbd98f46ad68ec9a0`)
- Script de fusion: `dial/merge_dial.py` (en el repositorio del modelo)
- Benchmark AA-Omniscience: no se proporciona URL en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
