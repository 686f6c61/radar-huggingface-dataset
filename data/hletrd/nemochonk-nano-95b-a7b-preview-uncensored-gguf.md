# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF calibradas del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin las capas de rechazo del modelo original) de Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6.700 millones activos por token. El modelo base fue desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition y esta disenado para ofrecer capacidades de nivel frontera con una huella de GPU reducida (una sola H100 o H200).

La relevancia de esta ficha radica en que el repositorio de hletrd permite ejecutar el modelo en hardware mucho mas modesto mediante cuantizaciones que van desde MXFP4 (4,49 bits por peso, 53,38 GB) hasta IQ1_S (1,81 bits por peso, 21,53 GB), con expertos MoE enrutados cuantizados de forma agresiva mientras las capas de atencion, SSM, proyecciones latentes y embeddings se mantienen en Q8_0 a Q5_K. El modelo soporta una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y niveles de esfuerzo de razonamiento ajustables (low, high, max).

El autor del repositorio es hletrd (cuantizaciones derivadas de Xylolabs), con 32.356 descargas y 3 likes en el momento de la consulta. La licencia es la Mistral 5 Ecosystem Open-Weight License, lo que impone restricciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion y componentes SSM; soporte nativo de la arquitectura `nemochonk` en llama.cpp |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base); no se detalla la lista completa |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa precision MXFP4 |
| Tokenizador | n4-v6 (~262.000 tokens de vocabulario); tokenizacion `tekken` de Mistral v15 |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware minimo recomendado (base) | 1x H100 o 1x H200 (FP8) |
| Tamano del repositorio | 246,4 GB |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 95,2B de parametros totales y 6,7B activos por token, lo que reduce el coste de inferencia en cargas de alto volumen. Combina mecanismos de atencion con componentes SSM (state space model) y proyecciones latentes, segun se desprende de la descripcion de las cuantizaciones ("attention, SSM, latent projections, and embeddings stay at Q8_0 to Q5_K"). Los expertos MoE enrutados se distribuyen en precision nativa MXFP4 (4,25 bits), lo que permite que la cuantizacion MXFP4_MOE los mantenga intactos sin reescalado.

El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La variante "Uncensored" es una version "abliterated" que elimina los mecanismos de rechazo del modelo original, con una perdida medida de capacidades en benchmarks (ver seccion de benchmarks). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante GGUF de hletrd aplica cuantizacion calibrada con imatrix sobre los expertos MoE enrutados, mientras mantiene las capas criticas (atencion, SSM, proyecciones latentes y embeddings) en precisiones mas altas (Q8_0 a Q5_K). Requiere una version de llama.cpp con soporte para la arquitectura `nemochonk` (PR #35025 / #35028) y, al usar `llama-server` con la tokenizacion `tekken` de Mistral v15, es necesario pasar los flags `-fit off` y `--special`.

## Capacidades

- Generacion de texto y razonamiento de nivel frontera con solo 6,7B de parametros activos.
- Capacidades multimodales: entrada de texto e imagen, salida de texto.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos largos y sesiones agenticas extensas.
- Esfuerzo de razonamiento ajustable por peticion (low, high, max) para equilibrar latencia y precision.
- Soporte multilingue en aproximadamente 50 idiomas.
- Generacion de codigo, resumen, traduccion y tareas de chat/copiloto segun la model card del modelo base.
- Capacidad de razonamiento multi-paso y flujos agenticos (mencionado en la model card del modelo base).
- Variante "uncensored" / "abliterated": elimina los rechazos del modelo original, lo que permite respuestas sin filtros de contenido.
- No se menciona explicitamente soporte de tool calling / function calling en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 millon de tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar. Los 6,7B de parametros activos reducen el coste por peticion en entornos de alto volumen.
- Generacion de codigo en produccion: con capacidad de generacion de codigo y esfuerzo de razonamiento ajustable, puede integrarse en pipelines de desarrollo para autocompletado, revision y generacion de pruebas, eligiendo el nivel de esfuerzo segun la criticidad de la tarea.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar informes, contratos o libros completos en una sola pasada, con entrada de imagen para documentos escaneados.
- Copilotos multimodales: la entrada de imagen y texto permite construir asistentes que interpretan capturas de pantalla, diagramas o fotografias junto con instrucciones textuales.
- Traduccion multilingue: con aproximadamente 50 idiomas soportados, es adecuado para pipelines de traduccion automatica y localizacion de contenido.
- Flujos agenticos de larga duracion: la combinacion de contexto de 1M tokens y razonamiento multi-paso permite mantener sesiones agenticas extensas con estado acumulado.
- Investigacion y fine-tuning local: al estar disponible en GGUF y con cuantizaciones desde 21,53 GB, investigadores pueden ejecutarlo y ajustarlo en hardware de gama alta de consumo o estaciones de trabajo.
- Generacion de contenido sin filtros: la variante "uncensored" permite casos de uso creativo o de investigacion donde los rechazos del modelo original resultan limitantes, siempre respetando la licencia.

## Benchmarks y rendimiento

### Calidad de cuantizacion (referencia: MXFP4 + BF16 GGUF, `llama-perplexity`, 160x512 tokens)

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check | Archivo |
|---|---:|---:|---:|---:|---:|---|
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04279 | 91,78% | 7/7 | `MXFP4_MOE/` (2 shards) |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06522 | 89,81% | 7/7 | `Q3_K_XL/` (2 shards) |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09622 | 87,75% | 7/7 | `NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ3_XXS.gguf` |
| IQ2_XS | 32,44 GB | 2,73 | 0,35171 | 76,59% | 7/7 | `NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XS.gguf` |
| IQ2_XXS | 28,21 GB | 2,37 | 0,53645 | 71,01% | 7/7 | `NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XXS.gguf` |
| IQ1_M | 24,74 GB | 2,08 | 0,83815 | 64,46% | 5/7 | `NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_M.gguf` |
| IQ1_S | 21,53 GB | 1,81 | 1,13719 | 58,99% | 5/7 | `NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S.gguf` |

Las cuantizaciones por debajo de 4,5 bpw se evaluaron con un chequeo de respuestas codiciosas de 7 prompts y una suite de cordura de 5 prompts.

### Capacidad frente al modelo base (MXFP4_MOE, llama.cpp, decodificacion codiciosa, `reasoning_effort="low"`, thinking cerrado, `max_length=8192`)

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde 21,53 GB (IQ1_S) hasta 53,38 GB (MXFP4_MOE), mas el overhead de la ventana de contexto (la ventana de 1M tokens requiere memoria adicional significativa).
- GPU recomendadas para el modelo base: 1x H100 o 1x H200 en FP8 segun la model card. Con cuantizaciones GGUF, el modelo puede ejecutarse en GPUs con menos VRAM.
- Cabe en GPU de consumo: las cuantizaciones IQ1_S (21,53 GB), IQ1_M (24,74 GB), IQ2_XXS (28,21 GB) e IQ2_XS (32,44 GB) pueden caber en GPUs de consumo de gama alta con 24-32 GB de VRAM (por ejemplo, RTX 4090 de 24 GB para IQ1_S/IQ1_M con contexto reducido) o en configuraciones multi-GPU. Las cuantizaciones de mayor calidad (Q3_K_XL, MXFP4_MOE) requieren 45-54 GB, lo que exige GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (requiere soporte de arquitectura `nemochonk`, PR #35025 / #35028), `llama-server` con flags `-fit off` y `--special` para tokenizacion `tekken`. Tambien compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (este) | 95,2B | 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face |
| Mistral 5 Nano Preview (base) | 95,2B | 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral AI) |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (Xylolabs, sin cuantizar) | 95,2B | 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La variante "uncensored" / "abliterated" elimina los mecanismos de rechazo del modelo original, lo que puede producir contenido inapropiado o inseguro y perdida de capacidades en tareas que dependen de esos filtros.
- Perdida de rendimiento frente al modelo base: -1,82 pp en MMLU, -1,21/-9,78 pp en GSM8K (strict/flex), -0,68 pp en ARC-Challenge, -0,14 pp en HellaSwag y -0,92 pp en IFEval (prompt strict).
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion en la informacion disponible.
- Las cuantizaciones agresivas (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) degradan notablemente la calidad (Mean KL hasta 1,13719 y Top-1 del 58,99% en IQ1_S), por lo que no son recomendables para tareas que requieran precision.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones para uso comercial; es necesario revisar el archivo LICENSE.md del repositorio.
- La model card del modelo base indica que no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin supervision humana.
- Dependencia de una version de llama.cpp con soporte para la arquitectura `nemochonk` (PR #35025 / #35028); versiones anteriores no podran cargar el modelo.
- La ventana de 1M tokens requiere memoria adicional significativa, lo que puede limitar el contexto efectivo en configuraciones de VRAM ajustada.
- No se detalla la lista completa de los aproximadamente 50 idiomas soportados ni sus niveles de calidad por idioma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio del modelo base GGUF (referencia): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/resolve/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/resolve/main/accuracy-by-size.csv
- Repositorio Tensix BFP GPTQ (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- PRs de llama.cpp para arquitectura nemochonk: PR #35025 y #35028 (repositorio llama.cpp)
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
