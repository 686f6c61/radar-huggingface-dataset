# Dave-Lab/Qwen4-35B-A3B-StyleTune-Gufo-GGUF

## Resumen

Qwen4-35B-A3B-StyleTune-Gufo-GGUF es una cuantización GGUF mixta de precisión Q4 del modelo Gryphe/Qwen4-35B-A3B-StyleTune, publicada por Dave-Lab. Se trata de un ajuste de estilo (style-tune) sobre la variante sin censura OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. El modelo está orientado a roleplay, escritura creativa y conversación, con la particularidad de que el finetune de Gryphe solo entrenó la capa `lm_head` (`output.weight`), de modo que la cuantización preserva esa capa en Q8_0 para conservar el ajuste de estilo prácticamente sin pérdida.

La arquitectura es MoE (mixture of experts) con 35B de parámetros totales y aproximadamente 3B activos (según la nomenclatura A3B), e incorpora un cabezal MTP (multi-token prediction) integrado en `blk.40.*` para decodificación especulativa, además de un proyector de visión BF16 opcional (`mmproj-BF16.gguf`) para capacidades multimodales. La cuantización está específicamente adaptada a AMD Strix Halo (`gfx1151`) mediante el runtime Gufo, con una receta de precisión mixta que mantiene en Q8_0 las embeddings, el `lm_head`, la atención, los SSM y los expertos compartidos.

Es relevante porque combina un modelo MoE grande con un runtime y una cuantización optimizados para hardware de consumo con memoria unificada (Strix Halo), permitiendo ejecutar un modelo de 35B en un equipo sin GPU discreta de gran VRAM, con soporte de decodificación especulativa y multimodalidad opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con SSM, atención y cabezal MTP integrado (`blk.40.*`) |
| Parametros totales | 56.376.690.560 (metadatos Hub; nomenclatura 35B) |
| Parametros activos | ~3B (según nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (receta mixta: Q4_K, IQ4_NL, Q6_K, Q8_0, BF16, F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo Q4_K_XL de 36.75 GB + `mmproj-BF16.gguf` de 0.90 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes SSM (state space model) y atención, e incluye un cabezal MTP (multi-token prediction) que actúa como decodificador especulativo integrado (`blk.40.*`). La cuantización conserva las 221 tensores pequeños de mixer, gate e indexer en BF16, las normas en F32 y los expertos enrutados en Q6_K (ffn_down_exps) y Q4_K (ffn_gate_exps / ffn_up_exps), mientras que la tabla PLE/Engram (`per_layer_token_embd.weight`) se cuantiza a IQ4_NL. Todas las 912 tensores se verificaron contra la whitelist de Gufo (`src/families/qwen/qwen4exp_model/weights.cpp`), sin Q5_0, Q4_0 ni IQ* en expertos enrutados.

El proceso de entrenamiento del modelo original no está detallado en la información disponible. Se sabe que el finetune de Gryphe fue un ajuste de estilo narrativo dirigido únicamente a `lm_head`, construido sobre OpenUncensored/Qwen4-35B-A3B-Uncensored (a su vez derivado de Qwen/Qwen4-35B-A3B). La cuantización se generó con `llama-quantize` de llama.cpp (b13492) usando `--allow-requantize --imatrix`, con una importance matrix de 543 chunks × 512 tokens. Se incluye un proyector de visión BF16 opcional (`clip` / `qwen3vl_merger`, 334 tensores: 224 F32 y 110 BF16).

## Capacidades

- Generación de texto conversacional y de escritura creativa, con ajuste de estilo narrativo (style-tune).
- Roleplay y conversación sin censura (variante uncensored).
- Razonamiento con modo de pensamiento (thinking) activable o desactivable; las etiquetas think están soportadas según la model card del modelo base.
- Capacidades multimodales opcionales mediante el proyector de visión BF16 (`mmproj-BF16.gguf`), con soporte de entrada de imágenes.
- Decodificación especulativa integrada mediante el cabezal MTP (`--speculative mtp` en Gufo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está específicamente afinado para escritura creativa y conversación de personajes, con ajuste de estilo en `lm_head` que se preserva en Q8_0 durante la cuantización, lo que permite mantener la voz narrativa del finetune en un modelo MoE de 35B ejecutado en hardware de consumo.
- Escritura creativa asistida: generación de relatos, diálogos y ficción con temperatura recomendada de 1.0, min_p 0.10 y presence_penalty 0.25, ajustes pensados para favorecer la diversidad narrativa sin degradar la coherencia.
- Despliegue en AMD Strix Halo: el modelo está empaquetado específicamente para el runtime Gufo en `gfx1151`, permitiendo servir un modelo de 35B en un equipo con memoria unificada mediante `gufo serve llm`, con decodificación especulativa MTP para reducir latencia.
- Asistente multimodal en local: con el proyector `mmproj-BF16.gguf` se pueden procesar imágenes junto con texto para tareas de descripción, análisis visual o conversación sobre imágenes, todo dentro de un flujo local sin dependencia de la nube.
- Investigación en cuantización de modelos MoE: la receta de precisión mixta (Q8_0 en capas críticas, Q6_K/Q4_K en expertos, IQ4_NL en PLE) y la verificación de 912 tensores contra la whitelist de Gufo sirven como referencia reproducible para cuantizar modelos MoE con cabezales MTP y componentes SSM.
- Evaluación de decodificación especulativa: el cabezal MTP integrado permite medir el impacto del speculative decoding en throughput y latencia sobre hardware Strix Halo, comparando con inferencia estándar sin MTP.
- Prototipado de conversación sin censura en entornos controlados: la variante uncensored facilita experimentación con modelos sin filtros de contenido en investigación de alineación y seguridad, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo Q4_K_XL ocupa 36.75 GB; con el proyector de visión BF16 (0.90 GB) el total es de aproximadamente 37.65 GB. Se requiere memoria suficiente para el modelo más el contexto KV y overhead del runtime.
- GPU recomendadas: AMD Strix Halo (`gfx1151`) con memoria unificada, que es el objetivo explícito de esta cuantización. No se especifican GPU discretas compatibles en la información disponible.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de al menos ~40 GB (como Strix Halo); no cabe en GPU de consumo con 24 GB o menos.
- Opciones de despliegue: Gufo (`gufo serve llm`), con soporte de `--speculative mtp` y `--mmproj` para visión. Al ser GGUF, es compatible con el ecosistema llama.cpp; no se documentan otras opciones de despliegue en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dave-Lab/Qwen4-35B-A3B-StyleTune-Gufo-GGUF | 56.376.690.560 (nomenclatura 35B-A3B) | no disponible | apache-2.0 | GGUF Q4_K_XL | Cuantización para Strix Halo con MTP y visión opcional |
| Gryphe/Qwen4-35B-A3B-StyleTune | no disponible | no disponible | apache-2.0 | BF16 (modelo base) | Finetune de estilo sobre `lm_head` |
| mradermacher/Qwen4-35B-A3B-StyleTune-GGUF | no disponible | no disponible | apache-2.0 | GGUF Q8_0 | Cuantización Q8_0 genérica, fuente de esta receta |
| bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF | no disponible | no disponible | apache-2.0 | GGUF + mmproj | Cuantizaciones con imatrix y proyector de visión |

## Limitaciones y advertencias

- El modelo es una variante uncensored, por lo que puede generar contenido sensible o inapropiado sin filtros; el operador debe aplicar sus propias salvaguardas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- La cuantización Q4_K_XL introduce pérdida de precisión en los expertos enrutados (Q4_K/Q6_K) y en la tabla PLE (IQ4_NL), aunque las capas críticas se mantienen en Q8_0.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe homogéneo.
- El modelo está optimizado para el runtime Gufo en Strix Halo (`gfx1151`); el rendimiento en otras plataformas no está verificado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los finetunes intermedios también son apache-2.0 según la información disponible; conviene verificar las condiciones de cada eslabón de la cadena.
- El número de descargas (7) y likes (0) indica un modelo recién publicado y poco validado por la comunidad.
- El tamaño del repo (37.7 GB) y del archivo principal (36.75 GB) exigen almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Dave-Lab/Qwen4-35B-A3B-StyleTune-Gufo-GGUF
- Modelo base (finetune de estilo): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Q8_0 fuente: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-GGUF
- Importancia matrix y proyector de visión: https://huggingface.co/bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF
- Runtime Gufo: https://github.com/gufo-org/gufo
- llama.cpp: https://github.com/ggml-org/llama.cpp
