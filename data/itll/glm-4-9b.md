# ITLL/glm-4-9b

## Resumen
GLM-4-9B es la version abierta de la familia de modelos GLM-4 desarrollada por Zhipu AI (THUDM). Se trata de un modelo de lenguaje de 9.4 mil millones de parametros disenado para generacion de texto, razonamiento, matematicas y codigo, con un rendimiento que segun la model card supera a Llama-3-8B en los benchmarks publicados. Esta ficha concreta corresponde al repositorio ITLL/glm-4-9b, que es la version base (no la variante Chat) del modelo, con soporte de contexto de 8K tokens.

El modelo emplea una arquitectura transformer de tipo GLM (General Language Model) con atencion bidireccional adaptada, y se distribuye bajo la licencia GLM-4. La relevancia de este lanzamiento radica en que ofrece una alternativa de tamano medio (clase 8-9B) con resultados competitivos en MMLU (74.7), C-Eval (77.1), GSM8K (84.0) y HumanEval (70.1), ademas de soporte multilingue declarado de hasta 26 idiomas en la familia GLM-4.

Es importante senalar que la model card disponible describe principalmente la familia GLM-4-9B y su variante Chat; la version base aqui referenciada soporta 8K de contexto (no los 128K de la variante Chat). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un espejo o reupload sin traccion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GLM (familia GLM-4) |
| Parametros totales | 9.399.951.392 (aprox. 9.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (version base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | zh, en (la familia GLM-4 declara hasta 26 idiomas) |
| Licencia | glm-4 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La informacion disponible indica que GLM-4-9B pertenece a la familia GLM-4 de Zhipu AI y utiliza una arquitectura transformer de tipo GLM. El articulo asociado (arXiv:2406.12793, "ChatGLM: A Family of Large Language Models from GLM-130B to GLM-4 All Tools") documenta la evolucion de la familia, aunque la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset para esta version concreta.

La model card menciona que la variante Chat ha sido alineada con preferencias humanas, pero no especifica si se empleo RLHF, DPO u otra tecnica. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal para esta version base. Los datos sobre el proceso de entrenamiento deben considerarse no disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto en chino e ingles (idiomas declarados en los metadatos).
- Razonamiento y conocimiento general, con resultados destacados en MMLU y C-Eval.
- Razonamiento matematico (GSM8K, MATH) y resolucion de problemas cuantitativos.
- Generacion de codigo (HumanEval).
- La familia GLM-4-9B-Chat declara soporte de navegacion web, ejecucion de codigo, tool calling / function calling y razonamiento multi-paso; estas capacidades corresponden a la variante Chat, no necesariamente a esta version base.
- Soporte multilingue ampliado en la familia (hasta 26 idiomas segun la model card), aunque los metadatos de este repositorio solo listan zh y en.
- No se declaran capacidades de vision ni audio para esta version (la variante multimodal es GLM-4V-9B, modelo separado).

## Casos de uso
- Generacion de texto y resumenes en chino e ingles: el modelo puede emplearse para sintetizar documentos y articulos en ambos idiomas, aprovechando su entrenamiento bilingue declarado.
- Asistencia en programacion: con un HumanEval de 70.1, es adecuado para autocompletado de codigo, generacion de funciones y explicacion de fragmentos en pipelines de desarrollo.
- Tutoria y resolucion de problemas matematicos: su rendimiento en GSM8K (84.0) lo hace util para generar explicaciones paso a paso de ejercicios cuantitativos.
- Base para fine-tuning especifico de dominio: al ser una version base, sirve como punto de partida para ajuste supervisado en tareas verticales (legal, sanitario, financiero) en chino o ingles.
- Procesamiento de documentos de hasta 8K tokens: util para analisis de contratos, informes o articulos de longitud media dentro de esa ventana.
- Generacion aumentada por recuperacion (RAG): puede integrarse como generador en sistemas RAG para responder preguntas sobre corpus documentales, con la ventana de 8K como limite practico.
- Experimentacion academica: su tamano de 9.4B permite reproducir experimentos en una sola GPU de gama alta, lo que facilita la investigacion comparativa frente a Llama-3-8B.

## Benchmarks y rendimiento
Resultados publicados en la model card para el modelo base GLM-4-9B frente a alternativas:

| Modelo | MMLU | C-Eval | GPQA | GSM8K | MATH | HumanEval |
|---|---|---|---|---|---|---|
| Llama-3-8B | 66.6 | 51.2 | - | 45.8 | - | - |
| Llama-3-8B-Instruct | 68.4 | 51.3 | 34.2 | 79.6 | 30.0 | 62.2 |
| ChatGLM3-6B-Base | 61.4 | 69.0 | - | 72.3 | 25.7 | - |
| GLM-4-9B | 74.7 | 77.1 | 34.3 | 84.0 | 30.4 | 70.1 |

No se han publicado en la informacion disponible resultados para esta version base en otros benchmarks adicionales.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18-19 GB para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: en torno a 10-11 GB de VRAM.
- En cuantizacion de 4 bits: en torno a 5-6 GB de VRAM, lo que permite ejecucion en GPUs consumer como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para fp16 en una sola tarjeta; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU consumer: si, en cuantizacion 4 u 8 bits en tarjetas de 12-16 GB o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se dispone de pesos GGUF, no confirmados en este repositorio), Ollama (sujeto a disponibilidad de GGUF), transformers con `transformers>=4.44.0` segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4-9B (este) | 9.4B | 8K | 74.7 | 70.1 | glm-4 | Hugging Face |
| Llama-3-8B | 8B | 8K | 66.6 | - | Llama 3 | Hugging Face |
| Llama-3-8B-Instruct | 8B | 8K | 68.4 | 62.2 | Llama 3 | Hugging Face |
| ChatGLM3-6B-Base | 6B | 8K (segun version) | 61.4 | - | ChatGLM3 | Hugging Face |

GLM-4-9B supera a Llama-3-8B y a ChatGLM3-6B-Base en MMLU, C-Eval, GSM8K y HumanEval segun los datos de la model card. La licencia GLM-4 impone condiciones de uso que deben revisarse antes de un despliegue comercial.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar sesgos derivados de los datos de entrenamiento, no cuantificados aqui.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se han publicado tasas de alucinacion para esta version.
- Limitacion de contexto: la version base soporta 8K tokens, muy por debajo de los 128K de la variante Chat o del 1M de GLM-4-9B-Chat-1M.
- Limitacion de idioma: los metadatos solo garantizan zh y en; el soporte de 26 idiomas corresponde a la familia y no esta verificado para esta version base.
- Licencia: la licencia glm-4 es de tipo "other" y puede restringir el uso comercial; es obligatorio revisar el texto de la licencia en el enlace oficial antes de produccion.
- Repositorio espejo: este repositorio (ITLL/glm-4-9b) tiene 0 descargas y 0 likes; se recomienda contrastar con el repositorio oficial de THUDM para garantizar integridad de los pesos.
- Capacidades de agente y tool calling: declaradas para la variante Chat, no confirmadas para esta version base.
- No se dispone de informacion sobre cuantizaciones oficiales ni pesos GGUF en este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ITLL/glm-4-9b
- Repositorio oficial de THUDM (referencia): https://huggingface.co/THUDM/glm-4-9b
- Licencia GLM-4: https://huggingface.co/THUDM/glm-4-9b/main/LICENSE
- GitHub del proyecto: https://github.com/THUDM/GLM-4
- Articulo arXiv: https://arxiv.org/abs/2406.12793
