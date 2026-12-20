# aimlapi/Mistral-5-Nano-NemoChonk-Uncensored-GGUF

## Resumen
NemoChonk Nano 95B A7B es un modelo de pesos abiertos de Mistral AI, publicado en fase de vista previa, con arquitectura Mixture of Experts (MoE) de 95.192 millones de parametros totales y 6.700 millones activos por token. El checkpoint original admite entrada de texto e imagen y una ventana de contexto de 1.048.576 tokens. Este repositorio concreto, publicado por aimlapi, es una edicion "uncensored" experimental del checkpoint de vista previa, cuantizada a GGUF para ejecucion local con llama.cpp.

La relevancia del modelo radica en su eficiencia: con solo 6.700 millones de parametros activos compite en el indice de inteligencia de Artificial Analysis v5.0.2 (puntuacion 35,7) con modelos mucho mayores, como Inkling 2 Small (594B/17B, 30,7) o Qwen3.8-Flash-Next (125B/6B, 28,2). Esta variante GGUF conserva unicamente el modo texto y limita la secuencia a 2.048 tokens, por lo que no reproduce las capacidades multimodales ni el contexto largo del modelo original.

El repositorio suma mas de 11.000 descargas y ofrece tres niveles de cuantizacion (IQ2_XXS, Q3_K_M y Q4_K_M) con calibracion mediante matriz de importancia (imatrix). La licencia es la mistral-5-ecosystem-open-weight-license, que restringe el uso comercial y requiere revision previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 2.048 tokens en esta cuantizacion GGUF (1.048.576 tokens en el modelo original) |
| Tipos de cuantizacion | IQ2_XXS (28,95 GB), Q3_K_M (47,57 GB), Q4_K_M (59,05 GB, en dos partes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture of Experts de 95,2B parametros totales y 6,7B activos, con soporte multimodal de entrada (texto e imagen) y contexto de 1M tokens. Mistral recomienda su fork de vLLM para servir los pesos originales, con parsers especificos de razonamiento y tool calling (`--reasoning-parser mistral`, `--tool-call-parser mistral`). No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

Esta variante concreta es una edicion "uncensored" experimental del checkpoint de vista previa, cuantizada a GGUF con llama.cpp (PR #35028, probado en el commit 56489a5). Las cuantizaciones Q3_K_M y Q4_K_M estan calibradas con matriz de importancia (imatrix). En IQ2_XXS se mantienen en Q8_0 las proyecciones compartidas, los embeddings y la salida. Las cuantizaciones pierden la entrada de imagen y reducen la ventana a 2.048 tokens.

## Capacidades
- Generacion de texto conversacional en modo chat.
- Razonamiento y resolucion de tareas aritmeticas basicas (verificado con cinco prompts cortos en la model card).
- Traduccion y recuperacion de hechos (verificado en las pruebas del autor).
- Soporte de tool calling y function calling en el modelo original (parsers de Mistral en vLLM); no confirmado en esta cuantizacion GGUF.
- Capacidad multimodal (imagen de entrada) en el modelo original; eliminada en estas cuantizaciones.
- Contexto largo de 1M tokens en el modelo original; limitado a 2.048 tokens en esta variante.
- Modo de razonamiento con etiquetas think en el modelo original (parser de razonamiento de Mistral); no confirmado en la cuantizacion.
- Multilingue: no disponible.

## Casos de uso
- Experimentacion con modelos MoE de gran tamano en hardware de consumo: la cuantizacion IQ2_XXS (28,95 GB) permite cargar un MoE de 95B en una GPU de 48 GB o en configuraciones multi-GPU, algo inviable con los pesos en precision completa.
- Generacion de texto creativo sin filtros de contenido: la edicion uncensored elimina las restricciones de alineacion del modelo base, adecuada para investigacion sobre comportamiento de modelos sin moderacion.
- Evaluacion comparativa de cuantizaciones: disponer de tres niveles (IQ2_XXS, Q3_K_M, Q4_K_M) permite medir la degradacion de calidad frente al modelo original en tareas de aritmetica, traduccion y recuperacion factual.
- Prototipado local de asistentes conversacionales: con llama-server y `--jinja` se levanta un endpoint compatible con la API de OpenAI para integrar en aplicaciones de desarrollo.
- Analisis de sesgos y seguridad en IA: el modelo uncensored sirve como caso de estudio para medir riesgos de alucinacion y contenido no filtrado antes de desplegar variantes en produccion.
- Investigacion sobre eficiencia de MoE: con 6,7B parametros activos, el modelo permite estudiar el rendimiento por parametro activo frente a modelos densos de tamano similar.
- Fine-tuning y destilacion experimental: los pesos GGUF cuantizados pueden servir de base para estudios de adaptacion de bajo rango sobre modelos MoE.

## Benchmarks y rendimiento
Los datos disponibles corresponden al modelo original (stock), no a esta cuantizacion. El autor indica que no volvio a ejecutar los benchmarks.

| Modelo | Total / activos | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| Mistral 5 Nano Preview (Max) | 95,2B / 6,7B | 35,7 |
| Inkling 2 Small | 594B / 17B | 30,7 |
| Qwen3.8-Flash-Next | 125B / 6B | 28,2 |
| Qwen4 35B A3B (xhigh) | 35B / 3B | 24,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks especificos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 29 GB para IQ2_XXS, 48 GB para Q3_K_M y 59 GB para Q4_K_M, mas el overhead de contexto y cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para los pesos originales (Mistral recomienda una H100 o H200 con su fork de vLLM). Para las cuantizaciones GGUF, GPUs de 48 GB (A6000, L40S) o configuraciones multi-GPU.
- En GPU de consumo: IQ2_XXS puede caber en una RTX 4090 de 24 GB solo con offloading parcial a RAM del sistema; Q3_K_M y Q4_K_M no caben en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (PR #35028, commit 56489a5) con `llama-server -m <archivo> -c 2048 -np 1 --jinja`; vLLM fork de Mistral para los pesos originales; endpoint OpenAI-compatible en AI/ML API.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Indice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B (este, GGUF uncensored) | 95,2B / 6,7B | 2.048 tokens (GGUF) | 35,7 (modelo original) | mistral-5-ecosystem-open-weight-license | Hugging Face, AI/ML API |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |

## Limitaciones y advertencias
- La edicion uncensored elimina las restricciones de alineacion del modelo base; puede generar contenido inapropiado, ofensivo o peligroso sin filtros.
- Riesgo de alucinacion no cuantificado en esta variante; la model card solo reporta cinco prompts cortos de prueba.
- Contexto limitado a 2.048 tokens en esta cuantizacion, frente a 1M tokens del modelo original; no apta para tareas que requieran contexto largo.
- Sin capacidad de entrada de imagen en estas cuantizaciones; el modo multimodal del modelo original no esta disponible.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y restrictiva; es obligatorio revisar el texto antes de cualquier uso comercial.
- El modelo es una vista previa (Preview) y una edicion experimental; no hay garantias de estabilidad ni de soporte a largo plazo.
- La cuantizacion IQ2_XXS puede degradar la calidad de forma notable frente a los pesos originales; no se han publicado mediciones de esa degradacion.
- Requiere una version concreta de llama.cpp (PR #35028, commit 56489a5); otras versiones pueden no cargar los archivos correctamente.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aimlapi/Mistral-5-Nano-NemoChonk-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/56489a569ded577e5420cedb839c47f0b338a17a
- Endpoint en AI/ML API: https://aimlapi.com/models/aimlapi-nemochonk-nano-95b-a7b-uncensored
- Catalogo de modelos uncensored de AI/ML API: https://aimlapi.com/uncensored-ai
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
