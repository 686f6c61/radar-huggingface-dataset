# jnjn/qwen4-sm121a-native

## Resumen

`jnjn/qwen4-sm121a-native` es un repositorio de habilitación de infraestructura, no un conjunto de pesos independiente: el autor lo describe como un espejo del repositorio canónico `sunshinejnjn/qwen4-sm75-sm121a-native` en GitHub y su función es documentar y automatizar la ejecución nativa de la familia Qwen4-35B-A3B en vLLM sobre dos objetivos de hardware validados: DGX Spark / GB10 (compute capability 12.1, SM121a) y RTX 2080Ti Turing (SM75).

El repositorio cierra dos huecos concretos que impedían arrancar el modelo en instalaciones nativas de vLLM (sin Docker ni wheel parcheado): por un lado, el registro de `sm_121a` en los kernels de atención dispersa QSA en NVFP4 de FlashInfer y el enrutado correcto de esa atención en vLLM, que en versiones `0.35.0rc1.dev318` estaba restringido a compute capability 8/9/10; por otro, en SM75, la inyección mediante plugin de una caché KV cuantizada (`fp8_per_token_head` o `int4_per_token_head`) junto con pesos AWQ W4A16 para Turing.

La relevancia actual es doble. Primero, permite ejecutar un modelo MoE de 35B de parámetros totales con 3B activos sobre hardware de consumo antiguo (2× RTX 2080Ti de 22 GB en tensor parallelism) y sobre un equipo compacto como DGX Spark. Segundo, la versión v0.4 (26 de diciembre de 2026) añade caché KV INT4 por token y cabeza en SM75, lo que reduce de forma sustancial la memoria dedicada a la caché de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA (atención dispersa cuantizada), según el repositorio; detalles internos no disponibles |
| Parámetros totales | 35B (Qwen4-35B-A3B, según la nomenclatura del autor) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (activo principal y out_proj), BF16 para GDN, MXFP8 para lm_head y componentes de visión; AWQ W4A16 (int4, group size 128) para SM75; caché KV NVFP4, `fp8_per_token_head` e `int4_per_token_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos en formato Hugging Face (no se específica safetensors/GGUF en la información disponible); cargados mediante vLLM |

## Arquitectura y entrenamiento

El modelo base modelado es Qwen4-35B-A3B, un Mixture of Experts de 35B parámetros totales y 3B activos por token. La información disponible se centra en el plano de inferencia y no en el entrenamiento: no se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La arquitectura de atención emplea lo que el repositorio denomina QSA, con kernels de atención dispersa cuantizada implementados en FlashInfer (`cake_qsa_nvfp4`), lo que permite operar en NVFP4 sobre los tensores de atención.

Las innovaciones técnicas documentadas son de integración más que de modelado: decodificación especulativa mediante el modelo borrador DFlash2 companion (`jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`) y MTP, un plugin (`qwen4_sm75_dflashvocatrimj`, anteriormente `qwen4-sm75-dflashvocatrimj-plugin`) que inyecta taps DFlash2 y la caché KV por token y cabeza en SM75, y un comportamiento cerrado por defecto (fail-closed) que en SM80 o superior no altera el comportamiento de vLLM estándar. En la versión v0.2 el plugin sondea la instalación de vLLM en tiempo de instalación y omite cualquier parche que upstream ya soporte nativamente. El stack validado incluye vLLM `0.35.0rc1.dev438+g3b3ffc977` (más tarde `0.36.0rc1.dev802` para SM75), FlashInfer `0.7.6.post1` y CUDA toolkit 13.5.

## Capacidades

- Generación de texto y razonamiento mediante un modelo MoE de 35B con 3B parámetros activos.
- Capacidades multimodales parciales: el repositorio menciona componentes de visión (`lm_head/vision parts`) retuneados a MXFP8 para SM75.
- Inferencia con decodificación especulativa (DFlash2 + MTP) para aumentar el throughput en hardware con margen de memoria.
- Caché KV cuantizada seleccionable por bandera: NVFP4 en SM121a, `fp8_per_token_head` e `int4_per_token_head` en SM75.
- Ejecución en tensor parallelism (TP2 validado en 2× RTX 2080Ti 22G).
- Integración como servicio systemd (`vllm-qwen4.service`) con `--model` y `--speculative-config`.
- La información disponible no documenta capacidades de tool calling, function calling, agentes ni modo de razonamiento extendido; no disponible.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en un DGX Spark: el repositorio aporta la receta exacta de instalación nativa de vLLM con FlashInfer para GB10 (SM121a), de modo que el equipo carga pesos NVFP4 y caché KV NVFP4 sin contenedores ni wheels parcheados.
- Reutilización de hardware Turing en producción de laboratorio: 2× RTX 2080Ti de 22 GB en TP2 ejecutan la derivada AWQ W4A16 con la receta `integration/vllm-serve-recipe-2080ti.sh`, lo que permite obtener un MoE de 35B con nodos que de otro modo quedarían sin uso para modelos de este tamaño.
- Retención de contexto amplia en GPU de VRAM limitada: con `--kv-cache-dtype int4_per_token_head` y `QWEN4_QSA_PTH=on` en SM75, la caché KV se cuantiza a INT4 por token y cabeza, ampliando el número de tokens de contexto servibles a costa de las 22 GB por GPU.
- Servicio persistente en el propio host: mediante la unidad systemd `vllm-qwen4.service` se levanta un endpoint de chat o completions que mantiene cargado el modelo principal y su borrador DFlash2 en `~/models/`, sin recompilar ni reinstalar el entorno.
- Experimentación A/B con dos cuantizaciones: el repositorio incluye un modelo NVFP4 alternativo (`jnjn/Qwen4-35B-NVFP4-Spark`) y una unidad `vllm-sn.service` deshabilitada por defecto, pensada para ejecuciones manuales y comparativas frente al modelo principal.
- Evaluación de cuantizaciones de atención en investigación aplicada: el código de patch de FlashInfer para `cake_qsa_nvfp4` y el plugin de inyección KV sirven de base para reproducir experimentos sobre cuantización de caché KV por token y cabeza en kernels QSA.
- Integración en pipelines internos de vLLM: al no requerir modificaciones en vLLM upstream (los parches son no-ops en SM80+), el entorno se puede fijar a una versión concreta de vLLM y de FlashInfer y versionar el cambio mediante los tags Git `v0.1`–`v0.4`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **SM121a (DGX Spark / GB10)**: ejecución nativa de Qwen4-35B-A3B con pesos NVFP4 y caché KV NVFP4, más decodificación especulativa con MTP y un borrador DFlash2. La receta se ha validado sobre un único nodo DGX Spark.
- **SM75 (RTX 2080Ti, 22 GB)**: requiere 2 GPU en tensor parallelism (TP2) con pesos AWQ W4A16 y caché KV `fp8_per_token_head` o `int4_per_token_head`, sobre kernels Marlin int4 y emulación nativa de SM75.
- **Consumer GPU**: sí, en RTX 2080Ti de 22 GB en configuración TP2. No hay información sobre otras GPU de consumo (series RTX 30/40/50).
- **Software validado**: vLLM `0.35.0rc1.dev438+g3b3ffc977` (SM121a) y `0.36.0rc1.dev802` (SM75), FlashInfer `0.7.6.post1`, CUDA toolkit 13.5, instalación en venv nativo (`~/vllm`), sin Docker.
- **Métodos de despliegue**: vLLM (`vllm-serve`) con `--speculative-config`, servicio systemd `vllm-qwen4.service` y `integration/setup_vllm-2080ti.sh.reference` para la preparación del entorno Turing. No se documenta soporte de llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jnjn/qwen4-sm121a-native (repositorio de habilitación) | 35B totales / 3B activos (modelo referenciado) | No disponible | Apache-2.0 | Hugging Face (espejo) y GitHub | Solo documentación, plugin e integración; los pesos están en repositorios separados |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 | 35B / 3B activos | No disponible | Apache-2.0 (hereda del repositorio) | Hugging Face | Modelo principal SU: NVFP4, BF16 GDN, NVFP4 out_proj; objetivo DGX Spark |
| jnjn/Qwen4-35B-NVFP4-Spark | 35B / 3B activos | No disponible | Apache-2.0 | Hugging Face | Cuantizado desde `nvidia/Qwen4-35B-NVFP4` con NVFP4/MXFP8 (ModelOpt); pensado para A/B |
| jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti | 35B / 3B activos | No disponible | Apache-2.0 | Hugging Face | Derivada AWQ W4A16 del fine-tune `ukisai/Swift-Qwen4-35B-A3B`; lm_head y visión a MXFP8; objetivo RTX 2080Ti |
| MhaWay/Qwen4-Hybrid-Spark | No disponible | No disponible | No disponible | GitHub | Distribuye NVFP4 KV + DFlash2 para GB10 en imagen Docker con dos parches; alternativa previa al enfoque nativo |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un repositorio de infraestructura y documentación: su URL de Hugging Face no contiene pesos de modelo descargables directamente en la información disponible, por lo que no debe usarse como un checkpoint estándar de `transformers`.
- El comportamiento de los parches depende de la versión concreta de vLLM y FlashInfer: la documentación cita `0.35.0rc1.dev318+g281bfa5e3`, `0.35.0rc1.dev438+g3b3ffc977` y `0.36.0rc1.dev802`. Un cambio en upstream puede invalidar la receta.
- En SM75 el entorno depende de emulación FP8/MXFP8, lo que reduce el rendimiento frente a kernels nativos; la configuración validada necesita 2× RTX 2080Ti de 22 GB sin margen trivial para ampliaciones de contexto.
- La cuantización de la caché KV por token y cabeza (`fp8_per_token_head`, `int4_per_token_head`) altera la precisión de la atención; no se publican evaluaciones de degradación de calidad con estas opciones.
- La lectura de la caché KV NVFP4 en GB10 depende de la rama experimental `cake_qsa_nvfp4` de FlashInfer y de nightlies de vLLM, por lo que no es un stack estable de producción sin fijado de versiones.
- No hay información sobre sesgos del modelo, alucinaciones ni cobertura de idiomas distinta de la ausencia de datos; la model card no documenta evaluación de calidad.
- La licencia Apache-2.0 aplica al código y a las derivadas declaradas por el autor; las condiciones de los checkpoints originales de Qwen4 y de los repositorios terceros citados conviene verificarlas antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no consta validación externa independiente de las recetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/qwen4-sm121a-native
- Repositorio canónico en GitHub: https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
- Modelo principal (SU): https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo alternativo NVFP4 (SN): https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo para SM75 / RTX 2080Ti (ST): https://huggingface.co/jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti
- Borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Fine-tune base de la derivada AWQ: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Derivada AWQ W4A16 de referencia: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Referencia de cuantización NVFP4: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Configuración NVFP4 KV + DFlash2 en Docker para GB10: https://github.com/MhaWay/Qwen4-Hybrid-Spark
