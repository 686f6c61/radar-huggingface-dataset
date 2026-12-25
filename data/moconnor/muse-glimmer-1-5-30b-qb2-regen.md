# moconnor/muse-glimmer-1.5-30b-qb2-regen

## Resumen

Muse-Glimmer-1.5-30B QB2 Regen es un paquete de despliegue para Tenstorrent Blackhole QuietBox 2 (dos tarjetas p300c, cuatro chips y 128 GiB de GDDR6) que incluye un motor de inferencia bare-metal en C++20 junto con los pesos pre-cuantizados del modelo multimodal meta-models/Muse-Glimmer-1.5-30B. El modelo base es un transformer causal denso de 29,8B parámetros con un backbone de texto de 52 capas y un codificador de visión y vídeo ViT-G/14 de 50 capas, orientado a tareas image-text-to-text. La publicación es de moconnor y está distribuida bajo licencia Apache 2.0.

El paquete destaca por eliminar por completo el stack de software habitual en el host: no requiere Python, PyTorch, TT-Metal, Docker ni compilación JIT, porque todo el runtime C++20, el firmware RISC-V de Blackhole (BRISC, NCRISC, TRISC0-2 y ERISC1) y los microkernels SFPU van embebidos en el binario runtime/tt-lab. Además incorpora decodificación especulativa DFlash-2 con un drafter oficial de 5 capas (Muse-Glimmer-1.5-30B-NVFP4-assistant), una caché KV paginada unificada que soporta hasta 1M de tokens de contexto y una pila de servidor compatible con OpenAI.

Su relevancia radica en que permite ejecutar en hardware Tenstorrent una ventana de contexto de 1M tokens con codificación de visión y vídeo íntegramente en dispositivo, con métricas medidas sobre hardware físico: 638 tokens/s a 8k de contexto con lote de 8, 883 tokens/s a 1k con lote de 1, 227 tokens/s a 8k y 13,5 s de TTFT a 128k. El repositorio tiene un tamaño de 0,0 GB, no registra descargas ni likes en el momento de la consulta, y el sumario indica que los pesos se obtienen aparte con el parámetro --with-weights de tt-model-manager.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal denso: backbone de texto de 52 capas + codificador de visión y vídeo ViT-G/14 de 50 capas |
| Parametros totales | 29,8B (modelo base); el drafter DFlash-2 auxiliar tiene 5 capas |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (la caché KV unificada gestiona 63.550 páginas de 128 tokens, equivalentes a 8,13M tokens globales repartidos entre hasta 8 usuarios concurrentes) |
| Tipos de cuantizacion | Pesos pre-cuantizados (bundle QB2); modo de precisión All-BFP8 + BF16-Vision; caché KV en BFP8 para las 39 capas de ventana deslizante y BFP4 en software-RNE para las 13 capas globales NoPE; drafter en NVFP4 con bloque de 16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle v6 de tt-model-manager con binario runtime/tt-lab y firmware RISC-V embebido; no se indica el formato de los ficheros de pesos (safetensors, GGUF u otro) en la información disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,8B parámetros con 52 capas en el backbone de texto y un codificador ViT-G/14 de 50 capas para imagen y vídeo. Las capas de atención se dividen en 39 capas con ventana deslizante de 2048 tokens y RoPE NeoX, y 13 capas globales sin posición explícita (NoPE). Esta combinación es la que permite escalar la caché KV a un millón de tokens: las capas locales usan páginas BFP8 y las globales BFP4. El codificador de visión se ejecuta íntegramente en dispositivo con agrupación temporal y espacial 2x2, pixel_shuffle 2x2, adaptador de visión, proyección y normalización de embeddings de percepción, más una caché de visión en dispositivo (VisCache) que evita relecturas del host en conversaciones con varias imágenes o vídeos.

La decodificación especulativa utiliza el drafter oficial de 5 capas DFlash-2 publicado en NVFP4 (block_size=16, W=2048) con un selector de candidatos en retícula de Markov que comparte el lm_head del modelo objetivo y muestreo de rechazo lossless de Leviathan, con tau medio declarado de 4,35 a 4,86 en modo de razonamiento xhigh. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; el drafter sí se describe como entrenado mediante QAT en NVFP4. La parte original de esta publicación es el motor de inferencia bare-metal C++20 para Blackhole (480 núcleos Tensix, TP=4), con overlay BRISC de 71 a 152 microsegundos, colectivos ERISC1 residentes de dos enlaces y prefill fragmentado con multidifusión 2D 64x64 usando tres TRISC.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen, vídeo y texto (pipeline image-text-to-text).
- Codificación de visión y vídeo completamente en dispositivo, con agrupación temporal 2x2 y caché de visión reutilizable entre turnos.
- Modo de razonamiento configurable mediante reasoning_effort con los niveles low, medium, high y xhigh, y etiquetas think en el chat template.
- Llamada a funciones y herramientas mediante streaming incremental de XML con etiquetas atem:function_calls.
- Salidas estructuradas con json_schema de Draft-2020-12, aplicadas en dispositivo con máscaras de bits L1.
- Agentes y razonamiento multi-paso, apoyados en contexto de hasta 1M tokens y caché de prefijos con copy-on-write.
- Servidor compatible con OpenAI: /v1/chat/completions, /v1/completions, /v1/responses, /tokenize y /health.
- Muestreo en dispositivo con Min-Heap Top-64 sobre dos RISC y control de usuarios concurrentes (8 por defecto).
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo atiende hasta 8 usuarios concurrentes con contexto de 1M tokens y puede reutilizar imágenes o vídeos ya subidos gracias a la caché de visión en dispositivo, sin reenviar los datos al host en cada turno.
- Análisis de documentos largos con figuras: con una ventana de 1M tokens y caché de prefijos copy-on-write, es adecuado para consultar informes extensos con gráficos o capturas incorporadas y reutilizar el prefijo común entre preguntas.
- Automatización de flujos con herramientas: el streaming de llamadas a funciones en XML permite integrar el modelo en orquestadores de agentes que necesiten invocar APIs externas paso a paso.
- Servicios con salida estructurada: el enmascaramiento de tokens para json_schema garantiza respuestas válidas en pipelines de extracción de datos, clasificación o generación de formularios.
- Procesamiento de vídeo en el borde: el codificador ViT-G/14 en dispositivo con agrupación espacial y temporal 2x2 permite resumir o etiquetar clips sin llevar el vídeo a un servidor con GPU.
- Despliegue en entornos sin stack de Python: el bundle bare-metal con firmware embebido simplifica la puesta en producción en máquinas QuietBox 2, evitando imágenes Docker, entornos virtuales y compilación JIT.
- Razonamiento de alto nivel con control de coste: el nivel reasoning_effort xhigh, combinado con la decodificación especulativa DFlash-2 (tau medio de 4,35 a 4,86), sirve para tareas complejas manteniendo un rendimiento declarado de 638 tokens/s a 8k con lote de 8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Sí se publican métricas de servicio medidas en hardware físico:

| Metrica | Valor |
|---|---|
| Throughput a 1k de contexto, lote de 1 | 883 tokens/s |
| Throughput a 8k de contexto, lote de 8 | 638 tokens/s |
| Throughput a 8k de contexto | 227 tokens/s |
| TTFT a 128k de contexto | 13,5 s |
| Radios de aceptación DFlash-2 (tau medio, modo xhigh) | 4,35-4,86 |
| Frecuencia de prefill y visión | 1.000 MHz (límite certificado por PSU de 4 gates a 1 kHz) |
| Frecuencia de decodificación y DFlash-2 | 1.350 MHz |
| Potencia y temperatura de placa | 0 picos >= 1.600 W, T_asic máxima de 67,6 °C |
| Overlay BRISC residente | 71-152 microsegundos |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con dos tarjetas p300c (4 chips, 480 núcleos Tensix y 128 GiB de GDDR6) y KMD >= 2.11.0.
- No es compatible con GPUs NVIDIA o AMD mediante este paquete: el binario runtime/tt-lab es x86_64 con firmware RISC-V embebido para Blackhole.
- No cabe en GPU de consumo; el despliegue está atado al hardware Tenstorrent mencionado.
- Despliegue mediante tt-model-manager v6 (tt-model pull con --with-weights, tt-model serve y tt-model stop) o lanzamiento directo con ./run.sh y servidor OpenAI-compatible en el puerto configurado (20000 por defecto en tt-model-manager, 8080 en el ejemplo de run.sh).
- Modo de precisión opcional All-BFP8 + BF16-Vision con --accuracy-mode, a cambio de mayor coste de memoria.
- Frecuencia de prefill configurable con --prefill-mhz o la variable TT_MG_PREFILL_MHZ, con respaldo de KMD a 800 MHz.
- Latencia y throughput medidos: 883 tokens/s (1k, lote 1), 638 tokens/s (8k, lote 8), 227 tokens/s (8k), TTFT de 13,5 s a 128k.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas de la misma categoría; los paquetes de despliegue para Tenstorrent y los modelos multimodales densos de ~30B comparables no aparecen en los datos proporcionados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B QB2 Regen (esta ficha) | 29,8B denso | 1M+ | 638 tokens/s a 8k con lote de 8 en QuietBox 2 | Apache 2.0 | Bundle en Hugging Face (0 descargas); pesos vía tt-model pull |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole QuietBox 2 con dos p300c y KMD >= 2.11.0; el paquete no funciona en GPUs convencionales ni, presumiblemente, en otras configuraciones de Blackhole distintas de la certificada.
- El repositorio declara un tamaño de 0,0 GB: los pesos no están incluidos y deben descargarse con --with-weights, por lo que no es un artefacto autocontenido a efectos de pesos.
- No se especifican los idiomas soportados, por lo que no hay garantía documentada de calidad multilingüe.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) que permitan evaluar la precisión del modelo frente a alternativas.
- El modo de precisión por defecto usa cuantización BFP8/BFP4 en la caché KV y pesos pre-cuantizados; el modo --accuracy-mode recupera precisión a costa de memoria y probablemente rendimiento.
- El uso de cuantización agresiva en las capas globales (BFP4 con redondeo a par más cercano en software) puede degradar la fidelidad en tareas sensibles a detalles numéricos o de contexto muy largo.
- Riesgo de alucinación inherente a un modelo generativo de 29,8B; no se documentan mitigaciones específicas aparte de las salidas estructuradas.
- La licencia Apache 2.0 permite uso comercial, pero las licencias y términos de los modelos base (meta-models/Muse-Glimmer-1.5-30B y el drafter NVFP4) y de las bibliotecas de terceros (yyjson, llhttp, utf8proc) deben verificarse por separado.
- El firmware y los binarios precompilados van empaquetados con un cargador de glibc/libstdc++ propio; conviene validar los SHA256SUMS antes de desplegar.
- El rendimiento declarado corresponde al modo de 1.000 MHz de prefill; reducir o cambiar esta frecuencia modifica las cifras de TTFT y throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moconnor/muse-glimmer-1.5-30b-qb2-regen
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Herramienta de despliegue tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el bundle: extra_code/muse_glimmer_1_5_30b_regen/ (dentro del propio repositorio de Hugging Face)
