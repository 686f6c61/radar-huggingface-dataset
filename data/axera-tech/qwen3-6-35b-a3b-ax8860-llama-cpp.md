# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje y vision de tipo Mixture of Experts desarrollado por Qwen (Alibaba). Con 256 expertos y 3B de parametros activos, esta pensado para tareas de generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes, con una longitud de contexto declarada de hasta 256K tokens. Esta disponible bajo licencia Apache 2.0.

AXERA-TECH publica en Hugging Face una cuantizacion GGUF optimizada para sus SoC NPU AX8860 y AX8860P, destinada a ejecutarse con llama.cpp. El paquete incluye el modelo en formato NVFP4, el codificador de vision (`mmproj`) y un modelo borrador DFlash2 para decodificacion especulativa sin perdida, lo que permite servir el modelo con compatibilidad con la API OpenAI. El repositorio ocupa 24,8 GB y acumula mas de 15.000 descargas.

El valor principal de esta ficha es la combinacion de una arquitectura MoE con NPU dedicada: los datos del autor indican 73,8-74,0 t/s de decodificacion nativa y picos de 206-266 t/s con decodificacion especulativa en una placa de desarrollo de 48 GiB, con un consumo de CMM de entre 24,8 y 26,1 GiB segun concurrencia y longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (256 expertos, segun model card) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | ~3B (segun la nomenclatura A3B de la model card) |
| Longitud de contexto | Hasta 256K tokens (32K, 128K y 256K en las configuraciones de ejecucion) |
| Tipos de cuantizacion | NVFP4 (pesos); FP8 en la KV Cache |
| Idiomas soportados | Chino (zh) e ingles (en) declarados en la model card; multilingue no detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 24,8 GB |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base ni los detalles de entrenamiento, composicion del dataset o ajustes de alineamiento (RLHF/DPO). La model card si describe la infraestructura de ejecucion: 40 capas, decodificacion especulativa DFlash2 con `block_size=8` y `n_max=7` (un kernel de borrador optimizado para NPU en paralelo y una verificacion dinamica fusionada en las 40 capas), fusion de utilidades relevantes (fc) y un LM Head con ruta ArgMax. Se anade un pool unificado de KV de 256K, una cache de prefijos LCP (longest common prefix) por usuarios y un prompt cache en RAM intercambiable entre slots.

El modelo borrador DFlash2 proviene de `incoai/Qwen3.6-35B-A3B-DFlash2`, bajo licencia Apache 2.0. Hay 128K bloques de contexto soportados si el objetivo es la ejecucion en una sola unidad NPU; en la placa la memoria es un CMM de 48 GiB compartido.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento, matematicas (la model card incluye pruebas con series de Maclaurin) y generacion de codigo (SVG, JSON, tabla, edicion de codigo).
- Comprension de imagenes: pipeline `image-text-to-text` con codificador de vision `mmproj`; resolucion configurable (por defecto alta precision; opcion 640x480 con encodificacion de 116 ms frente a 277 ms).
- Modo de razonamiento opcional mediante etiquetas think, configurable (`--reasoning off`, `auto`).
- Compatibilidad con la API OpenAI (`/v1/chat/completions`) mediante llama.cpp.
- Multiusuario: hasta 8 slots concurrentes con interfaces especificas `4x8` y `8x4` de DFlash2.
- Cache de prefijos multi-turno y prompt cache en RAM o en SSD persistente para reducir el tiempo hasta el primer token.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con 32K-256K de contexto y reutiliza caches de prefijo, lo que reduce el TTFT en conversaciones repetidas (hasta 157x en el ejemplo con 118K).
- Generacion de codigo asistida en produccion: soporta JSON y salida estructurada, y el perfil `agent-128k` cubre agentes de programacion con 128K de contexto y decodificacion especulativa para bucles de edicion.
- Razonamiento y calculo matematico: las pruebas del autor alcanzan 223,0 t/s en derivadas Maclaurin y pueden usarse como entrada para validar sistemas de analisis simbolico.
- Comprension de documentos con imagenes: procesa pedidos de factura o capturas y responde en texto (la mode card incluye una prueba con `bus.jpg`); tambien admite preguntas en ingles y chino.
- Analisis de documentacion extensa: con 256K de contexto se pueden cargar contratos o informes largos en una sola pasada en el perfil `single-256k`.
- Servicio multiusuario en una sola NPU: con la configuracion `-np 4` o `-np 8` se sirven 4 u 8 sesiones simultaneas en un KV pool compartido de 256K, pensado para teams de desarrollo o agentes autonomos.
- Agentes multi-paso con herramientas: la interfaz OpenAI y los 128K de contexto permiten mantener historiales largos con llamadas a herramientas, y la cache LCP reduce el coste de repetir contexto comun entre turnos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en una placa AX8860P (4 nucleos NPU, LPDDR5X-7500, 48 GiB CMM, `--reasoning off`). No son comparaciones contra MMLU, HumanEval o GSM8K; no se han publicado esos resultados en la informacion disponible.

| Escenario (AX8860P, `--reasoning off`) | Metrica | Valor |
|---|---|---|
| Decodificacion nativa (sin especulacion), 4K-256K | Decode | 73,8-74,0 t/s |
| Prefill, 4K | Prefill | ~5.280 t/s |
| Prefill, 18K | Prefill | 3.750 t/s |
| Prefill, 118K-122K | Prefill | 1.955-1.995 t/s |
| DFlash2, alta aceptacion (secuencia, temp=0) | Decode | 266,2 t/s (aceptacion 100,0%) |
| DFlash2, edicion de codigo (temp=0) | Decode | 255,2 t/s (aceptacion 98,0%) |
| DFlash2, JSON / tabla (temp=0) | Decode | 249,3 t/s (aceptacion 98,5%) |
| DFlash2, derivacion Maclaurin | Decode | 223,0 t/s (aceptacion 83,3%) |
| DFlash2, codigo SVG | Decode | 206,0-218,8 t/s (aceptacion 70,4%) |
| 4 usuarios concurrentes (`-np 4`, `4x8`) | Agregado | 344,8-412,7 t/s (91,2-106,2 t/s por usuario); pico 512,1-585,7 t/s (hasta 147,4 t/s por usuario) |
| 8 usuarios concurrentes (`-np 8`, `8x4`) | Agregado | 372,2-422,7 t/s (48,0-53+ t/s por usuario); pico 460,4-520,7 t/s (hasta 65,0 t/s por usuario) |
| Reutilizacion de cache, 1 usuario (118K) | TTFT | 92,89% de tokens reutilizados, 640 ms de vuelta, 157x mas rapido |
| Reutilizacion de cache, 4 usuarios (59,4K) | TTFT | 94,65% de tokens reutilizados, 402 ms de vuelta |
| Uso de memoria (CMM) | 128K single / 4-8-256K | 24,8 GiB / 26,0-26,1 GiB |
| Carga en arranque | Inicio | ~35 segundos (pesos NVFP4, ViT y borrador DFlash2) |

## Requisitos de hardware

- Plataforma objetivo: placas AX8860 o AX8860P con SDK `V0.9.0+` recomendado (minimo `V0.5.1+`). El repositorio no esta pensado para GPU convencionales; su salida es compatible con llama.cpp pero los kernels especificos y el script son de AXERA.
- Memoria: CMM de 48 GiB en la placa de referencia. El autor mide 24,8 GiB en un solo usuario con 128K y 26,0-26,1 GiB en los perfiles de 4 y 8 usuarios con KV de 256K, lo que deja unos 22 GiB libres.
- Disco: el repositorio ocupa 24,8 GB. La cache opcional en SSD (`CACHE_DIR`) tiene 32 GiB por defecto.
- Opciones de despliegue: llama.cpp con `run.sh` (servidor OpenAI compatible en el puerto 8080), `sh bench.sh` para benchmarks y `ax-model-manager >= v0.8.5` con modelos predefinidos `default`, `greedy`, `agent-128k`, `single-128k-think`, `single-256k`, `multi-4` y `multi-8`.
- No hay datos sobre VRAM en GPU convencional ni sobre despliegue en A100, H100 o RTX 4090; el formato GGUF es de llama.cpp, pero el paquete se distribuye para el stack AXERA.
- Latencia: prefill de ~5.280 t/s a 4K y decodificacion de 73,8-74,0 t/s sin especulacion; la decodificacion especulativa asciende a 206-266 t/s en los escenarios de alta aceptacion; TTFT tras cache de prefijo en 640 ms para 118K.

## Comparativa con modelos similares

No se dispone de resultados oficiales del modelo base frente a alternativas en benchmarks estandar, por lo que la comparacion se limita a parametros declarados.

| Modelo | Parametros totales/activos | Contexto | Despliegue | Licencia |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (AX8860 GGUF, esta ficha) | 256 expertos / ~3B activos | hasta 256K | llama.cpp sobre NPU AX8860 / AX8860P | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (modelo base) | no disponible | no disponible en la informacion | no especificado | Apache 2.0 |
| incoai/Qwen3.6-35B-A3B-DFlash2 (modelo borrador) | no disponible | no disponible | DFlash2 (block_size=8, n_max=7) | Apache 2.0 |

Alternativas de terceros de la misma categoria: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento proceden de una unica placa (AX8860P, 48 GiB) y de un firmware concreto; no hay estudios de reproducibilidad fuera de ese entorno.
- La model card solo declara chino e ingles; el soporte multilingue y el comportamiento en castellano no estan documentados.
- No hay informacion sobre sesgos, alineamiento ni tasas de alucinacion; hay que validar esto antes de usarlo en produccion.
- El modelo y el servidor OpenAI se ejecutan en llama.cpp sobre la NPU de AXERA; no se ofrecen pesos para GPU convencional ni versiones GGUF estandar sin los kernels de AXERA.
- El valor de 266 t/s solo se alcanza en escenarios de alta aceptacion o con decodificacion especulativa activa; los datos de configuracion incluyen `--reasoning off`, de modo que el rendimiento con razonamiento activado no esta publicado.
- El recuento de parametros no esta verificado por el repositorio; no se debe derivar el regimen de VRAM de ese dato.
- Las llamadas a los scripts del repositorio se ejecutan con `sh` porque los ficheros descargados no tienen permisos de ejecucion.
- El poder judicial libre de propiedad industrial de la licencia Apache 2.0 no cubre las obligaciones que se deriven del SoC AX8860 ni del SDK de AXERA; hay que revisar los terminos de uso del SDK.
- Las imagenes se codifican por defecto a alta precision; reducir a 640x480 cambia el coste computacional y puede afectar a la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Repositorio de despliegue: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles incluido en el repositorio: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp/blob/main/README_EN.md
