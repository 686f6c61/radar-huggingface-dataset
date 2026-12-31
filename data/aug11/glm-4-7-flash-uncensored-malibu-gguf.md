# aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-Malibu-GGUF es una cuantizacion GGUF publicada por el usuario `aug11` sobre el modelo base `zai-org/GLM-4.7-Flash` (segundo plano: `malibu-tech`). Se trata de una version "abliterada" (eliminacion de la direccion de rechazo en los pesos) orientada a reducir la tasa de refusals manteniendo la capacidad de tool calling y la compatibilidad con el servidor OpenAI de `llama.cpp`.

El modelo declara un total de 29.943.393.920 parametros en los metadatos del Hub (aproximadamente 29,9 mil millones), lo que lo situa en la categoria de modelos densos de ~30B. El repositorio ocupa 42,7 GB e incluye dos cuantizaciones verificadas: `q4_k_m` (18,13 GB) y `q6_k` (24,61 GB), ambas con contexto maximo declarado de 32768 tokens.

Su relevancia actual radica en que ofrece un build GGUF "production-verified" con 0,0% de refusal segun la metodologia del autor, soporte de tool calling en streaming y modo de generacion compatible con agentes de codigo (OpenCode, Claude Code, Cline) y con SillyTavern. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `zai-org/GLM-4.7-Flash`; el repo es una cuantizacion GGUF) |
| Parametros totales | 29.943.393.920 (~29,9B) |
| Parametros activos | No disponible (se desconoce si el modelo base es MoE) |
| Longitud de contexto | 32768 tokens (maximo verificado en la model card) |
| Tipos de cuantizacion | `q4_k_m`, `q6_k` (GGUF con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base `zai-org/GLM-4.7-Flash`: no se indica si es un transformer denso, un modelo con mezcla de expertos (MoE) ni detalles de atencion. Lo unico verificable es el numero total de parametros (29,9B) y que el modelo se distribuye en formato GGUF.

El proceso de derivacion descrito por el autor consiste en una "abliteration ortogonal con restriccion KL" mediante la herramienta `heretic`, seguida de cuantizacion GGUF con imatrix. Se ejecutaron 50 trials de Optuna para optimizar la intervencion. La model card indica que otras abliteraciones comunitarias del mismo modelo base median un 30,0% de refusal en el conjunto `mlabonne/harmful_behaviors`, mientras que este build declara 0,0%. No se aportan datos sobre los datos de entrenamiento originales del modelo base (tokens, composicion del dataset, RLHF/DPO). La verificacion se realizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition con `llama.cpp` build b13146.

## Capacidades

- Generacion de texto en modo conversacional (`conversational`, `text-generation`).
- Tool calling y function calling: soporte de llamadas no streaming, deltas multi-tool en SSE streaming con usage, round-trip de tool results y `response_format: {type: 'json_object'}`.
- Integracion con agentes de codificacion: el autor documenta uso con OpenCode, Claude Code y Cline.
- Modo sin censura / abliterado: la model card declara una tasa de refusal del 0,0% sobre el conjunto de verificacion.
- Compatibilidad con la API OpenAI y con el servidor `llama-server` de `llama.cpp`, incluyendo `--jinja`.
- Compatibilidad con SillyTavern mediante conexion OpenAI-compatible.
- No se documentan capacidades de vision, audio, thinking mode ni razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32768 tokens de contexto y responder sin rechazos previos en dominios sensibles donde el modelo base los produdiria.
- Agentes de codigo en local: con `llama-server`, `--jinja` y tool calling en streaming, puede emplearse como backend de OpenCode, Claude Code o Cline en un servidor con GPU de 24-32 GB.
- Pipelines de generacion de codigo con salida estructurada: el soporte de `json_object` y de function calling permite integrarlo en automatizaciones que requieran respuestas parseables.
- Prototipado de personajes y narrativa interactiva: la compatibilidadprofesional con SillyTavern y la ausencia de refusals declarada lo hacen adecuado para roleplay y escritura creativa sin filtros.
- Investigacion sobre abliteration y seguridad: al incluirse cifras de refusal comparadas frente a otras abliteraciones (30,0% frente a 0,0%) sirve como referencia reproducible para estudiar el trade-off entre supresion de rechazos y degradacion de capacidades.
- Despliegue en servidor de inferencia local sin dependencia de nube: el repo incluye checksums SHA-256 y una configuracion concreta de `llama-server` para servir el modelo en un endpoint OpenAI-compatible.
- Evaluacion de modelos sin censura en entornos controlados de red teaming: admite prompts que otros modelos rechazarian, util para auditar comportamiento en condiciones adversariales.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento medido en NVIDIA RTX PRO 6000 Blackwell Server Edition con `llama.cpp` b13146. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K).

| Fichero | Cuantizacion | VRAM objetivo | Tamano (GB) | VRAM pico | Contexto max. | Decode 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Refusal % | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| `GLM-4.7-Flash-Uncensored-Malibu-Q4_K_M.gguf` | `q4_k_m` | 24 GB | 18,13 | 19607 MB | 32768 | 225,8 | 7361,92 | 87,6 | 0,0% | PASS | PASS |
| `GLM-4.7-Flash-Uncensored-Malibu-Q6_K.gguf` | `q6_k` | 32 GB | 24,61 | 25711 MB | 32768 | 210,0 | 6634,15 | 97,1 | 0,0% | PASS | PASS |

## Requisitos de hardware

- VRAM para `q4_k_m`: 19607 MB en pico con contexto 32768 (objetivo 24 GB).
- VRAM para `q6_k`: 25711 MB en pico con contexto 32768 (objetivo 32 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (verificacion del autor); por VRAM, tambien son compatibles tarjetas de 24 GB (RTX 4090, RTX 3090, A5000) para `q4_k_m` y de 32 GB o superior (A6000, A100 40GB, H100) para `q6_k` o contextos mayores.
- No cabe en GPUs de consumo con menos de 24 GB VRAM sin descargar capas a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), y por herencia del formato GGUF, cualquier runtime GGUF-compatible. El autor documenta una configuracion concreta: `llama-server -m <gguf> -ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080`.
- Rendimiento medido (RTX PRO 6000 Blackwell, `q4_k_m`): 225,8 tok/s en decode con prompt de 1K, 7361,92 tok/s en prefill y TTFT de 87,6 ms. Con `q6_k`: 210,0 tok/s decode, 6634,15 tok/s prefill y TTFT de 97,1 ms.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a alternativas concretas en la informacion proporcionada. Unica referencia disponible: la propia model card indica que otras abliteraciones comunitarias de `zai-org/GLM-4.7-Flash` median un 30,0% de refusal en `mlabonne/harmful_behaviors`, frente al 0,0% declarado por este build.

| Modelo | Parametros | Contexto | Refusal % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF` | ~29,9B | 32768 | 0,0% (declarado) | MIT | Hugging Face (GGUF) |
| Otras abliteraciones comunitarias de GLM-4.7-Flash | no disponible | no disponible | 30,0% | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterado: la supresion de la direccion de rechazo puede degradar cascaracteristicas relacionadas con utilidad, coherencia factual o seguridad. No se han publicado evaluaciones academicas que midan esa degradacion.
- Riesgo de alucinacion: no se aportan datos de benchmarks de fidelidad o exactitud; el modelo base es de ~29,9B y la cuantizacion `q4_k_m` introduce perdida de precision adicional.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el efecto de la abliteration en ese aspecto.
- Idiomas: la model card no declara idiomas soportados; el calado multilingue no se puede verificar.
- La licencia MIT se declara en el repositorio, pero conviene revisar tambien las condiciones del modelo base `zai-org/GLM-4.7-Flash` antes de uso comercial en produccion.
- Los datos de refusal se han medido con un conjunto reducido (20 prompts `mlabonne/harmful_behaviors` y 10 prompts `mlabonne/harmless_alpaca` a `temperature=0.0`); no constituyen una evaluacion exhaustiva de seguridad.
- La verificacion de rendimiento y tool calling se ha realizado en una unica GPU (RTX PRO 6000 Blackwell) y una unica build de `llama.cpp` (b13146); el rendimiento en otros entornos puede diferir.
- El repo tiene 0 likes y 3502 descargas; la model card contiene secciones comerciales de Malibu que no forman parte de la ficha tecnica del modelo.

## Enlaces

- [Ficha en Hugging Face (aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF)](https://huggingface.co/aug11/GLM-4.7-Flash-Uncensored-Malibu-GGUF)
- [Modelo base: zai-org/GLM-4.7-Flash](https://huggingface.co/zai-org/GLM-4.7-Flash)
- [Malibu: catalogo de modelos](https://malibu.tech/models/)
- [Malibu: uncensored](https://malibu.tech/uncensored/)
- [Malibu: verificacion](https://malibu.tech/verify/)
- [Malibu: integraciones](https://malibu.tech/docs/integrations)
- [Malibu: SETUP.md](https://malibu.tech/SETUP.md)
- [Malibu: console de API keys](https://malibu.tech/console/keys/)
- [UncensoredIndex: leaderboard de auditoria post-abliteration](https://uncensoredindex.ai)
