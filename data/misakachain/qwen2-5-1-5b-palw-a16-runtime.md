# Misakachain/Qwen2.5-1.5B-PALW-A16-runtime

## Resumen

MISAKA PALW A16 Runtime es una conversión del checkpoint `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba Qwen a un formato de ejecución determinista propio denominado `.palwart`, diseñado para inferencia con aritmética entera (W8A16: pesos de 8 bits, activaciones de 16 bits). No es un modelo nuevo ni un fine-tuning: es el mismo conjunto de pesos de Qwen2.5-1.5B-Instruct reempaquetado para que la inferencia sea reproducible bit a bit y verificable on-chain. Lo desarrolla Misakachain como pieza del mecanismo de proof-of-compute de su red MISAKA, donde la ejecución de inferencia constituye el trabajo que genera bloques.

El interés técnico no está en las capacidades del modelo base (bien conocidas y modestas, 1.500 millones de parámetros), sino en el planteamiento de inferencia determinista con cuantización entera verificable: la conversión produce los mismos bytes para cualquiera que la ejecute desde el checkpoint original, y la cadena identifica la clase por un inventory root registrado en el génesis. El autor reporta fidelidad frente a la referencia en float32 de 45/57 en coincidencia top-1 y 56/57 en top-5, con correlación de rango 0,893 en el top-100.

La relevancia es acotada: es un artefacto de infraestructura para nodos de una testnet concreta (testnet-11 y testnet-12), no un modelo de propósito general para descargar y usar con vLLM o llama.cpp. El repositorio ocupa 6,5 GB e incluye tres variantes de contexto (512, 8k y 2M tokens), tokenizer y configuración del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas, con runtime de cuantización entera PALW W8A16 |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 (clase `graph-v5@512`), 8.192 (clase `graph-v7@8192`) y 2.097.152 (clase `graph-v7@2097152`), según el artefacto |
| Tipos de cuantizacion | W8A16: pesos int8, activaciones int16 transportadas en carriles int32 con acumulación int64; `eps_q` 256 |
| Idiomas soportados | Inglés y japonés (declarados en la model card); el modelo base soporta más idiomas, no verificados en este formato |
| Licencia | Apache-2.0 |
| Formato de pesos | `.palwart` (binario propio) con sidecar `.palwmanifest`; el repositorio incluye también `tokenizer.json`, `vocab.json`, `merges.txt`, `config.json` y `generation_config.json` en formato estándar |

Tamaños de los artefactos: 1.799.359.436 bytes (8k), 2.868.906.956 bytes (2M) y 1,7 GiB (512). El vocabulario es de 151.936 tokens.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 28 capas con atención por consultas agrupadas (GQA), SwiGLU en el bloque feed-forward y RoPE para codificación posicional. No hay entrenamiento adicional por parte de Misakachain: la model card es explícita en que no es un modelo nuevo ni un fine-tuning, sino una conversión de formato y precisión. Por tanto, los datos de entrenamiento, el proceso de alineación (SFT y DPO) y el corpus multilingüe son los del checkpoint original de Qwen, no documentados en esta ficha.

La innovación está en la capa de ejecución. La conversión aplica un post-training quantization estático a un grafo de operadores enteros: los pesos se almacenan en int8 y las activaciones en int16, con productos acumulados en int64 para evitar desbordamiento. El autor documenta que una variante W8A8 con activaciones de 7 bits hace colapsar el argmax a una constante en este checkpoint, mientras que W8A16 mantiene la fidelidad frente a la referencia en float32. La conversión es determinista: dado el mismo checkpoint de entrada, produce el mismo digest, lo que permite verificación criptográfica. El formato incluye además esquemas de divulgación por tiles para los logits de decodificación, necesario porque un pin plano sobre 151.936 tokens excede el límite de carga útil del carrier de 81.920 bytes y haría la clase no disputable.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, heredadas de Qwen2.5-1.5B-Instruct.
- Razonamiento básico de un solo paso y respuesta a preguntas factuales; el ejemplo verificado en la model card es "What is the capital of France?" con salida "The capital of France is Paris.".
- Generación de código y matemáticas elementales, en la medida en que lo permite un modelo de 1.500 millones de parámetros.
- Inferencia determinista y reproducible bit a bit, requisito para proof-of-compute y verificación on-chain.
- Ejecución con contexto de 512, 8.192 o 2.097.152 tokens según el artefacto cargado.
- Soporte de chat multi-turno mediante `base0-chat` con el tokenizer de Qwen2.5.
- Producción de bloques en la red MISAKA: la inferencia se registra como trabajo, se firma con ML-DSA-87 y se somete a consenso.
- No se documentan tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en este formato.

## Casos de uso

- Nodos de testnet MISAKA: el caso de uso principal y el único documentado por el autor. Un operador pasa `--palw-class-artifact` a `kaspad` con `--testnet --netsuffix=11` y el nodo ejecuta inferencia como trabajo de producción de bloques; el autor reporta un job anclado de 14 tokens de prefill más 2 de decode ejecutado en 474 ms, con 9,7 MB de material comprometido y aceptación por consenso.
- Verificación de proof-of-compute: un verificador regenera el artefacto desde el checkpoint público de Qwen en unos 3 segundos y compara el digest con el registrado en el génesis, sin necesidad de confiar en el binario descargado.
- Investigación en cuantización entera determinista: sirve como banco de pruebas reproducible para medir degradación de fidelidad entre W8A8, W8A16 y la referencia float32 en un modelo pequeño y bien conocido.
- Auditoría de reproducibilidad de inferencia: equipos que necesitan demostrar que dos ejecuciones en hardware distinto producen exactamente los mismos logits pueden usar el formato y los digests como referencia metodológica.
- Despliegue en hardware de gama baja para tareas triviales de respuesta a preguntas: con 1,7 GiB para la clase de 512 tokens, cabe en máquinas con poca memoria, aunque el runtime requerido es específico.
- Réplica de resultados académicos sobre Qwen2.5-1.5B: al ser una transformación determinista, permite comparar el comportamiento del modelo original con el cuantizado sin variabilidad de muestreo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 coincidencia con referencia f32 | 45/57 |
| Top-5 inclusión con referencia f32 | 56/57 |
| Correlación de rango (top-100) | 0,893 |
| Cosine por capa (stream) | 0,98 – 1,00 en las 28 capas |
| Prefill | 50 tok/s (M4 Pro) |
| Decode | 33 tok/s (M4 Pro) |
| Job anclado en nodo (14 prefill + 2 decode) | 474 ms |
| Conversión desde checkpoint | ~3 s, 2,9 GiB de lectura, 1,7 GiB de salida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este formato.

## Requisitos de hardware

- Memoria para la clase de 512 tokens: 1,7 GiB de artefacto; el nodo necesita además memoria de host para replay, con `--palw-host-memory-share` recomendado de 3,5 GiB o más para la clase de 8k (3,37 GiB de replay medidos).
- GPU: no se documenta aceleración por GPU. Las mediciones reportadas son en CPU (Apple M4 Pro), lo que sugiere ejecución en CPU.
- Cabe en hardware de consumo sin GPU dedicada, siempre que se disponga de memoria suficiente y del runtime `misaka-palw` compilado desde Rust.
- Opciones de despliegue: binarios propios `base0-chat` y `qwen25-convert` del workspace `misaka-palw-base0`, más el nodo `kaspad` con `--palw-class-artifact`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50 tok/s en prefill y 33 tok/s en decode sobre M4 Pro; 474 ms para un job de 16 tokens en producción de bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MISAKA PALW A16 (este) | 1.500 M | 512 / 8.192 / 2.097.152 | `.palwart` propietario | Apache-2.0 | Inferencia entera determinista para proof-of-compute |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | safetensors, GGUF, etc. | Apache-2.0 | Modelo base original, uso general |
| Qwen2.5-1.5B-Instruct en GGUF (Q8_0) | 1.500 M | 32.768 | GGUF | Apache-2.0 | Cuantización para llama.cpp, no determinista entre backends |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 | safetensors, GGUF | Apache-2.0 | Alternativa de tamaño similar para uso general en inglés |

La diferencia relevante no es de calidad de modelo sino de garantías de ejecución: el formato PALW ofrece reproducibilidad criptográfica y verificación on-chain que los formatos convencionales no proporcionan, a costa de un ecosistema de herramientas mucho más reducido y de una ventana de contexto efectiva menor en la clase de 512 tokens.

## Limitaciones y advertencias

- No es un modelo nuevo: todas las limitaciones de conocimiento, sesgos y alucinación de Qwen2.5-1.5B-Instruct se heredan sin cambios. Un modelo de 1.500 millones de parámetros alucina con facilidad en dominios especializados y en cadenas de razonamiento largas.
- El ecosistema es prácticamente inexistente: requiere compilar herramientas Rust propias y no funciona con vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- La clase de 512 tokens tiene una ventana de contexto muy reducida para uso conversacional real; las clases de 8k y 2M están atadas a versiones concretas de testnet y su disponibilidad depende de la red.
- La licencia Apache-2.0 cubre los pesos heredados, pero el uso comercial del runtime y del formato `.palwart` no está documentado en la información disponible; conviene verificar los términos del repositorio de herramientas antes de un despliegue comercial.
- El autor documenta explícitamente que `--netsuffix=11` sin `--testnet` arranca en mainnet, un riesgo operativo real para operadores de nodo.
- El número de descargas (7) y la ausencia de likes indican adopción prácticamente nula y, por tanto, escasa revisión independiente del código y de las afirmaciones de fidelidad.
- Los idiomas declarados son inglés y japonés; el rendimiento en castellano no está verificado en este formato.
- La fidelidad reportada no es perfecta: 12 de 57 casos fallan en top-1 frente a la referencia float32, lo que puede ser relevante en tareas sensibles a la elección exacta del token.
- El repositorio ocupa 6,5 GB por incluir tres variantes de contexto; descargar solo el artefacto necesario requiere selección explícita de ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misakachain/Qwen2.5-1.5B-PALW-A16-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación de unión a la testnet-12 (referenciada en la model card): `docs/testnet12-join-mining.md` del repositorio `misakas`
- Paper, blog o demo del proyecto MISAKA: no disponible en la información proporcionada
