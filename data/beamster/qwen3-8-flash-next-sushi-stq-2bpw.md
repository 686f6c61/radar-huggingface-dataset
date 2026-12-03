# beamster/Qwen3.8-Flash-Next-Sushi-STQ-2bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-STQ-2bpw es una cuantizacion empaquetada del modelo multimodal Qwen/Qwen3.8-Flash-Next, preparada por el usuario beamster para el motor de inferencia nativo sushi, disenado especificamente para Apple Silicon. No es un modelo nuevo, sino un reempaquetado de pesos con esquemas de cuantizacion propietarios (STQ PAIR1 y STQ SPEC1) que reducen el modelo base a aproximadamente 34,9 GiB de pesos residentes en GPU, con el objetivo de ejecutarlo en Macs de 48 GB y, mediante streaming de expertos desde SSD, en equipos de 32 GB.

La relevancia de este pack radica en que permite correr un modelo MoE multimodal con hasta 1.048.576 tokens de contexto (YaRN x4 sobre los 262.144 nativos) en hardware de consumo Apple, algo imposible con el checkpoint BF16 original. Incorpora la torre de vision Qwen3-VL para entrada de imagen y video, un adaptador de razonamiento en bucle opcional y una cabeza MTP para decodificacion especulativa.

El modelo cuenta con 19.385.328.019 parametros totales segun los safetensors del repositorio, y su licencia es qwen-community-1.0, derivada del modelo base. Es importante subrayar que este pack solo carga en sushi 1.9.0-dev3 o superior sobre macOS 26.2 o posterior: no funciona en transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen3.8-Flash-Next), con torre de vision Qwen3-VL ViT, GatedDeltaNet (GDN), hyper-connections y cabeza MTP |
| Parametros totales | 19.385.328.019 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN x4 sobre 262.144 nativos) |
| Tipos de cuantizacion | STQ PAIR1 2,0/2,5 bits (expertos enrutados, media 2,05 bpw); STQ SPEC1 5 bits (tronco denso); SPEC1 4 bits (cabeza MTP); 8-bit affine (embeddings, hyper-connections, proyecciones de puerta GDN, parte densa MTP); 4-bit affine grupo 32 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (empaquetado propietario para sushi; incluye ngram_table.bin) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 48 capas y 512 expertos enrutados por capa, segun se deduce de la descripcion del empaquetado. Incorpora componentes GatedDeltaNet en las proyecciones, hyper-connections, una torre de vision Qwen3-VL para procesar imagen y video, y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. Ademas, el pack incluye un adaptador de razonamiento en bucle entrenado con 3 pasadas (loop/default_t3, aproximadamente 150 MiB), desactivado por defecto y activable con el flag --loop o desde la interfaz web.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica de este pack concreto es el esquema de cuantizacion STQ: los expertos enrutados se almacenan en PAIR1 con tasas mixtas de 2,0 y 2,5 bits por banco de expertos (media 2,05 bpw), mientras que el tronco denso usa SPEC1 a 5 bits. La tabla de n-gram (29,80 GiB) reside en disco y nunca se carga en memoria de GPU. El resultado es un peso total en disco de 64,7 GiB, con 34,88 GiB de pesos residentes.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y video como entrada (pipeline image-text-to-text, torre Qwen3-VL).
- Razonamiento en bucle opcional mediante adaptador entrenado (3 pasadas), activable por flag.
- Decodificacion especulativa via cabeza MTP, con una tasa de aceptacion medida del 76% por borrador y 3,85 tokens por ronda.
- Soporte de tool calling: el pack reporta 94/100 en tool-eval-bench Hard Mode (categoria Excelente).
- Capacidades multilingues: la evaluacion KLD incluye una categoria multilingual, aunque no se detallan los idiomas concretos.
- Capacidades de codigo, matematicas, razonamiento, diseno, ciencia y narracion, evaluadas en el analisis de divergencia KL.
- Contexto largo de hasta 1M tokens, con cuantizacion de KV configurable (kv8 o kv4).

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona dialogos multi-turno con contexto de hasta 200k tokens en un Mac de 48 GB (kv8), suficiente para sesiones largas sin perder hilo, gracias a la ventana extendida con YaRN.
- Analisis de documentos extensos: con 1M de contexto en Macs de 64 GB o superiores, se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Procesamiento de imagen y video: la torre Qwen3-VL incluida permite describir, resumir o extraer informacion de capturas, fotogramas o clips, con un prefill de vision medido de aproximadamente 880 tok/s en M5 Max.
- Agente con tool calling: la puntuacion de 94/100 en tool-eval-bench Hard Mode lo hace adecuado para flujos de agente que invocan funciones externas, APIs o herramientas de sistema en entornos locales.
- Generacion y revision de codigo: las categorias code y math muestran los KLD mas bajos (0,0186 y 0,0172), lo que indica que la cuantizacion preserva bien la calidad en estas tareas; util para autocompletado y refactorizacion en IDE.
- Razonamiento multi-paso con bucle: activando el adaptador loop, el modelo repite pasadas de razonamiento, util para problemas de logica o matematicas que requieren verificacion iterativa.
- Despliegue en Mac de 32 GB con streaming: mediante --memory-budget-gb 24 y --expert-cache-bias 0.2, se obtienen mas de 20 tok/s decodificando con expertos servidos desde SSD, lo que permite usar el modelo en portatiles de gama media.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones de divergencia KL frente al checkpoint BF16, no benchmarks de tareas estandar. Se presentan a continuacion.

| Metrica | 2bpw v2.0 (STQ) | 2bpw v1.0 (EXL3-affine) |
|---|---:|---:|
| Pesos (GiB) | 34,88 | 34,97 |
| KLD 8 categorias (KV BF16) | 0,0637 | 0,0673 |
| Top-1 (KV BF16) | 92,41% | 91,90% |
| KLD 8 categorias (kv8) | 0,0640 (92,61%) | no disponible |
| KLD 16x512 raw (KV BF16) | 0,1628 | 0,1809 |
| tool-eval-bench Hard Mode | 94/100 (Excelente) | 88/100 (limitado por seguridad) |

Desglose de KLD por categoria (menor es mejor):

| Categoria | v2.0 (STQ) | v1.0 (EXL3-affine) |
|---|---:|---:|
| Code | 0,0186 | 0,0188 |
| Math | 0,0172 | 0,0218 |
| Reasoning | 0,0471 | 0,0482 |
| Design | 0,0497 | 0,0545 |
| Wikitext | 0,2306 | 0,2227 |
| Multilingual | 0,0761 | 0,0909 |
| Story | 0,1033 | 0,1118 |
| Science | 0,0325 | 0,0350 |
| Todas | 0,0637 | 0,0673 |

Rendimiento medido en M5 Max (Sushi Cooler, MTP activo, kv8): aproximadamente 162 tok/s en decodificacion de texto y 880 tok/s en prefill de vision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/presupuesto de GPU: 36,26 GiB de factura del modelo (34,63 GiB de pesos residentes, 1,18 GiB de arenas Cooler y 0,45 GiB de margen Metal), medido con MTP y vision activos.
- Mac de 32 GB: ejecutable mediante streaming de expertos desde SSD con --memory-budget-gb 20-24; 155-224 de 512 expertos en cache por capa; mas de 20 tok/s con --expert-cache-bias 0.2; contexto de 64k-128k.
- Mac de 48 GB: contexto de 200k (kv8) o 400k (kv4); 300k/500k con --no-mtp.
- Mac de 64 GB: contexto completo de 1M con 2,5-9,4 GiB de margen.
- Mac de 96 GB o superior: 1M de contexto con mas de 31 GiB de margen para concurrencia.
- GPU dedicadas: no aplica; el pack no carga en CUDA ni en vLLM, TGI, llama.cpp, Ollama, mlx-lm o exllamav3.
- Unico motor soportado: sushi 1.9.0-dev3 o superior sobre macOS 26.2 o superior en Apple Silicon.
- Espacio en disco: 64,7 GiB en total (34,88 GiB de pesos mas 29,80 GiB de tabla n-gram).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Sushi-STQ-2bpw | 19,39B | 1.048.576 | safetensors (sushi) | qwen-community-1.0 | Apple Silicon, 32-96 GB |
| Qwen3.8-Flash-Next-Sushi-2bpw (v1.0) | 19,39B (base) | 896k-1M segun RAM | safetensors (sushi) | qwen-community-1.0 | Apple Silicon, 48-96 GB |
| Qwen/Qwen3.8-Flash-Next (BF16) | 19,39B | 262.144 nativos | safetensors | qwen-community-1.0 | GPU de datacenter; no cabe en Mac de consumo |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor sushi: no funciona en transformers, vLLM, mlx-lm ni exllamav3, lo que limita el despliegue a Apple Silicon con macOS 26.2 o superior.
- La cuantizacion a 2,05 bpw en expertos y 5 bits en el tronco introduce perdida de calidad: el KLD global es 0,0637 y en wikitext sube a 0,2306, la peor categoria.
- El uso de --expert-cache-bias 0.2 es una aproximacion con perdida; para enrutamiento exacto debe ponerse a 0, con la consiguiente caida de rendimiento.
- La evaluacion KLD se basa en dos prompts por categoria y 7.283 posiciones; los resultados por categoria son poco robustos estadisticamente.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en el pack.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; solo se confirma una categoria multilingual en la evaluacion.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial, ya que la model card la etiqueta como "other".
- El adaptador de razonamiento en bucle esta desactivado por defecto y requiere sushi 1.9.0-dev3 o posterior.
- El repositorio tiene solo 24 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-STQ-2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version anterior del pack: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2bpw
- Motor sushi (repositorio): https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
