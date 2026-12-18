# naiss-se/hemma-gemma-4-12b-v0.10

## Resumen

Hemma Gemma-4-12B v0.10 es un modelo de lenguaje de 12.000 millones de parametros (~11,96 B segun los metadatos del Hub) desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden), que parte de `google/gemma-4-12b-it` y aplica un post-entrenamiento en sueco mediante GRPO on-policy con recompensas verificables (RLVR). La version v0.10 se centra en dos objetivos: la reescritura de sueco burocratico (*kanslisvenska*) a lenguaje claro (*klarsprak*) con restricciones deterministas de formato y numero de frases, y la seleccion equilibrada y el conocimiento civico, geografico y literario sueco.

El modelo es relevante porque cubre un nicho poco atendido: la calidad del sueco administrativo y la fidelidad factual en tareas de extraccion y reescritura con salida estructurada (JSON sin preambulos), evaluadas con verificadores deterministas y no solo con jueces LLM. Su pipeline es `image-text-to-text` con arquitectura `gemma4_unified`, lo que indica soporte multimodal de entrada, aunque la model card solo documenta evaluaciones de texto.

La ficha se basa exclusivamente en la informacion publicada en el Hub y en la model card; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4, transformer multimodal de entrada) |
| Parametros totales | 11.959.730.224 (~12 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | sueco (sv) y ingles (en) |
| Licencia | Gemma (heredada de `google/gemma-4-12b-it`) |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 24,0 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-12b-it` y sigue una cadena de post-entrenamiento documentada: `v0.7` → `v0.8-flow` → `v0.9-strict` → `v0.10`. El metodo es GRPO (Group Relative Policy Optimization) on-policy con RLVR, es decir, recompensas calculadas por verificadores deterministicos en lugar de por un modelo juez. En `v0.9-strict` se anadieron verificadores para reescritura de *kanslisvenska* a *klarsprak* con recuento exacto o maximo de frases, ausencia de preambulos y postambulos meta, preservacion factual y extraccion de JSON crudo en sueco; la recompensa de fluidez se condiciona a que se cumplan las restricciones deterministicas (`corr >= 0.99`).

La pasada `v0.10` aplica GRPO on-policy puro con KL alto (`beta = 0.10`) y tasa de aprendizaje `4e-7`, anadiendo tareas de seleccion equilibrada (equilibrio geografico entre Gotaland, Svealand y Norrland, sintesis multiperspectiva bajo encuadres sesgados y preseleccion multisectorial justa) y tareas abiertas de conocimiento civico, geografico, literario e idiomatico sueco, sin deriva por SFT off-policy. El entrenamiento se realizo en el cluster Berzelius (NVIDIA H200) operado por NAISS en el National Supercomputer Centre (NSC), Universidad de Linkoping, financiado por la Knut and Alice Wallenberg Foundation (KAW).

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con pipeline `text-generation` y `conversational`.
- Reescritura de lenguaje administrativo sueco (*kanslisvenska*) a lenguaje claro (*klarsprak*) con restricciones estrictas de formato: numero exacto o maximo de frases, sin preambulos ni comentarios meta.
- Extraccion estructurada con salida JSON cruda en sueco, sin texto envolvente.
- Razonamiento con verificacion de restricciones (RLVR) en tareas de fidelidad factual y preservacion de datos.
- Seleccion equilibrada y sintesis multiperspectiva (equilibrio geografico, preseleccion justa entre sectores).
- Conocimiento civico, geografico, literario e idiomatico sueco.
- Clasificacion y ordenacion de cadenas en sueco con el alfabeto `a-z, a, a, o` (colacion sueca; `StructProxy` 54,5 %).
- Soporte multimodal de entrada declarado por el pipeline `image-text-to-text` y la arquitectura `gemma4_unified`; no se documentan evaluaciones de vision.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Reescritura de textos administrativos para administraciones publicas suecas: el modelo convierte parrafos de *kanslisvenska* en *klarsprak* respetando un numero exacto de frases y sin anadir texto meta, lo que permite integrarlo en un pipeline de publicacion sin revision manual del formato.
- Extraccion de campos a JSON desde documentos oficiales: la salida JSON cruda en sueco, sin preambulos, reduce el trabajo de parseo y hace viable un flujo de ingestion documental automatizado.
- Atencion al ciudadano en sueco: el modelo responde en sueco natural con conocimiento civico y geografico local, adecuado para asistentes de tramites y preguntas frecuentes administrativas.
- Seleccion equilibrada de candidatos o propuestas: las tareas de preseleccion multisectorial justa y equilibrio geografico (Gotaland, Svealand, Norrland) permiten usarlo como apoyo en procesos de shortlisting que exigen representacion territorial.
- Sintesis de opiniones bajo encuadres sesgados: la capacidad de sintesis multiperspectiva sirve para resumir debates o consultas publicas presentando posturas equilibradas.
- Ordenacion y normalizacion de listados en sueco: la colacion con `a-z, a, a, o` (54,5 % en `StructProxy`) lo hace util para tareas de orden alfabetico en catalogos y directorios suecos, aunque con precision limitada.
- Clasificacion y respuesta a preguntas sobre datos abiertos suecos: con un 86,67 % en `sv-open-data` (Kolada y SCB), es adecuado para consultas verificadas sobre estadisticas publicas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Berzelius (NVIDIA H200) con `vLLM`:

| Benchmark | v0.8-flow | v0.9-strict | v0.10 |
|---|---:|---:|---:|
| Rubrica de klarsprak en 60 prompts (juez `gemma-4-31B-it`) | 96,1 / 100 (42 fallos) | 95,8 / 100 (43 fallos) | 96,2 / 100 (41 fallos) |
| ↳ Klarsprak / Gramatica y concordancia / Fidelidad y factualidad | 5,00 / 4,90 / 4,83 | 4,98 / 4,90 / 4,78 | 4,98 / 4,92 / 4,85 |
| ↳ Sensibilidad linguistica e idiomatica / Concision y fluidez | 4,72 / 4,57 | 4,72 / 4,57 | 4,75 / 4,55 |
| Sonda held-out de sueco burocratico estricto y JSON crudo | — | 4 / 4 (100 %) | 4 / 4 (100 %) |
| `sv-open-data` (60 items verificados Kolada y SCB) | 86,67 % (52/60) | 86,67 % (52/60) | 86,67 % (52/60) |
| `EuroEval-Quick-SV` `multi-wiki-qa-sv` (F1, 1 iteracion) | 72,56 | 72,65 | 72,89 |
| `EuroEval-Quick-SV` `suc3` (NER micro-F1, 1 iteracion) | 65,90 | 65,40 | 65,90 |
| `EuroEval-Quick-SV` `swedish-facts` (MCC, 1 iteracion) | 36,42 | 36,42 | 36,42 |
| `EuroEval-Quick-SV` `scala-sv` (MCC, 1 iteracion) | 43,03 | 40,61 | 40,61 |
| `StructProxy` colacion sueca (`a-z, a, a, o`) | — | 53,0 % | 54,5 % |

Nota de la model card: en la compuerta pairwise con juez Kolla Snabbt, `v0.9-strict` supero a `v0.8-flow` con un 65,3 % (7 victorias, 2 derrotas, 9 empates); `v0.10` empató con `v0.9-strict` al 50,0 % en 18 prompts pairwise, pero lo supero en la rubrica de 60 prompts, `suc3`, `multi-wiki-qa-sv` y colacion sueca.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia por tamano, 12 B de parametros en BF16 requieren del orden de 24 GB de pesos, mas cache KV; el ejemplo de despliegue fija `--max-model-len 16384`.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200. No se publican recomendaciones de GPU concretas para produccion.
- Encaje en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 ni en otras tarjetas consumer.
- Opciones de despliegue: `vLLM` documentado en la model card (`vllm serve naiss-se/hemma-gemma-4-12b-v0.10 --trust-remote-code --max-model-len 16384`). No se mencionan llama.cpp, Ollama ni TGI, y no hay cuantizaciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Hemma Gemma-4-12B v0.10 | ~12 B | no disponible (ejemplo con 16384) | Gemma | Post-entrenamiento en sueco con GRPO/RLVR sobre Gemma 4 | Hugging Face (`naiss-se/hemma-gemma-4-12b-v0.10`) |
| `google/gemma-4-12b-it` | ~12 B | no disponible | Gemma | Modelo base instructivo de Google, multilingue | Hugging Face |
| Hemma Gemma-4-12B v0.8-flow | ~12 B | no disponible | Gemma | Version anterior del mismo linaje, sin verificadores estrictos | Hugging Face (`naiss-se/hemma-gemma-4-12b-v0.8-flow`) |
| Hemma Gemma-4-12B v0.9-strict | ~12 B | no disponible | Gemma | Version intermedia con verificadores de klarsprak y JSON | Hugging Face (referenciada en la model card) |

No se han publicado comparativas frente a otros modelos suecos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: la model card menciona tareas de sintesis bajo encuadres sesgados y preseleccion multisectorial justa, lo que indica que el autor detecto sesgos de encuadre y de representacion; no se cuantifica su magnitud residual.
- Riesgo de alucinacion: los resultados en `swedish-facts` (MCC 36,42) y `scala-sv` (MCC 40,61) son bajos, por lo que no es fiable como fuente de conocimiento factual fuera del dominio sueco entrenado.
- Limitaciones de idioma: solo sueco e ingles; no se documenta rendimiento en otras lenguas.
- Restricciones de licencia: hereda la licencia Gemma de `google/gemma-4-12b-it`; el uso comercial esta sujeto a los terminos de la Gemma License, que deben revisarse antes de desplegar.
- Precisión limitada en tareas deterministas: `StructProxy` de colacion sueca se queda en 54,5 %, y la sonda estricta de JSON solo cubre 4 items, por lo que la robustez en produccion no esta demostrada a escala.
- Evaluaciones con tamano reducido: varios benchmarks de `EuroEval-Quick-SV` son de una sola iteracion y la rubrica usa 60 prompts con un juez LLM (`gemma-4-31B-it`), lo que anade varianza.
- Contexto maximo no confirmado: la model card no declara la longitud de contexto nativa; los 16384 tokens provienen del comando de ejemplo de `vLLM`.
- Multimodalidad no evaluada: aunque el pipeline es `image-text-to-text`, no hay resultados de vision publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.10
- Modelo base intermedio: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
- Modelo base original: https://huggingface.co/google/gemma-4-12b-it
- NAISS (National Academic Infrastructure for Supercomputing in Sweden): no disponible en la informacion proporcionada
- Berzelius (NSC, Universidad de Linkoping): no disponible en la informacion proporcionada
