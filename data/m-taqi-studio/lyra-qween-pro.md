# M-TAQI-STUDIO/LYRA-QWEEN-PRO

## Resumen

LYRA-QWEEN-PRO es un modelo de generacion de texto conversacional publicado por M-TAQI-STUDIO (creador: Muhammad Taqi) en el Hub de Hugging Face bajo el identificador `M-TAQI-STUDIO/LYRA-QWEEN-PRO`. Se trata de un ajuste fino derivado de `muhammad-taqi512/LYRA-QWEEN-PRO`, que a su vez parte de la familia Qwen2, segun los tags del repositorio (`qwen2`, `base_model:finetune`). El modelo esta orientado a generacion de texto y chat en ingles, con soporte de plantilla de chat via `apply_chat_template`.

Con 72.706.203.648 parametros (aproximadamente 72,7 mil millones), se situa en la categoria de modelos densos de gran escala. La model card indica que el `config.json` esta configurado para una longitud de contexto de 32.768 tokens, ampliable mediante YaRN (factor 4.0 con `original_max_position_embeddings: 32768`), una tecnica de extrapolacion de longitud de contexto referenciada al paper arXiv:2309.00071.

El modelo es relevante como ejemplo de ajuste fino comunitario sobre Qwen2 de gran tamano, con licencia heredada de tipo Qwen (`license: other`, `license_name: qwen`). El repositorio ocupa 145,4 GB y acumula 105 descargas en el momento de la consulta, sin likes registrados. La informacion publicada es escasa: no se documentan datos de entrenamiento, benchmarks ni detalles del proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (según tags `qwen2` y libreria `transformers`) |
| Parametros totales | 72.706.203.648 (aprox. 72,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (ampliable con YaRN, factor 4.0) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / `qwen` (licencia Qwen) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 145,4 GB |
| Modelo base | `muhammad-taqi512/LYRA-QWEEN-PRO` (finetune) |
| Libreria | `transformers` (requiere >= 4.37.0 para evitar `KeyError: 'qwen2'`) |
| Pipeline | `text-generation` |
| Descargas / likes | 105 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2, un transformer decoder-only con atencion causal estandar y embeddings posicionales rotatorios (RoPE). El tag `qwen2` y el error documentado `KeyError: 'qwen2'` en versiones de `transformers` anteriores a 4.37.0 confirman esta base. El modelo es denso, con 72,7 mil millones de parametros totales, sin mezcla de expertos.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Tampoco se detalla el procedimiento de ajuste fino respecto al modelo base `muhammad-taqi512/LYRA-QWEEN-PRO`. La unica innovacion tecnica explicitamente documentada es la extension de contexto mediante YaRN, que permite escalar la ventana efectiva por encima de los 32.768 tokens configurados por defecto, anadiendo el bloque `rope_scaling` con `type: yarn`, `factor: 4.0` y `original_max_position_embeddings: 32768` al `config.json`.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), con roles `system` y `user`.
- Razonamiento y generacion de contenido general en ingles.
- Procesamiento de textos largos hasta 32.768 tokens de contexto, con posibilidad de extension via YaRN.
- Compatibilidad con `text-generation-inference` y endpoints del Hub (`endpoints_compatible`).
- Soporte de cuantizacion en carga mediante `torch_dtype="auto"` y `device_map="auto"` en `transformers`.
- Capacidades de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion publicada.

## Casos de uso

- Asistente conversacional en ingles: el modelo gestiona dialogos multi-turno con plantilla de chat y un contexto de 32.768 tokens, adecuado para sesiones con historial extenso.
- Generacion de documentacion tecnica en ingles: con 72,7 B de parametros puede redactar textos largos y coherentes, aprovechando la ventana de contexto para mantener consistencia en documentos extensos.
- Analisis de documentos largos: la extension YaRN permite procesar entradas que superan los 32.768 tokens, util para resumenes de informes o contratos.
- Prototipado de aplicaciones de chat via `transformers`: la integracion directa con `AutoModelForCausalLM` y `AutoTokenizer` facilita pruebas en entornos de investigacion.
- Despliegue en endpoints compatibles con TGI: el tag `endpoints_compatible` permite servirlo como API de generacion de texto en infraestructura del Hub.
- Experimentacion academica sobre ajustes finos de Qwen2: sirve como referencia para estudiar el comportamiento de finetunes comunitarios de gran escala frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 145 GB solo para pesos, mas overhead de activaciones y KV cache, lo que exige multiples GPU de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 73 GB de pesos, viable en una GPU de 80 GB (A100 80GB, H100 80GB) o en dos GPU de 48 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 36-40 GB de pesos, posible en una RTX 4090 de 24 GB solo con cuantizaciones agresivas adicionales o descarga parcial a CPU; no cabe comodamente en consumer GPU de 24 GB en 4 bits.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU (2x A100 40GB en 8 bits, 4x A100 40GB en BF16).
- Consumer GPU: no cabe en RTX 4090 (24 GB) en precision completa ni en 8 bits; en 4 bits requeriria tecnicas de offload a CPU/RAM.
- Opciones de despliegue: `transformers` con `device_map="auto"` (soporte oficial documentado), `text-generation-inference` (tag `endpoints_compatible`). No se documentan soportes para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LYRA-QWEEN-PRO | 72,7 B | 32.768 (ampliable con YaRN) | Qwen (`other`) | Hugging Face, safetensors |
| Qwen2-72B | 72,7 B | 32.768 (ampliable con YaRN) | Qwen | Hugging Face, safetensors |
| Llama 3.1 70B | 70 B | 128.000 | Llama 3.1 Community | Hugging Face, safetensors |
| Mistral Large 2 | 123 B | 128.000 | Mistral Research / comercial | API y pesos bajo licencia |

La comparativa se basa en el tamano y la familia de arquitectura; no hay datos de rendimiento publicados para LYRA-QWEEN-PRO que permitan comparar calidad frente a Qwen2-72B o Llama 3.1 70B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un finetune comunitario sin evaluacion publicada, el riesgo de sesgos heredados de Qwen2 y del dataset de ajuste no esta cuantificado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fiabilidad publicadas.
- Limitaciones de idioma: el modelo declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: licencia `other` con `license_name: qwen`; es necesario revisar los terminos de la licencia Qwen para uso comercial antes de desplegar en produccion.
- Caveat de version: requiere `transformers>=4.37.0`; versiones anteriores fallan con `KeyError: 'qwen2'`.
- Caveat de contexto: el contexto por defecto es 32.768 tokens; superarlo exige configurar manualmente YaRN en `config.json`, con posible degradacion de calidad fuera del rango entrenado.
- Ausencia de documentacion de entrenamiento: no se conocen datos, tokens ni metodo de alineacion, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Tamano del repositorio (145,4 GB): el despliegue requiere infraestructura de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/M-TAQI-STUDIO/LYRA-QWEEN-PRO
- Modelo base: https://huggingface.co/muhammad-taqi512/LYRA-QWEEN-PRO
- Paper YaRN: https://arxiv.org/abs/2309.00071
