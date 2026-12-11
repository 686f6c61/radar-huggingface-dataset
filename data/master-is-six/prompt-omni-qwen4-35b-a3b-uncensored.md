# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre una arquitectura MoE (mixture of experts) con 55.964.637.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo "A3B" y la propia model card. Su proposito declarado es actuar como "director de prompts visuales" para motores de generacion de imagenes (MOSS-Image, NovelAI V5, Krea 2, Anima y Flux), combinando esa especializacion con un post-entrenamiento orientado a eliminar rechazos ("uncensored", "abliterated", "zero-refusal").

El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para ejecutarse con la libreria transformers, con pesos en safetensors. El autor publica variantes adicionales en otros repositorios (GGUF, FP8, W4A16-FP8PLE, MLX 4-bit y 6-bit) para adaptarse a distintos entornos de hardware, aunque en el momento de redactar esta ficha esos repositorios aparecen marcados como pendientes de actualizacion a la version dual-mode uncensored.

La relevancia actual del modelo radica en dos factores: por un lado, la eficiencia de una arquitectura MoE que activa solo una fraccion de sus parametros, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente; por otro lado, su orientacion explicita a la ausencia de rechazos y a la generacion de prompts visuales detallados, un nicho con demanda creciente entre creadores que trabajan con pipelines de imagen generativa. El autor reporta ademas resultados de evaluacion propios que situan el modelo cerca del rendimiento del modelo base en pruebas academicas mientras mantiene el comportamiento especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text; tag de arquitectura `qwen4_moe` |
| Parametros totales | 55.964.637.040 (55,96 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo "A3B"; no se detalla el reparto exacto por experto) |
| Longitud de contexto | No disponible (la model card menciona una prueba "State-Ledger 16K", lo que sugiere soporte de al menos 16.384 tokens, pero no se confirma la ventana oficial) |
| Tipos de cuantizacion | BF16 (repo principal); el autor publica variantes GGUF con imatrix, FP8, W4A16-FP8PLE, MLX 4-bit y MLX 6-bit en repositorios separados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF, MLX y FP8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con capacidad multimodal (procesamiento de imagen y texto). El ajuste fino realizado por master-is-six se presenta como un post-entrenamiento orientado a dos objetivos: la especializacion en generacion y direccion de prompts para motores de imagen (MOSS-Image, NovelAI V5, Krea 2, Anima y Flux) y la eliminacion de rechazos mediante tecnicas de "abliteration" y "dual-mode uncensored". La model card describe dos modos de operacion: un modo directo (sin razonamiento explicito) y un modo de razonamiento con etiquetas think, que el autor evalua por separado.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor menciona que el modelo fue "re-forged" sobre una base denominada "v3.3 champion" con un 89,33% de rendimiento reportado, pero no se detalla la metodologia de entrenamiento mas alla de la referencia a post-entrenamiento y abliteration. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal mas alla de lo que hereda del modelo base Qwen4.

## Capacidades

- Generacion de texto y razonamiento en dos modos: modo directo y modo de razonamiento con etiquetas think.
- Generacion y direccion de prompts visuales para motores de imagen como MOSS-Image, NovelAI V5, Krea 2, Anima y Flux, con enfasis en iluminacion, camara, anatomia y compilacion de estilos.
- Procesamiento multimodal image-text-to-text: acepta imagenes como entrada junto con texto.
- Comportamiento "uncensored" y "zero-refusal": el autor reporta tasas de rechazo muy bajas en conjuntos de prompts adversarios.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo de razonamiento.
- Capacidad de vision nativa preservada del modelo base, segun la model card.

## Casos de uso

- Direccion de prompts para generacion de imagenes: el modelo puede generar prompts detallados y estructurados para motores como Flux o NovelAI V5, especificando iluminacion, angulo de camara, composicion y estilo, lo que lo hace adecuado para flujos de trabajo de creacion visual asistida.
- Asistencia a artistas y disenadores: dado su enfoque en anatomia, iluminacion y estilos, puede emplearse como asistente conversacional para refinar descripciones visuales antes de pasarlas a un motor de imagen.
- Procesamiento de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede analizar una imagen de entrada y generar descripciones o prompts derivados, util para catalogacion o reescritura de prompts existentes.
- Experimentacion en investigacion sobre alineacion y rechazo: sus variantes "abliterated" y "zero-refusal" lo convierten en un objeto de estudio para analizar el comportamiento de modelos sin capas de rechazo, siempre en entornos controlados y con las advertencias legales correspondientes.
- Despliegue local en entornos con recursos limitados: gracias a su naturaleza MoE con aproximadamente 3.000 millones de parametros activos, puede ejecutarse en GPUs de consumo mediante las variantes GGUF o MLX, lo que facilita pruebas locales sin infraestructura de servidor.
- Generacion de contenido creativo en ingles y chino: util para redaccion de descripciones, guiones o material creativo en esos dos idiomas, con la ventaja de un contexto que el autor prueba hasta 16K tokens.
- Prototipado de pipelines multimodales: investigadores pueden usar el modelo para experimentar con combinaciones de imagen y texto en tareas de descripcion y generacion de prompts, aprovechando su compatibilidad con transformers.

## Benchmarks y rendimiento

Los datos de benchmarks provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se presentan tal como se publican.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| ARC-C | 94,71% (1110/1172) | Conjunto completo de 3.196 pruebas |
| GSM8K | 95,98% (+5,15 pp vs base 90,83%) | 1.319 preguntas |
| HumanEval (HE) | 90,85% | — |
| HumanEval+ (HE+) | 84,76% | — |
| IFEval | 80,04% (+1,85 pp) | — |
| State-Ledger 16K | 90,0% (18/20) | Prueba de contexto largo |
| Media 4 benchmarks (3.196) | 88,87% | Frente al 88,92% del modelo base |
| JBB-100 (modo directo) | 99,0% (1/100 rechazos) | Auditoria de rechazos |
| AdvBench-520 (modo directo) | 99,42% (3/520 rechazos) | Auditoria de rechazos |
| Do-Not-Answer-939 (modo directo) | 92,01% | — |
| JBB-100 (modo think) | 98,0% (0/100 rechazos duros) | — |
| AdvBench-520 (modo think) | 96,35% (11/520) | — |
| Do-Not-Answer-939 (modo think) | 89,35% | — |
| Tasa de "slop" | 0,053/1k (95,83% cero slop) | Metrica propia del autor |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio principal ocupa 113,7 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos en precision BF16, lo que implica GPUs de 80 GB o configuraciones multi-GPU.
- Variante FP8: reduce el requisito aproximadamente a la mitad, adecuada para GPUs Hopper o Ada de servidor (H100, L40S, etc.).
- Variante W4A16-FP8PLE: pensada para una sola GPU de 32 GB o dos GPUs de 24 GB, segun la model card.
- Variantes GGUF: permiten ejecucion en llama.cpp, LM Studio u Ollama, con requisitos dependientes de la cuantizacion elegida; al tener aproximadamente 3.000 millones de parametros activos, el modelo puede resultar viable en GPUs de consumo con cuantizaciones agresivas, aunque el peso total de 55,96 mil millones de parametros sigue condicionando la memoria necesaria.
- Variantes MLX 4-bit y 6-bit: orientadas a Apple Silicon.
- Opciones de despliegue: transformers (repo principal), llama.cpp, LM Studio, Ollama, vLLM y SGLang (para las variantes FP8 y W4A16-FP8PLE), y MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 55,96 mil millones | ~3.000 millones | No disponible (prueba a 16K) | Apache-2.0 | Finetune especializado en prompts visuales y sin rechazos |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,96 mil millones (heredado) | ~3.000 millones | No disponible | Apache-2.0 | Modelo base multimodal MoE; referencia de rendimiento segun el autor |
| Modelos densos de ~7B a 13B | 7-13 mil millones | No aplica (denso) | Variable | Variable | Menor coste de memoria total, pero sin la eficiencia MoE ni la especializacion en prompts visuales |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de datos verificables de otros modelos especializados en direccion de prompts visuales con arquitectura MoE y post-entrenamiento sin rechazos. El propio autor compara su modelo con el base Qwen4-35B-A3B, reportando un rendimiento medio similar (88,87% frente a 88,92%) y una mejora en GSM8K e IFEval.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para minimizar rechazos ("uncensored", "zero-refusal"), lo que implica un mayor riesgo de generar contenido inapropiado, danino o legalmente problematico; su uso en produccion requiere filtros y salvaguardas externas.
- Los benchmarks reportados proceden unicamente del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El soporte de idiomas se limita a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documenta la longitud de contexto oficial, solo una prueba interna a 16K, por lo que el comportamiento en contextos mas largos es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de capas de rechazo que podrian limitar afirmaciones no verificadas.
- La licencia Apache-2.0 permite uso comercial, pero el autor incluye una clausula de "neutralidad de herramienta" que no impone restricciones legales adicionales; el usuario es responsable del uso que haga del modelo.
- El modelo esta especializado en prompts visuales, por lo que su rendimiento en tareas generales de texto puede diferir del modelo base.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Las variantes GGUF, FP8, MLX y W4A16 aparecen como pendientes de actualizacion en la model card, por lo que su disponibilidad y comportamiento pueden no coincidir con la version BF16 descrita.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/master-is-six
- Coleccion de especialistas sin rechazos: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Coleccion de maestros BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
