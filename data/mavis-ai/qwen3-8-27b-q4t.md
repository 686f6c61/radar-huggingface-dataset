# mavis-ai/Qwen3.8-27B-Q4T

## Resumen

mavis-ai/Qwen3.8-27B-Q4T es una cuantizacion derivada del modelo multimodal denso Qwen3.8-27B, desarrollado originalmente por el equipo Qwen de Alibaba Group. La publica mavis-ai como artefacto listo para su motor de inferencia R.E.V.I.S., un "Cognitive OS" local para IA multiagente en Mac. No es un fine-tune: se trata de una conversion sin datos de calibracion (data-free) del checkpoint oficial, redistribuida bajo licencia Apache 2.0.

El modelo base combina 64 capas (48 Gated DeltaNet y 16 de atencion completa), tamano oculto 5120, MLP intermedio de 17408 y un vocabulario de 248320 tokens, con una longitud de contexto declarada de 262144 tokens. Acepta texto, imagenes y video como entrada. La particularidad de esta build es su receta Q4T: las proyecciones MLP de las 64 capas se almacenan como codigos trellis de 4 bits (K4, estilo EXL3 con codebook MCG), mientras que las proyecciones de atencion y Gated DeltaNet van en 6 bits afines.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (trellis coding con rotacion Hadamard) aplicada a un modelo multimodal grande; por otro, advierte de una restriccion critica de compatibilidad: los tensores trellis requieren kernels especificos y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 64 capas (48 Gated DeltaNet + 16 full attention), hidden size 5120, MLP intermediate 17408 |
| Parametros totales | 14.526.483.696 (segun safetensors); el nombre del repo indica 27B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262144 tokens (modelo base) |
| Tipos de cuantizacion | Q4T: MLP en trellis 4 bits (K4, codebook MCG EXL3, receta v3-gss110) + proyecciones 6 bits afines (group size 64) + embeddings y LM head 8 bits afines (g64) + tensores BF16; KV cache en runtime a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 ficheros trellis), mas drafters en safetensors bajo `drafts/` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido denso que alterna 48 capas Gated DeltaNet (una variante de attention lineal con estado recurrente) con 16 capas de atencion completa. Esta mezcla busca reducir el coste de atencion en contextos largos manteniendo capacidad de recuperacion exacta en las capas full attention. El vocabulario es inusualmente grande (248320 tokens) y el modelo es multimodal nativo: procesa texto, imagenes y video mediante un vision tower que en esta build se conserva en BF16.

No se aplico entrenamiento alguno en esta publicacion: es una cuantizacion data-free del checkpoint Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), leida a traves de la conversion BF16 MLX (`mlx-community/Qwen3.8-27B-bf16`). La receta Q4T es fija y no depende de datos de evaluacion: asigna un ancho por clase de modulo segun una regla escrita. Los MLP se codifican con trellis de 4 bits, rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); el encoder minimiza el MSE sobre pesos rotados, sin calibracion, Hessian rounding ni QAT. Las proyecciones se cuantizan con `mx.quantize` (round to nearest) a 6 bits. La regla R1 eleva a 8 bits cualquier tensor cuyo error de encode trellis supere 1,5 veces la mediana de su clase; en este caso afecta a los `out_proj` de Gated DeltaNet de las capas 0 y 1 y a proyecciones de atencion concretas.

El paquete incluye dos drafters para decodificacion especulativa: DFlash 2 (`DFlash2-Q8`, 2,35 GB) y un drafter MTP (`Draft-Q8`, 0,50 GB) con su `ProposalHead` (0,56 GB). En total, 3,41 GB adicionales. El peso de los pesos principales es de 18,13 GB decimales (16,9 GiB) y el repositorio completo ocupa 21,6 GB.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262144 tokens en el modelo base.
- Entrada multimodal: texto, imagenes y video (pipeline image-text-to-text).
- Procesamiento de imagenes y video mediante vision tower en BF16.
- Decodificacion especulativa integrada mediante DFlash 2 y MTP, orientada a reducir latencia en Apple silicon.
- Capacidades de codigo y matematicas heredadas del modelo base (no se detallan evaluaciones en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: la model card no lo menciona para esta build; no disponible.
- Ejecucion 100% local en Mac a traves de R.E.V.I.S. v1.3.0 o superior.

## Casos de uso

- Asistente cognitivo local en Mac: el modelo esta empaquetado especificamente para R.E.V.I.S., un sistema multiagente que corre en local; su tamano de 18,13 GB y la decodificacion especulativa con DFlash 2 y MTP encajan en equipos Apple silicon con memoria unificada alta, sin depender de la nube.
- Analisis de documentos con imagenes: al aceptar image-text-to-text, permite extraer informacion de capturas, diagramas o PDFs renderizados dentro de un flujo de agentes, manteniendo el contexto largo de 262144 tokens para documentos extensos.
- Procesamiento de video para resumenes: el pipeline admite video como entrada, lo que habilita tareas de descripcion, indexacion o QA sobre clips en entornos locales donde no se pueden enviar datos a un servicio externo.
- Agentes multi-paso con contexto largo: la ventana de 262144 tokens y la arquitectura hibrida con 48 capas Gated DeltaNet reducen el coste de atencion en conversaciones y cadenas de razonamiento prolongadas, adecuado para orquestacion de agentes en R.E.V.I.S.
- Desarrollo asistido por codigo en local: el modelo base Qwen3.8-27B es de proposito general; en esta build se puede integrar en el flujo de R.E.V.I.S. para autocompletado, revision y generacion de parches sin salir del equipo, siempre que el pipeline del motor lo exponga.
- Prototipado de investigacion en cuantizacion: el repositorio incluye manifiestos (`q4t_manifest.json`, `quantization_policy.json`, `q4t_sources.json`, `q4t-split-lineage.json`) que documentan la receta y los hashes, util para reproducir o auditar el proceso de encode trellis.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en local, es apto para datos sensibles (sanitario, legal, financiero) donde no se permite enviar informacion a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos principales ocupan 18,13 GB (16,9 GiB) y los drafters 3,41 GB adicionales; el total del repositorio es de 21,6 GB. Hay que sumar la KV cache en runtime (8 bits) y el overhead del motor.
- Plataforma objetivo: Apple silicon (tag `apple-silicon`); requiere memoria unificada suficiente para pesos mas KV cache, lo que en la practica apunta a configuraciones de gama alta de Mac.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas segun la model card; el modelo no funciona en vLLM, transformers ni mlx-lm.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o superior, cuyo motor incluye los kernels de decodificacion trellis. llama.cpp, Ollama y TGI no estan soportados.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa con DFlash 2 y MTP como mecanismo de aceleracion, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q4T | 14,53B (segun safetensors) | 262144 | Texto, imagen, video | Apache 2.0 | Solo R.E.V.I.S. v1.3.0+ en Apple silicon |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre del repo) | 262144 | Texto, imagen, video | Apache 2.0 | Ecosistema estandar (transformers, vLLM, MLX) |
| mlx-community/Qwen3.8-27B-bf16 | 27B (segun nombre del repo) | 262144 | Texto, imagen, video | Apache 2.0 | mlx-lm / mlx-vlm en Apple silicon |

La comparativa se limita al linaje directo del modelo porque la informacion disponible no incluye alternativas de otros autores con las que contrastar parametros, contexto y rendimiento de forma fiable.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP trellis (`.trellis`, `.suh`, `.svh`) exigen kernels propios; el modelo no arranca en mlx-lm, mlx-vlm, transformers ni vLLM. Solo funciona en R.E.V.I.S. v1.3.0 o superior.
- Discrepancia de parametros: el nombre del repositorio indica 27B, pero los safetensors declaran 14.526.483.696 parametros. La informacion no aclara si se debe a la codificacion trellis, a un error de nombrado o a otra causa; conviene verificarlo antes de dimensionar hardware.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en esta build.
- Sesgos: no disponibles en la informacion proporcionada; se heredan los del modelo base, no evaluados aqui.
- Idiomas: la model card no declara cobertura linguistica; no se puede asumir soporte de castellano sin verificar.
- Licencia: Apache 2.0 permite uso comercial, pero mavis-ai declara no tener derechos sobre el modelo subyacente y remite a la licencia del Qwen3.8-27B original. Verificar la cadena de licencias antes de un despliegue comercial.
- Ausencia de calibracion: la cuantizacion es data-free, sin QAT ni matrices de importancia; la perdida de calidad respecto al BF16 no esta cuantificada en la informacion disponible.
- Los flags de los manifiestos (`runtime_forward_verified`, `inference_test_run`) describen la verificacion de bytes del paso de conversion, no una pasada forward del motor; el soporte del motor llego despues, con R.E.V.I.S. v1.3.0.
- Repositorio con 181 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno, lo que reduce la probabilidad de encontrar soporte comunitario o parches.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Conversion BF16 MLX de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones de mavis-ai en X: https://x.com/mavis_ai_jp
- Paper referenciado en los tags (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
