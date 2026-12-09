# joonanykanen/Qwen4-35B-A3B-W8A16-AutoRound

## Resumen

Qwen4-35B-A3B-W8A16-AutoRound es una cuantizacion INT8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por el usuario joonanykanen mediante la herramienta intel/auto-round en modo Tuning. El modelo base es un transformer MoE (mixture of experts) con arquitectura hibrida que combina Gated DeltaNet, atencion dispersa y hyper-connections, disenado para tareas de imagen-a-texto y texto-a-texto. La cuantizacion solo afecta a los expertos enrutados del MoE, manteniendo el resto de componentes en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 32.120.018.835 parametros totales con un footprint reducido de pesos INT8 (30,7 GiB para los expertos enrutados), aunque el repositorio completo ocupa 82,2 GB debido a la tabla de embeddings n-gram en BF16 (38,2 GiB). La licencia Apache 2.0 facilita su uso comercial, y el soporte de vLLM con decodificacion especulativa MTP lo hace viable para despliegues en produccion con dos GPU.

El modelo esta pensado para desarrolladores que necesitan inferencia multimodal con tool calling y razonamiento multi-paso, pero que no pueden asumir el coste de memoria de un modelo BF16 completo. La cuantizacion W8A16 (pesos INT8, activaciones BF16, grupo de 128, simetrica) reduce el peso de los expertos sin degradar la atencion ni el encoder de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet, atencion dispersa, hyper-connections, MTP head, encoder de vision) |
| Parametros totales | 32.120.018.835 |
| Parametros activos | no disponible (MoE con 256 expertos por capa y 40 capas) |
| Longitud de contexto | no disponible (configurable via `--max-model-len auto` en vLLM) |
| Tipos de cuantizacion | INT8 W8A16, grupo 128, simetrica (solo expertos enrutados); resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa, de los cuales solo los expertos enrutados se cuantizan a INT8. El resto de componentes permanece en BF16: atencion (Gated DeltaNet y atencion dispersa, incluido el indexer), routers, expertos compartidos, hyper-connections, tabla de embeddings n-gram, cabeza MTP, encoder de vision, embeddings y LM head. Esta decision de cuantizacion selectiva preserva la precision de los mecanismos de atencion y del encoder multimodal, que son especialmente sensibles a la cuantizacion.

La cuantizacion se realizo con intel/auto-round en modo Tuning, basado en el metodo de optimizacion de redondeo de pesos mediante descenso de gradiente con signo (arXiv:2309.05516). Los datasets de calibracion citados son HuggingFaceH4/ultrachat_200k y nvidia/OpenCodeInstruct. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la decodificacion especulativa MTP (multi-token prediction) soportada en vLLM, que acelera la generacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento via `--reasoning-parser qwen4` en vLLM.
- Procesamiento de imagen-a-texto (pipeline `image-text-to-text`), incluyendo encoder de vision en BF16.
- Tool calling y function calling nativo, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Capacidades de codigo y matematicas, respaldadas por el dataset de calibracion nvidia/OpenCodeInstruct.
- Soporte de agentes y razonamiento multi-turno gracias a la ventana de contexto configurable y al modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa MTP con 2 tokens especulativos y comparticion de indice entre iteraciones.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, gracias a su ventana de contexto configurable y al parser de herramientas de vLLM.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, aprovechando el entrenamiento en OpenCodeInstruct.
- Asistentes multimodales: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados y responder en texto, con el encoder de vision intacto en BF16.
- Razonamiento agentico multi-paso: el modo de razonamiento y la decodificacion especulativa MTP permiten cadenas de razonamiento largas con latencia reducida, adecuado para agentes autonomos.
- Analisis de documentacion tecnica: combinacion de vision y contexto largo para extraer informacion de manuales, especificaciones o informes con tablas e imagenes.
- Despliegue en infraestructura limitada: con unos 38,4 GiB en GPU y la tabla n-gram en RAM del host, permite servir un modelo de 32B en dos GPU de 24 GB o una de 48 GB, reduciendo costes frente a BF16.
- Prototipado e investigacion: la licencia Apache 2.0 y el formato safetensors compatible con transformers facilitan experimentos reproducibles sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,4 GiB en GPU (expertos enrutados INT8 + resto BF16), mas la tabla n-gram de 38,2 GiB que puede residir en RAM del host (unos 64 GB de memoria compartida segun la model card).
- GPU recomendadas: dos GPU con tensor-parallel-size 2 (por ejemplo, 2x A100 40 GB, 2x H100, 2x L40S); el autor probo con dos GPU y la imagen `vllm/vllm-openai:qwen4`.
- Cabe en consumer GPU: no de forma directa; requiere al menos 48 GB de VRAM agregada y 64 GB de RAM del host para la tabla n-gram.
- Opciones de despliegue: vLLM (probado con decodificacion especulativa MTP), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card remite a `MEASUREMENTS.md` para numeros medidos, no incluidos en la informacion proporcionada.
- Configuracion de vLLM relevante: `--kv-cache-dtype fp8`, `--kv-cache-memory-bytes 1140006912`, `--max-num-seqs 2`, `--max-num-batched-tokens 4096`, `--disable-custom-all-reduce`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A16-AutoRound (este) | 32.120.018.835 | no disponible | INT8 W8A16 (expertos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 de los expertos puede introducir degradacion de calidad frente al modelo base BF16; no se han publicado evaluaciones comparativas.
- El repositorio ocupa 82,2 GB y requiere gestionar la tabla n-gram en RAM del host (unos 64 GB de memoria compartida), lo que complica el despliegue en entornos con memoria limitada.
- Solo se cuantizan los expertos enrutados; el resto en BF16 implica que el ahorro de memoria es parcial y el modelo no cabe en una unica GPU consumer.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base Qwen4-35B-A3B.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- El soporte de vLLM requiere la imagen especifica `vllm/vllm-openai:qwen4` y `--trust-remote-code`, lo que implica ejecutar codigo remoto.
- La longitud de contexto no esta documentada; el uso de `--max-model-len auto` depende de la memoria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/joonanykanen/Qwen4-35B-A3B-W8A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio auto-round: https://github.com/intel/auto-round
- Paper de cuantizacion: https://arxiv.org/abs/2309.05516
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
