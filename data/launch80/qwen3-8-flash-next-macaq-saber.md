# Launch80/Qwen3.8-Flash-Next-MACaQ-SABER

## Resumen

Qwen3.8-Flash-Next MACaQ (Saber served pack) es un empaquetado cuantizado del modelo multimodal Qwen3.8-Flash-Next de Qwen, preparado por el usuario Launch80 para el motor de inferencia Saber, un engine nativo de ROCm orientado a GPUs AMD RDNA4 (arquitectura gfx1201). El modelo base es un Mixture of Experts (MoE) con 512 expertos enrutados por capa, capacidades de vision (pipeline image-text-to-text) y una ventana de contexto de 262.144 tokens.

La particularidad del pack es su formato de cuantizacion propietario MACaQ int4 (W4A8) aplicado a los expertos enrutados y compartidos, disenado especificamente para el motor Saber. Segun el autor, la divergencia KL frente al modelo en bf16 es la mitad que la de los expertos MXFP4 de AMD Quark, y la decodificacion es aproximadamente un 9 % mas rapida. No se trata de un checkpoint safetensors ni GGUF: solo carga en Saber y no funciona en transformers, vLLM ni llama.cpp.

Su relevancia radica en que demuestra una via de despliegue de un MoE multimodal de gran escala sobre hardware AMD de consumo profesional (dos Radeon AI PRO R9700 de 32 GB), con decodificacion especulativa MTP, hasta 8 peticiones concurrentes y una API compatible con OpenAI, algo poco habitual en el ecosistema ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision; 48 capas, 512 expertos enrutados por capa, mas expertos compartidos |
| Parametros totales | No disponible (el modelo base no declara el total en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MACaQ int4 (W4A8) en expertos enrutados y compartidos; el checkpoint base de referencia usa MXFP4 (AMD Quark); el pack tambien menciona int8 y fp8 en sus etiquetas |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | Formato propietario del motor Saber (no safetensors ni GGUF); requiere el checkpoint base amd/Qwen3.8-Flash-Next-Quark-MXFP4 para embeddings, normas, router, atencion y la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE multimodal con 48 capas y 512 expertos enrutados por capa, complementados por expertos compartidos. Incluye una tabla de embeddings por capa (PLE, per-layer-embedding) de 102 GB que el pack lee directamente de los shards del checkpoint base en los offsets de byte que registra `manifest.json`, con sha256 de cabecera por shard. La parte multimodal (entrada de imagen junto con texto) se expone mediante el pipeline `image-text-to-text`.

El pack aplica cuantizacion MACaQ int4 a los expertos: codigos int4 por fila de salida, una escala f32 por fila, una escala `t` por canal de entrada aplicada antes de una transformacion de Walsh-Hadamard de 32 columnas. El layout esta preparado para paralelismo tensorial en dos GPUs (TP=2), con directorios `rank0/` y `rank1/` que contienen cada uno la mitad de cada experto. El motor Saber anade decodificacion especulativa MTP (multi-token prediction). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (las etiquetas think aparecen en `message.reasoning`; se puede desactivar con `enable_thinking: false` o `--fn-thinking off`).
- Entrada multimodal de imagen y texto mediante partes `image_url` en el formato de la API de OpenAI.
- Contexto largo de hasta 262.144 tokens, con una losa de KV cache de aproximadamente 35 GiB fijada en RAM de host.
- Servidor con API compatible con OpenAI: `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Hasta 8 peticiones concurrentes en dos Radeon AI PRO R9700.
- Decodificacion especulativa MTP integrada en el motor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal de documentacion tecnica: el modelo acepta imagenes (capturas de pantalla, diagramas, tablas escaneadas) junto con texto y responde con razonamiento explicito, util para soporte interno donde hay que interpretar figuras y texto en una misma consulta.
- Analisis de repositorios y ficheros extensos: con 262.144 tokens de contexto se pueden pasar arboles de proyecto completos, logs largos o varios documentos normativos en una sola peticion sin troceado manual.
- Atencion al cliente automatizada multi-turno: la API compatible con OpenAI permite integrarlo en backends existentes y mantener conversaciones largas con historial extenso, con hasta 8 peticiones concurrentes por par de GPUs.
- Procesamiento por lotes de informes con imagenes: pipelines internos que extraen texto de capturas o graficos y generan resumenes estructurados, aprovechando la entrada image-text-to-text.
- Evaluacion de modelos cuantizados en hardware AMD: el pack sirve como banco de pruebas para medir divergencia KL y velocidad de decodificacion de MACaQ int4 frente a MXFP4 en RDNA4, con el motor Saber como referencia.
- Despliegue on-premise con requisitos de soberania de datos: al ejecutarse en dos GPUs AMD locales con ROCm y contenedor podman/docker, encaja en entornos donde no se permite enviar datos a APIs externas.
- Prototipado de agentes con razonamiento visible: el campo `message.reasoning` separa el razonamiento de la respuesta final, lo que facilita auditar decisiones en flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos metricas relativas frente a los expertos MXFP4 de AMD Quark: la divergencia KL respecto al modelo bf16 es aproximadamente la mitad, y la decodificacion es cerca de un 9 % mas rapida. No se indican valores absolutos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- GPUs: 2x AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB cada una), TP=2. No se soportan otras GPUs.
- Sistema operativo: Linux con driver de kernel ROCm (`/dev/kfd`, `/dev/dri`) y podman o docker; toda la compilacion y el trabajo en GPU se ejecuta dentro del contenedor del motor.
- RAM de host: 64 GB; el tier de expertos en RAM mas la losa de KV de 262k tokens fijan unos 35 GiB.
- Disco: 210,6 GB en un NVMe rapido, correspondientes al pack (71,1 GB) mas 83 de los 131 shards del checkpoint base de AMD (139,5 GB). El checkpoint base completo ocupa 182,3 GB y la descarga omite 48 shards que nunca se abren (42,8 GB menos).
- Cabe en GPU de consumo: no en el sentido habitual; requiere dos GPUs profesionales Radeon AI PRO R9700. No hay soporte para RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente el motor Saber (`tools/fetch_packs.sh flashnext-macaq` y `tools/serve_flashnext.sh`). No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el arranque del servidor tarda entre 1 y 3 minutos tras compilar el motor, y la decodificacion es un 9 % mas rapida que con expertos MXFP4 segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next MACaQ (este pack) | MoE 512 expertos, total no disponible | 262.144 | MACaQ int4, solo Saber | qwen-community-license-1.0 | Hugging Face, 0 descargas |
| amd/Qwen3.8-Flash-Next-Quark-MXFP4 | Mismo modelo base | 262.144 | MXFP4, checkpoint base de referencia | qwen-community-license-1.0 | Requerido como dependencia de este pack |
| Qwen/Qwen3.8-Flash-Next | Mismo modelo base | 262.144 | Pesos originales del modelo base | qwen-community-license-1.0 | Referenciado como `base_model` |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las dos metricas relativas citadas (mitad de divergencia KL y 9 % mas de velocidad de decodificacion frente a MXFP4). No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Portabilidad nula: el pack solo carga en el motor Saber; no funciona en transformers, vLLM ni llama.cpp, y sin las GPUs o el motor solo se pueden inspeccionar ficheros, no ejecutar inferencia.
- Dependencia obligatoria del checkpoint base amd/Qwen3.8-Flash-Next-Quark-MXFP4 en la revision `b2091c38`; el pack lee de sus shards embeddings, normas, router, atencion y la tabla PLE de 102 GB. Una revision posterior difiere solo en metadatos de `config.json` y README, pero la probada es esa.
- Rutas absolutas heredadas: `manifest.json` y `ple/ple_index.json` registran la ruta del checkpoint de los mantenedores (`/mnt/nvme/models/...`); el motor la reubica bajo `$SABER_NVME` o el directorio que contiene `saber-packs/`, pero puede requerir `--fn-ckpt-dir` si la estructura no coincide.
- Lanzamiento fuera del registro: se sirve con `tools/serve_flashnext.sh`, no con `saber models` / `saber serve --model`, cuyas entradas son los packs densos de 27B.
- Licencia: qwen-community-license-1.0, etiquetada como `other`; hay que revisar sus terminos antes de uso comercial.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion.
- El modo de pensamiento esta activado por defecto, lo que incrementa tokens generados y latencia si no se desactiva explicitamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- Consumo de disco elevado (210,6 GB) y requisito de 64 GB de RAM de host, lo que restringe el despliegue a servidores dedicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Launch80/Qwen3.8-Flash-Next-MACaQ-SABER
- Motor Saber: https://github.com/GGZ14/saber-engine
- Checkpoint base de AMD: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4 (revision b2091c3809eb51902f46a163973362d8176f9e58)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
