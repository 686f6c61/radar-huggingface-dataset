# fierceloop/glm

## Resumen

`fierceloop/glm` es una cuantización EXL3 (ExLlamaV3) de `dealignai/GLM-5.3-UNCENSORED-FP8`, a su vez una edición de pesos —sin fine-tuning— de `zai-org/GLM-5.3`. Emplea la arquitectura `GlmMoeDsaForCausalLM` con 753B parámetros totales, 256 expertos enrutados (8 activos más 1 compartido), atención MLA con indexador disperso DSA y 78 capas más una capa MTP (predicción del siguiente token). La cuantización se distribuye en safetensors con formato exl3 a 3,04 bpw y ocupa 273 GiB (292,8 GB de repositorio).

El modelo resuelve el problema de servir un MoE de 753B en hardware limitado: la cuantización a 3 bpw reduce el peso frente al checkpoint FP8 de origen y la capa MTP incluida permite usar decodificación especulativa en TabbyAPI. El autor (fierceloop) no está afiliado a dealignai ni a Z.ai, y la edición "uncensored" procede del checkpoint de dealignai documentada en `CRACK_SURGERY.json`.

La ficha se basa en la model card del repo, el propio README, metadatos del Hub. No se dispone de información sobre idiomas soportados ni sobre la ficha de la versión original de Z.ai en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`GlmMoeDsaForCausalLM`), atención MLA con indexador disperso DSA, 78 capas + 1 capa MTP |
| Parámetros totales | 753B (146.311.635.584 parámetros en metadatos del Hub; el README declara 753B) |
| Parámetros activos | 256 expertos enrutados, 8 activos + 1 compartido (cifra activa exacta no disponible) |
| Longitud de contexto | Hasta 65.536 tokens (`max_seq_len: 65536` en la configuración de servicio; caché compartida de 98.304 tokens) |
| Tipos de cuantización | EXL3 a 3,04 bpw medio (atención y expertos compartidos a 5 bpw, MLP denso a 4 bpw, expertos enrutados a 3 bpw, `lm_head` a 6 bpw, codebook `mul1`); capa MTP: expertos a 4 bpw, atención y experto compartido a 6 bpw, sin calibración |
| Idiomas soportados | No disponible |
| Licencia | MIT (siguiendo las publicaciones upstream de GLM-5.3 y dealignai) |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) sobre un transformer causal con atención MLA (Multi-head Latent Attention) y un indexador disperso DSA (DeepSeek Sparse Attention, según la nomenclatura del identificador de arquitectura `glm_moe_dsa`). El bloque MoE contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. La torre tiene 78 capas más una capa adicional MTP usada para predicción especulativa del siguiente token.

No se han publicado detalles en la información disponible sobre el entrenamiento original de GLM-5.3 (tokens, composición del dataset, RLHF/DPO). La cuantización se realizó con ExLlamaV3 en el commit `d3739fd`, con calibración por defecto de 250 filas x 2048 tokens leídas directamente desde el checkpoint FP8. La versión `UNCENSORED` de dealignai es una edición de pesos, no un fine-tuning, documentada en `CRACK_SURGERY.json`. Fidelidad frente al FP8 de origen (20 filas x 2048 tokens de wikitext-2 test):

| Métrica | Valor |
|---|---|
| KL divergence (quant ‖ FP8) | 0,089 |
| KL divergence (FP8 ‖ quant) | 0,097 |
| KL por token, mediana / p90 | 0,021 / 0,221 |
| Perplexity, quant / FP8 | 3,440 / 3,302 |
| KL mediana donde FP8 top-prob ≥ 0,95 (44 % de tokens) | 0,0011 |

## Capacidades

- Generación de texto conversacional y razonamiento de largo contexto (hasta 65.536 tokens configurados, con caché compartida de 98.304 tokens).
- Llamada a herramientas (tool calling) en formato `glm4_7`, con razonamiento (`reasoning: true`) en la configuración de TabbyAPI.
- Uso como agente multi-paso: el autor lo evaluó en tau2-bench en los dominios airline y retail con un usuario simulado.
- Decodificación especulativa ligera gracias a la capa MTP incluida (`draft_mode: mtp` en TabbyAPI).
- Capacidad de código y matemáticas: no documentada explícitamente en la model card, no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub marca "no disponibles").
- Visión y audio: no soportados (modelo de texto, `pipeline_tag: text-generation`).
- La variante "uncensored" elimina las capas de alineación del checkpoint original, pero no se documenta el alcance exacto en la información proporcionada.

## Casos de uso

- Agentic tool calling en producción: el modelo escribe argumentos de herramienta como texto plano (`<arg_value>...</arg_value>`) y puede integrarse en frameworks que respeten el schema; el autor advierte que el parser `glm4_5` de TabbyAPI (commit `be74bf0`) debe corregirse para mantener como texto las cadenas que parecen números, porque el 70 % de las llamadas falló en tau2-bench retail sin ese arreglo.
- Asistente conversacional de largo contexto: con 65.536 tokens de ventana y caché compartida de 98.304 tokens, puede mantener sesiones extensas sobre documentación técnica o legales sin reenviar el historial completo.
- Generación de narrativa y contenido creativo sin filtros: al ser una edición uncensored, encaja en escenarios de escritura donde los modelos alineados rechazan peticiones (ficción, guiones, exploración creativa).
- Evaluación de ataques de jailbreak y robustez: el checkpoint sirve como referencia para comparar tasas de rechazo y comportamiento de modelos alineados frente a no alineados.
- Investigación sobre cuantización extrema de MoE: la tabla de fidelidad KL/perplexity del repo (sin calibrar y calibrado) permite replicar estudios de compresión de modelos grandes.
- Pipelines de búsqueda aumentada con agentes: la combinación de tool calling y ventana amplia permite orquestar consultas a APIs externas dentro de flujos multi-paso en TabbyAPI o vLLM-like servidores compatibles con EXL3.
- Fine-tuning downstream: la licencia MIT y el formato EXL3 permiten reutilizar los pesos como base, aunque la cuantización 3 bpw no es la mejor base para entrenamiento; se recomienda partir del FP8 original.

## Benchmarks y rendimiento

Evaluación agéntica del autor sobre tau2-bench (Pass^1, temperatura del agente 1,0, top_p 0,95, simulador de usuario y jueces GPT-4.1 con temperatura 0). La referencia es GLM-5.3 stock (no la edición uncensored) servida en FP8 por Z.ai mediante OpenRouter, con el mismo arnés:

| Dominio | GLM-5.3 FP8 stock (Z.ai) | Esta cuantización | Diferencia |
|---|---|---|---|
| airline (50 tareas x 2 trials) | 0,710 ± 0,045 | 0,640 ± 0,048 | -0,070 (~1,1 SE) |
| retail (114 tareas) | 0,504 ± 0,033 (2 trials) | 0,482 ± 0,047 (1 trial) | -0,022 (~0,4 SE) |

Por trial: airline baseline 0,740 / 0,680 frente a cuantizado 0,600 / 0,680; retail baseline 0,465 / 0,544 frente a cuantizado 0,482. El autor señala que ninguna diferencia es estadísticamente significativa con estos tamaños de muestra y que el punto de airline podría ser una pequeña regresión no medida.

Fidelidad frente al FP8 de origen (tabla incluida en la sección de arquitectura): KL 0,089 / 0,097, perplexity 3,440 frente a 3,302 en wikitext-2.

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantización ocupa 273 GiB en disco, por lo que requiere reparto de capas entre GPUs múltiples en la práctica; el autor probó en 8 x A100 40 GB con `gpu_split_auto` y una caché compartida de 98.304 tokens.
- GPU recomendadas: 8 x A100 40 GB como configuración de referencia del autor; configuraciones equivalentes o superiores (H100 80 GB, A100 80 GB) permiten menos GPUs.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) ni en consumer de gama alta con 3 bpw; incluso repartido entre varias consumer requiere verificar el soporte de multi-GPU de exllamav3 (no documentado en la info disponible).
- Opciones de despliegue: TabbyAPI con backend `exllamav3` (configuración exacta del autor en la model card), con MTP drafting (`draft_mode: mtp`), `tool_format: glm4_7` y `reasoning: true`. Otros servidores como vLLM, llama.cpp, Ollama y TGI no soportan EXL3 nativamente según la información disponible (no disponible confirmado).
- Latencia y throughput estimados: no disponibles; no se publican cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `fierceloop/glm` (esta) | 753B totales, 8+1 activos | 65.536 | MIT | EXL3 safetensors (3,04 bpw) | Cuantización uncensored de GLM-5.3 |
| `dealignai/GLM-5.3-UNCENSORED-FP8` | 753B totales | no disponible | MIT (heredada) | FP8 | Modelo base cuantizado; mayor fidelidad pero requiere más VRAM |
| `zai-org/GLM-5.3` | 753B totales | no disponible | MIT | no disponible | Modelo stock alineado; referencia usada en tau2-bench |
| `zai-org/GLM-4.5` y variantes | no disponible | no disponible | no disponible | no disponible | Generación anterior de la familia GLM; no se dan datos comparables en la información |

No hay datos de benchmarks de propósito general para construir comparativas numéricas con otros modelos de la misma categoría. Los únicos números comparables son los de tau2-bench frente a GLM-5.3 FP8 stock, ya mostrados arriba.

## Limitaciones y advertencias

- Sesgos y alineación: al ser una edición uncensored, se han retirado o reducido las capas de seguridad del modelo stock; el autor no documenta el alcance exacto, pero el uso en producción debe asumir respuestas sin filtros de contenido sensible.
- Riesgo de alucinación: no evaluado en la información disponible; el autor solo reporta KL y perplexity frente al FP8.
- Limitaciones de contexto e idioma: el contexto útil depende de la caché (98.304 tokens compartidos en la configuración de prueba); el campo de idiomas del Hub no está poblado.
- Caveat crítico de tool calling: GLM escribe argumentos como texto (`<arg_value>...</arg_value>`); el parser `glm4_5` de TabbyAPI (commit `be74bf0`) hace JSON-decoding de todos los valores sin consultar el schema, convirtiendo IDs, códigos postales y otros parámetros que deberían ser `string` en enteros. Sin el arreglo, aproximadamente el 70 % de las llamadas en tau2-bench retail falló. Es obligatorio corregir el parser antes de usar el modelo para agentes.
- Cuantización a 3 bpw: pérdida medible frente al FP8 (perplexity 3,440 frente a 3,302; KL 0,089), pequeña pero no nula. Para tareas sensibles a exactitud puede ser preferible el FP8 original.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero hereda obligaciones de atribución hacia upstream GLM-5.3 y dealignai. No hay cláusulas adicionales documentadas.
- Reparto de capas: la configuración de referencia necesita 8 x A100 40 GB, con `gpu_split_auto`; no se documenta el soporte en GPUs consumer en multi-GPU.
- Estado del repositorio: 0 descargas y 1 like en metadatos del Hub en la fecha de creación (2026-12-23), lo que sugiere una publicación muy reciente sin validación comunitaria extensa.
- No afiliado a dealignai ni a Z.ai: las atribuciones y responsabilidades de producción recaen en el usuario del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/fierceloop/glm
- Modelo base: https://huggingface.co/dealignai/GLM-5.3-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3
- Fichero `CRACK_SURGERY.json` (referenciado en la model card, copiado del repo de dealignai; URL exacta no disponible)
- ExLlamaV3 (commit `d3739fd`): repositorio no enlazado en la model card; URL no disponible
- TabbyAPI (commit `be74bf0`): repositorio no enlazado en la model card; URL no disponible
- No se han encontrado papers, blogs, demos ni otros enlaces en la información proporcionada.
