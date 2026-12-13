# anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx

## Resumen

MiniCPM5-15B-A2.5B-oQ3h-mlx es una cuantizacion de 3 bits del modelo Mixture-of-Experts MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario anerjy mediante la receta oQ3h de la herramienta oMLX. El modelo resultante ocupa 6,7 GB en disco frente a los 28 GB del original en bfloat16, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada moderada a traves del framework MLX. El checkpoint esta pensado exclusivamente para inferencia en macOS con chips de la serie M.

El modelo base es un MoE con 160 expertos enrutados y top-16 activos, una configuracion que lo hace especialmente sensible a la cuantizacion: segun la propia model card, la cuantizacion uniforme a 4 bits con redondeo simple (RTN) rinde peor que esta receta oQ3h de 3 bits. La receta aplica rotacion de Walsh-Hadamard sobre los tensores de expertos y calibracion con matriz de importancia (oQe) sobre 196 de las 197 capas lineales, preservando mejor el comportamiento del modelo original.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion especifica para MoE con muchos expertos pequenos; por otro, advierte de que la arquitectura `minicpm5_moe` aun no esta soportada en una release estable de oMLX, por lo que requiere la PR #6075 para cargarse. El modelo conserva la licencia Apache-2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (minicpm5_moe), transformer con 160 expertos enrutados, top-16 |
| Parametros totales | 2.904.899.296 (segun safetensors del repo cuantizado) |
| Parametros activos | top-16 expertos por token (el modelo base se denomina A2.5B, lo que sugiere ~2.5B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits oQh para 81 tensores de expertos enrutados (rotacion Walsh-Hadamard, escala por fila); capas restantes en affine mixto 4/5/6/8 bits; group_size 64 |
| Idiomas soportados | no disponible (la calibracion uso `oqe_code_multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con capas MoE: 160 expertos enrutados con activacion top-16 por token, lo que da un ratio de activacion bajo y, en teoria, buen rendimiento por parametro activo. Esta cuantizacion no reentrena el modelo: parte del checkpoint bf16 de OpenBMB y aplica la receta oQ3h de oMLX 0.8.5 (`quantize_oq_streaming` con `level=3`, `group_size=64`, `hadamard=True`, dtype bfloat16). La calibracion usa el dataset integrado `oqe_code_multilingual` con 128 muestras de 512 tokens; la matriz de importancia se aplica a 196 de las 197 capas lineales (solo `lm_head` queda sin ella) y los 12.960 expertos enrutados vieron tokens de calibracion.

La innovacion tecnica clave es la rotacion de Walsh-Hadamard aplicada a los 81 tensores de expertos enrutados apilados, que reduce los valores atipicos antes de cuantizar y permite bajar a 3 bits sin la degradacion catastrofica que sufre el redondeo simple. El resto de capas se mantiene en precisiones mixtas de 4, 5, 6 y 8 bits. Para construir el checkpoint fue necesario apilar los pesos por experto en `switch_mlp` antes de la calibracion; sin ese paso la matriz de importancia no coincide con ningun tensor y el resultado degenera en redondeo simple. No se dispone de informacion sobre el dataset de preentrenamiento original, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmetico basico: la model card reporta acierto en `17·23+144/12 = 403` con `enable_thinking=False`, aunque con derivaciones fisicas incompletas.
- Generacion de codigo y contenido tecnico multilingue (la calibracion uso un corpus code/multilingual, aunque no se detalla el soporte real por idioma).
- Modo thinking configurable mediante `enable_thinking`; el autor recomienda desactivarlo para respuestas cortas.
- Capacidad de ejecucion en Apple Silicon via MLX y exposicion mediante API compatible con OpenAI usando oMLX.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: desarrolladores con un Mac de 16-24 GB de memoria unificada pueden cargar el modelo (6,7 GB) y probar flujos conversacionales sin GPU dedicada ni servicios en la nube.
- Asistente de redaccion tecnica en ingles: el modelo mantiene coherencia en prosa tecnica (perplejidad 19,5 sobre texto held-out) y sirve para borradores y resumenes donde no se exige precision numerica.
- Generacion de codigo exploratoria: util para autocompletar y explicar fragmentos, siempre con revision humana, dado que la cuantizacion introduce errores en razonamiento aritmetico.
- Servicio local con API OpenAI-compatible: mediante oMLX (con la PR #6075 aplicada) se puede levantar un endpoint para integrar en herramientas de desarrollo internas.
- Experimentacion con cuantizacion MoE: investigadores pueden comparar esta receta oQ3h frente a RTN 4 bits y oQ2h/oQ4h usando el mismo script de evaluacion publicado.
- Filtrado y clasificacion de texto en lotes: para tareas de etiquetado o triaje donde el throughput importa mas que la precision exacta, el tamano reducido permite ejecutarlo junto a otros procesos.
- Educacion y demos offline: escenarios sin conectividad donde se necesita un LLM local razonablemente capaz en un portatil Apple.

## Benchmarks y rendimiento

Evaluacion cualitativa publicada por el autor (perplejidad sobre ~2.000 tokens de prosa tecnica en ingles y cuatro prompts con `enable_thinking=False`):

| Build | Tamano | Perplejidad | 17·23+144/12 | copper k_F | Einstein a baja T | Calor electronico (zh) |
|---|---|---|---|---|---|---|
| bf16 (fuente) | 28 GB | 15,0 | 403 ✓ | correcto | correcto | correcto |
| oQ4h | 8,4 GB | 18,8 | 391 ✗ | fallo 3π², inacabado | mayormente correcto | correcto |
| oQ3h (este repo) | 6,7 GB | 19,5 | 403 ✓ | fallo 3π², inacabado | direccion correcta, mecanismo erroneo | mayormente correcto |
| oQ2h | 5,3 GB | 21,6 | 511 ✗ | bucles | direccion erronea | correcto |
| MLX 4-bit RTN (g64) | 7,9 GB | 24,4 | 409 ✗ | bucles | direccion erronea | parcialmente erroneo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La muestra del autor es muy pequena (cuatro prompts y un texto de 2.000 tokens) y la velocidad de decodificacion no se reporta por variar entre ejecuciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~6,7 GB para los pesos mas overhead de MLX; recomendable al menos 16 GB de memoria unificada en el equipo.
- Hardware objetivo: Apple Silicon (serie M1/M2/M3/M4) con MLX. No es compatible con CUDA ni con GPUs NVIDIA sin conversion previa a otro formato.
- GPU consumer: cabe en Mac con 16 GB o mas; en GPUs NVIDIA no aplica este checkpoint (habria que recurrir al modelo base o a otra cuantizacion).
- Despliegue: MLX directo u oMLX 0.8.5 con la PR #6075 aplicada (la release estable no conoce la arquitectura `minicpm5_moe`). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no reportados; el autor indica que la velocidad de decodificacion vario entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-oQ3h-mlx (este) | ~2,9B en safetensors (MoE 160 expertos) | no disponible | 3 bits oQh + mixto 4/5/6/8 | Apache-2.0 | MLX, requiere PR #6075 |
| MiniCPM5-15B-A2.5B (bf16) | 15B nominales / ~2,5B activos | no disponible | bf16 | Apache-2.0 | MLX/transformers |
| MLX 4-bit RTN del mismo base | ~2,9B safetensors | no disponible | 4 bits RTN g64 | Apache-2.0 | MLX |
| oQ2h del mismo base | ~2,9B safetensors | no disponible | 2 bits oQh | Apache-2.0 | MLX |

La comparativa relevante es interna a la familia de cuantizaciones del mismo modelo base: oQ3h ofrece el mejor equilibrio tamano/calidad de la tabla publicada, superando a RTN 4 bits en perplejidad (19,5 frente a 24,4) pese a usar menos bits. No se dispone de datos para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantizacion: el MoE con 160 expertos pequenos pierde precision en derivaciones fisicas y aritmetica incluso en oQ3h; el autor desaconseja su uso para tareas que exijan calculo fiable.
- No cargable en oMLX estable: requiere la PR #6075 (modelo `minicpm5_moe` y tres cambios de routing). Sin ella, la aplicacion estandar falla al descubrir la arquitectura.
- Muestra de evaluacion muy reducida (cuatro prompts y un texto de 2.000 tokens): los numeros de perplejidad deben leerse como orientativos.
- Riesgo de alucinacion y errores de razonamiento superiores al modelo bf16, especialmente en matematicas y fisica.
- Idiomas soportados no documentados; la calibracion fue code/multilingual pero no se garantiza calidad por idioma.
- Formato exclusivo MLX/safetensors: no usable en stacks CUDA sin conversion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la calidad degradada por cuantizacion hace recomendable validar en el dominio concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de soporte MiniCPM5 en oMLX: https://github.com/jundot/omlx/pull/6075
