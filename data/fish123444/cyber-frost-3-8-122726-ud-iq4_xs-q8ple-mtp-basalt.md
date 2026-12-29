# fish123444/CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt

## Resumen

CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt es un empaquetado comunitario en formato Basalt v2 de un modelo Mixture-of-Experts (MoE) de 180.000 millones de parametros totales y 6.000 millones activos, derivado de la arquitectura `qwen4exp` de Qwen/Qwen3.8-Flash-Next y afinado por Blackfrost-AI con orientacion a ciberseguridad. Lo publica el usuario fish123444 y no tiene vinculacion oficial con Blackfrost-AI, Zapdev-Labs, Qwen ni con el proyecto Basalt.

El paquete resuelve un problema concreto de despliegue: reunir en un unico fichero de 123,625 GiB el backbone cuantizado de Zapdev-Labs (UD-IQ4_XS), la tabla per-layer token embedding (PLE) en Q8_0 de 50,66 GiB y la capa MTP (multi-token prediction) afinada en BF16 de Blackfrost-AI, para habilitar decodificacion especulativa nativa con ventana de verificacion de 8 tokens en el runtime Basalt v0.12.0 o superior.

Su relevancia es fundamentalmente de ingenieria: el autor reporta entre 3,0x y 3,4x de velocidad de decodificacion frente a llama.cpp con el mismo modelo y GPU, y mediciones sostenidas de 230-274 tokens por segundo en contextos de 29K-38K tokens sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB. Es un artefacto text-only, sin soporte de vision, y requiere hardware de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer `qwen4exp` con hyper-connections, tabla PLE por capa y capa MTP nativa de decodificacion especulativa |
| Parametros totales | 180.000 millones (180B) |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | 131.072 tokens configurados en las pruebas del autor |
| Tipos de cuantizacion | IQ4_XS / IQ4_NL en capas 6-41; Q4_K / Q8_0 en capas 0-5 y 42-47; PLE en Q8_0; MTP dense en 110,7 MiB y MTP experts en q2_0 (675,0 MiB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | Basalt v2 de fichero unico (15 secciones), con `gguf` interno y tensores `mtp/*` empaquetados; `hc8` reconstruido |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next con arquitectura `qwen4exp`: un transformer Mixture-of-Experts de 180B totales y 6B activos, con proyecciones de hyper-connection no BF16, una tabla `per_layer_token_embd` (PLE) que en este paquete ocupa 50,66 GiB en Q8_0 y una capa MTP nativa afinada por Blackfrost-AI con 31 tensores `mtp.*`. El autor no proporciona datos sobre el corpus de entrenamiento, volumen de tokens, composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos detalles no estan disponibles.

La innovacion tecnica del empaquetado es doble. Por un lado, las 36 capas centrales (6-41) se copian byte a byte del GGUF de origen en IQ4_XS / IQ4_NL, pero las 12 capas de los extremos (0-5 y 42-47) usaban Q6_K / IQ4_NL, que queda fuera de los kernel fusionados `DM_PAIRS` de Basalt v0.12.0 y no cumple la restriccion `n_ff=640 % 256 == 0`. Esas capas se reconvirtieron con `libggml` de referencia (`dequantize_row_q6_K`, `quantize_row_q4_K_ref`, `quantize_row_q8_0_ref`) a Q4_K / Q8_0 con coseno verificado de 0,997197 en gate y 0,999986 en down de la capa 0. Por otro, los 31 tensores MTP se descargaron por HTTP Range desde Blackfrost-AI y se empaquetaron como `mtp/dense`, `mtp/dense.index`, `mtp/experts` y `hc8` (679,9 MiB, 298 entradas), todo verificado con SHA-256 individualmente mediante `ModelFile.verify()`.

## Capacidades

- Generacion de texto autoregresiva con razonamiento profundo y esfuerzo de razonamiento configurable mediante niveles `none`, `low`, `medium`, `high`, `xhigh` y `max`, con asignacion automatica de espacio de respuesta.
- Decodificacion especulativa nativa mediante capa MTP afinada, con ventana de verificacion de 8 y tasas de aceptacion medidas del 66% al 83%.
- Contexto largo de hasta 131.072 tokens, con cache KV en `fp16`.
- Orientacion a ciberseguridad y tareas de seguridad, segun las etiquetas del modelo y su linaje CYBER-FROST.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada de forma intencionada; el paquete se construyo con `--no-vision` y no incluye sidecar de vision.

## Casos de uso

- Analisis de codigo y revision de vulnerabilidades a gran escala: el modelo acepta contextos de hasta 131.072 tokens, lo que permite volcar ficheros completos o submodulos enteros y obtener un analisis coherente sin fragmentar el contexto; con 38.000 tokens medidos a 230 tokens/s, un informe detallado de miles de tokens se genera en decenas de segundos.
- Asistente de investigacion en seguridad con carga pesada: la configuracion de 6B parametros activos sobre un pool de 180B permite mantener velocidad de decodificacion superior a 230 tokens/s incluso con contexto casi saturado, adecuado para sesiones de analisis de logs o trazas de incidentes extensas.
- Procesamiento por lotes offline de documentos tecnicos: el despliegue con `--max-running 4` y decodificacion especulativa alcanza unos 402 tokens/s agregados end-to-end con 4 peticiones concurrentes, lo que lo hace viable para tareas batch en un servidor dedicado.
- Generacion de codigo en pipelines internos: aunque el soporte de tool calling no esta documentado, el modelo puede usarse como generador de codigo y pruebas en un servicio propio con el runtime Basalt exponiendo una API de completado.
- Simulacion de razonamiento profundo: los niveles `high`, `xhigh` y `max` con `max_tokens=16384` permiten tareas de razonamiento extendido en las que la latencia de pensamiento se controla de forma explicita.
- Comparacion de rendimiento de runtimes: el paquete esta pensado como referencia reproducible para medir el impacto de MTP nativo frente a llama.cpp en el mismo modelo y GPU, con numeros publicados de 3,0x-3,4x en decodificacion de un solo flujo.
- Evaluacion de cadenas de cuantizacion hibridas: el detalle de la reconversion de 12 capas con metricas de coseno sirve como caso de estudio para ingenieros que calibran precision mixta en MoE.

## Benchmarks y rendimiento

Las mediciones del autor se realizaron sobre NVIDIA RTX PRO 6000 Blackwell de 96 GB, Basalt v0.12.0 (09a63c2896), Linux, CUDA 13.0, 176 GiB de RAM, con `--max-running 4 --max-context 131072 --kv fp16 --ple-io ram --temperature 0.4 --top-p 0.9 --top-k 20`.

| Metrica | llama.cpp (sm_120, sin MTP) | Basalt v0.12.0 sin MTP | Basalt v0.12.0 con MTP nativo (verify-window=8) | Aceleracion frente a llama.cpp |
|---|---|---|---|---|
| Decodificacion un flujo (T1/T2/T5) | 94,3-115,3 t/s | 184,1-187,0 t/s | 287,6-322,7 t/s (aceptacion 72%-76%, dl 2,7-3,3) | 3,0x-3,4x |
| Agregado con 4 flujos concurrentes | 129,7 t/s (35 t/s por flujo) | 315,0 t/s, pico 397 t/s | 402,2 t/s end-to-end, pico 469 t/s (105-128 t/s por flujo) | 3,1x-3,6x |
| Prefill en frio de contexto largo | 4.470 t/s (32K en 7,26 s) | 13.664 t/s (78,8K en 5,77 s) | 13.650-13.798 t/s (78,8K en 5,77 s) | 3,1x |
| TTFT con prefijo cacheado | 56 ms (32K) | 36 ms (78,8K) | 28 ms (78,8K) | 2,0x |
| Decodificacion en contexto largo | 100,1-115,3 t/s (32K) | 177,0-181,4 t/s (78,8K) | 239,4-279,9 t/s (78,8K, aceptacion 66%-78%) | 2,4x-2,8x |
| Huella de memoria | 75,7 GiB VRAM | 72,6 GiB VRAM / 91 GiB RAM | 74,2 GiB VRAM / 93 GiB RAM | — |
| Tiempo de carga en frio | 226,1 s | 203,9 s | 216,2 s | — |

Carga sostenida real medida por el autor: en un flujo unico con 29,6K de contexto (97% cacheado) y 5.361 tokens de salida se obtuvieron 273,8 t/s de media y pico de 303,1 t/s con TTFT de 0,3 s; con 38,3K de contexto y 99% cacheado se alcanzaron 229,9 t/s de media, pico de 307,4 t/s, aceptacion del 83% y TTFT de 0,2 s. Con dos flujos concurrentes (28,8K y 37,9K) se midieron 259 t/s combinados (147,9 y 110,8 t/s). La utilizacion de GPU fue de 78,1/97,9 GiB de VRAM, 100% de computo y 371,7 W.

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa 123,625 GiB en disco y en las pruebas del autor consumio 74,2 GiB de VRAM con PLE en RAM. Como el PLE ocupa 50,66 GiB, un despliegue sin `--ple-io ram` exigiria bastante mas VRAM; no se ha publicado esa cifra exacta.
- RAM del sistema: minimo recomendado de 128 GiB, con 176 GiB recomendados por el autor (en pruebas se usaron 93 GiB).
- Espacio en disco: aproximadamente 130 GiB de SSD.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB es la unica configuracion con mediciones publicadas. No hay datos para A100, H100 ni otras GPU, y por el peso del fichero tampoco es desplegable en GPU de consumo como RTX 4090 (24 GB) sin opciones de offloading no documentadas.
- Runtime: Basalt v0.12.0 o superior, con la orden `basalt serve CF38-UD-IQ4_XS-Q8PLE-MTP.basalt --max-running 4 --max-context 131072 --kv fp16 --ple-io ram --temperature 0.4 --top-p 0.90 --top-k 20`. El paquete no es compatible con llama.cpp ni con Ollama en su formato nativo; seria necesario reconvertir.
- Latencia y throughput: TTFT de 0,2-0,3 s con prefijo cacheado, decodificacion un flujo de 287-322 t/s en contexto corto y 230-280 t/s en contexto de 78,8K, y 13.650-13.798 t/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (CYBER-FROST-3.8-122726 UD-IQ4_XS+Q8PLE+MTP, Basalt) | 180B totales / 6B activos | 131.072 | 287-322 t/s un flujo; 402 t/s agregado 4 flujos en RTX PRO 6000 96 GB | qwen-community-license-1.0 | Hugging Face, formato Basalt v2 |
| Blackfrost-AI/CYBER-FROST-3.8-122726 | 180B totales / 6B activos | no disponible | no disponible | no disponible | Hugging Face (pesos de origen del MTP) |
| Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF | 180B totales / 6B activos | no disponible | no disponible | no disponible | Hugging Face (GGUF de origen) |
| Qwen/Qwen3.8-Flash-Next | 180B totales / 6B activos | no disponible | no disponible | no disponible | Hugging Face (arquitectura base) |

Los tres modelos comparables son las fuentes upstream del propio paquete, por lo que no constituyen alternativas independientes; no hay datos de benchmarks publicados para ninguno de ellos en la informacion disponible que permitan una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Es una conversion comunitaria no oficial; el autor declara explicitamente que no esta afiliado a Blackfrost-AI, Zapdev-Labs, Qwen ni Basalt. No debe tratarse como una publicacion validada por los desarrolladores originales.
- Licencia `qwen-community-license-1.0` con implicaciones que deben revisarse antes de cualquier uso comercial; la etiqueta en Hugging Face es `other` y el autor remite a las model cards upstream.
- Modelo text-only construido con `--no-vision`: cualquier entrada de imagen fallara o producira resultados invalidos.
- La reconversion de 12 capas de Q6_K / IQ4_NL a Q4_K / Q8_0 supone una perdida de precision respecto al GGUF original, cuantificada con un coseno de 0,997197 en gate para la capa 0; el impacto real en la calidad generativa no ha sido evaluado con benchmarks.
- La decodificacion especulativa depende de la tasa de aceptacion del drafter; el autor recomienda temperatura 0,4, top-p 0,90 y top-k 20 para mantenerla en el 72%-83% y evitar bucles en modo greedy. Valores de muestreo distintos pueden degradar sustancialmente el throughput.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia: no existe validacion de terceros sobre la integridad del empaquetado ni sobre la calidad de la salida.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos ni tasas de alucinacion de este modelo ni de sus fuentes upstream.
- Cobertura de idiomas no documentada; no hay garantia de rendimiento en castellano u otros idiomas distintos del ingles.
- Requisitos de hardware muy restrictivos: 96 GiB de VRAM y al menos 128 GiB de RAM de sistema lo excluyen de estaciones de trabajo convencionales.
- El paquete solo funciona con Basalt v0.12.0 o superior; versiones anteriores no soportan los kernel DM_PAIRS ni el formato de secciones compactadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fish123444/CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt
- Modelo de origen del MTP: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- GGUF de origen del backbone y la tabla PLE: https://huggingface.co/Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
