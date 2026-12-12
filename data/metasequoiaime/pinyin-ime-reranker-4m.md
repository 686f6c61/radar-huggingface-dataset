# metasequoiaime/pinyin-ime-reranker-4M

## Resumen

pinyin-ime-reranker-4M es un modelo de reranking a nivel de carácter desarrollado por metasequoiaime para su uso dentro de motores de entrada de pinyin chino. No es un modelo generativo ni un decodificador de pinyin: recibe una lista de candidatos ya construida por el motor del teclado y decide cuál de ellos encaja mejor con el contexto comprometido, cubriendo la brecha entre la primera conjetura del motor y lo que el usuario realmente pretendía escribir. Con 4.250.112 parámetros y un fichero safetensors int8 de 4,5 MB, está pensado para rutas sensibles a la latencia, como extensiones de teclado en móvil.

La arquitectura es un transformer de carácter de tamaño muy reducido, entrenado sobre allenai/c4 y silver/lccc, con licencia Apache-2.0. Su relevancia actual reside en la relación entre coste y utilidad: en la evaluación del autor recupera 10 de las 56 frases que el motor resolvía mal, con un coste de 0,33 ms por carácter candidato, frente a los 2,0 ms de la variante de 25M del mismo autor. La implementación de referencia está publicada en Rust en crates.io como `chinese-ime-lm`, sin `unsafe` y con dependencias mínimas.

El modelo se distribuye como un único fichero `sentence-model.safetensors` autodescriptivo, sin ficheros auxiliares, y el autor documenta el formato y el cálculo de la pasada forward en `docs/format.md` para facilitar reimplementaciones en otros lenguajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter (text-ranking) |
| Parametros totales | 4.250.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en el fichero distribuido) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único `sentence-model.safetensors`, 4,5 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer de carácter con 4,25M de parámetros, diseñado para puntuar candidatos condicionados por el texto ya comprometido en el campo de entrada. El autor indica que la primera palabra del candidato se predice desde la última posición del prefijo, no desde la primera posición del propio candidato, un detalle que las reimplementaciones suelen pasar por alto. Asimismo, la GELU debe calcularse en su forma exacta con erf, no con la aproximación tanh, para reproducir los resultados.

El entrenamiento se realizó sobre los conjuntos allenai/c4 y silver/lccc, según los metadatos de la model card. No se especifican el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. El pipeline de entrenamiento es GPL-3.0 y está separado de la implementación de referencia, que se distribuye bajo Apache-2.0. La decodificación no incorpora técnicas especulativas; la innovación práctica es el cálculo incremental por posición entre pulsaciones: el 61% de los caracteres a puntuar en una pulsación son prefijo de una cadena ya calculada, y el `Reranker` conserva el estado por posición y recalcula solo lo nuevo.

## Capacidades

- Reranking de candidatos de entrada de pinyin: recibe la lista del motor y devuelve el índice del candidato promovido, o `None` para dejar el orden intacto.
- Puntuación a nivel de carácter con normalización por longitud (media de log-probabilidades por carácter), necesaria porque la suma bruta favorece candidatos más cortos.
- Uso de contexto previo: puede condicionar la decisión sobre el texto ya comprometido, aunque en el conjunto de evaluación de 52 frases ninguna incluía contexto y esa capacidad no se ejercitó.
- Gestión de candidatos de distinta longitud que cubren la totalidad de la clave, incluidos casos de segmentación ambigua como `xian` (现 frente a 西安).
- Integración con lógica de confianza en el diccionario mediante `CandidateFacts { answers_key, trusted_dictionary_hit }`.
- Ejecución en CPU: la implementación de referencia funciona en un solo hilo de CPU, sin GPU.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no es un modelo de propósito general.

## Casos de uso

- Extensión de teclado en iOS o Android: el modelo cabe en el presupuesto de memoria de una extensión (12,3 MB en residente conservando int8) y su p95 de 8,61 ms por pulsación con continuación por posición permite mantener la latencia dentro de un frame de 16 ms en la mayoría de pulsaciones.
- Reordenación en tiempo real en teclados de escritorio: con 9 candidatos y 15 caracteres, una decisión cuesta 44,97 ms en el peor caso sin continuación; con la ruta de continuación, la pulsación más lenta medida fue de 16,22 ms.
- Corrección de errores de segmentación del motor: cuando el motor propone una lectura que no cubre bien la clave, el modelo puede promover una alternativa que sí la cubre, siempre que el llamador marque correctamente `answers_key`.
- Motores de entrada con corrección ortográfica: si el motor corrige la entrada, el llamador debe marcar `trusted_dictionary_hit` como falso para los aciertos del diccionario sobre la lectura sin corregir, evitando que el modelo ceda ante una frecuencia que corresponde a otra palabra.
- Sistemas con restricciones severas de memoria: el autor documenta un intercambio entre expandir los pesos a f32 (24,5 MB residentes) y conservarlos en int8 (12,3 MB), con un coste de aproximadamente un 8% de latencia adicional.
- Integración en pipelines de Rust: la crate `chinese-ime-lm` 0.2 permite incorporar el reranker con `serde`, `serde_json` y `thiserror` como únicas dependencias, sin `unsafe`, lo que simplifica la auditoría en productos de teclado.
- Evaluación comparativa de motores de entrada: el modelo sirve como referencia ligera para medir la ganancia de un reranker sobre el orden nativo del motor, con la advertencia de que el autor recomienda separar las métricas de aciertos recuperados y de aciertos estropeados.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del autor sobre 60 frases escritas a mano y ejecutadas a través del runtime real del motor de entrada, pulsación a pulsación; 56 frases caen en la clase que activa el reranking.

| Sistema | Aciertos / 56 | Tasa |
|---|---|---|
| Orden nativo del motor | 41 | 0,732 |
| + pinyin-ime-reranker-4M | 49 | 0,875 |
| + pinyin-ime-reranker-25M | 52 | 0,929 |
| Techo (respuesta correcta presente en la lista) | 52 | 0,929 |

Desglose de cambios: el modelo de 4M recupera 10 frases que el motor erraba y estropea 2 que el motor acertaba; el de 25M recupera 11 y no estropea ninguna. El autor aplica la prueba exacta de McNemar: 4M frente a 25M da 0 victorias y 3 derrotas, p = 0,250; 4M frente a Qwen3-0,6B da 3 a 3, p = 1,000. Sobre las 52 frases alcanzables, los modelos que aciertan entre 48 y 52 no se distinguen de forma significativa.

Latencia medida en un Apple M4 Pro con `reference/examples/bench.rs`, p50 en milisegundos por decisión:

| Candidatos \ Caracteres | 1 | 4 | 8 | 12 | 15 |
|---|---|---|---|---|---|
| 1 | 0,52 | 1,55 | 2,85 | 4,27 | 5,12 |
| 9 | 3,17 | 12,03 | 24,31 | 35,77 | 44,97 |

Coste por carácter candidato: 0,33 ms en este modelo frente a 2,0 ms en el de 25M. Una frase de 15 caracteres con 9 candidatos consume 366 ms en total y 46 ms en la pulsación más lenta, frente a 2.160 ms y 268 ms del modelo de 25M. Con continuación por posición en Apple Silicon, sobre 1.320 pulsaciones: p95 de 8,61 ms y 1 pulsación de 1.320 por encima de 16 ms, frente a p95 de 20,64 ms y 129 de 1.320 sin continuación. El autor advierte que la media de 7,9 ms oculta que el 25,2% de las pulsaciones en entrada de frase completa superan un frame, por lo que recomienda reportar percentiles.

## Requisitos de hardware

- VRAM: no aplica; la implementación de referencia se ejecuta en CPU. Memoria residente de 12,3 MB conservando los pesos en int8, o 24,5 MB si se expanden a f32.
- GPU: no se requieren ni se documentan; el modelo está diseñado para CPU de un solo hilo.
- GPU de consumo: irrelevante para este modelo; el despliegue objetivo son dispositivos móviles y equipos de escritorio sin acelerador.
- Despliegue: crate `chinese-ime-lm` 0.2 en Rust desde crates.io, con implementación de referencia en el directorio `reference/` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no encajan con un reranker de 4M parámetros orientado a CPU.
- Latencia: 0,33 ms por carácter candidato; p50 de 0,52 ms para 1 candidato y 1 carácter; p95 de 8,61 ms por pulsación con continuación por posición en Apple Silicon; 4,2 ms por decisión sobre un pool de candidatos con la versión `main` de la implementación de referencia en un hilo de CPU (12 ms en la crate 0.2.0 publicada).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Fichero | Aciertos / 56 | Coste por carácter | Licencia |
|---|---|---|---|---|---|
| pinyin-ime-reranker-4M | 4.250.112 | 4,5 MB int8 | 49 | 0,33 ms | Apache-2.0 |
| pinyin-ime-reranker-25M | 24.863.104 | 25,5 MB int8 | 52 | 2,0 ms | no disponible |
| Qwen3-0,6B (como scorer) | ~600M | 278 MB–1,7 GB | 49–52 | no disponible | no disponible |
| 含章·通变 / 含章·知微 (青简) | no disponible | 46–162 MB | 49–52 | no disponible | no disponible |
| 知意 1.4V2-Long-L12 / ML-pumpkin-1026 | no disponible | 46–162 MB (+34 MB de vocabulario en 知意) | 49–52 | no disponible | no disponible |

El autor señala que, sobre el mismo pool de candidatos y las mismas 52 frases alcanzables, diez scorers distintos aciertan entre 49 y 52, de modo que la diferencia de este modelo es el tamaño, no la precisión. El de 4M es el más pequeño del grupo por un margen amplio: los modelos de otras entradas ocupan entre 46 y 162 MB, y los Qwen entre 278 MB y 1,7 GB. La latencia por decisión sobre un pool de candidatos está en el mismo orden que la de los modelos de entrada rivales: 4,2 ms en un hilo de CPU con la versión `main`, frente a 5–10 ms de aquellos en GPU o cuatro hilos de CPU.

## Limitaciones y advertencias

- No decodifica pinyin: alimentarlo con una cadena de pinyin no produce texto chino. Solo reordena listas de candidatos ya generadas.
- No debe usarse para invalidar aciertos del diccionario que cubren la clave completa. En 2.052 casos de ese tipo, el primer candidato del motor alcanza 0,719 y el mejor resultado con reranking entre todos los umbrales probados es 0,690; ninguna de las 25 combinaciones de pesos probadas supera a no tocar esos aciertos.
- La regla anterior presupone que el diccionario responde a la entrada que el usuario quería escribir. En motores con corrección de entrada, el llamador debe marcar `trusted_dictionary_hit` como falso para los aciertos sobre la lectura sin corregir.
- Solo deben compararse candidatos que cubren la clave completa; prefijos y completados responden a otra entrada y no son alternativas al primer candidato.
- Cubrir la clave no equivale a tener la misma longitud que el primer candidato; filtrar por longitud deja fuera lecturas válidas como 西安 para `xian`. El llamador debe aportar `answers_key` explícitamente, y `Reranker::best` infiere ambos hechos de forma incorrecta en motores con corrección.
- La evaluación se hizo con 60 frases, de las cuales 12 empiezan por `ta` con 他 como referencia y son indistinguibles desde el pinyin; el autor indica que no deberían haberse incluido. Para detectar diferencias reales de 1 a 2 puntos porcentuales harían falta entre mil y diez mil casos, por lo que la columna de precisión no debe leerse como ranking de calidad.
- El modelo estropea 2 de las frases que el motor resolvía bien; el autor recomienda reportar por separado los aciertos recuperados y los estropeados.
- La continuación por posición no es una transformación idéntica: cambia el agrupamiento de las sumas en coma flotante y altera los últimos dígitos, aunque las dos suites de evaluación producen salidas idénticas byte a byte con y sin continuación.
- El contexto es limitado al texto comprometido que proporcione el motor; no se documenta una longitud máxima de contexto.
- Solo soporta chino; no hay capacidades multilingües documentadas.
- El pipeline de entrenamiento es GPL-3.0, aunque los pesos y la implementación de referencia son Apache-2.0; conviene revisar la procedencia si se reutiliza código de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede promover candidatos incorrectos cuando el contexto es ambiguo, como muestran los 2 casos estropeados.
- El repositorio registra 0 descargas en el momento de la consulta y el tamaño indicado es 0,0 GB, dato que no concuerda con el fichero de 4,5 MB descrito en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metasequoiaime/pinyin-ime-reranker-4M
- Modelo de 25M del mismo autor: https://huggingface.co/msime/pinyin-ime-reranker-25M
- Repositorio de entrenamiento y referencia: https://github.com/metasequoiaime/chinese-ime-lm
- Implementación de referencia en Rust: https://github.com/metasequoiaime/chinese-ime-lm/tree/main/reference
- Documentación del formato y la pasada forward: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/format.md
- Análisis completo de medidas: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/measurements.md
- Crate en crates.io: https://crates.io/crates/chinese-ime-lm
- Dataset allenai/c4: https://huggingface.co/datasets/allenai/c4
- Dataset silver/lccc: https://huggingface.co/datasets/silver/lccc
