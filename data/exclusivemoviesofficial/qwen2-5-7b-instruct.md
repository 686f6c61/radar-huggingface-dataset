# ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct

## Resumen

Qwen2.5-7B-Instruct es un modelo de lenguaje causal de 7.610 millones de parametros (6.53B sin embeddings) desarrollado por Alibaba Cloud, publicado originalmente en el repositorio oficial Qwen/Qwen2.5-7B-Instruct. Esta ficha corresponde a la copia redistribuida por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que republica los pesos byte a byte identicos al original (revision a09a35458c702b33eeacc393d103063234e8bc28) sin entrenamiento, ajuste ni modificacion alguna.

El modelo esta disenado para generacion de texto conversacional e instrucciones, con soporte de contexto largo de hasta 131.072 tokens (32.768 por defecto en config.json, ampliable con YaRN) y generacion de hasta 8.192 tokens. Su arquitectura es un transformer decoder-only con RoPE, SwiGLU, RMSNorm y sesgo en QKV, con 28 capas y atencion por grupos (GQA) de 28 cabezas Q y 4 KV.

Es relevante porque combina un tamano manejable en GPU de consumo con capacidades mejoradas de codigo, matematicas, salida estructurada (JSON), seguimiento de instrucciones y soporte multilingue declarado de mas de 29 idiomas, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RoPE, SwiGLU, RMSNorm y sesgo QKV |
| Parametros totales | 7.615.616.512 (7.61B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (32.768 por defecto en config.json; ampliable con YaRN factor 4.0) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 29 idiomas segun la model card del autor original (incluye chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe); metadatos del Hub: en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales: 28 capas, 28 cabezas de atencion Q y 4 KV (GQA), 6.53B parametros sin embeddings, tamano del repo 15.2 GB, pipeline text-generation.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only estandar de la familia Qwen2.5, con 28 capas y atencion por grupos (28 cabezas Q, 4 KV) para reducir el coste de memoria KV. Usa RoPE para codificacion posicional, activacion SwiGLU, normalizacion RMSNorm y sesgo en las proyecciones QKV. El contexto nativo configurado es de 32.768 tokens, extensible a 131.072 mediante YaRN (factor 4.0, original_max_position_embeddings 32768).

Segun la model card original, el entrenamiento incluye fases de preentrenamiento y postentrenamiento, con modelos expertos especializados en codigo y matematicas que mejoran esas areas respecto a Qwen2. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La model card menciona mejoras en seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados y generacion de salidas JSON, asi como mayor resiliencia ante diversidad de system prompts.

Esta copia concreta no ha sido entrenada, ajustada ni evaluada por el republicador; los pesos son identicos a los del repositorio original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (apply_chat_template).
- Razonamiento, matematicas y generacion de codigo, con mejoras atribuidas a modelos expertos especializados.
- Generacion de texto largo (mas de 8K tokens) y procesamiento de contextos extensos (hasta 131.072 tokens con YaRN).
- Comprension y generacion de datos estructurados, especialmente JSON.
- Seguimiento de instrucciones robusto ante diversidad de system prompts y soporte de role-play.
- Capacidades multilingues declaradas para mas de 29 idiomas.
- Compatible con text-generation-inference y endpoints_compatible segun los tags del Hub.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131.072 tokens con YaRN), manteniendo el historial completo de la interaccion y respondiendo con la plantilla de chat nativa.
- Generacion de codigo asistida: adecuado para autocompletado, explicacion y refactorizacion en entornos de desarrollo, dado su enfasis en capacidades de programacion y su tamano de 7.6B, que permite despliegue en GPU unica.
- Extraccion y generacion de datos estructurados: su capacidad declarada para generar JSON y comprender tablas lo hace util en pipelines de extraccion de informacion desde documentos o formularios.
- Analisis de documentos largos: con YaRN habilitado puede procesar contratos, informes o articulos extensos de hasta 131.072 tokens, resumiendo o respondiendo preguntas sobre ellos.
- Chatbots multilingues: el soporte declarado de mas de 29 idiomas permite atender usuarios en espanol, ingles, frances, aleman, arabe, japones y otros sin modelos separados.
- Prototipado e investigacion academica: al ser un modelo denso de 7.6B con licencia Apache 2.0, es apropiado para experimentos de fine-tuning y evaluacion comparativa en entornos con recursos limitados.
- Sistemas de role-play y asistentes con personalidad: la model card destaca mayor resiliencia ante system prompts diversos, util para asistentes con condicionamiento de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite al blog de Qwen (https://qwenlm.github.io/blog/qwen2.5/) y a la documentacion de rendimiento (https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html) para resultados detallados de evaluacion y throughput, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 15 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda GPU de 24 GB o superior.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para produccion con contexto largo; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) en BF16 con contexto contenido, o en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria indicada en el Hub), vLLM (recomendado por el autor original para despliegue), text-generation-inference (tag presente en el Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor remite a la documentacion de speed benchmark de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (original) | 7.61B | 131.072 tokens (32.768 por defecto) | apache-2.0 | Hugging Face (Qwen/Qwen2.5-7B-Instruct) |
| Qwen2.5-7B-Instruct (esta copia) | 7.61B | 131.072 tokens (32.768 por defecto) | apache-2.0 | Hugging Face (ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct) |
| Qwen2-7B-Instruct | 7.6B (aproximado, no confirmado en la informacion disponible) | No disponible | No disponible | Hugging Face |
| Llama 3.1 8B Instruct | No disponible en la informacion proporcionada | No disponible | No disponible | Hugging Face |

Nota: esta copia es byte a byte identica al modelo original Qwen/Qwen2.5-7B-Instruct; el rendimiento es el mismo. No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que no se puede realizar una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; debe asumirse el riesgo habitual de los LLM de 7B en tareas factuales.
- Limitaciones de contexto: el config.json por defecto fija 32.768 tokens; superar esa longitud requiere configurar YaRN. El autor advierte que vLLM solo soporta YaRN estatico, lo que puede degradar el rendimiento en textos cortos si se activa siempre.
- Idiomas: los metadatos del Hub solo listan "en", aunque la model card original declara mas de 29 idiomas; conviene validar el rendimiento real en espanol antes de produccion.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; esta copia mantiene la licencia y la atribucion al autor original.
- Caveat de produccion: esta copia no ha sido evaluada ni modificada por el republicador; para auditorias o soporte conviene referenciar el repositorio original de Qwen.
- Requiere transformers 4.37.0 o superior; versiones anteriores producen un error KeyError: 'qwen2'.
- No se documenta soporte de tool calling, agentes, vision ni audio; si se necesitan esas capacidades, deben verificarse en la documentacion oficial de Qwen2.5.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct
- Repositorio original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Documentacion de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Qwen2 (referencia arxiv:2407.10671): https://arxiv.org/abs/2407.10671
