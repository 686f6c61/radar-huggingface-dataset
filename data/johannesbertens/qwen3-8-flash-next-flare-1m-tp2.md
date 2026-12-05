# JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-TP2

## Resumen

Qwen3.8-Flash-Next FLARE 1M — TP2 es un paquete de ejecucion preparado por JohannesBertens para servir el modelo Qwen3.8-Flash-Next de NVIDIA (checkpoint `nvidia/Qwen3.8-Flash-Next-FP4-Local` en la revision `b9ce18a6`) sobre el runtime Flare/Hyperflare. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos originales junto con tablas rotatorias precalculadas que extienden la ventana de contexto nativa de 262.144 tokens hasta 1.048.576 tokens (1M) mediante interpolacion rope de tipo YaRN con factor 4, solo en frecuencia y sin ajuste de temperatura de atencion. La interpolacion queda embebida en el paquete en tiempo de preparacion, de modo que el checkpoint no se modifica y ningun kernel en tiempo de ejecucion sabe que se ha aplicado.

La variante TP2 esta pensada para dos GPU Blackwell de la misma arquitectura y ofrece un cache KV de 108,0 GiB (7.471.104 tokens KV, 811 slots de snapshot compartido) con hasta 32 peticiones concurrentes, frente a los 20,1 GiB y 8 peticiones de la variante TP1. El paquete ocupa 444,2 GB en el repositorio y requiere el motor Flare compilado desde `NVIDIA/hyperflare-inference` en el commit `6b586398` (2026-11-22) o posterior, con ABI de ejecucion 6 y contrato de modelo preparado 2.

Es relevante ahora porque permite servir contexto de 1M tokens en hardware de dos GPU consumer-profesional (RTX PRO 6000 Blackwell, SM120) sin Python ni descarga adicional del modelo, con decodificacion especulativa MTP activa (5 tokens de borrador). No obstante, el propio autor advierte de un problema conocido en esta revision (2026-11-23): los grafos de verificacion especulativa se reproducen en 39-49 ms por ronda frente a 7 ms de una ronda de anchura uno, lo que degrada la decodificacion a 136 tok/s en un solo stream y 460 tok/s con 16 peticiones concurrentes, aproximadamente la mitad del rendimiento esperado. Para produccion en TP2 recomienda el hermano TP2 A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-Flash-Next, pesos FP4) con atencion rope interpolada YaRN factor 4 en tablas rotatorias precalculadas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) por peticion; nativa 262.144 tokens, extendida 4x |
| Tipos de cuantizacion | NVFP4 (W4A16 en el hermano TP2 A16); pesos empaquetados en safetensors |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (other) |
| Formato de pesos | safetensors (paquete preparado para Flare; core.safetensors + publisher.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next en formato FP4 publicado por NVIDIA. El paquete no reentrena ni modifica el checkpoint: lo que hace es preparar los pesos para el runtime Flare con un plan de dispositivo compilado de 39,6 GiB por rango (unas 110 asignaciones por rango) y 112 grafos CUDA capturados. La extension de contexto se implementa mediante declaracion embebida de interpolacion rope estilo YaRN (factor 4, solo frecuencia, sin cambio de temperatura de atencion), cocida en las tablas rotatorias durante la preparacion. La decodificacion especulativa usa MTP con 5 tokens de borrador.

El empaquetado emplea la cadena de herramientas "compiler-owned-storage" del proyecto Hyperflare, que reduce el consumo de memoria del dispositivo en 2,7 GiB por rango (1,7 GiB en TP1) respecto al paquete ABI 5 anterior; ese ahorro se reasigna integramente a cache KV. Los pesos se sirven sin Python y sin descarga adicional del modelo; las dependencias de preparacion (FlashInfer, cabeceras liburing, CUDA toolkit) no son necesarias para servir. La reproduccion exige la misma arquitectura GPU sobre la que se preparo el paquete: GB202 (RTX PRO 6000 Blackwell, SM120). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Contexto extremo de 1M tokens por peticion, adecuado para documentos completos, repositorios de codigo o historiales de conversacion muy largos.
- Decodificacion especulativa MTP con 5 tokens de borrador (activa en el paquete, aunque degradada en esta revision por el problema de verificacion).
- Servicio concurrente: hasta 32 peticiones simultaneas en TP2 con 811 slots de snapshot compartido.
- Cache de prefijo en host de 256 GB, lo que permite reutilizar contexto entre peticiones.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no confirmadas en la informacion disponible para este paquete.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas sobre arquitectura, dependencias o cambios, reutilizando el cache de prefijo de 256 GB entre consultas.
- Procesamiento de expedientes legales o contractuales: un unico contexto puede albergar cientos de documentos y permitir preguntas cruzadas sin trocear el material, gracias a los 7,4 millones de tokens KV del paquete TP2.
- Atencion al cliente con historial largo: las 32 peticiones concurrentes y el cache de snapshots compartidos permiten mantener conversaciones multi-turno con historial extenso sin reenviar todo el contexto en cada turno.
- Analisis de imagenes documentales: al ser un pipeline image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto largo en la misma ventana.
- Investigacion sobre corpus cientifico: ingesta de articulos completos y preguntas de sintesis sobre ellos, aprovechando la ventana de 1M para mantener coherencia entre secciones.
- Despliegue on-premise de dos GPU: el paquete permite servir el modelo sin Python ni descarga adicional, lo que simplifica el aprovisionamiento en entornos con dos RTX PRO 6000 Blackwell.
- Evaluacion de decodificacion especulativa: util como banco de pruebas para medir el impacto de MTP y de la interpolacion YaRN en latencia y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de serving:

| Metrica | Este paquete (TP2) | Hermano TP2 A16 | Revision anterior (2026-10-29) |
|---|---|---|---|
| Decodificacion, 1 stream | 136 tok/s | 224 tok/s | 229 tok/s |
| Decodificacion, 16 concurrentes | 460 tok/s | ~1.056 tok/s | no disponible |
| Verificacion especulativa por ronda | 39-49 ms (anchura >1) / 7 ms (anchura 1) | no disponible | no disponible |
| Cache KV al cargar | 108,0 GiB · 7.471.104 tokens | misma que este checkpoint | 102,6 GiB · 7.086.080 tokens |
| Peticiones concurrentes maximas | 32 | 32 | 32 |
| Plan de dispositivo compilado | 39,6 GiB por rango | no disponible | no disponible |
| Grafos CUDA capturados | 112 | no disponible | no disponible |

## Requisitos de hardware

- GPU: 2 x RTX PRO 6000 Blackwell (GB202, SM120) de 96 GB; la reproduccion exige la misma arquitectura sobre la que se preparo el paquete.
- VRAM: plan de dispositivo de 39,6 GiB por rango mas cache KV de 108,0 GiB medido con presupuesto completo de GPU y sin `--memory-limit`; en total, aproximadamente 187 GiB entre ambas GPU.
- Memoria host: 256 GB de cache de prefijo; tablas de embedding en RAM de host.
- No cabe en GPU consumer de gama alta tipo RTX 4090: requiere dos aceleradores Blackwell de 96 GB.
- Despliegue: runtime Flare compilado desde `NVIDIA/hyperflare-inference` en el commit `6b586398` o posterior (`cargo build --release --manifest-path flare-cli/Cargo.toml`); imagen validada `ghcr.io/local-inference-lab/flare:release-6f2bd11-main-20261119` (digest `sha256:9988c705...`). En hosts SELinux, anadir `--security-opt label=disable` y montar el core y el perfil del publicador para que el UID 10001 pueda leerlos.
- Latencia y throughput: 136 tok/s en un stream y 460 tok/s con 16 peticiones concurrentes en esta revision; el hermano TP2 A16 alcanza 224 tok/s y ~1.056 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento serving | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (TP2) | no disponible | 1M | 136 tok/s (1 stream), 460 tok/s (16) | nvidia-open-model-agreement | Hugging Face, 444,2 GB, 184 descargas |
| Qwen3.8-Flash-Next FLARE 1M TP2 A16 | mismo checkpoint | 1M | 224 tok/s (1 stream), ~1.056 tok/s (16) | nvidia-open-model-agreement | Hugging Face (hermano del autor) |
| Qwen3.8-Flash-Next FLARE 1M TP1 | mismo checkpoint | 1M | no disponible | nvidia-open-model-agreement | Hugging Face, 1 GPU, 8 concurrentes, 20,1 GiB KV |
| Qwen3.8-Flash-Next-FP4-Local (NVIDIA) | no disponible | 262.144 nativo | no disponible | nvidia-open-model-agreement | Hugging Face (checkpoint base) |

## Limitaciones y advertencias

- Problema conocido en esta revision (2026-11-23): la verificacion especulativa degrada la decodificacion a la mitad del rendimiento esperado; ningun flag del runtime lo corrige (`--scheduler-policy throughput` probado, `--autotune-effort audit` sin efecto). Para TP2 en produccion, usar el hermano TP2 A16.
- Requiere Flare con ABI 6 / contrato de modelo preparado 2; motores anteriores rechazan el paquete en `Prepare model` con "unsupported execution contract version".
- Solo reproducible en GB202 (RTX PRO 6000 Blackwell, SM120); no funciona en otras arquitecturas GPU.
- La extension de contexto a 1M se logra por interpolacion YaRN de frecuencia sin ajuste de temperatura de atencion; la calidad en el extremo de 1M no esta documentada con benchmarks.
- Licencia nvidia-open-model-agreement: revisar condiciones antes de uso comercial.
- Idiomas soportados no disponibles; riesgo de sesgos y alucinaciones no documentado para este paquete.
- Consumo de memoria muy elevado: 108 GiB de KV mas 39,6 GiB por rango, lo que limita el despliegue a hardware de gama profesional.
- El repositorio ocupa 444,2 GB, lo que complica el almacenamiento y la distribucion.

## Enlaces

- [Paquete en Hugging Face (TP2)](https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-TP2)
- [Hermano TP1](https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M)
- [Hermano TP2 A16](https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-TP2-A16)
- [Checkpoint base NVIDIA](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local)
- [Runtime Hyperflare](https://github.com/NVIDIA/hyperflare-inference)
- [Rama de derivacion del autor](https://github.com/JohannesBertens/flare-local-inference) (rama `tp2-derived`)
