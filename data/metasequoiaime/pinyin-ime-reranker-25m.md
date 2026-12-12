# metasequoiaime/pinyin-ime-reranker-25M

## Resumen

pinyin-ime-reranker-25M es un modelo de reranking a nivel de carácter desarrollado por metasequoiaime para su uso en motores de entrada de pinyin chino. Con 24,9 millones de parámetros, no realiza decodificación de pinyin: recibe una lista de candidatos ya generada por el motor del IME y decide cuál de ellos encaja mejor con el texto ya confirmado por el usuario. Su función es cubrir la brecha entre la primera conjetura del motor y lo que el usuario realmente quería escribir.

El modelo se distribuye como un único fichero safetensors autocontenido de 25,5 MB en int8, sin ficheros auxiliares, y está pensado para ejecutarse en rutas que no se disparan en cada pulsación de tecla, como escritorios o como referencia de precisión frente a su hermano menor de 4,25M parámetros. La implementación de referencia está escrita en Rust, sin `unsafe` y con dependencias mínimas (`serde`, `serde_json`, `thiserror`), publicada en crates.io bajo licencia Apache-2.0.

Es relevante ahora porque aborda un problema poco cubierto: el reranking de candidatos en IME chinos con un modelo lo bastante pequeño para ejecutarse localmente, con un formato de pesos documentado de forma explícita y una separación clara entre el código de inferencia (Apache-2.0) y el pipeline de entrenamiento (GPL-3.0). La model card es inusualmente honesta sobre los límites estadísticos de sus propias mediciones, lo que facilita una evaluación realista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter |
| Parametros totales | 24.863.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero publicado de 25,5 MB) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único `sentence-model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un transformer a nivel de carácter que puntúa candidatos condicionados por el texto ya confirmado. El modelo no decodifica pinyin: consume la lista de candidatos producida por el motor y devuelve un índice sobre esa misma lista, o `None` si decide no alterar el orden. La puntuación se calcula como log-probabilidad media por carácter, no como suma, para que candidatos de distinta longitud sean comparables.

El entrenamiento y la medición se realizaron en el repositorio `metasequoiaime/chinese-ime-lm`, con datos de `allenai/c4` y `silver/lccc`. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La model card sí documenta dos detalles de implementación críticos para reimplementar el forward pass: la GELU debe usarse en su forma exacta con `erf`, no con la aproximación `tanh`, y el primer carácter del candidato se predice desde la última posición del prefijo, no desde la primera posición del propio candidato.

Una innovación destacable es que el modelo incorpora el gating como parte de su contrato de API: el crate fuerza dos reglas que el llamador no puede olvidar. Primero, no se debe sobrescribir un acierto de diccionario fiable, porque el diccionario aporta frecuencias de corpus que el modelo a nivel de carácter no tiene. Segundo, solo son comparables los candidatos que cubren la totalidad de la entrada, y "cubrir la totalidad" no equivale a "tener la misma longitud": `xian` puede leerse como 现 o como 西安. Por eso la API `best_where` exige al llamador proporcionar `CandidateFacts { answers_key, trusted_dictionary_hit }` en lugar de inferirlos.

## Capacidades

- Reranking de candidatos de IME chino a nivel de carácter, condicionado por el texto ya confirmado.
- Puntuación comparable entre candidatos de distinta longitud mediante log-probabilidad media por carácter.
- Gestión explícita de aciertos de diccionario fiables y de candidatos que cubren la totalidad de la entrada.
- Soporte de corrección de entrada: el llamador puede indicar que un acierto de diccionario no es fiable cuando el motor ha corregido la lectura.
- Inferencia local en CPU sin GPU, con un fichero de 25,5 MB en int8.
- Implementación de referencia en Rust publicada como crate `chinese-ime-lm` 0.2.
- No realiza decodificación de pinyin, generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- **Reranking en IME de escritorio:** el modelo se integra en la ruta de decisión de un motor de entrada de escritorio donde la latencia por pulsación no es crítica, y reordena la lista de candidatos usando el texto ya confirmado como contexto. Es adecuado porque su coste de 2,0 ms por candidato y carácter es tolerable fuera del camino de cada tecla.
- **Referencia de precisión para modelos menores:** sirve como techo de calidad frente al que medir el reranker de 4,25M en el mismo conjunto de evaluación, ya que ambos comparten formato de fichero y API.
- **Evaluación offline de motores de IME:** se puede usar para medir cuánta brecha hay entre la primera conjetura de un motor y la elección correcta en un conjunto de frases, siempre que se use el mismo criterio de gating que en producción.
- **Prototipado de motores de entrada con corrección:** al aceptar `CandidateFacts` explícitos, permite experimentar con motores que corrigen la entrada del usuario sin que el reranker confíe en aciertos de diccionario sobre lecturas no corregidas.
- **Integración en aplicaciones Rust:** el crate `chinese-ime-lm` con dependencias mínimas y sin `unsafe` facilita incorporar el reranking en aplicaciones de escritorio o servicios en Rust sin arrastrar un runtime de Python.
- **Investigación sobre gating en reranking:** la separación entre aciertos de diccionario fiables y no fiables, y entre candidatos que cubren o no la totalidad de la entrada, ofrece un marco reproducible para estudiar cuándo el reranking aporta valor y cuándo degrada el resultado.

## Benchmarks y rendimiento

Evaluación sobre 60 frases escritas a mano y ejecutadas a través de un runtime real de IME pulsación a pulsación; 56 de ellas caen en la categoría de decodificador y activan el reranking.

| Sistema | Aciertos / 56 | Tasa |
|---|---|---|
| Primera opción del motor | 41 | 0,732 |
| + modelo de 4,25M | 49 | 0,875 |
| + pinyin-ime-reranker-25M | 52 | 0,929 |
| Gold standard dentro de la lista de candidatos | 52 | 0,929 |

El modelo recupera 11 casos en los que el motor falló y no estropea ninguno de los que el motor acertaba. El modelo de 4,25M recupera 10 y estropea 2. La model card advierte que las diferencias entre modelos que aciertan entre 48 y 52 casos no son estadísticamente significativas (McNemar exacto: 3–0 frente al de 4,25M, p = 0,250) y que 12 de las 60 frases empiezan por `ta` con 他 como gold standard, un caso informacionalmente indeterminado sin contexto que refleja el prior del corpus.

Latencia p50 de una decisión, en milisegundos, sobre Apple M4 Pro:

| Candidatos \ Caracteres | 1 | 4 | 8 | 12 | 15 |
|---|---|---|---|---|---|
| 1 | 3,52 | 9,43 | 17,33 | 25,16 | 31,10 |
| 9 | 19,57 | 73,71 | 145,41 | 216,18 | 270,15 |

Coste por candidato y carácter: 2,0 ms (frente a 0,33 ms del modelo de 4,25M). Una frase de 15 caracteres con 9 candidatos cuesta 2.160 ms en total y 268 ms en la pulsación más lenta.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero int8 ocupa 25,5 MB y la inferencia de referencia corre en CPU.
- GPU recomendadas: no aplica para la ruta de referencia; la model card menciona que otros rerankers comparables tardan 5–10 ms por decisión en GPU o en cuatro hilos de CPU.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna; el límite práctico es la latencia, no la memoria.
- Opciones de despliegue: crate `chinese-ime-lm` 0.2 en Rust; el formato y el forward pass están documentados en `docs/format.md` para reimplementaciones en otros lenguajes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,0 ms por candidato y carácter con la implementación de referencia en `main` (23 ms por decisión en un hilo de CPU); la versión publicada del crate 0.2.0 tarda 72 ms por decisión. El p95 medido con un runtime real y recálculo completo por pulsación fue de 97,2 ms, con un 40,4% de pulsaciones por encima de un frame de 16 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Fichero (int8) | Aciertos / 56 | Coste por candidato y carácter | Licencia |
|---|---|---|---|---|---|
| pinyin-ime-reranker-25M | 24.863.104 | 25,5 MB | 52 | 2,0 ms | Apache-2.0 |
| pinyin-ime-reranker-4M | 4.250.112 | 4,5 MB | 49 | 0,33 ms | no disponible |
| 含章·通变 (青简) | no disponible | 46–162 MB | 50 | 5–10 ms (GPU o 4 hilos CPU) | no disponible |
| 含章·知微 (青简) | no disponible | 46–162 MB | 49 | 5–10 ms (GPU o 4 hilos CPU) | no disponible |
| 知意 1.4V2-Long-L12 | no disponible | 46–162 MB | 51 | 5–10 ms (GPU o 4 hilos CPU) | no disponible |
| 知意 ML-pumpkin-1026 | no disponible | 46–162 MB | 49 | 5–10 ms (GPU o 4 hilos CPU) | no disponible |

Ninguna de las diferencias de aciertos entre estos modelos es estadísticamente significativa según la model card. La ventaja del modelo de 25M frente a los de 46–162 MB es el tamaño del fichero; su desventaja es la latencia por decisión.

## Limitaciones y advertencias

- No decodifica pinyin: alimentarlo con una cadena de pinyin no produce texto chino.
- Latencia incompatible con la ruta de cada pulsación: 109 ms por decisión con 9 candidatos y 6 caracteres, frente a un frame de 16 ms.
- El conjunto de evaluación es pequeño (56 casos útiles, 40 tras descartar los indeterminados) y no permite distinguir mejoras de 1 a 2 puntos porcentuales; harían falta entre mil y diez mil casos.
- El 52/52 se alcanza porque 52 es el techo de cualquier reranker en ese conjunto: 4 casos tienen un gold standard que nunca apareció entre los candidatos.
- Doce de las 60 frases dependen del prior del corpus (他 frente a 她 y 它), no de capacidad de ordenación.
- Riesgo de degradación si el llamador no respeta el gating: sobrescribir aciertos de diccionario fiables reduce la precisión (0,690 frente a 0,719 en 2.052 casos).
- Los motores con corrección de entrada deben marcar `trusted_dictionary_hit` como falso cuando el acierto corresponde a la lectura no corregida; de lo contrario el modelo confiará en frecuencias de una palabra que el usuario no quería.
- Medir con un filtro basado en la longitud del gold standard da cifras mejores que las de producción; hay que medir con el criterio real de despliegue.
- Solo soporta chino; no hay datos sobre otros idiomas.
- El pipeline de entrenamiento es GPL-3.0, aunque el código de inferencia de referencia es Apache-2.0.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones fuera del conjunto descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metasequoiaime/pinyin-ime-reranker-25M
- Modelo hermano de 4,25M: https://huggingface.co/msime/pinyin-ime-reranker-4M
- Repositorio de entrenamiento y medición: https://github.com/metasequoiaime/chinese-ime-lm
- Documentación del formato y forward pass: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/format.md
- Análisis completo de mediciones: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/measurements.md
- Implementación de referencia en Rust: https://github.com/metasequoiaime/chinese-ime-lm/tree/main/reference
- Crate en crates.io: https://crates.io/crates/chinese-ime-lm
