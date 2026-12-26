# ecogpt/humanizer-mini-9b-FP8

## Resumen

EcoHuman Mini 9B (FP8 Dynamic) es un modelo denso de 9.000 millones de parametros especializado en reescritura de texto ("humanizacion" de borradores generados por IA) en un unico paso. Lo desarrolla EcoGPT, con destilacion realizada por Karsten Palmer a partir del profesor EcoHuman-1 (122,6B) sobre la base Qwen/Qwen3.5-9B.

Su proposito es reescribir borradores de IA para que suenen a escritura humana natural, preservando voz, registro, estructura de parrafos, hechos, cifras, fechas, citas y encabezados. Emplea una plantilla ChatML sin modo de razonamiento (sin etiquetas think), de modo que devuelve la reescritura de forma directa en vLLM, llama.cpp, Ollama, LM Studio y MLX.

El modelo es relevante porque ofrece en 9B unos resultados en la suite de evaluacion del autor similares a los de su profesor de 122,6B (50,0% frente a 48,4% en EcoSlop Joint Pass) con una fidelidad mecanica superior (71,9% frente a 53,1%) y una tasa de retencion de numeros de 0,987. Requiere aproximadamente 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (Qwen/Qwen3.5-9B), cuantizado en FP8 Dynamic con compressed-tensors |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; en el ejemplo de servicio con vLLM se usa `--max-model-len 4096` |
| Tipos de cuantizacion | FP8 Dynamic (este repo); la familia dispone tambien de GGUF, MLX-8bit y MLX-4bit en repos separados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Otra (`other`), con nombre `mrl` (enlace a LICENSE en el repo); condiciones concretas no disponibles en la informacion proporcionada |
| Formato de pesos | safetensors (compressed-tensors); 12,8 GB de tamano de repo |
| Modelo base | Qwen/Qwen3.5-9B; destilado de ecogpt/humanizer-v195b (EcoHuman-1, 122,6B) |
| Plantilla de chat | ChatML sin modo de razonamiento (sin etiquetas think) |
| Pipeline | text-generation |
| Descargas / likes | 119 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3.5-9B a escala de 9,4B de parametros, cuantizado en FP8 Dynamic mediante compressed-tensors. Se trata de un modelo destilado: EcoGPT ha transferido el comportamiento de reescritura de su profesor EcoHuman-1 (122,6B, tambien publicado como humanizer-v195b) sobre la base Qwen3.5-9B.

El entrenamiento se orienta a una tarea concreta de reescritura humanizadora en un unico paso (`K=1`), con una instruccion recomendada que exige conservar estructura de parrafos, elementos numerados o con vinetas, hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, cabeceras de memo o seccion, salvaguardas y verbos modales de atenuacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La plantilla `chat_template.jinja` aplica automaticamente la instruccion de reescritura, por lo que basta pasar el borrador.

## Capacidades

- Reescritura de texto generado por IA para aproximar su estilo al de escritura humana, en un solo paso.
- Preservacion de estructura: parrafos, listas numeradas y con vinetas, encabezados de memo o seccion.
- Preservacion de fidelidad factual: hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y verbos modales atenuantes.
- Mantenimiento de voz, registro y punto de vista del borrador original.
- Control aproximado de longitud (ratio mediano de longitud de 0,978x en la suite de evaluacion del autor).
- Generacion de texto conversacional en ingles mediante plantilla ChatML directa.
- No soporta modo de razonamiento (no emplea etiquetas think).
- No se documenta soporte de tool calling, agentes, vision, audio ni multi-step reasoning.
- Multilingue: solo ingles.

## Casos de uso

- Reescritura de correos y memos internos: recibir un borrador generado con un asistente y devolver una version con tono mas natural, conservando cifras, fechas y nombres, gracias a una retencion de numeros de 0,987 en la evaluacion del autor.
- Redaccion academica de estudiantes: humanizar parrafos de ensayos o trabajos manteniendo la estructura de parrafos y las citas literales, con longitud cercana al original (ratio 0,978x).
- Explicaciones tecnicas y documentacion: pasar borradores de guias o notas tecnicas por el modelo para eliminar marcadores de estilo IA sin alterar comandos, URL ni marcadores de posicion.
- Publicacion de blog o boletines: procesar articulos completos por lotes dentro de una ventana de 4096 tokens, usando vLLM con `--enable-prefix-caching` para amortizar la instruccion fija de reescritura.
- Uso local en portatiles Apple Silicon: desplegar las variantes MLX-4bit (5,06 GB) o MLX-8bit (9,53 GB) en Mac de 16 a 24 GB de memoria unificada, con generacion en Metal a traves de `mlx-lm`.
- Integracion en pipelines editoriales: servir el modelo con vLLM u Ollama y encadenar la reescritura con un detector como ecogpt/dualdet-v3-9b para comprobar la fidelidad mecanica antes de publicar.
- Normalizacion de estilo en contenido de soporte: humanizar respuestas plantilla antes de enviarlas a clientes, manteniendo salvaguardas y verbos modales tal como indica la instruccion certificada.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una suite propia de 64 borradores de IA disjuntos (memos y correos de trabajo, ensayos, prosa academica y explicaciones tecnicas), evaluados en un solo paso (`K=1`) con ecogpt/dualdet-v3-9b como sustituto calibrado, no contra API externas en vivo.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Estricto (Joint + mecanica) | Ratio mediano de longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B FP8 Dynamic | 32/64 (50,0%) | 52/64 (81,2%) | 32/64 (50,0%) | 71,9% | 32,8% | 0,978x | 0,987 |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 8 GB para la variante FP8 actual, segun la propia model card para el 9B de la familia.
- Variantes de menor huella: MLX-4bit de 5,06 GB (Mac de 16 GB) y MLX-8bit de 9,53 GB (Mac de 16 a 24 GB). Tambien existen repos GGUF en la familia.
- GPU de servidor: no se indican recomendaciones concretas (A100, H100); la variante FP8 es compatible con GPU con soporte de FP8 y con vLLM.
- GPU de consumo: cabe en GPU con 8 GB o mas de VRAM; las variantes GGUF y MLX-4bit reducen el requisito.
- Despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-9b-FP8 --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX (`mlx-lm`, con `mlx >= 0.33.0` y `mlx-lm >= 0.32.2` recomendados).
- Rendimiento en Apple Silicon: 48,8 tok/s en un M5 Pro con la variante MLX-4bit y 5,5 GB de pico, segun la model card.
- Trafico estimado en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Desempeno en la suite del autor | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| EcoHuman Mini 9B FP8 (este) | 9,4B | 4096 en el ejemplo de servicio (no declarado) | Joint 50,0%; fidelidad mecanica 71,9%; estricto 32,8% | Other (`mrl`) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoHuman-1-FP8 (profesor) | 122,6B | No disponible | Joint 48,4%; fidelidad mecanica 53,1%; estricto 20,3% | Other (`mrl`, presumiblemente) | Hugging Face (`humanizer-v195b`) |
| EcoHuman Mini 14B | 14B (indicado en la familia) | No disponible | No disponible | Other (`mrl`) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoHuman Mini 27B | 27B (indicado en la familia) | No disponible | No disponible | Other (`mrl`) | Hugging Face, variantes FP8/MLX |

No hay datos de modelos externos comparables a este especialista de humanizacion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo trabaja en ingles; el volcado en otros idiomas no esta documentado.
- La evaluacion procede de un sustituto calibrado propio (dualdet-v3-9b) y no de API de terceros en vivo, por lo que las cifras de EcoSlop no equivalen a puntuaciones reales de GPTZero o Pangram.
- La fidelidad mecanica es del 71,9% y la tasa estricta (Joint + mecanica) del 32,8%: mas de dos tercios de los borradores no superan ambos criterios simultaneamente.
- Riesgo de alucinacion o de omision de detalles: aunque la instruccion pide conservar hechos y cifras, la retencion de numeros no es perfecta (0,987).
- El ejemplo de servicio fija 4096 tokens de contexto; los borradores mas largos pueden truncarse si no se amplia el limite.
- La licencia es `other` con nombre `mrl`; las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el archivo LICENSE antes de desplegar en produccion.
- El modelo no tiene modo de razonamiento y su uso esta limitado a reescritura; no debe emplearse como asistente general sin evaluacion previa.
- Conviene validar con un detector propio el resultado antes de publicar, dado que las cifras de evasion proceden de evaluaciones internas del autor.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector sustituto del autor: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes de la familia: https://huggingface.co/ecogpt/humanizer-mini-9b , https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF , https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit , https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit , https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit , https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Perfil del desarrollador en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (version francesa): https://ecogpt.com/fr
- ecogpt.co (consumo energetico de IA): https://www.ecogpt.co/ y https://www.ecogpt.co/about
- PR de MLX sobre optimizacion de memoria de atencion por ventana: https://github.com/ml-explore/mlx/pull/5214
