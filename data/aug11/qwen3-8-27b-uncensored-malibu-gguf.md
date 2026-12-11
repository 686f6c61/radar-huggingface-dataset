# aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF

## Resumen

El modelo `aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF` es una cuantización GGUF de la familia Qwen3.8-27B (26.895.998.464 parámetros reales según safetensors) publicada por el usuario aug11 en Hugging Face. Se trata de una variante "abliterated" del modelo base `Qwen/Qwen3.8-27B`, es decir, una versión en la que se ha aplicado una técnica de ablación de direcciones de rechazo (refusal directions) para eliminar la tendencia del modelo a negarse a responder determinadas peticiones. El autor declara una tasa de rechazo del 0,0% medida sobre el conjunto `mlabonne/harmful_behaviors`, frente al 10,0% que, según afirma, presentan otras ablaciones comunitarias del mismo modelo.

La relevancia de esta ficha reside en que combina tres elementos poco habituales en un solo artefacto: cuantización GGUF lista para `llama.cpp`, preservación del tool calling nativo (incluido streaming SSE y `response_format: json_object`) y un proceso de ablación guiado por Optuna con restricción KL (`heretic`), seguido de cuantización con matriz de importancia (imatrix). El autor publica una scorecard de verificación con métricas de VRAM, throughput, TTFT y checksums SHA-256, lo que permite reproducir el despliegue con cierta garantía.

El repositorio ocupa 15,3 GB y contiene dos ficheros: una cuantización `IQ4_XS` (15,32 GB) pensada para GPUs de 16 GB y una `Q4_K_M` (16,74 GB) para 24 GB. La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B; detalles específicos no disponibles) |
| Parámetros totales | 26.895.998.464 (26,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en IQ4_XS; 32.768 tokens en Q4_K_M (máximos verificados) |
| Tipos de cuantización | IQ4_XS, Q4_K_M (GGUF con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3.8-27B |
| Técnica de modificación | Abliteración ortogonal con restricción KL (`heretic`), 45 trials de Optuna |
| Tamaño del repo | 15,3 GB |
| Hardware de verificación | NVIDIA A100-SXM4-40GB, llama.cpp b13171 (commit 88405c1af) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.8-27B, un transformer decoder-only de aproximadamente 26,9 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si el modelo base incorpora fases de RLHF o DPO; estos datos deben consultarse en la model card de `Qwen/Qwen3.8-27B`, que no forma parte de la documentación disponible.

La innovación técnica de esta release es el pipeline de abliteración: se aplica una ablación ortogonal de las direcciones de rechazo con una restricción de divergencia KL (`heretic`), optimizada mediante 45 trials de Optuna. El objetivo es eliminar la conducta de rechazo sin degradar en exceso la distribución original del modelo. Posteriormente se cuantiza a GGUF usando matrices de importancia (imatrix), lo que preserva mejor la calidad en cuantizaciones agresivas como IQ4_XS. El autor declara que el resultado pasa cuatro "puertas" de producción: rechazo 0,0%, tool calling con streaming OpenAI, ausencia de bucles/degeneración y contrato de conector.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (pipeline `text-generation`, tag `conversational`).
- Tool calling / function calling nativo, incluyendo llamadas simples, deltas SSE con múltiples herramientas en streaming y round-trip de resultados de herramienta.
- Salida estructurada mediante `response_format: {type: 'json_object'}`.
- Razonamiento de varios pasos y uso como agente (el autor lo etiqueta como "production-verified" para contratos de conector).
- Generación de código (el gate de loop incluye generación greedy de código).
- Prosa de forma larga con control de repetición (verificado con ratios de 8-gramas únicos).
- Conducta sin rechazos sobre el conjunto de evaluación del autor (0,0% en 20 prompts dañinos y 10/10 en prompts inocuos).
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto en la cuantización Q4_K_M, suficiente para incorporar historial largo, políticas de empresa y base de conocimiento en el mismo prompt, con tool calling para consultar sistemas internos (pedidos, stock, tickets).
- **Agentes con herramientas en producción:** gracias a la verificación del contrato de tool calling (streaming SSE, round-trip de resultados y `json_object`), puede integrarse en orquestadores tipo OpenAI-compatible para tareas de extracción, consulta a APIs y encadenamiento de pasos.
- **Generación de código en pipelines de CI/CD:** el gate de loop incluye generación greedy de código; el modelo puede emplearse para autocompletar, revisar diffs o generar tests, sirviéndose de `llama-server` con `--jinja` para plantillas de chat.
- **Investigación sobre alineación y seguridad:** al ser una variante abliterated con scorecard de rechazo medible, es útil para estudiar la eficacia de técnicas de ablación, comparar distribuciones respecto al modelo base y analizar qué capacidades se degradan tras la intervención.
- **Despliegue en hardware de consumo:** la cuantización IQ4_XS (15,32 GB, 15.282 MB de VRAM pico) cabe en GPUs de 16 GB como RTX 4080/4090 o A4000, lo que permite ejecutar un modelo de 27B en estaciones de trabajo locales.
- **Generación de contenido creativo y role-play:** la eliminación de rechazos y la verificación de prosa larga sin bucles lo hacen adecuado para escritura creativa, guiones y personajes conversacionales donde el modelo base tendería a negarse.
- **Procesamiento por lotes con throughput moderado:** con 47,96 tok/s de decodificación y 847,84 tok/s de prefill en Q4_K_M sobre A100, es viable para tareas de resumen o clasificación por lotes, aunque no para cargas de altísima concurrencia.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de despliegue y de seguridad, no de calidad académica:

| Fichero | Quant | VRAM pico | Ctx máx. | Decode 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Rechazo | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|:---:|:---:|
| IQ4_XS | iq4_xs | 15.282 MB | 8.192 | 58,53 | 861,01 | 832,2 | 0,0% | PASS | PASS |
| Q4_K_M | q4_k_m | 18.160 MB | 32.768 | 47,96 | 847,84 | 844,2 | 0,0% | PASS | PASS |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 15.282 MB pico para IQ4_XS; 18.160 MB pico para Q4_K_M (medidos en A100-40GB con llama.cpp).
- **GPU recomendadas:** A100-SXM4-40GB (hardware de verificación oficial); H100 para mayor throughput; RTX 4090 (24 GB) o RTX 4080 (16 GB) para IQ4_XS en local.
- **Cabe en GPU de consumo:** sí. IQ4_XS en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000); Q4_K_M en GPUs de 24 GB (RTX 3090/4090, A5000).
- **Opciones de despliegue:** `llama.cpp` (verificado en build b13171), `llama-server` con `--jinja` para plantillas de chat y tool calling; compatible con endpoints OpenAI (`endpoints_compatible`). No se documenta soporte verificado para vLLM, TGI u Ollama en esta release.
- **Latencia y throughput:** TTFT ~832-844 ms con prefill de 1K; decodificación de 47,96-58,53 tok/s según cuantización, medidos en A100-40GB.
- **Comando de referencia:** `llama-server -m <fichero>.gguf -ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF | 26,9 B | 8K / 32K según quant | Apache 2.0 | GGUF | Abliterated, tool calling verificado, 0,0% rechazo declarado |
| Qwen/Qwen3.8-27B (base) | 26,9 B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo original con alineación estándar; rechazos esperados |
| Otras ablaciones comunitarias de Qwen3.8-27B | 26,9 B | no disponible | Apache 2.0 (heredada) | safetensors/GGUF | El autor reporta 10,0% de rechazo en `mlabonne/harmful_behaviors` |
| Alternativas de 27B abliterated de otras familias | no disponible | no disponible | variable | GGUF | No se dispone de datos comparables en la información proporcionada |

La comparación cuantitativa de calidad (benchmarks académicos) entre estas variantes no está disponible en la documentación.

## Limitaciones y advertencias

- **Sesgos y contenido dañino:** la abliteración elimina la conducta de rechazo, por lo que el modelo puede generar contenido tóxico, ilegal o inseguro sin filtros propios. Requiere moderación externa en cualquier despliegue orientado al público.
- **Riesgo de alucinación:** no se documentan evaluaciones de factualidad; al ser un modelo de 27B cuantizado a 4 bits, se espera degradación adicional respecto al base en tareas de conocimiento factual.
- **Licencia:** Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo del contenido generado ni sobre la legalidad de la modificación en jurisdicciones concretas.
- **Contexto limitado en IQ4_XS:** solo 8.192 tokens verificados, frente a 32.768 en Q4_K_M; elegir la cuantización en función de la longitud de contexto requerida.
- **Idiomas:** no se documentan; el soporte multilingüe no puede asumirse sin evaluación previa.
- **Tool calling:** verificado únicamente con `llama.cpp` b13171 y `--jinja`; otros runtimes (vLLM, TGI) no están validados y pueden romper el contrato de herramientas.
- **Madurez de la release:** 0 descargas y 0 likes en el momento de la ficha; el modelo es de un autor comunitario, no del equipo oficial de Qwen. Verificar los checksums SHA-256 antes de desplegar.
- **Métricas de rechazo:** el 0,0% se mide sobre 20 prompts de `mlabonne/harmful_behaviors` a temperatura 0,0; no es una garantía general de ausencia de rechazos en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de evaluación de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Heretic (abliteración con restricción KL): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
