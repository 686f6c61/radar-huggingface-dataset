# mradermacher/AlphaHitchhiker-7B-GGUF

## Resumen

AlphaHitchhiker-7B-GGUF es la version cuantizada en formato GGUF del modelo macadeliccc/AlphaHitchhiker-7B, un ajuste fino (fine-tune) de la familia Mistral de 7.000 millones de parametros. El modelo original fue entrenado mediante SFT (supervised fine-tuning) sobre el dataset migtissera/Hitchhiker utilizando las librerias unsloth y trl, y esta pensado para generacion de texto conversacional en ingles. Esta version concreta la publica mradermacher, un conocido empaquetador de cuantizaciones GGUF de la comunidad, el 22 de diciembre de 2024.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp), con cuantizaciones que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB). El modelo base tiene 7.241.732.096 parametros y licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

No obstante, conviene ser honesto sobre su alcance: se trata de un fine-tune comunitario de nicho, con solo 160 descargas y 1 like en el momento de redactar esta ficha, sin benchmarks publicados ni model card detallada sobre composicion del dataset o proceso de entrenamiento. Es un modelo para experimentacion y prototipado, no para despliegues criticos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, segun tags) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Mistral 7B original soporta 8.192 tokens; no confirmado para este fine-tune) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien existen pesos originales en safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo base AlphaHitchhiker-7B es un fine-tune de la arquitectura Mistral de 7B (transformer decoder-only con atencion por ventanas deslizantes en el modelo original). Segun los tags del repositorio, el entrenamiento se realizo con las librerias unsloth (para eficiencia en memoria) y trl, mediante SFT sobre el dataset migtissera/Hitchhiker. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases adicionales de RLHF o DPO.

La model card del repositorio cuantizado no aporta detalles sobre innovaciones tecnicas del modelo base; se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existe una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/AlphaHitchhiker-7B-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, derivado del ajuste SFT sobre el dataset Hitchhiker.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- Sin capacidades de vision, audio ni modo thinking documentadas.
- Compatible con text-generation-inference (tag en el repo), aunque el formato principal es GGUF para llama.cpp.

## Casos de uso

- Prototipado rapido de chatbots en local: con la cuantizacion Q4_K_M (4,5 GB) se puede desplegar un asistente conversacional en una GPU de consumo o incluso en CPU, ideal para validar ideas antes de invertir en modelos mayores.
- Experimentacion con fine-tuning sobre Mistral: al ser un fine-tune de la familia Mistral 7B con licencia Apache 2.0, sirve como punto de partida o referencia para comparar tecnicas de SFT con unsloth y trl.
- Generacion de texto creativo en ingles: cuentos, descripciones o borradores, aprovechando la naturaleza conversacional del ajuste sobre Hitchhiker.
- Educacion e investigacion sobre cuantizacion: el repositorio ofrece 12 variantes de cuantizacion del mismo modelo, lo que permite estudiar el impacto de la cuantizacion en la calidad de salida (perplejidad, coherencia) con un caso controlado.
- Despliegue en entornos con recursos limitados: la version Q2_K (2,8 GB) permite ejecutar el modelo en equipos con poca VRAM o en CPU, util para demos offline o entornos embebidos.
- Evaluacion comparativa de fine-tunes comunitarios: util para investigadores que estudien la calidad de ajustes derivados de datasets pequenos frente a modelos instruct oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio cuantizado ni los metadatos de Hugging Face incluyen resultados de MMLU, HumanEval, GSM8K ni metricas equivalentes para el modelo base AlphaHitchhiker-7B.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K: ~3 GB (2,8 GB de pesos + overhead de contexto)
  - Q4_K_M: ~5 GB
  - Q5_K_M: ~6 GB
  - Q6_K: ~7 GB
  - Q8_0: ~9 GB
  - f16: ~15 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4-Q6; RTX 4090 o A100/H100 para f16 o para contextos largos con cuantizaciones altas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M; con 8 GB se cubren Q5 y Q6; con 12 GB se puede usar Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-inference (para pesos originales en safetensors). El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI en algunos runners.
- Latencia y throughput: no disponibles. Como referencia orientativa para un 7B en Q4_K_M, cabria esperar decenas de tokens por segundo en una RTX 4090 y unos pocos tokens por segundo en CPU, pero son estimaciones genericas no verificadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AlphaHitchhiker-7B-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF + safetensors | Fine-tune comunitario, sin benchmarks |
| Mistral-7B-Instruct-v0.2 (GGUF) | 7,24 B | 32.768 tokens | Apache 2.0 | GGUF + safetensors | Base oficial, ampliamente evaluado |
| Zephyr-7B-beta (GGUF) | 7,24 B | 32.768 tokens | MIT | GGUF + safetensors | Fine-tune DPO muy popular |
| OpenHermes-2.5-Mistral-7B (GGUF) | 7,24 B | 8.192 tokens | Apache 2.0 | GGUF + safetensors | Fine-tune SFT con buen rendimiento reportado |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Mistral 7B y entrenarse sobre un dataset comunitario, es probable que herede sesgos del corpus original, pero no hay analisis publicado.
- Riesgo de alucinacion: alto en modelos de 7B sin evaluacion especifica; no hay datos de benchmarks que permitan acotar la tasa de alucinacion.
- Limitaciones de contexto e idioma: solo ingles declarado; longitud de contexto no confirmada (probablemente 8K por herencia de Mistral, pero no verificado).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base macadeliccc/AlphaHitchhiker-7B y del dataset migtissera/Hitchhiker por si anaden condiciones adicionales.
- Caveat para produccion: modelo de nicho con muy poca traccion (160 descargas, 1 like), sin benchmarks ni evaluaciones de seguridad; no recomendado para sistemas en produccion sin una evaluacion propia exhaustiva.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/AlphaHitchhiker-7B-GGUF
- Modelo base: https://huggingface.co/macadeliccc/AlphaHitchhiker-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/AlphaHitchhiker-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AlphaHitchhiker-7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/migtissera/Hitchhiker
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
