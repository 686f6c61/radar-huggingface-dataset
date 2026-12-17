# JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE

## Resumen

Qwen4-35B-A3B WARMIND DUO FLARE es un paquete de inferencia empaquetado por JMNI-Labs en torno al modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos. El repositorio no contiene un modelo entrenado desde cero, sino una distribucion cuantizada en NVFP4 con dos ramas de despliegue (`gb202-tp1` para NVIDIA RTX 5090 y `gb10-tp1` para NVIDIA DGX Spark) que incluyen el drafter especulativo DFlash2 de 7 borradores y un sidecar opcional de steering por activaciones.

Su relevancia practica es de ingenieria de despliegue: permite ejecutar un contexto de 1.048.576 tokens directamente en los 32 GiB de VRAM de una RTX 5090 mediante KV cache NVFP4 de 4/6 bits, compresion sin perdida en CPU y PLE (parameter lookup embedding) alojado en RAM. Segun los datos del autor, la rama `gb202-tp1` carga 21,94 GiB (20,7 GiB de pesos en GPU y 10,7 GiB de PLE en RAM) y sostiene 1.376.256 tokens de KV en VRAM.

El modelo esta pensado para ser consumido con el runtime Flare (`NVIDIA/hyperflare-inference`), version >= v0.7.0, y no con los runtimes habituales de la comunidad. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE); atencion hibrida con GDN/QSA segun la model card |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) en VRAM en `gb202-tp1`; 1M configurado en `gb10-tp1` |
| Tipos de cuantizacion | NVFP4 (W4A4 LiL QAD), W4A16 CSF inline MoE decode, MXFP8, FP8 PLE, NVFP4 KV cache 4/6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Flare (ramas `gb202-tp1` y `gb10-tp1`); tamano del repo 97,6 GB |
| Modalidad | image-text-to-text (pipeline tag) |
| Drafter especulativo | DFlash2, 7 borradores causales (`RadixArk/Qwen4-35B-A3B-Dflash2`) |
| Memoria cargada | 21,94 GiB en `gb202-tp1`; 26,64 GiB en `gb10-tp1` |
| KV cache viva | 1.376.256 tokens en `gb202-tp1` (95 slots compartidos, 83.409 slots de prefijo en RAM); 7.868.416 tokens en `gb10-tp1` (1.087 slots compartidos) |
| Configuracion | `C=8`, 4 imagenes, prefill 4K en `gb202-tp1`; `C=16`, 4 imagenes, prefill 4K en `gb10-tp1` |
| Entorno de ejecucion | Flare >= v0.7.0 (`NVIDIA/hyperflare-inference`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B de parametros totales y 3B activos por token. La model card del paquete menciona componentes GDN/QSA en cuantizacion MXFP8 y una tabla de embeddings (PLE, parameter lookup embedding) que en la rama `gb202-tp1` se cuantiza en NVFP4 con QAD y se aloja en RAM, mientras que en `gb10-tp1` se sirve en FP8. El `lm_head` nativo en MXFP8 se comparte con el drafter DFlash2 de 7 borradores, lo que permite decodificacion especulativa sin duplicar cabezales.

La cuantizacion es el eje tecnico del paquete: pesos en NVFP4 con escalas CSF y QAD (quantization-aware distillation) para W4A4, un modo W4A16 con escalas CSF en linea para el decode de los expertos MoE en la rama de DGX Spark (`--force-moe-decode-a16`), y KV cache en NVFP4 con 4 y 6 bits. El autor reporta 5.100 kernels y 8,3 segundos de arranque en la rama `gb202-tp1`.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base recibio RLHF, DPO o algun otro ajuste de preferencias. Tampoco se detallan los datos de entrenamiento del sidecar de steering.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con configuracion para 4 imagenes por peticion.
- Decodificacion especulativa mediante DFlash2 de 7 borradores, orientada a reducir latencia en generacion larga.
- Steering por activaciones opcional por peticion mediante el parametro `steering_scale` en `[0.0, 1.0]`, con valor por defecto `0.0` (comportamiento stock).
- Exposicion de API compatible con OpenAI (`/v1/chat/completions`) y proxy adicional `scale_proxy.py` con soporte de JSON y streaming SSE para clientes que no pueden enviar `core_parameters`.
- Endpoint alias dedicado `Qwen4-35B-CORTEX` a traves de `scale_proxy.py` para fijar `steering_scale=1.0` sin afectar al servidor stock.
- Soporte de prefijo en cache con slots compartidos y almacenamiento de prefijos en RAM (40G configurable con `--prefix-cache-memory`).
- Compresion de KV sin perdida en CPU (`--lossless-kv-compression cpu`).
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Atencion al cliente con historial muy largo: el modelo sostiene 1M tokens de contexto en una RTX 5090, lo que permite arrastrar conversaciones completas y documentacion de producto sin truncar; el prefijo en cache en RAM acelera peticiones repetidas sobre el mismo contexto.
- Analisis de documentos extensos con imagenes: al ser `image-text-to-text` con soporte de 4 imagenes por peticion, encaja en revision de informes con graficos, capturas de pantalla o tablas escaneadas junto a texto largo.
- Asistente local en estacion de trabajo con RTX 5090: la rama `gb202-tp1` carga en 21,94 GiB y deja margen en los 32 GiB de la GPU, por lo que se puede desplegar en una unica tarjeta consumer de gama alta sin servidor adicional.
- Despliegue en DGX Spark para prototipado de agentes: la rama `gb10-tp1` con 26,64 GiB y 7,87M tokens de KV viva permite sesiones concurrentes largas en un equipo de escritorio con 121 GiB de memoria unificada.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve como banco de pruebas reproducible para comparar NVFP4 W4A4, W4A16 CSF y MXFP8 en un mismo modelo MoE con drafter especulativo.
- Servicio con dos perfiles de comportamiento: `scale_proxy.py` expone en `:8001` un alias `Qwen4-35B-CORTEX` con steering activo mientras `:8000` mantiene el comportamiento stock, util para comparar A/B el efecto del sidecar sin reiniciar el servidor.
- Inferencia de baja latencia en generacion larga: la combinacion de drafter DFlash2 de 7 borradores con KV cache NVFP4 reduce el coste por token en contextos de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento que aparecen en la model card son de ingenieria de despliegue, no de calidad: 21,94 GiB cargados en `gb202-tp1`, 20,7 GiB de pesos en GPU, 10,7 GiB de PLE en RAM, 5.100 kernels y 8,3 s de arranque. No se reportan cifras de throughput (tokens/s) ni de latencia por peticion.

## Requisitos de hardware

- VRAM en `gb202-tp1`: 20,7 GiB de pesos en GPU mas KV cache; el autor indica que el contexto completo de 1.048.576 tokens cabe en 32 GiB de VRAM con 1.376.256 tokens de KV viva.
- VRAM en `gb10-tp1`: 22,9 GiB de asignacion en GPU mas 19,1 GiB de PLE, sobre 121 GiB de memoria unificada.
- GPU soportadas: NVIDIA RTX 5090 (SM120, 32 GiB) para `gb202-tp1` y NVIDIA DGX Spark (SM121, 121 GiB) para `gb10-tp1`. No se documenta soporte para A100, H100 ni otras tarjetas.
- Cabe en GPU consumer: si, en RTX 5090, con la salvedad de que el PLE se aloja en RAM (10,7 GiB) y se recomienda `--embedding-table-storage ram`.
- Opciones de despliegue: exclusivamente el runtime Flare (`NVIDIA/hyperflare-inference`, compilado con `cargo build --release --manifest-path flare-cli/Cargo.toml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Version minima del runtime: Flare >= v0.7.0 para `gb202-tp1`; para `gb10-tp1` se requiere `main` o >= v0.7.0, ya que `flare <= 0.6.1` falla con el error "engram table has no encoding".
- Almacenamiento: el repositorio ocupa 97,6 GB, por lo que conviene descargar solo la rama necesaria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B WARMIND DUO FLARE (este) | 35B totales / 3B activos | 1M | NVFP4, MXFP8, FP8 PLE | Apache 2.0 | Flare >= v0.7.0 |
| JMNI-Labs/Qwen4-35B-A3B-FLARE | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Flare >= v0.7.0 |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | pesos originales | no disponible | ecosistema estandar |

La diferencia principal frente a `Qwen4-35B-A3B-FLARE` es la inclusion del sidecar de steering WARMIND y del drafter DFlash2 de 7 borradores. Frente al checkpoint base, este paquete sacrifica portabilidad de runtime a cambio de un despliegue optimizado para dos SKUs concretas de NVIDIA.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el paquete no es utilizable con vLLM, llama.cpp, Ollama ni TGI; requiere Flare >= v0.7.0 compilado desde `NVIDIA/hyperflare-inference`.
- El sidecar de steering es experimental y de la comunidad: el propio autor advierte de que puede reducir los rechazos de seguridad estandar y alterar el estilo de respuesta respecto al checkpoint base. Debe mantenerse `steering_scale` en `0.0` para comportamiento stock.
- El sidecar se aplica sobre los residual streams durante la inferencia; su integridad se referencia con un SHA-256 concreto, lo que implica verificacion manual si se quiere reproducibilidad.
- Idiomas soportados no documentados en la informacion disponible; no se puede asumir cobertura multilingue sin verificar el modelo base.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K u otros) para este paquete, por lo que no se puede cuantificar la perdida por cuantizacion NVFP4 frente al checkpoint original.
- Hardware muy restringido: solo se documentan RTX 5090 (SM120) y DGX Spark (SM121). No hay garantia de funcionamiento en A100, H100 ni generaciones anteriores.
- El PLE en `gb202-tp1` reside en RAM (10,7 GiB), por lo que el rendimiento depende de la velocidad de memoria del host y de la opcion `--embedding-table-storage`.
- Tamano del repositorio de 97,6 GB: la descarga completa es costosa y conviene aislar la rama `gb202-tp1` o `gb10-tp1`.
- El modelo es un empaquetado de terceros sobre Qwen4-35B-A3B; la licencia Apache 2.0 se declara en el paquete, pero conviene verificar las condiciones del checkpoint base antes de uso comercial.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE
- Rama `gb202-tp1`: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE/tree/gb202-tp1
- Rama `gb10-tp1`: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE/tree/gb10-tp1
- Variante sin sidecar: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base (local-inference-lab): https://huggingface.co/local-inference-lab/Qwen4-35B-A3B
- Checkpoint intermedio NVFP4-Hybrid: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Proxy de steering: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE/blob/gb202-tp1/scale_proxy.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
