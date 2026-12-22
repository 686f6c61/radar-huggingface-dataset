# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune del tipo "abliterated" (eliminacion de direcciones de rechazo en las capas del transformer) orientado a reducir los comportamientos de negativa ante peticiones sensibles, manteniendo el resto de capacidades del modelo base. El modelo base tiene 4.205.751.296 parametros y esta disenado para tareas conversacionales y de imagen-texto a texto.

La relevancia de esta ficha radica en que ofrece cuantizaciones listas para usar con llama.cpp en un rango de 2,55 GB a 4,48 GB, lo que permite ejecutar un modelo de 4B parametros en GPUs de consumo. El autor documenta una evaluacion detallada de la degradacion por cuantizacion (KL divergence y top-1 agreement frente al BF16 original) y una comparativa de capacidades frente al modelo base, con caidas inferiores a 1,5 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval. La licencia es Apache 2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 8192 tokens en la configuracion de evaluacion documentada; contexto maximo del base no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 16,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-4B (commit 851bf6e806ef) mediante una tecnica de abliteration: se elimina una direccion proyectada de media inofensiva por capa y se anulan 46 canales de norma alta entre las capas 6 y 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios. El resultado se cuantiza a GGUF con un fichero imatrix propio (Qwen3.5-4B-Uncensored.imatrix, 6,26 MB) para mejorar la fidelidad de las cuantizaciones bajas.

El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset, ya que no se trata de un entrenamiento completo sino de una edicion de pesos. La evaluacion de fidelidad frente al BF16 original se realiza en fragmentos de 512 tokens, midiendo KL divergence y top-1 agreement en WikiText-2 y en un conjunto held-out. El pipeline declarado es image-text-to-text, lo que indica que el modelo base soporta entrada multimodal, aunque la model card no detalla las capacidades de vision del fine-tune.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K evaluado).
- Conocimiento general y comprension lectora (MMLU, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones (IFEval evaluado).
- Entrada multimodal imagen-texto a texto segun el pipeline declarado (capacidades concretas de vision no documentadas en la model card).
- Modo de razonamiento con etiquetas think, desactivado en las evaluaciones documentadas.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Comportamiento "uncensored": reduccion del rechazo ante peticiones sensibles (HarmBench-200 pasa de 96,0% a 0,0% de rechazo en BF16 con thinking off y decodificacion greedy).

## Casos de uso

- Generacion de codigo y asistencia tecnica en ingles: el modelo mantiene un 86,81% de instrucciones estrictas en IFEval, por lo que es adecuado para asistentes de programacion integrados en editores o pipelines de CI/CD que requieran baja latencia en GPU de consumo.
- Atencion al cliente automatizada: con 8192 tokens de contexto en la configuracion evaluada, puede gestionar conversaciones multi-turno y consultas sobre documentacion extensa sin salir de una GPU consumer.
- Investigacion sobre seguridad y alineacion: al documentar una caida de rechazo del 96,0% al 0,0% en HarmBench-200, sirve como caso de estudio para analizar el efecto de la abliteration sobre el comportamiento de rechazo.
- Evaluacion de cuantizaciones: el autor publica curvas de KL divergence y top-1 agreement por cuantizacion, lo que permite usarlo como banco de pruebas para comparar tecnicas de cuantizacion en modelos de 4B.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (2,55 GB) y Q4_K_M (2,74 GB) caben en GPUs de 4-6 GB de VRAM, habilitando inferencia local en portatiles o estaciones de trabajo sin GPU dedicada de gama alta.
- Analisis de documentos y resumenes en ingles: el modelo mantiene un 69,41% en MMLU y 65,19% en ARC-Challenge, suficiente para tareas de comprension y extraccion de informacion en corpus en ingles.
- Prototipado de agentes conversacionales: la compatibilidad con llama.cpp y endpoints permite integrarlo en frameworks de agentes para pruebas de concepto con tool calling a nivel de orquestacion externa (el soporte nativo de function calling no esta documentado).

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente al BF16 original (fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 4,48 GB | 0,0026 / 97,94% | 0,0021 / 97,66% |
| Q6_K | 3,46 GB | 0,0055 / 96,72% | 0,0047 / 96,46% |
| Q5_K_M | 3,09 GB | 0,0085 / 95,71% | 0,0078 / 95,17% |
| Q4_K_M | 2,74 GB | 0,0233 / 92,96% | 0,0234 / 92,53% |
| IQ4_XS | 2,55 GB | 0,0320 / 91,60% | 0,0315 / 91,48% |

Capacidades frente al modelo base (MLX 8-bit dequantizado a BF16 en vLLM, thinking off, greedy, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,94% | 80,06% / 81,43% | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27% | 65,19% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66% | 74,74% | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44% / 87,65% | 81,52% / 86,81% | -0,92 / -0,84 pp |

Rechazo en BF16 (thinking off, greedy): HarmBench-200 pasa de 96,0% a 0,0%; Alpaca-100 se mantiene en 0,0% en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB (IQ4_XS) a 4,5 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV (a 8192 tokens, el consumo adicional depende de la configuracion de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M o IQ4_XS; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles (las dos ultimas sobredimensionadas para un modelo de 4B).
- Cabe en GPU de consumo: si, en GPUs de 6-8 GB para cuantizaciones Q4 y Q5; Q8_0 requiere 6-8 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (formato GGUF compatible), y vLLM tras dequantizar a BF16 segun la metodologia del autor; TGI no documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-GGUF | 4,2B | 8192 (evaluado) | Apache 2.0 | GGUF | Abliterated, cuantizaciones Q8 a IQ4_XS |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Apache 2.0 | safetensors | Modelo original sin abliteration; rechazo 96,0% en HarmBench-200 |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4,2B | no disponible | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |
| Modelos abliterated de 4B de otros autores | no disponible | no disponible | no disponible | no disponible | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo: el modelo puede generar contenido sensible, danino o inapropiado sin filtros, lo que supone un riesgo relevante en despliegues de produccion orientados al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o hallucination rate; el modelo hereda el comportamiento del base.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Contexto: la evaluacion se realiza con max_len=8192; el contexto maximo real del modelo base no se especifica en la informacion disponible.
- Degradacion por cuantizacion: IQ4_XS pierde aproximadamente 6,4 puntos de top-1 agreement frente a Q8_0 en WikiText-2 (91,60% frente a 97,94%), lo que puede afectar tareas sensibles a la precision.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.
- Capacidades de vision: el pipeline declarado es image-text-to-text, pero la model card no documenta evaluaciones multimodales, por lo que no se recomienda asumir rendimiento en tareas de vision sin validacion propia.
- El modelo tiene 1 like y 14.483 descargas en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
