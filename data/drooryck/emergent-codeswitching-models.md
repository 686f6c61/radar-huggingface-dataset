# drooryck/emergent-codeswitching-models

## Resumen

`drooryck/emergent-codeswitching-models` es una coleccion de 286 modelos de lenguaje de tipo GPT-2 entrenados desde cero para el estudio "Code-Switching Ability Emerges From Bilingual Pre-Training" (Rooryck, Kangaslahti, Nayak, Carvalho y Alvarez-Melis, 2026). El problema que abordan es empirico: caracterizar como emerge la capacidad de alternar idiomas dentro de una misma frase (code-switching) durante el preentrenamiento bilingue, usando un barrido controlado de escalas de parametros, presupuestos de tokens y composiciones de datos.

La coleccion no contiene un unico modelo, sino checkpoints finales organizados por experimento (ladder de datos, barrido N×D, rejilla de composicion de idiomas, sustitucion con dosis de code-switching y referencias). Los tamanos van de 11M a 817M parametros, con presupuestos de tokens de entre 0.5B y 52B, y contexto de entrenamiento de 512 tokens. Todos comparten un tokenizador BPE a nivel de bytes de 30k entradas y se cargan como subcarpetas independientes con `AutoModelForCausalLM.from_pretrained`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer causal) |
| Parametros totales | 11M a 817M segun el checkpoint (modelos disponibles: 52M, 108M, 232M, 334M, 817M y otros) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 512 tokens (`--max-length 512` en la evaluacion oficial) |
| Tipos de cuantizacion | safetensors en precision original; no se publican GGUF ni cuantizaciones reducidas |
| Idiomas soportados | Ingles y aleman (dato de la model card); la metadata de Hugging Face indica solo `en`, discrepancia sin aclarar por el autor |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Se trata de modelos GPT-2 estandar, con tokenizador BPE a nivel de bytes de vocabulario 30.000, entrenados para predecir el siguiente token sin ajuste de instrucciones ni de seguridad. La coleccion descompone el fenomeno del code-switching en cinco experimentos reproducibles: un ladder de datos de 1/20x a 1x del presupuesto optimo de Chinchilla (68 modelos 50/50 ingles+aleman), un barrido de escalado N×D de 7 tamanos por 7 presupuestos de tokens (51 modelos), una rejilla de composicion de idiomas (22 modelos, con cuatro celdas de 52M en las esquinas), sustitucion de datos code-switched en un presupuesto fijo de 2.74B tokens (67 modelos, de 52M a 334M) y una rejilla de composicion cruzada con dosis de code-switching (71 modelos, a 52M/108M/232M). Los 7 modelos de `references/` son referencias monolingues en ingles y solo con TongueSwitcher.

La innovacion tecnica no reside en la arquitectura sino en el diseno experimental y en la infraestructura de evaluacion: metrica Switch BPB (bits-per-byte sobre texto con cambios de idioma), pares minimos ACS y un split held-out sin fugas construido con `data.py ts-leakfree`. Los manifiestos (`manifest.csv`) enlazan cada checkpoint con su receta exacta en los YAML del repositorio de codigo y con el nombre interno de ejecucion original.

## Capacidades

- Generacion de texto autoregresiva en ingles y aleman, con ventana de 512 tokens.
- Produccion de texto con alternancia de idiomas dentro de la frase (code-switching), objetivo central del estudio.
- Evaluacion cuantitativa mediante Switch BPB, BPB monolingue y pares minimos ACS.
- Sincronizacion y reproducibilidad de experimentos de scaling laws (parametros, tokens, dosis de code-switching, semilla).
- No dispone de tool calling, function calling, modo de razonamiento, vision ni interfaz conversacional: no hay ajuste por instrucciones.

## Casos de uso

- Investigacion en scaling laws bilingues: usar pares de checkpoints de `fig2_scaling_sweep/` (por ejemplo 52M frente a 232M con el mismo presupuesto de tokens) para aislar el efecto del tamano en la aparicion de code-switching sin confundirlo con otros factores.
- Analisis de composicion de datos de entrenamiento: los modelos de `fig3_composition_grid/` permiten comparar el efecto de mezclas asimetricas ingles/aleman (de 0.125B a 5.5B por idioma) sobre las metricas de alternancia.
- Estudio de transferencia con datos code-switched: sustituyendo una fraccion fija de tokens por texto de TongueSwitcher en un presupuesto de 2.74B, los checkpoints de `fig4_substitution/` cuantifican el rendimiento frente a la dosis (`cs0` a decenas de millones de tokens).
- Validacion de metodologias de evaluacion: los checkpoints y el codigo `switch_bpb.py score` permiten replicar resultados publicados (Switch BPB, BPB monolingue) y probar variantes de split con `ts-leakfree`.
- Docencia y prototipado de bajo coste: los modelos de 52M y 108M caben en una GPU de consumo y sirven para demostrar fenomenos de bilinguismo emergente con un coste de computo pequeno.
- Estudio de cadenas de custodia y reproducibilidad: `manifest.csv` y las recetas YAML permiten reentrenar un modelo concreto con `slurm/launch.py` y comparar la replica (incluidas las retrenadas tras el borrado de almacenamiento de noviembre y diciembre de 2026).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita valores de Switch BPB para el split reconstruido (por ejemplo, 2.5231 frente a 2.5211 para `fig2_scaling_sweep/52M_D2.74B_s1`) y tolerancias de reproducion de 0.002 a 0.005 BPB, pero no proporciona tablas comparativas con MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de entrenamiento (fp32): entre ~0.05 GB y ~3.3 GB para pesos, segun el tamano (11M a 817M parametros).
- El repositorio completo ocupa 162.6 GB en disco, por lo que conviene descargar subcarpetas concretas en lugar del clon completo.
- Cabe en GPU de consumo (RTX 3060, RTX 4090) para todos los tamanos publicados; contexto de 512 tokens mantiene baja la memoria de las cachés KV.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM` con `subfolder`) es el camino documentado; no se indica soporte verificado de vLLM, TGI, llama.cpp ni Ollama, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparacion con modelos externos; la unica referencia interna son los 7 modelos de `references/` (monolingues en ingles y solo con TongueSwitcher) y las distintas celdas de la propia coleccion.

## Limitaciones y advertencias

- No estan ajustados por instrucciones ni por seguridad; no estan pensados para uso en produccion, tal y como advierte el autor.
- Entrenados exclusivamente con texto web en ingles y aleman; no hay validacion multilingue formal en la model card.
- La metadata de Hugging Face lista solo `en`, mientras la model card declara `en` y `de`; conviene verificar el comportamiento bilingue en produccion.
- Riesgo de alucinacion y sesgos propio de modelos GPT-2 pequenos entrenados sobre texto web, sin mitigaciones documentadas.
- Licencia MIT: permite uso comercial, pero el autor lo desaconseja explicitamente por ser modelos de investigacion.
- Ocho modelos de `fig4_substitution/` (brazo `g25`/`g75`) y dos de `fig3_composition_grid/` fueron retrenados en nov-dic de 2026 tras un borrado de almacenamiento; la rejilla held-out original de TongueSwitcher se perdio y se reconstruyo (6.000 documentos, ~18k palabras de switch).
- Nueve modelos mayores solo entrenados con TongueSwitcher no estan reproducidos.
- El contexto de 512 tokens limita la generacion a ventanas cortas; no apto para conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/drooryck/emergent-codeswitching-models
- Paper (arXiv): https://arxiv.org/abs/2612.22901
- Repositorio de codigo: https://github.com/dcml-lab/emergent_cs_code
- Conjunto de datos (dinamicas de entrenamiento y otros datos): https://huggingface.co/datasets/drooryck/emergent-codeswitching-data
