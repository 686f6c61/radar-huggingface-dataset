# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una colección de cuantizaciones GGUF calibradas del modelo base Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, publicado por el usuario hletrd en Hugging Face. El modelo original es una variante "uncensored" (abliterated) de Mistral 5 Nano Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. Cuenta con 95.192.439.439 parámetros totales y aproximadamente 6,7B parámetros activos, lo que permite servirlo en una única GPU H100 o H200.

La relevancia de esta ficha reside en que ofrece versiones cuantizadas del modelo en formatos que van desde MXFP4_MOE (53,38 GB) hasta IQ1_S (21,53 GB), con calibración mediante imatrix y evaluación de perplejidad y divergencia KL frente a la referencia nativa. Esto permite desplegar un modelo de frontera con ventana de contexto de 1M tokens en hardware más modesto, a costa de una degradación medible en calidad. El repositorio acumula 78.618 descargas y 3 likes, con licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con componentes SSM y proyecciones latentes; etiquetado como "mistral" y "nemochonk" |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (según la model card del modelo base) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; expertos MoE desde MXFP4_MOE hasta IQ1_S calibrado con imatrix; atención, SSM, proyecciones latentes y embeddings en Q8_0 a Q5_K |
| Idiomas soportados | no disponible (la model card base menciona aproximadamente 50 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), con archivos de 1 o 2 shards según la cuantización |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 95,2B parámetros totales con 6,7B activos por token, lo que reduce el coste de inferencia en cargas de alto volumen. La model card del modelo base indica que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition. La variante "Uncensored" ha sido sometida a un proceso de abliteration, que elimina o reduce las direcciones de rechazo en el espacio de activaciones para disminuir las negativas del modelo a peticiones sensibles.

Las cuantizaciones GGUF de este repositorio se han calibrado con imatrix y evaluado frente a la referencia nativa MXFP4 + BF16 mediante llama-perplexity sobre 160×512 tokens en WikiText-2, Mistral v15 chat y texto reservado (held-out). Los expertos MoE enrutados se cuantizan de forma agresiva (hasta IQ1_S), mientras que atención, SSM, proyecciones latentes y embeddings se mantienen en Q8_0 a Q5_K para preservar la fidelidad de las representaciones críticas. El tokenizer es n4-v6, con un vocabulario de aproximadamente 262k tokens. Se soporta un parámetro de reasoning_effort con valores low, high (por defecto) y max.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento configurable (low, high, max).
- Capacidades multimodales de entrada: texto e imagen como entrada, texto como salida.
- Generación de código y matemáticas (evaluado en GSM8K y MMLU).
- Soporte de tool calling y function calling mediante plantilla de chat Jinja (chat_template.jinja).
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de contexto de 1M tokens.
- Capacidades multilingües: la model card base menciona aproximadamente 50 idiomas soportados; los idiomas concretos de esta variante no están disponibles.
- Modo de razonamiento con etiquetas think y cierre controlado del bloque de pensamiento.
- Variante uncensored/abliterated que reduce las negativas del modelo a peticiones.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncamiento.
- Generación de código en producción: soporta tool calling y plantilla Jinja, lo que permite integrarlo en pipelines de CI/CD y agentes de codificación que invocan herramientas externas.
- Análisis de documentos extensos: con 1M tokens de contexto, puede procesar contratos, informes o bases de código completas en una sola pasada sin fragmentación.
- Copilotos multimodales: al aceptar imagen y texto como entrada, es adecuado para asistentes que interpretan capturas de pantalla, diagramas o documentos escaneados y devuelven texto.
- Traducción multilingüe: la model card base declara aproximadamente 50 idiomas soportados, lo que permite usarlo en flujos de traducción y localización.
- Investigación y fine-tuning local: al estar disponible en GGUF con cuantizaciones desde 21,53 GB, investigadores pueden ejecutarlo en hardware consumer o de gama media para experimentación.
- Despliegue en una sola GPU: con 6,7B parámetros activos y cuantización MXFP4_MOE de 53,38 GB, cabe en una H100 o H200 para cargas de alto volumen.
- Sesiones agénticas extendidas: la combinación de contexto de 1M tokens y tool calling permite agentes que ejecutan tareas multi-paso con memoria de largo plazo.

## Benchmarks y rendimiento

La model card proporciona dos conjuntos de datos. El primero evalúa la degradación de las cuantizaciones frente a la referencia nativa MXFP4 + BF16:

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04279 | 91,78% | 7/7 |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06522 | 89,81% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09622 | 87,75% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,35171 | 76,59% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,53645 | 71,01% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,83815 | 64,46% | 5/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,13719 | 58,99% | 5/7 |

El segundo compara la variante Uncensored frente al modelo base, evaluado sobre los archivos MXFP4_MOE con decodificación greedy (temperature=0), reasoning_effort="low", pensamiento cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 21,53 GB (IQ1_S) hasta 53,38 GB (MXFP4_MOE), según la cuantización elegida.
- GPU recomendadas: 1x H100 o 1x H200 en precisión FP8 para el modelo base; las cuantizaciones GGUF permiten GPUs con menos VRAM.
- Cabe en GPU consumer: las cuantizaciones IQ1_S (21,53 GB) e IQ1_M (24,74 GB) caben en GPUs de 24 GB como la RTX 4090; IQ2_XXS (28,21 GB) e IQ2_XS (32,44 GB) requieren GPUs de 32 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server) con b13439 o superior; el repositorio está etiquetado como endpoints_compatible y compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF (este) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base sin cuantizar) |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (referencia nativa MXFP4 + BF16) |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La variante Uncensored/abliterated reduce las negativas del modelo, lo que puede aumentar el riesgo de generar contenido sensible o inapropiado; requiere filtros y políticas de uso en producción.
- La abliteration degrada el rendimiento: MMLU cae 1,82 pp y GSM8K Flex cae 9,78 pp frente al modelo base.
- Las cuantizaciones agresivas (IQ1_S, IQ1_M) muestran una degradación significativa: Mean KL de 1,13719 y 0,83815, con Top-1 de 58,99% y 64,46% respectivamente, y solo 5/7 en answer check.
- Los archivos GGUF no incluyen plantilla de chat; es necesario descargar chat_template.jinja y usar las flags --jinja y --chat-template-file, o las respuestas no se detienen.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en producción.
- La model card base indica que el modelo no está diseñado para diagnóstico médico ni asesoramiento legal.
- Los idiomas concretos soportados por esta variante no están disponibles; la model card base menciona aproximadamente 50 idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas para esta variante.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio de cuantizaciones del modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
