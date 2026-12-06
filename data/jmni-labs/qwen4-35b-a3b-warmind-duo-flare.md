# JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE

## Resumen

Qwen4-35B-A3B WARMIND DUO es un paquete de inferencia firmado y empaquetado por JMNI-Labs para NVIDIA DGX Spark (plataforma GB10, arquitectura SM121), construido sobre el modelo base Qwen/Qwen4-35B-A3B (Apache-2.0). No se trata de un modelo entrenado desde cero, sino de una composicion de artefactos: una cuantizacion NVFP4-Hybrid del checkpoint original, un cabezal borrador especulativo DFlash2 de 7 tokens (RadixArk), un sidecar opcional de steering por activaciones (WARMIND, de jcartu) y un runtime propietario de NVIDIA denominado Flare/HyperFlare.

El modelo resuelve el problema de desplegar un MoE de 35B parametros totales y 3B activos en un unico nodo DGX Spark con 121 GiB de memoria unificada, manteniendo un KV cache vivo de hasta 7.868.416 tokens y una ventana de contexto de 1M. La combinacion de decodificacion especulativa de 7 borradores, cuantizacion W4A16 en decode y W4A4 en prefill permite alcanzar cotas de throughput de hasta 402-412 tok/s con concurrencia 16, segun las mediciones del autor.

Es relevante ahora porque ejemplifica una tendencia: paquetes de inferencia "llave en mano" con kernels especificos de hardware, firmas criptograficas y sidecars de comportamiento opcionales. El tag `image-text-to-text` indica que el modelo base acepta entradas multimodales, aunque la model card no detalla el pipeline de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) con cuantizacion hibrida NVFP4, cabezal DFlash2 y sidecar de steering |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | 1M tokens (segun config del paquete); KV cache vivo de 7.868.416 tokens |
| Tipos de cuantizacion | NVFP4-Hybrid; W4A16 CSF inline MoE decode; W4A4 CSF prefill; MXFP8 GDN/QSA; FP8 PLE; NVFP4 en cabezal borrador |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado en la model card; el paquete se distribuye como repositorio de 44,1 GB con rama `gb10-tp1` y se consume via runtime Flare |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 35B parametros totales y 3B activos, heredada del checkpoint Qwen/Qwen4-35B-A3B. Sobre esa base, JMNI-Labs aplica una cuantizacion NVFP4-Hybrid que combina: decodificacion MoE en W4A16 con CSF inline (`--force-moe-decode-a16`), prefill en W4A4 CSF, capas GDN/QSA y cabezal LM del target en MXFP8, y una tabla de embeddings PLE en FP8 (FP8_E4M3_GLOBAL = 4). El cabezal borrador DFlash2 se cuantiza a NVFP4. El resultado ocupa 26,64 GiB cargados (22,9 GiB de asignacion GPU + 19,1 GiB de PLE).

La innovacion principal es la decodificacion especulativa con 7 borradores causales DFlash2, que acelera la generacion al proponer tokens que el modelo target verifica en paralelo. A esto se suma un sidecar opcional de steering por activaciones (WARMIND) que aplica vectores de direccion sobre los residual streams durante la inferencia, controlable por peticion mediante el parametro `steering_scale` en `[0.0, 1.0]` (por defecto 0.0, modo stock bit-exacto). No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), aunque el detalle del pipeline de vision no se documenta en la model card.
- Decodificacion especulativa de 7 borradores DFlash2 para acelerar la generacion.
- Steering de comportamiento opcional por peticion (`steering_scale`), orientado a reducir rechazos innecesarios y modular el estilo de respuesta.
- Servicio compatible con la API `/v1/chat/completions` del runtime Flare.
- Contexto de hasta 1M tokens con KV cache vivo de 7,87M tokens y 1.087 slots de snapshot compartido.
- Soporte de concurrencia hasta C=16 en el hardware de referencia.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en un unico nodo DGX Spark: el paquete esta optimizado para GB10/SM121 y permite servir un MoE de 35B con 26,64 GiB de memoria cargada, sin necesidad de cluster multi-GPU.
- Procesamiento de documentos largos: con 1M de contexto y 7,87M de tokens de KV cache vivo, es adecuado para analisis de corpus extensos, auditoria de contratos o resumen de repositorios completos en una sola pasada.
- Asistencia conversacional de alta concurrencia: con C=16 y ~402-412 tok/s medidos, puede atender varias sesiones simultaneas en un solo nodo para prototipos de atencion al cliente.
- Generacion de codigo interactiva: el autor reporta un "coding peak" de 137,3 tok/s de mediana y 140,3 de maximo, util para asistentes de IDE o pipelines de CI/CD que requieran baja latencia.
- Prefill de prompts largos: con 4.874 tok/s a 128k de contexto (26,36 s), encaja en tareas de retrieval-augmented generation sobre ventanas muy grandes.
- Experimentacion con steering de comportamiento: investigadores pueden comparar respuestas en modo stock (`steering_scale: 0.0`) frente a modo steerado (`steering_scale: 1.0`) en la misma instancia de servidor.
- Evaluacion de decodificacion especulativa: util como banco de pruebas para medir el impacto de DFlash2 de 7 borradores frente a decodificacion autoregresiva clasica.

## Benchmarks y rendimiento

Mediciones del autor en DGX Spark (`gb10-tp1`), con 26,64 GiB cargados, 7.868.416 tokens de KV cache vivo y 1.087 slots de snapshot compartido. Throughput en tok/s:

| Contexto \ Concurrencia | C=1 | C=2 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|---:|
| 0 | 77,3 | 131,5 | 195,3 | 275,0 | 402,0 |
| 8k | 68,7 | 138,5 | 189,3 | 279,3 | 412,3 |
| 32k | 72,1 | 115,3 | 184,8 | 273,4 | 408,0 |

Prefill medido: 8k = 4.717 tok/s (1,74 s); 32k = 5.067 tok/s (6,37 s); 128k = 4.874 tok/s (26,36 s). Coding peak (5/5, 0 CJK): 137,3 de mediana, 140,3 de maximo, 134,4 de media. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: NVIDIA DGX Spark (GB10, SM121, 121 GiB de memoria unificada).
- Memoria cargada: 26,64 GiB (22,9 GiB de asignacion GPU + 19,1 GiB de PLE). El repositorio completo ocupa 44,1 GB.
- Opcion `--embedding-table-storage ram` para fijar el PLE en RAM unificada; por defecto `disk` conserva los 7,87M de tokens de KV cache vivo.
- GPU recomendadas: DGX Spark (unica plataforma validada por el autor). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: exclusivamente mediante el runtime Flare de NVIDIA/HyperFlare, compilado desde `main` de `NVIDIA/hyperflare-inference` (las versiones `<= 0.6.1` fallan con `Error: engram table has no encoding`).
- Throughput estimado: 402-412 tok/s con C=16; 77,3 tok/s con C=1 a contexto 0; prefill de 4.717-5.067 tok/s en ventanas de 8k-32k.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base Qwen4-35B-A3B ni de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B WARMIND DUO FLARE (este) | 35B totales / 3B activos | 1M | Apache-2.0 | Paquete Flare para DGX Spark |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| JMNI-Labs/Qwen4-35B-A3B-FLARE (sin sidecar) | 35B totales / 3B activos | 1M | Apache-2.0 | Paquete Flare para DGX Spark |

## Limitaciones y advertencias

- El sidecar WARMIND es experimental y, segun el propio autor, puede reducir los rechazos de seguridad estandar y alterar el estilo de respuesta respecto al checkpoint base. Mantener `steering_scale` en 0.0 para comportamiento stock.
- Requiere compilar el runtime Flare desde `main`; las versiones publicadas hasta 0.6.1 fallan al cargar la tabla de embeddings PLE.
- Solo esta validado en DGX Spark (GB10/SM121). No hay garantias de funcionamiento en otras GPU.
- El paquete no incluye pesos en formatos estandar como safetensors o GGUF accesibles; depende del runtime Flare para su consumo.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El steering por peticion introduce no determinismo de comportamiento entre llamadas con distinto `steering_scale`.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de artefactos (cuantizacion, drafter, sidecar) debe verificarse individualmente antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4-Hybrid: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Variante sin sidecar: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Recetas HyperFlare: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
