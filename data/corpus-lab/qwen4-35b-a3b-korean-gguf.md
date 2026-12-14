# Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF

## Resumen

Qwen4-35B-A3B-Korean-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B afinado para coreano por Corpus-Lab. El modelo base, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta variante concreta parte del checkpoint FP8 afinado en coreano (Corpus-Lab/Qwen4-35B-A3B-Korean-FP8) y lo reempaqueta para su ejecucion en llama.cpp, LM Studio y Ollama sobre Apple Silicon y GPUs de consumo.

El objetivo del modelo es corregir el sesgo hacia el ingles y el chino del modelo original en tareas de comprension lectora, redaccion larga y conversacion en coreano, reduciendo la mezcla de caracteres extranjeros (hanja, kana, cirilico) en textos generados. Segun la model card, el ajuste fino afecta a 190 modulos de proyeccion lineal (650.117.120 elementos) y se distribuye junto a un proxy opcional en Python (korean_guard_client.py) que filtra caracteres no coreanos en modo no streaming.

Es relevante porque demuestra que un MoE de 35.000 millones puede cuantizarse a Q4_K_M y Q2_K manteniendo e incluso mejorando metricas de comprension lectora en coreano respecto al checkpoint FP8 original, lo que permite desplegar un modelo de esta escala en hardware de consumo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal fusionada, PLE (n-gram embedding) y MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (55.518.065.792 elementos en pesos segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token (designacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M y Q2_K publicados; pesos clave en Q8_0; PLE en IQ4_NL; resto de tensores no entrenados tomados del GGUF oficial BF16 de ggml-org |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama); el modelo base FP8 esta en formato compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B, un transformer MoE con atencion lineal fusionada (modulos attn_qkv_gate), hiperconexiones (hc_*_down_inject), modulos SSM (ssm_beta_alpha) y una tabla PLE (per-layer embedding) de n-gramas de 10,73 GiB. Incluye ademas un sidecar MTP (multi-token prediction) fechado el 12/07 que permite decodificacion especulativa. El ajuste fino en coreano se aplico sobre 190 modulos de proyeccion lineal seleccionados, con 650.117.120 elementos entrenados, y se fusiono en BF16 antes de la cuantizacion.

La estrategia de cuantizacion evita la doble cuantizacion: los expertos de enrutamiento no entrenados (ffn_*_exps), la tabla PLE, los modulos de atencion lineal e hiperconexion y el sidecar MTP se toman directamente de los tensores BF16 del GGUF oficial de ggml-org, mientras que los 190 modulos afinados se cuantizan a Q8_0 (882 tensores en total, sin NaN ni Inf). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Comprension lectora en coreano: KorQuAD 1.0 y Belebele con mejoras medibles respecto al modelo original.
- Redaccion de textos largos en coreano con reduccion de caracteres extranjeros (hanja, kana, cirilico).
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado en el Hub).
- Razonamiento de varios pasos y soporte de agentes mediante API compatible con OpenAI a traves del proxy incluido.
- Capacidad de decodificacion especulativa gracias al sidecar MTP.
- Modo de razonamiento desactivable mediante el flag --reasoning off en llama-server.
- Filtrado opcional de caracteres no coreanos mediante el harness korean_guard_client.py (solo en modo no streaming).

## Casos de uso

- Redaccion y edicion de textos largos en coreano: el modelo reduce la aparicion de hanja fuera de parentesis de 6.120 a 990 caracteres (-84%) en 130 textos de alta exigencia, lo que lo hace util para redaccion editorial, traduccion y correccion estilistica donde la pureza del hangul es critica.
- Atencion al cliente en coreano: con la API compatible con OpenAI del proxy, se puede integrar en chatbots multi-turno; el ajuste fino mejora la fluidez y reduce respuestas con mezcla de caracteres chinos.
- Construccion de corpus y anotacion de datos: el harness permite obtener salidas sin caracteres extranjeros en pipelines por lotes no streaming, adecuado para generar datasets de entrenamiento o evaluacion en coreano.
- Comprension lectora y extraccion de respuestas: con un EM de 72,16% en KorQuAD 1.0 (muestra de 255 preguntas), es viable para sistemas de question answering sobre documentos coreanos.
- Evaluacion academica automatizada: la mejora de +11,14 puntos en Belebele (359 preguntas) lo hace apto para tareas de seleccion multiple y evaluacion de conocimiento en coreano.
- Despliegue local en estaciones de trabajo: al caber en GPUs de consumo y Apple Silicon con cuantizacion Q4_K_M o Q2_K, sirve para prototipado y desarrollo sin depender de la nube.
- Asistente de codigo bilingue: aunque no se detallan benchmarks de codigo, el soporte de tool calling y la ventana de contexto del modelo base permiten su uso en entornos de desarrollo con documentacion en coreano e ingles.

## Benchmarks y rendimiento

Resultados medidos por el autor en NVIDIA DGX Spark (GB10) con llama.cpp (b1-aa16847), sobre los archivos Q4_K_M y Q2_K reales, comparados con el checkpoint FP8 en vLLM:

| Evaluacion (muestra, pesos solos) | FP8 original | Korean-FP8 (vLLM) | Korean-GGUF Q4_K_M | Korean-GGUF Q2_K |
|---|---|---|---|---|
| KorQuAD 1.0 dev, EM / F1 (255 preguntas) | 68,63% / 87,49 | 70,59-70,98% / 89,30-89,55 | 72,16% (184/255) / 90,24 | 73,33% (187/255) / 90,04 |
| Belebele coreano, eleccion forzada (359 preguntas) | 78,55% (282/359) | 89,69% (322/359) | 89,69% (322/359) | 89,14% (320/359) |
| Mezcla de caracteres extranjeros en 24 textos largos (menor es mejor) | 16/24 | 8-12/24 (23 caracteres) | 10/24 (33 caracteres / 24.353 = 0,14%) | No disponible |
| Mezcla en KoMT-Bench, 20 turnos | 8/20 | No disponible | 4/20 (18 caracteres / 15.796 = 0,11%) | No disponible |

El autor indica ademas una mejora de +5,5 puntos en KMMLU y de +11,14 puntos en Belebele respecto al modelo original. No se han publicado resultados de benchmarks de codigo (HumanEval) ni de razonamiento general (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 128,3 GB, pero una unica cuantizacion Q4_K_M o Q2_K ocupa una fraccion de ese total; el autor confirma ejecucion en Apple Silicon y en una unica GPU de consumo, sin detallar cifras exactas de VRAM por archivo.
- GPU recomendadas: DGX Spark (GB10) validado para Q4_K_M y Q2_K; el checkpoint FP8 esta pensado para H100, H200, DGX Spark y configuraciones RTX 5090 x2 con vLLM o SGLang.
- GPU de consumo: si, cabe en GPUs de consumo y en Apple Silicon con llama.cpp, LM Studio o Unsloth Desktop segun la model card.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio (puerto 1234), Ollama (puerto 11434), vLLM y SGLang para el checkpoint FP8.
- Latencia y throughput: no disponibles. El proxy de filtrado anade 0 ms de latencia segun el autor porque opera en modo no streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste coreano, cuantizado para local |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos en Hugging Face | Base sin ajuste coreano; peor en KorQuAD y Belebele |
| Corpus-Lab/Qwen4-35B-A3B-Korean-FP8 | 35B totales / ~3B activos | No disponible | Apache 2.0 | FP8 para vLLM/SGLang | Mismo ajuste, orientado a servidor |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El modelo no elimina por completo la mezcla de caracteres extranjeros: en 24 textos largos persisten 33 caracteres extranjeros (0,14%) y en KoMT-Bench 18 caracteres (0,11%); se requiere el harness para acercarse a cero.
- El harness korean_guard_client.py solo funciona con stream=false; con streaming activado el proxy deja pasar la salida sin corregir.
- LM Studio no permite insertar el proxy en su interfaz de chat nativa; hay que usar el servidor en el puerto 1234 y conectar una UI externa al proxy en el 18080.
- El ajuste fino se limita a coreano e ingles; no se garantiza calidad en otros idiomas.
- No se han publicado datos de sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Los benchmarks presentados por el autor usan muestras parciales (255 de 5.774 preguntas en KorQuAD) y fueron medidos por el propio desarrollador, sin validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio completo pesa 128,3 GB; descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Checkpoint FP8 afinado: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial BF16 de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Harness de filtrado: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF/resolve/main/harness/korean_guard_client.py
- Perfil del autor en X: https://x.com/wowhit55
