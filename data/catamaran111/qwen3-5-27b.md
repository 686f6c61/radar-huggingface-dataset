# catamaran111/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo de lenguaje multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache 2.0. Este repositorio concreto (`catamaran111/Qwen3.5-27B`) es una redistribución de los pesos oficiales en formato Hugging Face Transformers, con 27.781 millones de parámetros reales según los safetensors y un tamaño de repositorio de 55,6 GB. El modelo pertenece a la generación Qwen3.5, que integra fusion temprana de tokens multimodales y una arquitectura hibrida poco habitual.

La innovacion principal es la combinacion de Gated Delta Networks (atencion lineal) con atencion con compuertas (Gated Attention) en un layout de 16 bloques que alternan 3 capas de Gated DeltaNet por cada capa de Gated Attention. Esto reduce el coste computacional en contextos largos manteniendo calidad. Ademas, el modelo incorpora un encoder de vision y se ha entrenado con RL a gran escala en entornos multi-agente.

Es relevante ahora porque ofrece una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, con capacidades de razonamiento, codigo, agentes y comprension visual, y soporte declarado de 201 idiomas. La model card indica que existe una version posterior, Qwen3.6-27B, lo que conviene tener en cuenta al elegir version para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; hibrida Gated DeltaNet + Gated Attention, con FFN y MTP |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (la model card no lo declara como MoE para esta variante; menciona MoE de forma generica en la familia) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de vision y un layout de 64 capas organizado como 16 repeticiones de (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La Gated DeltaNet usa 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 5120, la dimension intermedia del FFN es 17408 y el vocabulario (padded) es de 248.320 tokens. Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, con fusion temprana sobre tokens multimodales (paridad cross-generacional con Qwen3 y mejora sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual). El RL se ha escalado en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura declara cerca del 100 % de eficiencia de entrenamiento multimodal respecto a texto puro. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se uso RLHF, DPO u otra tecnica de alineamiento concreta.

## Capacidades

- Generacion de texto y razonamiento de nivel conocimiento (MMLU-Pro 86,1; MMLU-Redux superior al 94 segun la tabla parcial).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con encoder de vision integrado.
- Generacion de codigo y matematicas (la model card menciona paridad o mejora frente a Qwen3 y Qwen3-VL en coding y reasoning).
- Soporte de agentes y razonamiento multi-paso, con RL entrenado en entornos multi-agente.
- Capacidades multilingues amplias: 201 idiomas y dialectos.
- Compatibilidad con tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque el enfoque en agentes lo sugiere; conviene verificar en la documentacion oficial.
- Modo thinking: no se detalla en la informacion disponible.
- MTP (Multi-Token Prediction) para decodificacion mas rapida.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial largo y documentos adjuntos sin truncar, reduciendo perdida de contexto en soporte tecnico.
- Analisis de documentos e imagenes combinados: al aceptar image-text-to-text, permite extraer datos de facturas, capturas o diagramas junto con el texto asociado en un mismo prompt.
- Generacion de codigo en produccion: su soporte declarado de vLLM y SGLang facilita integrarlo en pipelines de CI/CD y asistentes de codigo con baja latencia gracias a la atencion lineal hibrida.
- Agentes autonomos multi-paso: el entrenamiento con RL en entornos multi-agente y el contexto largo lo hacen adecuado para orquestacion de tareas con muchas llamadas a herramientas.
- Razonamiento sobre repositorios o bases de codigo extensas: la ventana extensible hasta 1.010.000 tokens permite ingerir grandes volumenes de codigo o documentacion en una sola pasada.
- Despliegue multilingue: con 201 idiomas declarados, sirve para localizacion, traduccion y atencion global sin modelos separados por idioma.
- Analisis de imagenes tecnicas: con el encoder de vision, puede interpretar graficos, esquemas y capturas en flujos de documentacion tecnica.

## Benchmarks y rendimiento

Resultados parciales extraidos de la model card (la tabla original esta truncada en la informacion disponible; solo se incluyen filas con datos completos o suficientemente legibles).

| Benchmark | GPT-5-mini 2025-08-07 | GPT-OSS-120B | Qwen3-235B-A22B | Qwen3.5-122B-A10B | Qwen3.5-27B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 83,7 | 80,8 | 84,4 | 86,7 | 86,1 | 85,3 |
| MMLU-Redux | 93,7 | 91,0 | 93,8 | 94,0 | no disponible (tabla truncada) | no disponible |

No se han publicado en la informacion disponible resultados completos de HumanEval, GSM8K u otros benchmarks; la tabla de la model card aparece cortada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55,6 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 80 GB o mas por GPU para contexto largo.
- Cuantizacion a 8 bits: en torno a 28 GB de pesos, viable en una A100 40 GB o H100 con margen limitado para contexto.
- Cuantizacion a 4 bits: en torno a 14-16 GB de pesos, potencialmente ejecutable en RTX 4090 (24 GB) o RTX 3090, con contexto reducido.
- GPU recomendadas: H100 80 GB, A100 80 GB para BF16 y contexto largo; A100 40 GB o L40S para cuantizacion 8 bits.
- Consumer GPU: solo con cuantizacion agresiva (4 bits) y contexto limitado; no cabe en GPUs de 12-16 GB en precision completa.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B | 27,78 B | 262.144 (ext. 1.010.000) | 86,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B | no disponible (MoE, 3B activos segun nombre) | no disponible | 85,3 | Apache 2.0 (presumible) | Hugging Face |
| Qwen3.5-122B-A10B | 122 B (10 B activos) | no disponible | 86,7 | Apache 2.0 (presumible) | Hugging Face |
| Qwen3-235B-A22B | 235 B (22 B activos) | no disponible | 84,4 | Apache 2.0 | Hugging Face |
| GPT-OSS-120B | 120 B | no disponible | 80,8 | no disponible | no disponible |

El modelo destaca por ofrecer un MMLU-Pro de 86,1 con solo 27,78 B de parametros, superando a GPT-OSS-120B y Qwen3-235B-A22B en ese benchmark segun la propia model card, y quedando cerca de variantes mucho mayores de la misma familia.

## Limitaciones y advertencias

- La model card esta truncada en la informacion disponible; faltan filas de benchmarks y detalles de alineamiento, por lo que las cifras deben contrastarse con la documentacion oficial.
- Existe una version posterior declarada (Qwen3.6-27B); para produccion conviene evaluar esa version antes de fijar Qwen3.5-27B.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas concretas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El soporte de 201 idiomas es una declaracion de la model card; el rendimiento real por idioma no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio oficial.
- El repositorio es una redistribucion de un tercero (`catamaran111`) con solo 23 descargas y 1 like; para produccion se recomienda usar los pesos oficiales de Qwen.
- El tamaño de 55,6 GB y los 27,78 B de parametros implican requisitos de hardware elevados para despliegue en BF16.
- No se detalla el soporte explicito de tool calling ni modo thinking; verificar antes de disenar agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catamaran111/Qwen3.5-27B
- Repositorio oficial de referencia: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Version posterior: https://huggingface.co/Qwen/Qwen3.6-27B
