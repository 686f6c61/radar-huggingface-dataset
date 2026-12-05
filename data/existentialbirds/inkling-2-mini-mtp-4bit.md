# existentialbirds/Inkling-2-Mini-MTP-4bit

## Resumen

Inkling-2-Mini-MTP-4bit es una extracción cuantizada del módulo de predicción multi-token (MTP, multi-token prediction) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario existentialbirds. No se trata de un modelo generativo completo, sino de un drafter especulativo de tipo DSpark que se ejecuta junto al modelo objetivo para acelerar la decodificación mediante speculative decoding. El checkpoint se ha extraído del fichero mtp.safetensors del modelo base y se ha reconvertido al formato mlx-vlm con el tipo de modelo inkling2_dspark.

El artefacto ocupa 247 MiB tras cuantizar sus tres capas transformer a 4 bits afines (group_size=64), frente a los 635,8 MB del original. Comparte las embeddings y la lm_head con el modelo objetivo en tiempo de ejecución, de modo que su huella efectiva en memoria es reducida. Está pensado para su uso en Apple Silicon mediante la librería mlx-vlm y el servidor MLX, con soporte explícito de decodificación especulativa por bloques (dflash).

Su relevancia es práctica: permite aumentar el throughput de generación del modelo base en cargas de código Python, con una ganancia medida de 46,5 a 54,3 tok/s en un Apple M4 Max de 48 GB, a cambio de un coste de ~57 ms por ronda de borrador. El repositorio declara 317.897.872 parámetros en safetensors y una licencia Apache 2.0, heredada del modelo original de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas (drafter especulativo DSpark, model_type inkling2_dspark) sobre modelo base multimodal |
| Parametros totales | 317.897.872 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín (group_size=64) en las 3 capas transformer; markov_head.* en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de tipo DSpark, compuesto por tres capas transformer cuantizadas a 4 bits afines con group_size=64. La cabeza markov_head se mantiene en su precisión original para preservar la calidad de las predicciones del borrador. En tiempo de ejecución comparte las embeddings y la lm_head con el modelo objetivo existentialbirds/Inkling-2-Mini-mlx-vlm-4bit, por lo que no duplica esos tensores. No se ha realizado entrenamiento adicional: el checkpoint se obtiene por extracción y cuantización del fichero mtp.safetensors del modelo thinkingmachines/Inkling-2-Mini (commit c9d028302cd0f035fdf8e7e91f089a4ce94d2195).

El mecanismo de aceleración es la decodificación especulativa por bloques (dflash): el drafter propone un bloque de tokens que el modelo objetivo verifica en paralelo. El autor recomienda un tamaño de bloque de 5 (~57 ms por ronda, punto de equilibrio en 2,48 tokens por ronda) en lugar de 8 (~100 ms por ronda, punto de equilibrio en 4,35), para limitar el crecimiento de la unión de expertos enrutados a lo largo de las 48 visitas al modelo objetivo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO para este artefacto.

## Capacidades

- Decodificación especulativa: actúa como borrador de tokens para el modelo objetivo Inkling-2-Mini, acelerando la generación verificada por el modelo grande.
- Generación acelerada de código: mejora el throughput en cargas de código Python (54,3 tok/s frente a 46,5 tok/s sin drafter a T=0,6).
- Integración con mlx-vlm: se sirve mediante mlx_vlm.server con los parámetros --draft-model, --draft-kind dflash y --draft-block-size.
- Compartición de embeddings y lm_head con el modelo objetivo, lo que reduce el consumo de memoria.
- No es un modelo autónomo: no genera texto por sí mismo sin el modelo objetivo, no soporta tool calling ni function calling de forma nativa, y no se documentan capacidades de agentes, razonamiento multi-paso ni multimodalidad propias.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Aceleración de servidores de inferencia en Apple Silicon: desplegar mlx_vlm.server con el drafter como --draft-model permite reducir la latencia de generación del modelo objetivo en un Mac con chip M-series, sin cambiar el modelo principal.
- Generación de código en local para desarrollo: en tareas de autocompletado y síntesis de código Python, el drafter eleva el throughput de 46,5 a 54,3 tok/s, lo que mejora la experiencia en asistentes de código ejecutados en portátiles o estaciones Mac.
- Evaluación de técnicas de decodificación especulativa: el checkpoint sirve como referencia reproducible para medir puntos de equilibrio de tokens por ronda y comparar configuraciones de block size en el framework Peregrine.
- Investigación en cuantización de drafters: al incluir la receta exacta (4-bit afín, group_size=64, markov_head en precisión original), es útil para estudiar el impacto de la cuantización en la tasa de aceptación del borrador.
- Prototipado de pipelines de inferencia multimodal: al integrarse con el modelo base Inkling-2-Mini (multimodal), permite experimentar con decodificación especulativa en flujos que combinan texto e imagen, siempre que el modelo objetivo esté desplegado.
- Despliegue con presupuesto de memoria ajustado: con 247 MiB, el drafter añade una huella mínima al servidor, lo que lo hace adecuado para entornos con VRAM o memoria unificada limitada donde no cabe un segundo modelo completo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de throughput realizadas por el autor en un Apple M4 Max de 48 GB:

| Escenario | Sin drafter | Con drafter (block size 5) |
|---|---|---|
| Código Python, T=0,6 | 46,5 tok/s | 54,3 tok/s |
| Prosa de mayor entropía o lotes c4 | 93,3 tok/s | no recomendado (se desaconseja activarlo) |

| Parámetro de configuración | Block size 5 | Block size 8 |
|---|---|---|
| Coste por ronda | ~57 ms | ~100 ms |
| Punto de equilibrio | 2,48 tokens/ronda | 4,35 tokens/ronda |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 247 MiB para el drafter, más la memoria del modelo objetivo Inkling-2-Mini cuantizado a 4 bits (no especificada en la información disponible).
- Hardware de referencia: Apple M4 Max con 48 GB de memoria unificada, único entorno con mediciones publicadas.
- GPU recomendadas: no disponible; el artefacto está empaquetado para mlx-vlm y, por tanto, orientado a Apple Silicon. No se documenta soporte para CUDA ni ROCm.
- ¿Cabe en GPU de consumo? No hay datos para GPU NVIDIA; en Apple Silicon cabe holgadamente dentro de la memoria unificada de un M4 Max.
- Opciones de despliegue: mlx_vlm.server con los flags --draft-model, --draft-kind dflash, --draft-block-size 5 y --prefill-step-size 512; evaluado con el framework Peregrine.
- Latencia y throughput: ~57 ms por ronda de borrador con block size 5; 54,3 tok/s en código Python a T=0,6 y 93,3 tok/s sin drafter en lotes c4.

## Comparativa con modelos similares

No se dispone de información sobre otros drafters especulativos comparables en la documentación proporcionada. La comparación más directa es con el propio módulo MTP sin cuantizar del modelo base:

| Artefacto | Tamaño | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MTP-4bit (este) | 247 MiB | 4-bit afín (group_size=64) | Apache 2.0 | Hugging Face, mlx-vlm |
| mtp.safetensors de Inkling-2-Mini | 635,8 MB | Original | Apache 2.0 | Repositorio del modelo base |

No disponible para el resto de criterios (contexto, rendimiento en benchmarks estándar, otros drafters comparables).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo existentialbirds/Inkling-2-Mini-mlx-vlm-4bit para funcionar; por sí solo no genera texto.
- Solo inglés según la model card; no se documentan capacidades multilingües.
- La aceleración depende del dominio: gana en código Python a T=0,6, pero el autor desaconseja activarlo en prosa de mayor entropía o en lotes c4, donde el rendimiento sin drafter es superior (93,3 tok/s).
- La cuantización a 4 bits puede reducir la tasa de aceptación del borrador; no se publican métricas de aceptación ni de degradación de calidad.
- Riesgo de alucinación: inherente al modelo objetivo; el drafter no lo mitiga y puede propagar tokens incorrectos que el verificador debe rechazar.
- Restricciones de uso: aunque la licencia es Apache 2.0, el uso está sujeto a la Model Acceptable Use Policy de Thinking Machines Lab; conviene revisar las notas de seguridad y la documentación de datos de entrenamiento del modelo original.
- Entorno de ejecución restringido a mlx-vlm y Apple Silicon; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Repositorio con 158 descargas y 0 likes en el momento de la consulta; ecosistema de validación limitado.
- No se dispone de información sobre longitud de contexto, sesgos conocidos ni latencia en hardware distinto al M4 Max de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-MTP-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo objetivo cuantizado: https://huggingface.co/existentialbirds/Inkling-2-Mini-mlx-vlm-4bit
- Framework Peregrine: https://github.com/existential-birds/peregrine
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
