# KazumaNaka/nazuna

## Resumen

Nazuna (なずな) es un modelo de lenguaje ultracompacto especializado en una unica tarea: el reranking contextual de candidatos en la conversion kana-kanji de teclados IME japoneses. Lo desarrolla Kazuma Naka (KazumaProject) y se distribuye bajo licencia Apache 2.0. No es un modelo conversacional ni de generacion libre, sino un reranker que reordena las N candidatas de un sistema de conversion (N-best) en funcion del contexto izquierdo, el contexto derecho y una etiqueta de estilo de escritura, resolviendo homofonos, errores tipograficos y variaciones ortograficas.

El modelo parte de `llm-jp/llm-jp-3-150m`, al que se le aplican podas de capas y vocabulario seguidas de un entrenamiento continuo con destilacion de conocimiento desde `llm-jp/llm-jp-3-1.8b` y `Qwen/Qwen2.5-7B`. Se ofrecen dos variantes: una "xsmall" de 33,4 M de parametros (6 capas, vocabulario de 16k, embeddings atados) y una "small" de 83,1 M de parametros (12 capas, vocabulario de 32k, embeddings no atados), que es la que corresponde al checkpoint principal en safetensors.

Su relevancia radica en el diseno para ejecucion completamente offline en dispositivos moviles: la variante xsmall en Q4_K_M ocupa 20,9 MiB y la small en Q8_0 unos 85 MiB, con latencias de decenas de milisegundos en un Pixel 6. Esto permite integrar correccion contextual de IME en un teclado de Android sin conexion de red ni servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), con poda de capas y vocabulario sobre llm-jp-3-150m |
| Parametros totales | 83.112.448 (variante small); 33,4 M (variante xsmall) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Contexto izquierdo de hasta 64 caracteres y derecho de hasta 24 caracteres (no se declara una ventana de contexto en tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors en bfloat16 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

Nazuna es un transformer decoder-only con la arquitectura de Llama. La variante small tiene 12 capas, dimension oculta de 512, vocabulario SentencePiece Unigram de 32k y embeddings no atados (161 MiB en bfloat16). La variante xsmall tiene 6 capas, dimension oculta de 512, vocabulario de 16k y embeddings atados (65 MiB en bfloat16). Ambas derivan de `llm-jp/llm-jp-3-150m` mediante poda de capas y vocabulario y entrenamiento continuo, con destilacion de conocimiento desde `llm-jp/llm-jp-3-1.8b` y `Qwen/Qwen2.5-7B`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que los benchmarks de evaluacion (AJIMEE, Anthy) se excluyeron explicitamente del pipeline de generacion de datos.

La innovacion tecnica principal es el calculo de una log-verosimilitud condicional bidireccional PROSE con prefijo compartido (shared-prefix scoring). Para cada conjunto de candidatas, se construye un prefijo formado por el token BOS, la etiqueta de estilo y el contexto izquierdo recortado a 64 caracteres, que se evalua una sola vez y cuyo KV cache se reutiliza para todas las candidatas. La puntuacion de cada candidata es log P(candidata + contexto derecho | BOS, estilo, contexto izquierdo), en unidades nat. Las candidatas se tokenizan con SentencePiece Unigram, con el prefijo `▁` omitido cuando existe contexto izquierdo y presente cuando esta vacio, garantizando coincidencia exacta de IDs con el tokenizador Unigram `t5` de llama.cpp. Ademas se emplean etiquetas de estilo (`[表記:標準]`, `[表記:硬め]`, `[表記:かな]` o cadena vacia) para controlar la preferencia entre escritura estandar, con mas kanji o con mas kana.

## Capacidades

- Reranking de candidatas N-best de conversion kana-kanji segun contexto izquierdo (hasta 64 caracteres) y derecho (hasta 24 caracteres).
- Desambiguacion de homofonos japoneses mediante puntuacion de verosimilitud contextual.
- Recuperacion de errores tipograficos y omision de dakuten en la entrada del usuario.
- Control de variacion ortografica mediante etiquetas de estilo: estandar, con mas kanji (formal) o con mas kana (suave).
- Puntuacion por lotes con prefijo compartido, lo que reduce el coste de evaluar K candidatas a una sola pasada de prefijo.
- Inferencia completamente offline en dispositivo, sin dependencia de red.
- Compatibilidad con llama.cpp mediante metadatos GGUF para tokenizador Unigram (`tokenizer.ggml.model = "t5"`, `add_bos_token = false`).
- No soporta tool calling, uso como agente, vision, audio ni generacion libre de texto; su funcion es exclusivamente de reranking.

## Casos de uso

- Teclado IME japones en Android: integrado en Sumire Keyboard (Full Edition) con la variante xsmall Q4_K_M de 20,9 MiB incluida por defecto, reordena las candidatas de conversion en cada pulsacion sin conexion de red.
- Correccion de homofonos en escritura movil: en frases como las que alternan kanji y kana, el modelo puntua candidatas como "変換" frente a "返還" usando el contexto izquierdo y derecho, reduciendo la tasa de seleccion incorrecta.
- Control de registro de escritura: un usuario puede fijar la etiqueta de estilo para que el teclado prefiera "下さい" o "宜しく" en contextos formales, o "きれい" y "わかる" en contextos informales.
- Recuperacion de errores de tecleo: cuando el usuario omite un dakuten o comete un error tipografico, el reranker puede seleccionar la candidata correcta aunque el diccionario no la haya priorizado.
- Integracion en pipelines de investigacion de IME: los checkpoints safetensors en bfloat16 permiten reentrenamiento, ajuste fino o conversion a ONNX para experimentos academicos sobre conversion kana-kanji.
- Despliegue en dispositivos de bajos recursos: la variante xsmall Q8_0 (34,2 MiB) ofrece latencia P50 de 33,7 ms y P95 de 46,0 ms en un Pixel 6 con 2 hilos de CPU, con un consumo adicional de memoria PSS de 49,7 MB.
- Evaluacion comparativa de rerankers de IME: los resultados publicados sobre AJIMEE, Anthy y suites internas permiten usar el modelo como linea base en investigacion sobre conversion japonesa.

## Benchmarks y rendimiento

Precision Top-1 con la pipeline de tres capas de Sumire Keyboard:

| Modelo | AJIMEE | Anthy (bidireccional) | Anthy (contexto izquierdo) | @taku910 | CTX_E2E | Suite D (D1/D2/D3/D4/D5) | Falsas correcciones en entrada normal |
|---|---:|---:|---:|---:|---:|---|---:|
| nazuna-xsmall-q8_0.gguf | 73,0% | 88,55% | 86,95% | 33/43 | 28/37 | 85,0 / 82,5 / 77,5 / 57,5 / 97,5% | 0/40 |
| nazuna-small-q8_0.gguf | 72,5% | 90,61% | 88,32% | 38/43 | 32/37 | 85,0 / 82,5 / 80,0 / 62,5 / 100,0% | 0/40 |

Rendimiento en dispositivo (Google Pixel 6, Tensor G1, CPU ARM64, 2 hilos, K=8 candidatas):

| Modelo | Tamano | Tiempo de carga | Inferencia P50 (K=8) | Inferencia P95 (K=8) | Memoria adicional (PSS) | Fugas al descargar |
|---|---:|---:|---:|---:|---:|---:|
| nazuna-xsmall-q8_0.gguf | 34,2 MiB | 44,1 ms | 33,7 ms | 46,0 ms | +49,7 MB | 0 MB |
| nazuna-small-q8_0.gguf | 85,0 MiB | 76,7 ms | 48,1 ms | 83,9 ms | +116,2 MB | 0 MB |

## Requisitos de hardware

- VRAM para inferencia: minima; los GGUF caben en memoria de sistema o en VRAM de cualquier GPU moderna (20,9 MiB a 85,0 MiB segun variante y cuantizacion).
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU ARM64 en moviles. En escritorio funciona en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sin requisitos relevantes.
- Cabe en cualquier GPU consumer y en moviles de gama media; la variante xsmall Q4_K_M es la opcion para dispositivos con poca memoria.
- Opciones de despliegue: llama.cpp (formato GGUF con metadatos Unigram), transformers con safetensors, y conversion a ONNX segun la model card. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: en Pixel 6 con 2 hilos, P50 de 33,7 ms y P95 de 46,0 ms para la xsmall Q8_0 con K=8; P50 de 48,1 ms y P95 de 83,9 ms para la small Q8_0. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de otros rerankers de IME comparables en la informacion proporcionada. Como referencia de su modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Nazuna small | 83,1 M | 64 caracteres izquierdos + 24 derechos | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Nazuna xsmall | 33,4 M | 64 caracteres izquierdos + 24 derechos | Apache 2.0 | Hugging Face, GGUF y safetensors |
| llm-jp-3-150m (base) | 150 M | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de generacion libre ni conversacional; usarlo como LLM de chat produce resultados sin sentido.
- Requiere un generador de candidatas N-best (por ejemplo, la capa de diccionario de un IME) para funcionar; no genera candidatas por si mismo.
- Los nombres propios y neologismos ausentes de los datos de entrenamiento deben gestionarse con diccionarios de usuario o reglas de prioridad.
- Solo soporta japones; no hay capacidades multilingues.
- El contexto se limita a 64 caracteres a la izquierda y 24 a la derecha, lo que puede ser insuficiente en textos con dependencias largas.
- Riesgo de sesgo hacia los estilos de escritura representados en los datos de entrenamiento; las etiquetas de estilo pueden no cubrir registros muy especializados.
- Aunque la licencia Apache 2.0 permite uso comercial, deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- No se han publicado datos sobre sesgos demograficos ni sobre tasas de alucinacion en generacion, dado que el modelo no esta pensado para generar texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KazumaNaka/nazuna
- Demo en el navegador: https://huggingface.co/spaces/KazumaNaka/nazuna-demo
- Aplicacion Sumire Keyboard: https://github.com/KazumaProject/MarkdownHelperKeyboard
- Modelo base: https://huggingface.co/llm-jp/llm-jp-3-150m
- Modelo profesor de destilacion: https://huggingface.co/llm-jp/llm-jp-3-1.8b
- Modelo profesor de destilacion: https://huggingface.co/Qwen/Qwen2.5-7B
