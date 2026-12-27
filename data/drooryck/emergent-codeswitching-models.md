# drooryck/emergent-codeswitching-models

## Resumen

`drooryck/emergent-codeswitching-models` es una coleccion de 278 modelos de lenguaje de estilo GPT-2 publicados por el laboratorio dcml-lab (Rooryck, Kangaslahti, Nayak, Carvalho y Alvarez-Melis) como material reproducible del articulo "Code-Switching Ability Emerges From Bilingual Pre-Training" (arXiv:2612.22901, 2026). No es un modelo unico, sino un conjunto de checkpoints finales de experimentos de leyes de escala sobre el fenomeno del code-switching (alternancia de idiomas dentro de una misma emision) en modelos entrenados de forma bilingue o multilingue.

Los modelos son transformers decoder-only de la familia GPT-2, con tamanos que van desde 11M hasta 817M parametros (con celdas adicionales de 52M, 108M, 232M y 334M) y presupuestos de entrenamiento entre 0,5B y 52B tokens. Todos comparten un tokenizador BPE byte-level de 30.000 entradas y se distribuyen como carpetas independientes dentro del repositorio, cada una con pesos, configuracion y tokenizador.

Su relevancia es metodologica: permiten estudiar cuando y como emerge la capacidad de alternar idiomas en funcion del tamano del modelo, la composicion del corpus y la dosis de texto code-switched, ademas de servir como referencia para investigacion sobre entrenamiento bilingue. No estan ajustados a instrucciones ni a seguridad y no estan pensados para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal language modeling) |
| Parametros totales | Entre 11M y 817M segun el checkpoint (familias 52M, 108M, 232M, 334M, 817M) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | Ingles y aleman (algunos checkpoints con mezclas 50/50, 25/75 o solo un idioma); los tags incluyen "ar" pero la model card solo declara en y de |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas autocontenidas con config y tokenizador BPE byte-level de 30k) |

## Arquitectura y entrenamiento

Todos los checkpoints son transformers decoder-only de tipo GPT-2 con tokenizador BPE byte-level compartido de 30.000 tokens. El repositorio organiza 278 ejecuciones en seis grupos experimentales: una escalera de emergencia con 68 modelos 50/50 ingles-aleman desde 1/20x hasta 1x del presupuesto optimo de Chinchilla (`fig1_emergence_ladder/`); un barrido de escalado N x D con 51 modelos que cruza 7 tamanos (11M-817M) con 7 presupuestos de tokens (0,5B-52B) en regimen bilingue 50/50 (`fig2_scaling_sweep/`); una rejilla de composicion de 22 modelos de 108M (mas cuatro celdas de 52M) que varia los tokens en ingles y aleman entre 0,125B y 5,5B cada uno (`fig3_composition_grid/`); un experimento de sustitucion con 59 modelos de 52M a 334M que inyectan texto code-switched a dosis crecientes dentro de un presupuesto fijo de 2,74B tokens (`fig4_substitution/`); una rejilla de dosis de code-switching por composicion con 71 modelos de 52M, 108M y 232M (`appendix/cs_dose_by_composition/`); y 7 modelos de referencia solo en ingles o solo con TongueSwitcher (`references/`).

El entrenamiento se realizo sobre texto web en ingles y aleman, con datos code-switched generados por TongueSwitcher y dosis controladas (hasta 98M tokens en la rejilla del apendice). Cada checkpoint se nombra como `<tamano>_<datos>_<semilla>` (por ejemplo, `52M_D2.74B_s1` o `en0.5B_de1.37B_cs9.8M_g25`), y `manifest.csv` mapea cada carpeta a su receta exacta, especificada en ficheros YAML del repositorio de codigo. No se indica en la informacion disponible que se aplicara RLHF, DPO ni ningun ajuste por preferencias. La innovacion tecnica principal es la cuantificacion sistematica del code-switching mediante dos metricas propias: Switch BPB y pares minimos ACS.

## Capacidades

- Generacion de texto autoregresiva en ingles y aleman, incluyendo texto con alternancia de idiomas.
- Modelado de lenguaje puro: la tarea de entrenamiento es prediccion del siguiente token, sin ajuste instructivo.
- Reproduccion controlada de fenomenos de code-switching para estudios de emergencia de capacidades.
- Evaluacion mediante metricas especificas del paper: Switch BPB (bits por byte en contextos code-switched) y ACS sobre pares minimos.
- Capacidad de servir como referencia base para comparar dietas de datos bilingues frente a code-switched.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre leyes de escala: usar los 51 checkpoints del barrido N x D para ajustar curvas de rendimiento en code-switching frente a tamanos de 11M a 817M y presupuestos de 0,5B a 52B tokens.
- Estudio de emergencia de capacidades: comparar la escalera de `fig1_emergence_ladder` para determinar en que umbral de tokens o de parametros aparece la alternancia de idiomas.
- Diseno de mezclas de datos: emplear la rejilla de composicion de `fig3_composition_grid` para decidir proporciones optimas de tokens en ingles y aleman en entrenamientos bilingues.
- Validacion de pipelines de generacion sintetica de code-switching: usar `fig4_substitution` para medir el rendimiento frente a dosis crecientes de texto TongueSwitcher (0 a 98M tokens).
- Reproducibilidad de articulos: cargar cualquier checkpoint con `AutoModelForCausalLM.from_pretrained(..., subfolder=...)` y ejecutar los scripts de evaluacion del repositorio dcml-lab/emergent_cs_code.
- Analisis de sesgo linguistico en modelos pequenos: estudiar diferencias de perplexidad y BPB entre modelos 50/50, 25/75 y monolingues de las carpetas `references/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia metricas internas del paper (Switch BPB y pares minimos ACS) y menciona que dos modelos de `fig3_composition_grid` reentrenados en noviembre de 2026 reproducen los valores originales del articulo con una diferencia inferior a 0,005 BPB, pero no se incluyen cifras completas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 para un modelo de 817M; en fp16 o bf16 alrededor de 1,6 GB; los modelos de 11M a 108M ocupan menos de 0,5 GB en fp16. Los valores son estimaciones a partir del numero de parametros, ya que la informacion no proporciona cifras medidas.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM es suficiente para los modelos mas grandes; una RTX 4090 o A100 puede servir como mucho varios checkpoints en paralelo, pero no se requiere hardware de datacenter.
- Cabe en GPU de consumo: si, todos los checkpoints caben en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso en CPU para los tamanos pequenos.
- Opciones de despliegue: carga directa con transformers mediante `AutoModelForCausalLM` y `AutoTokenizer` apuntando al subdirectorio correspondiente; también son compatibles formatos derivados como GGUF o llama.cpp u Ollama si se convierten, aunque no se documentan en la informacion disponible. No hay referencias a vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drooryck/emergent-codeswitching-models | 11M-817M | No disponible | GPT-2 bilingue para code-switching | MIT | Hugging Face |
| GPT-2 de OpenAI | 124M-1,5B | 1.024 tokens | Monoingles de proposito general | MIT | Hugging Face (openai-community/gpt2) |
| GPT-2 aleman (biblioteca regional) | 124M-1,5B | 1.024 tokens | Monoaleman | MIT | Hugging Face |
| TongueSwitcher (referencia sintetica) | No disponible | No disponible | Generacion de texto code-switched | No disponible | Repositorio de datos del paper |

Los modelos de esta coleccion se distinguen de los GPT-2 clasicos por estar entrenados con mezclas bilingues controladas y por existir en pares o series con hiperparametros identicos salvo la variable experimental, lo que permite atribuir diferencias de rendimiento a la dieta de datos. Frente a TongueSwitcher, que es un generador de datos y no un modelo de lenguaje comparable, la coleccion proporciona los modelos entrenados sobre su salida. No se dispone de modelos comparables publicados con las mismas condiciones de experimento en la informacion proporcionada.

## Limitaciones y advertencias

- No estan ajustados a instrucciones: no siguen directrices ni formatos de chat y daran respuestas pobres a prompts conversacionales.
- No estan ajustados a seguridad ni a alineacion; pueden generar contenido inapropiado si se hace prompting directo.
- Los autores declaran explicitamente que no estan pensados para uso en produccion ni downstream.
- Cobertura linguistica limitada a ingles y aleman; no se documenta el idioma arabe aunque figure en los tags.
- Riesgo de alucinacion no evaluado: los modelos son pequenos (11M a 817M) y estan entrenados sobre texto web sin depuracion refinada.
- Faltan ocho modelos `fig4_substitution` (brazo `g25`/`g75`) y nueve modelos grandes solo TongueSwitcher que se perdieron en un borrado de almacenamiento; parte se esta reentrenando y los segundos no se reproduciran.
- El repositorio ocupa 160,9 GB, lo que exige descarga selectiva por subcarpeta; no es practico clonar todo el conjunto sin planificacion de almacenamiento.
- La longitud de contexto no esta especificada en la informacion disponible, por lo que no se puede garantizar su comportamiento en contextos largos.
- Licencia MIT: permite uso comercial y redistribucion sin restricciones de atribucion mas alla de la propia licencia, pero el uso comercial de estos modelos con propositos de generacion de texto real no es recomendable por su calidad y falta de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/drooryck/emergent-codeswitching-models
- Paper: https://arxiv.org/abs/2612.22901
- Repositorio de codigo y evaluacion: https://github.com/dcml-lab/emergent_cs_code
- Datos y dinamicas de entrenamiento: https://huggingface.co/datasets/drooryck/emergent-codeswitching-data
