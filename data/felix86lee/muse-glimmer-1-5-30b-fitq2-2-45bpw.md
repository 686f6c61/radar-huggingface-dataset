# felix86lee/Muse-Glimmer-1.5-30B-FITQ2-2.45bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-2.45bpw es un checkpoint cuantizado del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario felix86lee. Se trata de una cuantizacion FITQ2 de 2,45 bits por peso (bpw) disenada especificamente para ejecutar un modelo de 30.000 millones de parametros en una unica GPU de 12 GB de VRAM, como la RTX 3060 12GB, mediante el motor propietario Dolsoe Engine (DS_SM86 v3.3.0 o superior).

El modelo conserva la modalidad del base: pipeline `image-text-to-text`, es decir, entrada de imagen y texto con salida de texto, con soporte conversacional. La cuantizacion va acompanada de un drafter de decodificacion especulativa (DFlash2 FITQ, variante `t2` de 817 MiB) y de un paquete de pesos que ocupa 11,167 GiB, con embedding en INT8 cargado por mmap en host (0 B de VRAM) y vision en formato `fq6` con carga perezosa de VRAM nula.

Es relevante ahora porque demuestra una via practica para servir modelos multimodales de 30B en hardware de consumo: el autor reporta 10,35 GiB de VRAM medidas en RTX 3060 12GB con contexto de hasta 256K y decodificacion especulativa activada, con un coste de calidad acotado (KL medio 0,0735 frente al BF16 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del base no disponibles |
| Parametros totales | 30B segun denominacion del base; metadatos del Hub: 4.985.291.920 parametros (warm) / repo de 12,0 GB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K en 12GB segun la card (Near 32K configurado, near_cap 32768 en health check); el hermano 3.8bpw soporta hasta 1M con cache KV en RAM |
| Tipos de cuantizacion | FITQ2 2,45 bpw (2-sided H_out + fitq heal); lm_head en Plain8, embedding int8row, vision fq6 |
| Idiomas soportados | no disponible en la model card (el benchmark desglosa un dominio multilingual) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 12,0 GB |
| Decodificacion especulativa | Si, con drafter DFlash2 FITQ (t2 817 MiB o t4 1,44 GiB) |
| Motor de inferencia | Dolsoe Engine DS_SM86 v3.3.0+ |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones como atencion lineal no estan disponibles). Lo que si se describe con detalle es el proceso de cuantizacion: la herramienta `Morrowmake/fitq v2.0.4` aplica una cuantizacion de dos lados sobre `H_out` mas un paso `fitq heal` que reduce el KL de validacion en un 9,592 % sin anadir bytes (`+0 B`), con `verify_errors = 0`.

El empaquetado de pesos suma 11,167 GiB y distribuye la precision segun la sensibilidad de cada componente: `lm_head` en Plain8 con `rot_in=128` y un `lmhead_svd512.bin` empaquetado (93,2 MiB), embedding en `int8row` cargado por mmap en host para no consumir VRAM en 12GB, y torre de vision en `fq6` con carga perezosa (Zero-VRAM). La decodificacion especulativa se apoya en un drafter DFlash2 cuantizado en FITQ, con codebook exacto en BF16 (`t4`) o version compacta `t2` recomendada. El sistema tambien soporta paralelismo de pipeline en 2 GPUs con reparto automatico de capas (medido 36/16 capas en RTX 3090 + RTX 3060).

## Capacidades

- Generacion de texto conversacional multi-turno con historial largo (hasta 256K en la configuracion 12GB).
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text` y la torre de vision se carga de forma perezosa.
- Razonamiento con "modo think": la card menciona etiquetas think (Think ON / Think OFF) en sus mediciones de velocidad; el modo ON obtiene mayores tasas de generacion en los dominios medidos.
- Dominios evaluados en la SpeedBench: razonamiento, prosa, literatura, JSON estructurado, codigo, matematicas y generacion aleatoria; en la evaluacion de calidad se anaden agentic, contexto largo y multilingual.
- Decodificacion especulativa para acelerar la generacion (drafter DFlash2 dedicado).
- Servidor con API compatible con OpenAI en `/v1` y UI web; endpoint de health check con campos `ready`, `cublas`, `spec_decode`, `draft_svd` y `near_cap`.
- Concurrencia multiusuario en la variante 24GB (hasta 4 slots con `DS_MAX_RUNNING=4`).
- Soporte de paralelismo de pipeline entre dos GPUs.
- No se informa de tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Inferencia local en PC de desarrollo con RTX 3060 12GB: el caso de diseno del checkpoint. Con `auto_fit`, el servidor resuelve la configuracion (1024 filas, Near 32K, 256K de contexto, SVD512, decodificacion especulativa) y ocupa 10,35 GiB de VRAM, lo que permite ejecutar un 30B multimodal en una sola tarjeta de consumo sin ajustes manuales.
- Asistente conversacional con analisis de imagenes en entornos sin acceso a la nube: gracias al pipeline image-text-to-text y a la carga perezosa de la torre de vision, se puede desplegar un asistente que responda sobre capturas de pantalla, diagramas o documentos escaneados manteniendo los pesos en disco hasta que llega una imagen.
- Analisis y generacion de JSON estructurado: la evaluacion de calidad reporta el mejor KL por dominio en datos estructurados (0,023) y la SpeedBench mide 253,3 tok/s en el dominio JSON en RTX 3060, lo que lo hace adecuado para extraccion y validacion de campos en pipelines de datos.
- Generacion de codigo asistida: el dominio code obtiene KL 0,0275 y 282,9 tok/s, la mayor tasa de la SpeedBench en 12GB, relevante para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Aplicaciones de contexto largo con presupuesto de VRAM ajustado: con `near_cap` de 32768 por defecto pero capacidad nominal de hasta 256K, sirve para resumir documentos extensos o mantener conversaciones con historial largo, gestionando la cache KV segun el presupuesto de VRAM configurado.
- Servicio API compatible con OpenAI para integracion en herramientas existentes: el `ds-server` expone `/v1` en el puerto 8096, de modo que frameworks y clientes que ya hablan el protocolo de OpenAI pueden apuntar al endpoint local sin cambios.
- Despliegue multi-GPU en estaciones de trabajo mixtas: la variante de 3,8 bpw con pipeline parallelism reparte el modelo en un equipo RTX 3090 + RTX 3060 (12,5 + 6,8 GiB, 36/16 capas), util para quienes disponen de dos tarjetas de gama distinta.
- Experimentacion en investigacion sobre cuantizacion extrema: el detalle de metricas (KL medio, top-1, top-5, delta PPL, high-confidence flip) por dominio ofrece una base cuantitativa para estudiar el impacto de 2,45 bpw frente a 3,8 bpw y BF16.

## Benchmarks y rendimiento

Calidad frente a BF16 (86.025 tokens, 84 documentos):

| Metrica | 24GB - 3,8 bpw (RTX 3090) | 12GB - 2,45 bpw (RTX 3060) |
|---|---|---|
| KL medio | 0,011664 | 0,07873 (macro 0,07350) |
| Top-1 match | 96,83 % | 92,00 % |
| Top-5 match | 99,96 % | 99,47 % |
| Delta PPL | +0,517 % | +5,155 % (2,3768 -> 2,4993) |
| High-confidence flip | 0,074 % | 0,86 % |

KL por dominio (2,45 bpw): estructurado 0,023; codigo 0,0275; stem 0,0280; agentic 0,0466; contexto largo 0,0536; chat 0,1426; multilingual 0,1868.

Velocidad SpeedBench, Think ON (tok/s, dominios individuales):

| Dominio | 3,8 bpw (RTX 3090, 24GB) | 2,45 bpw (RTX 3060, 12GB) |
|---|---|---|
| reasoning | 498,5 | 272,4 |
| prose | 487,6 | 277,6 |
| random | 467,9 | 261,5 |
| literature | 466,6 | 243,6 |
| json | 460,8 | 253,3 |
| code | 413,3 | 282,9 |
| math | 405,8 | 244,2 |
| pattern | 282,8 | 207,2 |

La variante 3,8 bpw alcanza 506,7 tok/s en el dominio pattern con Think OFF. Para 2,45 bpw el rango es minimo 207,2, mediana 261,5 y maximo 282,9 tok/s. En concurrencia, la card reporta para 24GB con 4 slots: C=2 483,3 tok/s y C=4 (temperatura 0,7) 269,6 tok/s. Los apartados de contexto largo, prefill y A/B de inteligencia de la card quedan truncados en la informacion disponible y no se recogen sus cifras.

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,167 GiB de pesos empaquetados; medicion real en configuracion auto_fit: 10,35 GiB (10.603 / 12.288 MiB) con decodificacion especulativa activada.
- GPU objetivo: RTX 3060 12GB; cabe en cualquier GPU consumer con 12 GB o mas de VRAM.
- Variante 24GB (3,8 bpw): pensada para RTX 3090 o superiores, con contexto nominal de hasta 1M y cache KV en RAM (`DS_RAM_KV_CACHE_MIB=4096`).
- Variante 16GB de gama extendida: configura 128K de contexto con 14,96 GiB medidos.
- Multi-GPU: pipeline parallelism en 2 tarjetas; medido en RTX 3090 + RTX 3060 con 12,5 + 6,8 GiB y reparto de 36/16 capas.
- Despliegue: exclusivamente mediante Dolsoe Engine (DS_SM86 v3.3.0+), un servidor Rust con cubins CUDA; compilacion en Linux o Windows (MSVC x64 + CUDA 12.x). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato FITQ no es GGUF.
- Throughput medido: 207,2 a 282,9 tok/s por dominio en RTX 3060 12GB con drafter t2; hasta 483,3 tok/s en concurrencia C=2 con la variante 24GB.
- Memoria RAM: el embedding se carga por mmap en host, por lo que se necesita espacio en RAM/almacenamiento para esos pesos; el 24GB usa cache KV pinneada en RAM.
- Requiere ademas el drafter DFlash2 (817 MiB en t2 o 1,44 GiB en t4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Motor |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-2.45bpw (este) | 30B (metadatos: 4,98B) | hasta 256K en 12GB | 2,45 bpw | Apache 2.0 | DS_SM86 v3.3.0+ |
| Muse-Glimmer-1.5-30B-FITQ2-3.8bpw (hermano) | 30B | hasta 1M con KV en RAM | 3,8 bpw | Apache 2.0 | DS_SM86 v3.3.0+ |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 | Apache 2.0 | no disponible |

El hermano de 3,8 bpw sirve de comparacion directa: mismo modelo base, mejor fidelidad (KL 0,011664 frente a 0,07873; delta PPL +0,517 % frente a +5,155 %) y mayor tasa de generacion gracias a la RTX 3090, a cambio de requisitos de 24 GB o 16 GB en configuracion extendida. El base en BF16 es la referencia de calidad superior, pero no se dispone de cifras de contexto ni de requisitos de hardware en la informacion proporcionada. No hay datos disponibles de otros modelos de 30B cuantizados comparables en la busqueda.

## Limitaciones y advertencias

- Perdida de calidad medible frente a BF16: delta PPL de +5,155 %, KL medio 0,07873 y 0,86 % de high-confidence flip; el impacto es mayor en chat (KL 0,1426) y multilingual (KL 0,1868), por lo que este checkpoint es menos aconsejable para conversacion fina o tareas multilingues exigentes.
- Riesgo de alucinacion no evaluado en la card; el 8 % de desacuerdo en top-1 y los flips de alta confianza indican que puede emitir contenido divergente respecto al base en tokens de confianza.
- Exclusividad de motor: el checkpoint FITQ requiere Dolsoe Engine DS_SM86 v3.3.0 o superior; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Dependencia de un drafter separado (DFlash2) para la decodificacion especulativa; sin el, las cifras de velocidad no son aplicables.
- Soporte de idiomas no declarado en la metadatos; el rendimiento multilingue es el dominio con peor KL.
- Compilacion propia del servidor (Rust + cubins CUDA) en Linux o Windows con MSVC y CUDA 12.x; no se ofrece un binario precompilado en la informacion disponible.
- El apartado de la card sobre contexto largo, prefill y A/B de inteligencia esta truncado, por lo que no hay datos verificados de esos escenarios.
- Popularidad muy baja (0 descargas, 1 like en el momento de la consulta) y autor individual no oficial respecto al modelo base; conviene validar el comportamiento en el dominio propio antes de produccion.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero no se documentan restricciones adicionales del modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-2.45bpw
- Modelo hermano 3,8 bpw: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw
- Drafter DFlash2 FITQ t2: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Drafter DFlash2 FITQ t4: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Motor Dolsoe Engine (DS_SM86): https://github.com/Felix-lee86/DS_SM86
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la informacion proporcionada)
