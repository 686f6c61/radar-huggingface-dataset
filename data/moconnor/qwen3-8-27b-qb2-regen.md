# moconnor/qwen3.8-27b-qb2-regen

## Resumen

`moconnor/qwen3.8-27b-qb2-regen` es un paquete de despliegue (bundle) para el modelo multimodal Qwen3.8-27B de 27.000 millones de parametros, empaquetado como bundle v6 de `tt-model-manager` para hardware Tenstorrent Blackhole QuietBox 2 (2x p300c, 4 chips). No se trata de un modelo nuevo entrenado, sino de una infraestructura de inferencia bare-metal en C++20 llamada `qwen-tt`, que sustituye por completo la pila Python/PyTorch/TT-Metal/Docker por un binario nativo con firmware RISC-V embebido y pesos pre-cuantizados en formato de punto flotante por bloques BFP4/BFP8.

El objetivo es ejecutar Qwen3.8-27B con una ventana de contexto completa de 262.144 tokens, capacidades de vision y decodificacion especulativa DFlash2 sobre aceleradores Tenstorrent Blackhole, con un rendimiento declarado de 163 tokens por segundo por usuario a 8K de contexto y un TTFT de 22,51 s a 128K. El bundle incluye el arbol de codigo fuente completo (68 ficheros C++20, firmware y microkernels SFPU) bajo `extra_code/qwen38_regen/`, lo que lo hace inspeccionable y auditable.

Es relevante ahora porque demuestra un camino de despliegue nativo y sin dependencias en hardware alternativo a GPU, con motor de batching dinamico para hasta 16 usuarios concurrentes, cache de prefijo CoW y gestion de energia por KMD. La licencia es Apache 2.0. El repositorio tiene un tamano de 0,4 GB (bundle nativo de ~11 MB mas los pesos pre-cuantizados, que se descargan aparte con `--with-weights`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con atencion Gated DeltaNet y extractor de vision dedicado; motor de inferencia bare-metal `qwen-tt` en C++20 con firmware RISC-V BRISC/TRISC/ERISC1 |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens de entrada y de salida (`--context 262144 --max-tokens 262144`) |
| Tipos de cuantizacion | BFP4 (`BFP4_B`, 4,5 bits/peso) y BFP8 (`BFP8_B`, 8,5 bits/peso), punto flotante por bloques nativo de hardware; KV cache en BFP4; estado recurrente GDN en FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors BF16 originales como referencia; pesos pre-cuantizados en formato ttq del repositorio `moconnor/Qwen3.8-27B-QB2-ttq` (20,6 GiB); bundle nativo Linux x86_64 + firmware embebido |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer multimodal de la familia Qwen con mecanismo de atencion Gated DeltaNet (GDN), segun las referencias del propio paquete a la escalabilidad de Gated DeltaNet a 262K de contexto. Sobre el modelo base se aplica una variante de decodificacion especulativa denominada DFlash2, procedente de `incoai/Qwen3.8-27B-DFlash2` y usada tanto en prefill como en decode con kernels especificos para lotes `B=12x4` y `B=16x4`. El extractor multimodal se ejecuta mediante un Vision Overlay de 480 nucleos que admite hasta 128 imagenes o 25 megapixeles por peticion.

La cuantizacion se realiza por redondeo directo (`round-to-nearest`) desde los safetensors BF16 oficiales a BFP4/BFP8, sin QAT, sin dataset de calibracion y sin AWQ, GPTQ ni imatrix. El formato BFP4_B comparte un exponente IEEE de 8 bits entre 16 elementos (0,5 bits por peso) mas una mantisa de 4 bits con signo y magnitud, con 144 bytes por tesela de 16x16. No se ha documentado en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el paquete no aporta detalles de entrenamiento del modelo base.

Entre las innovaciones del motor destacan el nuevo DVFS de prefill a 1.200 MHz en tarjetas P300 con rejillas de 120 nucleos y sin NOPs estaticos, un pool de KV paginado de ~2,52 millones de tokens con preemption LIFO y cache de prefijo CoW, 64 ranuras de cache de prefijo GDN+Conv en GDDR6 con checkpoints en el limite del ultimo turno (~0,22 s de TTFT en caliente a 179K), All-Gather en un solo lanzamiento en ERISC1, llamada a herramientas con JSON Schema/XML en dispositivo y gestion de energia en reposo exclusivamente por KMD (800 MHz tras 5 s, puerta de Tensix tras 30 s y aparcado del PHY GDDR automatico en firmware >= 19.17.10).

## Capacidades

- Generacion de texto y razonamiento con ventana de 262.144 tokens de entrada y salida.
- Capacidades multimodales de imagen a texto (`image-text-to-text`) con Vision Overlay de 480 nucleos, hasta 128 frames o 25 Mpx.
- Llamada a herramientas y function calling nativo en dispositivo mediante PDA de JSON Schema y XML (`tt-model check --tools`).
- Decodificacion especulativa DFlash2 para acelerar la generacion en modos de lote alto y bajo.
- Servidor HTTP compatible con la API de OpenAI en `http://127.0.0.1:20000`, con arranque de ~28 s y sin flags obligatorios.
- Concurrencia de hasta 16 usuarios con batching dinamico por paso; una peticion individual activa el kernel `B=1` a velocidad completa.
- Cache de prefijo GDN+Conv en dispositivo con preservacion de padres compartidos y comparticion de prefijo por CoW de coste cero.
- Gestion automatica de energia en reposo y liberacion limpia de los 4 chips con `tt-model stop`.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con un historial de hasta 262.144 tokens, lo que permite arrastrar documentacion de producto, historial de tickets o normativa interna sin recortes, y atender hasta 16 usuarios concurrentes con batching dinamico.
- Analisis de documentos extensos con imagen: al combinar ventana de 262K con el Vision Overlay (hasta 128 frames o 25 Mpx), el modelo puede procesar informes escaneados, facturas o presentaciones y responder preguntas sobre el contenido en una sola pasada.
- Generacion de codigo asistida con herramientas: el soporte de tool calling en dispositivo con JSON Schema y XML permite integrar el modelo en un asistente que invoca funciones de busqueda, ejecucion o consulta de repositorios sin requerir parseo adicional en el host.
- Agentes multi-paso con memoria larga: el pool de KV paginado de ~2,52 millones de tokens y la cache de prefijo en GDDR6 con checkpoints por turno permiten mantener el estado de un agente a traves de muchas iteraciones con TTFT en caliente de ~0,22 s a 179K.
- Despliegue de inferencia en hardware no GPU: el bundle bare-metal elimina Python, PyTorch, TT-Metal, Docker y compilacion JIT en el host, por lo que encaja en entornos donde solo se dispone de un QuietBox 2 y KMD >= 2.11.0.
- Evaluacion y reproduccion de experimentos de cuantizacion: el arbol de codigo fuente completo bajo `extra_code/qwen38_regen/` y el ensamblador SFPU permiten auditar los kernels, reproducir la build y comparar BFP4/BFP8 frente a W4A16, AWQ, GPTQ, MXFP4 o FP8 en GPU.
- Servicio de vision por lotes con imagenes repetidas: la cache de prefijo compartida y la comparticion CoW evitan recomputar el prefijo visual en peticiones que parten del mismo contexto.

## Benchmarks y rendimiento

El autor publica en el resumen del modelo datos de rendimiento propios (no comparaciones MMLU, HumanEval o GSM8K):

| Metrica | Valor |
|---|---|
| Throughput por usuario a 8K de contexto | 163 t/s/u |
| Throughput B=8 en prefill a 1.200 MHz | 467,6 t/s (507,2 t/s en regimen estable), +13,2% frente a la version anterior |
| TTFT a 128K de contexto | 22,51 s (-5,39 s, -19,3%) |
| TTFT en caliente a 179K con cache de prefijo | ~0,22 s |
| Frecuencia de prefill | 1.200 MHz en P300 (1.350 MHz en decode; limite de emergencia ARC L1 `0x10`) |
| Tiempo de arranque del servidor | ~28 s |
| Contexto maximo | 262.144 tokens |
| Usuarios concurrentes | hasta 16 |
| Pool de KV paginado activo | ~2,52M tokens |
| Slots de cache de prefijo en GDDR6 | 64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU u homologos) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 2x p300c (4 chips) y KMD >= 2.11.0; el bundle exige Linux x86_64 para el binario `qwen-tt`.
- Memoria: los pesos pre-cuantizados ocupan 20,6 GiB en BFP4/BFP8 y se descargan aparte del bundle de ~11 MB.
- No es compatible con GPU convencionales (A100, H100, RTX 4090); el motor es especifico para arquitectura Tenstorrent Blackhole.
- Despliegue: `tt-model-manager` v6 (`tt-model pull moconnor/qwen3.8-27b-qb2-regen --with-weights`, `tt-model serve`, `tt-model check`, `tt-model stop`). No requiere Docker, Python, PyTorch, TT-Metal ni la cadena SFPI en el host.
- Red: escucha en `127.0.0.1:20000` por defecto; para exponer en red local, pasar `-- --host 0.0.0.0` (usa `socat` del host si esta instalado).
- Memoria KV: pool paginado de ~2,52M tokens con preemption LIFO y 64 ranuras de snapshot GDN+Conv en GDDR6.
- Latencia y throughput estimados: 163 t/s/u a 8K, 467,6 t/s (507,2 t/s estable) en `B=8`, TTFT de 22,51 s a 128K y ~0,22 s en caliente a 179K con cache de prefijo.
- Gestion de energia: 800 MHz a los 5 s de inactividad, puerta de Tensix a los 30 s y aparcado automatico del PHY GDDR en firmware >= 19.17.10.
- Actualizacion desde la version v5.1 en contenedor: `tt-model pull ... --force`; la revision fijada de pesos (`f9486a60`) no cambia y `run.sh` reutiliza pesos ya presentes en `$HF_HUB_CACHE`, `$HF_HOME/hub` o `~/.cache/huggingface/hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| moconnor/qwen3.8-27b-qb2-regen | 27B (base Qwen3.8-27B) | 262.144 | Tenstorrent Blackhole QuietBox 2 (4 chips) | BFP4/BFP8 nativo, KV en BFP4 | Apache 2.0 | Bundle v6 + pesos ttq (20,6 GiB); 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B | 27B | no disponible | GPU convencional | BF16 safetensors | no disponible | Modelo base oficial en Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | derivado de 27B | no disponible | no disponible | no disponible | no disponible | Variante de decodificacion especulativa DFlash2 |
| moconnor/Qwen3.8-27B-QB2-ttq | 27B | no disponible | Tenstorrent QuietBox 2 | BFP4/BFP8 en formato ttq | no disponible | Repositorio de pesos pre-cuantizados |

El paquete es comparable a una pila de inferencia optimizada para GPU (por ejemplo vLLM con W4A16, AWQ, GPTQ, MXFP4 o FP8 y GGUF) en cuanto a precision efectiva de pesos, pero no hay tablas comparativas publicadas en la informacion disponible; el autor recomienda explicitamente usar esta comparacion de cuantizacion para evaluaciones homogeneas.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en Tenstorrent Blackhole QuietBox 2 con KMD >= 2.11.0; no hay ruta documentada para GPU o CPU.
- No es un modelo entrenado nuevo: `regen` es un bundle de despliegue sobre Qwen3.8-27B, por lo que los sesgos y el comportamiento del modelo base se heredan integramente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, sesgos ni tasas de alucinacion en la informacion disponible.
- Idiomas: no se declara la lista de idiomas soportados; no debe asumirse cobertura multilingue sin verificacion.
- Cuantizacion agresiva: BFP4 de 4,5 bits por peso y KV cache en BFP4, sin QAT ni calibracion, pueden degradar la precision en tareas sensibles (matematicas, codigo largo, contexto muy profundo) sin datos publicados que la cuantifiquen.
- Capacidad de lote y concurrencia: el limite de 16 usuarios concurrentes y el pool de ~2,52M tokens imponen restricciones en cargas con muchos contextos largos simultaneos; el preemption LIFO puede penalizar peticiones que lleguen tarde.
- Exposicion en red: por defecto solo escucha en `127.0.0.1`; abrir con `--host 0.0.0.0` expone la API sin autenticacion documentada.
- Popularidad y soporte: el repositorio muestra 0 descargas y 0 likes, sin senales de comunidad ni de mantenimiento a largo plazo; la actualizacion desde v5.1 requiere `--force`.
- Licencia: el repositorio declara Apache 2.0, pero no se especifican en la informacion disponible las condiciones de los pesos base ni del modelo DFlash2 de terceros; conviene revisar ambas fichas antes de uso comercial.
- Aviso de firmware y energia: depende de versiones de firmware concretas (>= 19.17.10, >= 19.17.10 para el aparcado del PHY) y de umbrales de frecuencia/energia propios del autor, no validados de forma independiente en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen3.8-27B-QB2-ttq
- Herramienta de despliegue: https://github.com/tenstorrent/tt-model-manager
- Codigo fuente incluido en el bundle: `extra_code/qwen38_regen/` (directorio dentro del repositorio del modelo)
- Imagen de resultados: `assets/summary_comparison_2x2.png` (dentro del repositorio del modelo)
