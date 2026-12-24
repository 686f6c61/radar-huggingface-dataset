# intel-ai/GLM-5.4-MXFP4-AutoRound

## Resumen

GLM-5.4-MXFP4-AutoRound es una cuantización mixta MXFP4/MXFP8 del modelo zai-org/GLM-5.4, generada por el equipo intel-ai con la herramienta intel/auto-round en modo RTN (model-free). Se trata de un modelo de texto de arquitectura MoE con 386.766.156.802 parámetros totales según los metadatos del Hub, publicado en formato safetensors compatible con transformers y compressed-tensors, y con un tamaño de repositorio de 413,1 GB.

La cuantización reduce el coste de memoria e inferencia manteniendo la estructura del modelo base: los expertos enrutados se almacenan en MXFP4, mientras que las proyecciones densas, la atención MLA, el indexador DSA y los expertos compartidos pasan a MXFP8; el resto de parámetros (torre de visión, embeddings, lm_head, normas y gates) se conservan en BF16/FP32. Es relevante porque habilita el despliegue de un modelo de esta escala con kernels W4A4 y W8A8 en hardware Blackwell, incluyendo GPU RTX PRO 6000 (SM120) y centros de datos SM100.

No se han publicado evaluaciones numéricas en la información disponible: la tabla de benchmarks de la model card aparece con todos los valores como "TBD".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, indexador DSA y región de bucle (glm_loop); incluye torre de visión y capas MTP |
| Parametros totales | 386.766.156.802 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4/MXFP8 mixta (W4A4 en expertos enrutados, W8A8 en capas lineales restantes, group_size 32); parámetros sensibles en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | glm-5-4-license (other, la del modelo base) |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con atención de atención latente multi-cabeza (MLA), un indexador DSA y una región de bucle denominada glm_loop. El checkpoint cuantizado distribuye la precisión del siguiente modo: MXFP4 en las proyecciones de los expertos enrutados de todas las capas MoE; MXFP8 en las proyecciones del MLP denso, las proyecciones de atención MLA, las proyecciones del indexador DSA y las proyecciones de los expertos compartidos; y BF16/FP32 en la torre de visión, embeddings, lm_head, parámetros de normalización, gates del router MoE, gates de la región de bucle y parámetros densos de las capas MTP de borrador. El alcance de cuantización replica módulo a módulo el de RadixArk/GLM-5.4-MXFP4-FP8.

El método empleado es RTN (round-to-nearest) sin calibración, mediante intel/auto-round con salida en formato llm_compressor. No se usaron datos de entrenamiento adicionales ni ajuste fino: la cuantización no añade alineamiento y puede alterar las salidas en casos límite debido a la menor precisión numérica. El checkpoint está pensado para ejecutarse con vLLM sobre la imagen `vllm/vllm-openai:glm54`, usando `--kv-cache-dtype fp8_ds_mla`, backend de atención `FLASHINFER_MLA_SPARSE_SM120` y backend MoE `cutile`; con el parche correspondiente en SM120 los expertos MXFP4 se ejecutan como W4A4 reales y las capas MXFP8 mediante `FlashInferCutlassMxfp8LinearKernel` (W8A8).

## Capacidades

- Generación de texto conversacional según el pipeline declarado (text-generation) y la plantilla de chat del modelo base.
- Modo de razonamiento siempre activo en la plantilla de chat de GLM-5.4, con selección de esfuerzo mediante `reasoning_effort` (`low`, `high`, `max`) a través de `chat_template_kwargs`.
- Arquitectura con torre de visión y capas MTP de borrador, lo que sugiere capacidad multimodal y decodificación especulativa, aunque la model card no detalla el comportamiento del checkpoint cuantizado en estas rutas.
- Razonamiento de múltiples pasos y uso como modelo agente: la model card advierte explícitamente de que el comportamiento agéntico no se ha medido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat con razonamiento de alta calidad: el checkpoint expone la plantilla de chat del modelo base con esfuerzo de razonamiento configurable (`low`/`high`/`max`), lo que permite ajustar latencia frente a calidad por petición en un endpoint vLLM compatible con OpenAI.
- Inferencia de un MoE de ~387.000 millones de parámetros en hardware Blackwell: al reducir los expertos enrutados a 4 bits y las capas lineales a 8 bits, el checkpoint cabe en nodos SM100 o en GPU RTX PRO 6000 (SM120) con los parches indicados, ejecutando W4A4 reales en lugar de FP4 solo de pesos.
- Despliegue con kv-cache cuantizada: la configuración documentada (`--kv-cache-dtype fp8_ds_mla`) permite servir sesiones largas con memoria de clave/valor en FP8, lo que resulta útil para cargas conversacionales sostenidas.
- Investigación sobre cuantización sin calibración: al ser un modelo RTN generado íntegramente con intel/auto-round y sin datos adicionales, sirve como referencia reproducible para medir la degradación de un MoE de gran escala frente al checkpoint original.
- Comparación con otras recetas de cuantización: el repositorio documenta cómo replicar módulo a módulo el esquema de RadixArk/GLM-5.4-MXFP4-FP8, lo que permite contrastar MXFP8 frente a FP8 por canal en las mismas capas.
- Evaluación interna de calidad tras cuantizar: dado que la model card solo publica una tabla con resultados pendientes, un caso de uso directo es ejecutar la batería académica (PIQA, HellaSwag, MMLU, GSM8K) sobre este checkpoint y compararla con el modelo base antes de llevarlo a producción.
- Base para pipelines de desarrollo con transformers y compressed-tensors: el formato de pesos permite cargar la cuantización desde las bibliotecas estándar y auditar qué módulos permanecen en BF16/FP32 para depurar discrepancias numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una tabla con PIQA, HellaSwag, MMLU, GSM8K y su media, pero todos los valores figuran como "TBD". También se indica explícitamente que no se han medido el comportamiento en contexto largo, agéntico, con distintos niveles de esfuerzo de razonamiento ni multimodal.

## Requisitos de hardware

- Tamaño del repositorio: 413,1 GB en safetensors, lo que sitúa los requisitos de almacenamiento y de memoria en el orden de cientos de gigabytes para cargar los pesos completos.
- VRAM estimada para inferencia: no disponible de forma explícita; dada la escala del modelo (386.766.156.802 parámetros con expertos en MXFP4 y peso restante en MXFP8/BF16) es necesario repartir la carga entre varias GPU o usar hardware con memoria muy grande. No cabe en GPU de consumo (RTX 4090 de 24 GB, ni siquiera con cuantizaciones agresivas sobre el agregado de pesos).
- GPU recomendadas: centros de datos Blackwell (SM100), donde vLLM selecciona automáticamente `CutlassExpertsMxfp4` en W4A4, y RTX PRO 6000 (SM120) con la imagen y los parches que acompañan al checkpoint.
- En SM120 sin el parche cuTile o sin `--moe-backend cutile`, vLLM cae al camino de FP4 solo de pesos (`MarlinExperts`, W4A16), con mayor huella y menor rendimiento que el camino nativo MXFP4.
- Opciones de despliegue documentadas: vLLM (`vllm/vllm-openai:glm54`) con `--attention-backend FLASHINFER_MLA_SPARSE_SM120`, `--moe-backend cutile`, `--kv-cache-dtype fp8_ds_mla` y `--dtype bfloat16`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Dependencias de entorno indicadas: `cuda-tile==1.8.1`, `nvidia-cuda-tileiras==13.5.37`, `nvidia-cuda-nvcc==13.5.37` y `nvidia-nvvm==13.5.37`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/GLM-5.4-MXFP4-AutoRound | 386.766.156.802 | no disponible | MXFP4/MXFP8 mixta, RTN, AutoRound | glm-5-4-license | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| RadixArk/GLM-5.4-MXFP4-FP8 | no disponible | no disponible | MXFP4 en expertos enrutados y FP8 por canal en el resto | no disponible | Hugging Face (referencia de esquema citada por el autor) |
| zai-org/GLM-5.4 | no disponible | no disponible | BF16/FP32 original | glm-5-4-license | Hugging Face (modelo base) |

La única diferencia verificable entre este checkpoint y la referencia de RadixArk es sustituir la cuantización FP8 por canal por MXFP8 en las mismas capas; no hay datos de rendimiento comparados en la información disponible.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos y el comportamiento de seguridad del checkpoint base; la cuantización no añade alineamiento ni filtros nuevos.
- Alucinación: no se aportan evaluaciones que permitan estimarla; la menor precisión numérica puede cambiar salidas en casos límite respecto al modelo original.
- Evaluación insuficiente: la model card solo contempla cuatro benchmarks académicos de texto y sus resultados están pendientes; no se han medido contexto largo, capacidades agénticas, comportamiento con distintos niveles de esfuerzo de razonamiento ni multimodalidad.
- Licencia: se distribuye bajo la licencia glm-5-4-license del modelo base, que debe respetarse para cualquier uso, incluido el comercial; no es un lanzamiento oficial de Z.ai.
- Despliegue condicionado al hardware: en SM120 el rendimiento W4A4 depende de parches de vLLM específicos; sin ellos se cae a FP4 solo de pesos (W4A16), con requisitos de memoria y latencia distintos.
- Configuración de razonamiento obligatoria: la plantilla de chat mantiene el modo de razonamiento siempre activo, lo que incrementa el número de tokens generados; es necesario ajustar `reasoning_effort` para controlar coste y latencia.
- Idiomas soportados: no disponibles en los metadatos del Hub, por lo que no puede garantizarse cobertura multilingüe más allá de la del modelo base.
- Advertencia de la propia model card: el método es RTN sin calibración, por lo que no se ha validado con datos de calibración específicos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/GLM-5.4-MXFP4-AutoRound
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Referencia de esquema de cuantización: https://huggingface.co/RadixArk/GLM-5.4-MXFP4-FP8
- Repositorio de AutoRound: https://github.com/intel/auto-round
