# jcgamingonlinux/Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF es una cuantizacion GGUF de tipo IQ3_K de un modelo Qwen3.8-Flash-Next de 125B parametros con arquitectura MoE (48 capas), en su variante "uncensored" obtenida mediante abliteration. El repositorio lo publica el usuario jcgamingonlinux y deriva del GGUF no censurado de orcarouter, que a su vez parte del modelo base Qwen3.8-Flash-Next. Su proposito no es solo reducir el peso, sino hacer que el modelo funcione en el motor Avalon (freriadoc/Avalon), un fork de llama.cpp orientado a inferencia MoE con cache de expertos empaquetada.

La relevancia tecnica esta en el proceso de conversion: los GGUF generados con ik_llama.cpp no son compatibles con Avalon porque este no decodifica tipos de tensor exclusivos de ik y necesita su propio layout de expertos empaquetados. El autor re-cuantiza con una receta que solo emplea tipos compartidos por ambos forks (IQ3_K, IQ4_NL, Q8_0, BF16, Q5_1), remapea los type-ids del header GGUF (138 a 43) y empaqueta los expertos con los scripts de Avalon. El resultado ocupa unos 101 GB repartidos en 5 shards y permite ejecutar un MoE de 125B en una GPU consumer como la RX 7900 XT de 20 GB con decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas), con proyecciones indexer por capa |
| Parametros totales | 113.406.485.376 (~125B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (segun el ejemplo de lanzamiento con `-c 262144`) |
| Tipos de cuantizacion | IQ3_K (96 expertos ffn gate/up), IQ4_NL (48 ffn_down_exp), Q8_0 (666 tensores: shared experts y remanente global), BF16 (24 proyecciones indexer), Q5_1 (token embedding por capa) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, 5 shards, layout de expertos empaquetado (`blk.N.ffn_exps_packed`) |

## Arquitectura y entrenamiento

Se trata de un modelo Mixture of Experts de 48 capas y 125B parametros, con expertos compartidos (shared experts) y proyecciones indexer por capa, lo que apunta a un esquema de enrutamiento tipo DeepSeek o Qwen-MoE moderno. La cuantizacion usa un reparto heterogeneo: los expertos ffn gate/up van en IQ3_K, los ffn_down_exp en IQ4_NL (porque `ne0=640` no cumple la alineacion de 256 que exige IQ3_K), los shared experts y el remanente global en Q8_0, las proyecciones indexer en BF16 y los embeddings por capa en Q5_1. La matriz de importancia se estimo en tiempo de cuantizacion con `--estimate-imatrix`, sin dataset externo.

No hay informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion destacable es el pipeline de conversion: re-cuantizacion con ik_llama.cpp (`--allow-requantize --estimate-imatrix --keep-split`), verificacion con `--dry-run` exigiendo `fallbacks = 0` y el histograma esperado (96 iq3_k / 48 iq4_nl / 1 q5_1 / 24 bf16), remapeo de type-ids 138 a 43 en `tensor_info`, y empaquetado con `pack-experts.py` y `check-packed-experts.py` (gate de exito: `0 mismatches`). El coste de conversion fue de 2 h 30 min en CPU de 16 hilos con pico de ~28 GB de RAM. Ademas, el modelo es compatible con un draft MTP compartido que anade ~+27% de velocidad de decode.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`, `conversational`).
- Razonamiento y codigo: no hay datos especificos en la informacion disponible, pero al derivar de Qwen3.8-Flash-Next se espera el perfil habitual de la familia, sin confirmacion en esta ficha.
- Modo "uncensored": el modelo base ha sido sometido a abliteration, por lo que reduce los rechazos en contenido sensible.
- Decodificacion especulativa mediante draft MTP compartido (`--spec-type ngram-simple,draft-mtp`) con tasa de aceptacion ~30/47.
- Contexto largo: hasta 262.144 tokens configurados en el ejemplo de lanzamiento.
- Soporte de chat template externo (`chat_template.jinja` proporcionado por freriadoc).
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU consumer: con cuantizacion IQ3_K/IQ4_NL y el motor Avalon, el modelo cabe en una RX 7900 XT de 20 GB apoyandose en el arena de expertos en RAM (margen de 6 GiB en una maquina de 30 GB). Es el caso principal del repo.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o codebases completos en una sola pasada sin troceado.
- Generacion de texto sin filtros editoriales: para investigacion sobre sesgos, red teaming o generacion creativa donde los rechazos del modelo alineado resultan limitantes.
- Despliegue en servidor con llama-server: el ejemplo usa `--jinja --parallel 1`, apto para servir una API compatible con OpenAI en un entorno de un solo usuario o baja concurrencia.
- Aceleracion con decodificacion especulativa: el draft MTP compartido anade ~+27% de decode (37,9 t/s frente a 29,8 t/s sin speculative), util en aplicaciones interactivas de chat.
- Reproduccion de la receta de conversion: el README documenta el pipeline completo para aplicar la misma receta a otras cuantizaciones ik del mismo modelo, util para quien necesite portar GGUF entre forks de llama.cpp.
- Evaluacion comparativa de motores: permite A/B entre Avalon y el quant incumbente de freriadoc (IQ3_KS) en condiciones equivalentes, segun el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de inferencia en una RX 7900 XT de 20 GB (ROCm 10.1, 30 GB de RAM, 238 W):

| Metrica | Valor |
|---|---|
| Tiempo de carga (5 shards empaquetados) | ~25 s (frente a ~80 s del quant original de 33 shards) |
| Decode con draft MTP | ~37,9 t/s en caliente (aceptacion ~30/47) |
| Decode sin speculative | ~29,8 t/s |
| Prefill | en par con el IQ3_KS de freriadoc en A/B |
| Coste de conversion | 2 h 30 min CPU (16 hilos), pico ~28 GB RAM |

No probado por el autor en CUDA ni en multi-GPU.

## Requisitos de hardware

- VRAM: el repo pesa ~101 GB en 5 shards; con cuantizacion IQ3_K/IQ4_NL y arena de expertos en RAM, el autor lo ejecuta en una GPU de 20 GB (RX 7900 XT) con 30 GB de RAM del sistema.
- GPU recomendadas: RX 7900 XT (20 GB, probada), GPUs AMD RDNA3/RDNA4 con HIP, o NVIDIA con CUDA (no probado por el autor). Para carga completa sin offload de expertos harian falta ~100 GB de VRAM (A100 80 GB en multi-GPU, H100 80 GB en multi-GPU).
- Consumer GPU: si, en GPUs de 20 GB o mas con suficiente RAM del sistema para el arena de expertos (`GGML_CUDA_MOE_ARENA_MARGIN_MB=6144` en una maquina de 30 GB).
- Opciones de despliegue: llama-server de Avalon (unico motor soportado por el layout empaquetado); no es compatible con ik_llama.cpp sin des-empaquetar, ni con llama.cpp estandar sin conversion.
- Latencia y throughput: ~37,9 t/s de decode con MTP y ~29,8 t/s sin el, en RX 7900 XT; prefill en par con el IQ3_KS incumbente.
- Nota de configuracion: no anadir flags extra (`--fit`, `--mmap`, `--experts-cache*`) mas alla de los del README de Avalon; el autor reporta cuelgues en carga con ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcgamingonlinux/Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF | ~125B MoE | 262.144 | IQ3_K/IQ4_NL/Q8_0/BF16/Q5_1, packed | Apache-2.0 | Hugging Face, 5 shards, ~101 GB |
| freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF | ~125B MoE | no disponible | IQ3_KS (33 shards) | MIT (scripts y draft) | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF | ~125B MoE | no disponible | ik_llama.cpp (no compatible con Avalon) | Apache-2.0 | Hugging Face |
| Qwen3.8-Flash-Next (base) | ~125B MoE | no disponible | safetensors / GGUF | Apache-2.0 | Hugging Face |

El quant de jcgamingonlinux se distingue por el layout empaquetado (carga en ~25 s frente a ~80 s del quant de 33 shards) y por incorporar el draft MTP compartido, que el original no aprovecha (aceptacion 0 con el draft nextn de orca). El quant de orcarouter, aunque es la fuente, no arranca en Avalon por los tipos de tensor exclusivos de ik.

## Limitaciones y advertencias

- Modelo "uncensored" via abliteration: reduce los rechazos en contenido sensible, lo que implica mayor riesgo de generar contenido inapropiado, sesgado o danino. El autor declina toda responsabilidad por el uso.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; al ser una cuantizacion agresiva (IQ3_K en la mayoria de expertos) la degradacion frente al modelo en BF16 no esta medida.
- Compatibilidad restringida: solo funciona en Avalon; no es portable a llama.cpp estandar ni a ik_llama.cpp sin conversion inversa.
- Requiere descargar archivos adicionales fuera del repo (draft MTP y `chat_template.jinja` de freriadoc) para el uso documentado.
- El draft nextn original de orca no es compatible (aceptacion 0); hay que usar el draft MTP compartido.
- No probado en CUDA ni en multi-GPU; el rendimiento reportado es de un unico sistema AMD.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado en esta ficha.
- Licencia Apache-2.0 en el repo, pero los scripts de Avalon y el draft MTP son MIT y el modelo base tiene su propia licencia; revisar la cadena de licencias antes de uso comercial.
- El nombre de los shards esta duplicado (`...-00001-of-00005-00001-of-00005.gguf`); hay que mantener los 5 archivos en una misma carpeta y cargar el shard 1.

## Enlaces

- Hugging Face: https://huggingface.co/jcgamingonlinux/Qwen3.8-Flash-Next-Uncensored-IK3K-Avalon-GGUF
- Modelo base (GGUF no censurado): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF
- Quant de referencia en Avalon (draft MTP y chat template): https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Motor Avalon: https://github.com/freriadoc/Avalon
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
