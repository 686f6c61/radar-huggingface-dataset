# 0xSero/GLM-5.4-EXL3-3.05bpw

## Resumen

GLM-5.4-EXL3-3.05bpw es una cuantización de alta fidelidad en formato EXL3 del modelo zai-org/GLM-5.4, un transformer de tipo loop (recurrente, con 78 capas físicas y 106 capas efectivas) con arquitectura MoE de 256 expertos, atención MLA, DSA, encoder de visión y cabezal MTP, desarrollado originalmente por Z.AI. La cuantización la ha realizado el usuario 0xSero y está orientada a librería exllamav3, con un presupuesto efectivo de 3,05 bits por peso en el decodificador.

El objetivo de esta ficha es doble: reducir el peso en disco del modelo base (727 GB en MXFP8) hasta 275 GB (un 62,2 % menos) y preservar la fidelidad numérica mediante una receta de bitrate por región y una calibración multi-dominio de 1,11 millones de tokens. El resultado declarado es una SQNR media de 36,80 dB en el decodificador y una KLD mediana de 0,0129 nats sobre un vocabulario de 154.880 tokens.

Es relevante ahora porque permite ejecutar un modelo de clase 744B en hardware con mucha menos memoria que el original, manteniendo módulos críticos sin cuantizar (embeddings, proyecciones KV, routers, normas y el encoder de visión completo) y habilitando decodificación especulativa mediante el cabezal MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con MoE de 256 expertos, MLA, DSA, encoder de visión y cabezal MTP; 78 capas físicas / 106 efectivas |
| Parametros totales | Clase 744B (dato declarado en la model card); número exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (v1.7.5, codebook `mul1`, `--out_scales auto`, `--scaled_hessian`); 3,05 bpw decodificador, 8,00 bpw `lm_head`, 4,08 bpw MTP |
| Idiomas soportados | Inglés (en) y chino (zh); la model card menciona tareas multilingües en la calibración |
| Licencia | `other`, con nombre `glm-5.4` (archivo LICENSE incluido) |
| Formato de pesos | safetensors (39 shards, 275 GB en disco) para exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un Loop Transformer: 78 capas físicas donde la región L26–L53 se ejecuta dos veces por token, dando 106 capas efectivas. Combina atención MLA (Multi-head Latent Attention), enrutamiento disperso DSA, un MoE de 256 expertos con expertos compartidos siempre activos, un encoder de visión y un cabezal MTP para decodificación especulativa. El modelo base se distribuye en MXFP8 (E4M3 con escalas UE8M0).

La cuantización aplica una receta empírica de bitrate por región, calibrada con 534 secuencias (1.106.807 tokens, `cal_cols=4096`) sin solapamiento con el conjunto de evaluación. Los expertos enrutados de la región con bucle (L26–L53) usan Hessianas de afinidad fusionadas en dos pasadas (ciclo 0 y ciclo 1, unas 524.000 filas muestreadas por capa), con asignación 3,0/3,0/3,5 bpw para `gate_proj`/`up_proj`/`down_proj`. Las capas densas L0–L2 se mantienen a 6,0 bpw, las atenciones MLA y el indexador DSA a 6,0 bpw, los expertos compartidos a 6,0 bpw y el `lm_head` a 8,0 bpw. Se preservan sin cuantizar `embed_tokens`, `kv_b_proj`, `indexer.wk`, `loop_region_gate_1_{0,1}`, routers, normas y los 347 tensores de `model.visual.*`. Según la model card, `gate_proj` y `up_proj` comparten bitrate por capa para compatibilidad con los kernels fusionados `BC_BlockSparseMLP` de ExLlamaV3.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y tareas de matemáticas y código (la calibración cubre math/code/multilingual).
- Capacidades multimodales: el encoder de visión se conserva íntegro (347 tensores sin cuantizar).
- Soporte de agentes de navegador (browser-use) y de uso de ordenador (computer-use), con evaluación específica en la model card.
- Formateo estructurado en hilos largos (evaluado en 20 turnos).
- Decodificación especulativa mediante el cabezal MTP (`--mtp_bits 4 --hq 1`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de navegador automatizados: la cuantización mantiene una KLD mediana de 0,0017 nats en tareas browser-use y conserva el encoder de visión, lo que permite procesar capturas de pantalla y decidir acciones en un bucle multi-paso.
- Agentes de uso de ordenador: con KLD de 0,0009 nats en computer-use, el modelo es adecuado para controlar interfaces gráficas donde pequeños errores de formato rompen la ejecución.
- Generación de texto estructurado en hilos largos: la KLD de 0,0000 nats y la concordancia top-1 del 98,07 % en formateo de 20 turnos lo hacen apto para pipelines que producen JSON o Markdown extenso con consistencia entre turnos.
- Asistente conversacional en inglés y chino: el modelo base cubre ambos idiomas y la cuantización preserva routers y normas, que son los módulos más sensibles al cambio de distribución.
- Razonamiento matemático y generación de código: la receta sube el bitrate en las capas densas iniciales (6,64 bpw) y en el `lm_head` (8,0 bpw), que son las regiones que más afectan a la precisión en tareas de razonamiento.
- Despliegue con decodificación especulativa: el cabezal MTP a 4,08 bpw permite acelerar la generación en ExLlamaV3 sin cargar un modelo draft separado.
- Evaluación de cuantizaciones: la receta `recipe.yaml` y la telemetría por capa (SQNR y error coseno) sirven como referencia reproducible para comparar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al modelo base MXFP8:

| Metrica | Valor |
|---|---|
| SQNR media del decodificador (L0–L77) | 36,80 dB (mín. 30,72 dB, máx. 60,78 dB) |
| Error coseno medio | 2,66e-4 (cos 0,99973) |
| SQNR de `lm_head` | 50,97 dB |
| KLD mediana (vocab. 154.880) | 0,0129 nats |
| KLD en formateo de hilo largo | 0,0000 nats |
| KLD en computer-use | 0,0009 nats |
| KLD en browser-use | 0,0017 nats |
| Concordancia top-1 / top-3 / top-5 | 86,07 % / 94,54 % / 96,11 % |
| Concordancia top-1 en formateo de 20 turnos | 98,07 % |
| Tamaño en disco | 275 GB (62,2 % menor que 727 GB en MXFP8) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 275 GB en disco; la VRAM necesaria para inferencia no está indicada en la información proporcionada, pero será del orden del tamaño de los pesos más la caché KV.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño, se requiere un sistema multi-GPU de clase centro de datos.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones habituales de varias unidades.
- Opciones de despliegue: ExLlamaV3 (librería declarada, con kernels `BC_BlockSparseMLP` y soporte MTP). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están indicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xSero/GLM-5.4-EXL3-3.05bpw | Clase 744B (MoE) | No disponible | EXL3, 3,05 bpw, 275 GB | `other` (glm-5.4) | Hugging Face, 0 descargas |
| zai-org/GLM-5.4 (base) | Clase 744B (MoE) | No disponible | MXFP8, 727 GB | `other` (glm-5.4) | Hugging Face |
| Otras cuantizaciones de GLM-5.4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros (0xSero), no oficial de Z.AI; la fidelidad depende de la receta y del corpus de calibración.
- La KLD mediana de 0,0129 nats y la concordancia top-1 del 86,07 % implican deriva acumulable en generaciones largas fuera de los dominios calibrados.
- La calibración cubre dominios específicos (ciberseguridad, sistemas ML, filosofía, agentes de navegador y de ordenador, formateo, matemáticas, código y multilingüe); el rendimiento fuera de esos dominios no está medido.
- Idiomas declarados: inglés y chino; no hay evaluación de otros idiomas.
- La licencia `other` con nombre `glm-5.4` remite al archivo LICENSE; las restricciones comerciales concretas no están detalladas en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Requiere ExLlamaV3 para cargar los pesos; no hay conversión a GGUF ni a otros formatos.
- El tamaño de 275 GB exige hardware multi-GPU de centro de datos; no es desplegable en equipos de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/GLM-5.4-EXL3-3.05bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Paper referenciado en los tags: arxiv:2602.15763
- Receta de cuantización: `recipe.yaml` (incluido en el repositorio)
- Telemetría por capa: `assets/layer_fidelity_3.05bpw.png` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
