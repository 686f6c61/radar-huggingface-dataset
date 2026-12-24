# ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro en formato Flare es un core de ejecución empaquetado por el usuario ciprianv a partir del modelo base moonshotai/Kimi-K3.1-Pro, preparado específicamente para servir en un clúster de 16 nodos NVIDIA DGX Spark (GB10 / SM121) con paralelismo tensorial 16 sobre fabric RoCE. No se trata de un modelo entrenado desde cero, sino de una adaptación de despliegue: pesos en 8 bits, runtime propietario Flare v0.7.7 y un binario de servidor modificado para el transporte GB10 TP16.

La relevancia de esta ficha es acotada: el repositorio demuestra cómo llevar un modelo de gran tamaño a un clúster de hardware compacto con interconexión de bajo coste, con datos medidos de throughput (hasta 1.064 tokens/s de prefill y 51,1 tokens/s en generación de código) y una ventana de contexto máxima de 500.736 tokens por stream. El repositorio ocupa 1.564,4 GB y se publica bajo licencia MIT, pero su utilidad práctica está condicionada a disponer exactamente de la plataforma de 16 nodos descrita.

La información disponible no detalla arquitectura interna, número de parámetros ni composición del dataset de entrenamiento del modelo base; esos datos se marcan como no disponibles. La documentación se centra en el plano de inferencia y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: moonshotai/Kimi-K3.1-Pro; runtime Flare con paralelismo tensorial TP16) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 500.736 tokens máximos por stream; piscina KV de 1.800.000 tokens por defecto, ampliable hasta 2.100.000 |
| Tipos de cuantizacion | 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado como core Flare |
| Modelo borrador | Inferact/Kimi-K3.1-Pro-DSpark |
| Biblioteca | flare |
| Tarea | text-generation |
| Concurrencia | 4 streams concurrentes máximas |
| Tamaño del repositorio | 1.564,4 GB |
| Plataforma objetivo | 16x NVIDIA GB10 (DGX Spark / ASUS GX10), aarch64, SM121 |
| Interconexión | RoCE, doble raíl (hca_count=2) |
| Versiones de referencia | Driver 580.196.07, kernel 7.0.0-1028-nvidia, firmware ConnectX-7 28.50.1002 |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna del modelo base Kimi-K3.1-Pro en la documentación proporcionada: no se indica si es un transformer denso, un MoE, un híbrido ni el número de capas, cabezas o parámetros. Tampoco se describe el dataset de entrenamiento, el volumen de tokens ni si se aplicaron etapas de RLHF o DPO.

Lo que sí documenta la model card es el plano de inferencia. El core v5 utiliza chunk de prefill de 5120 tokens, un catálogo de decodificación especulativa NST6 con anchuras de 1 a 7 y 86 grafos por rango, y soporte de draft model mediante Inferact/Kimi-K3.1-Pro-DSpark. El binario Flare v0.7.7 incorpora un parche de coste `SingleSample` en el planificador P1 y un proxy RoCE deslizante de anchura 3. La decodificación especulativa admite dos modos: adaptativo (por defecto, `--mtp-draft-tokens 6 --mtp-adaptive-verification`) o fijo (`--mtp-draft-tokens 3 --no-mtp-adaptive-verification --no-history-drafts`). Los kernels colectivos están especializados con el valor `hca_count=2` en tiempo de exportación, por lo que el core exige dos HCAs configurados por host.

## Capacidades

- Generación de texto en modo autoregresivo con contexto de hasta 500.736 tokens por stream.
- Decodificación especulativa con modelo borrador (DSpark) en modo adaptativo o fijo.
- API compatible con OpenAI en el rango 0, puerto 8000.
- Hasta 4 streams concurrentes con piscina KV configurable.
- Perfil de rendimiento diferenciado para código y prosa.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el benchmark de código excluye el bloque de pensamiento (content2000).

## Casos de uso

- Análisis de repositorios completos: la ventana de 500.736 tokens por stream permite cargar bases de código enteras junto con su historial, lo que encaja con la métrica de 51,1 tokens/s medida en `content-bench code 12000`.
- Generación de código en pipelines internos: el servidor expone API compatible con OpenAI, de modo que puede conectarse a herramientas de autocompletado o revisión sin adaptadores propietarios, a costa de operar un clúster de 16 nodos.
- Procesamiento de documentos extensos: con prefill de 1.064 tokens/s a 32.000 tokens de prompt y ventana de 500 K, es viable resumir informes, expedientes o libros técnicos completos en un solo paso.
- Preguntas y respuestas sobre corpus internos sin búsqueda vectorial: al caber el corpus en contexto, se elimina la fase de recuperación, con TTFT de ~30 s a 32 K y ~198 s a 200 K.
- Evaluación de técnicas de decodificación especulativa: el repositorio publica dos políticas (NST6 adaptativo y NST3 fijo) sobre el mismo core, lo que sirve como banco de pruebas para investigadores de inferencia.
- Servicio de escritura con latencia controlada: el modo prosa ofrece 33 tokens/s sostenidos, suficiente para asistencia de redacción en lote o generación de borradores internos.

## Benchmarks y rendimiento

Escalado en profundidad de contexto con llama-benchy 0.4.0, modo latencia, C=1, `--no-cache`, generaciones de prosa de 1.500 tokens, core v5 y binario v5, `--kv-cache-limit 1800000`, NST6 adaptativo y relojes de GPU limitados a 2300 MHz:

| Tokens de prompt | TTFT | pp tokens/s | tg tokens/s (prosa) |
|---:|---:|---:|---:|
| 32.000 | 30,08 s | 1064,1 | 32,61 |
| 40.000 | 38,01 s | 1052,5 | 36,12 |
| 100.000 | 97,33 s | 1027,5 | 33,97 |
| 200.000 | 198,19 s | 1009,1 | 29,48 |

La fila de 200.000 tokens es la media de dos ejecuciones. La cifra de codificación se midió con `content-bench code 12000`, relojes a 2300 MHz y servidor en caliente, arrojando 51,1 tokens/s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- 16 nodos NVIDIA DGX Spark / ASUS GX10 con GB10 (SM121) y arquitectura aarch64, un rango por nodo (`--rank` 0 a 15).
- Repositorio de 1.564,4 GB en disco o almacenamiento compartido (el caché vive en `~/.cache/flare` y puede montarse por NFS).
- Piscina KV de 1.800.000 tokens por defecto, ampliable a 2.100.000 según memoria libre del host; sin `--kv-cache-limit` el runtime consume toda la memoria libre.
- Red RoCE con dos HCAs por host para el core v5; firmware ConnectX-7 28.50.1002 en las cuatro HCAs.
- Driver 580.196.07 y kernel 7.0.0-1028-nvidia (Ubuntu 24.04 DGX OS, Secure Boot activado).
- Lanzamiento con `--gpus 0 --memory-limit=-2G`; relojes de GPU limitados a 2300 MHz con `nvidia-smi -lgc 0,2300`.
- Binario `flare-linux-aarch64` (v5) instalado como `/usr/local/bin/flare` en los 16 nodos; los binarios upstream de flare fallan la verificación de confianza o la conexión de transporte contra este core.
- No cabe en GPU de consumo: la configuración de referencia son 16 aceleradores GB10 en red.
- No se reportan despliegues alternativos con vLLM, llama.cpp, Ollama o TGI; el único runtime soportado es Flare.
- Throughput de referencia: ~1.050 tokens/s de prefill, 51,1 tokens/s en código, 33 tokens/s en prosa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otro modelo de la misma categoría ni datos de calidad que permitan comparaciones objetivas; el único dato comparable sería el modelo base moonshotai/Kimi-K3.1-Pro, del que no constan especificaciones en la documentación.

| Modelo | Parámetros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16 | No disponible | 500.736 tokens | MIT | Flare v0.7.7, TP16 sobre RoCE |
| moonshotai/Kimi-K3.1-Pro | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre su comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- No se han publicado evaluaciones de calidad ni tasas de alucinación; la única evidencia empírica es de rendimiento, no de corrección.
- El repositorio tiene 0 descargas y 5 likes, lo que reduce la evidencia de uso comunitario y de verificación independiente.
- El alcance del recuento de parámetros está sin verificar; no debe inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El core es un artefacto firmado con clave de producción del publicador ciprianv, cuya huella se muestra en la primera carga y debe aceptarse nodo a nodo.
- El core v5 está especializado con `hca_count=2` en tiempo de exportación: una red de un solo raíl requiere dos HCAs por host o reexportar el core.
- El binario Flare v5 debe coincidir con el core; versiones upstream de flare no verifican contra este artefacto.
- La memoria asignada a la piscina KV y la RAM libre del host varían entre reinicios si no se fija `--kv-cache-limit`.
- La licencia MIT cubre el artefacto publicado; conviene verificar la licencia del modelo base moonshotai/Kimi-K3.1-Pro antes de un uso comercial en producción, dato no disponible en este repositorio.
- NST3 fijo es una opción no medida en la tabla; solo NST6 adaptativo tiene datos públicos de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo borrador: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Código del runtime: https://github.com/ciprianveg/gb10-hyperflare (rama `k31-gb10-tp16`, tag `v5`)
- Publicador en X: https://x.com/ciprianveg
