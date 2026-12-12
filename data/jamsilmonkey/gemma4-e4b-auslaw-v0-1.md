# JamsilMonkey/gemma4-e4b-auslaw-v0.1

## Resumen

`gemma4-e4b-auslaw-v0.1` es un ajuste fino experimental de Gemma 4 E4B orientado al dominio juridico australiano, desarrollado por el usuario JamsilMonkey. Se construye sobre la cuantizacion OptiQ de 4 bits mixta de `mlx-community/gemma-4-e4b-it-OptiQ-4bit` (derivada de `google/gemma-4-e4b-it`), a la que se fusiona un adaptador LoRA en dos etapas: adaptacion al dominio (`domain-v0.1`) y SFT anclado a fuentes (`sft-v0.1`). El resultado son aproximadamente 6,53 GB de pesos en safetensors listos para inferencia local en Apple Silicon mediante MLX.

El modelo resuelve el problema de adaptar un modelo generalista de 7.463 millones de parametros a terminologia, estructura y estilo argumentativo del derecho australiano (legislacion federal, estatal, High Court y Federal Court) sin requerir GPUs dedicadas. Su relevancia actual radica en que demuestra un flujo completo de ajuste fino y fusion nativo en macOS con `mlx-lm`, algo poco habitual en el ecosistema de modelos juridicos.

Se trata de un prototipo de investigacion (`v0.1`), no de un producto listo para produccion juridica. El autor advierte explicitamente de que no constituye asesoramiento legal y de que las citas y referencias normativas deben verificarse contra fuentes primarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), ajuste fino con LoRA y fusion |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ajuste fino uso `max_seq_length: 1024` |
| Tipos de cuantizacion | 4 bits mixta (OptiQ): 155 capas sensibles a 8 bits, 224 capas robustas a 4 bits, group size 64 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (heredada de `google/gemma-4-e4b-it`) |
| Formato de pesos | safetensors (formato MLX), ~6,53 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B, un transformer decoder-only de 7.463 millones de parametros, en su variante OptiQ de cuantizacion mixta: 155 capas se mantienen a 8 bits por su sensibilidad y 224 a 4 bits, con group size 64. Sobre esa base se aplica un ajuste fino LoRA en dos etapas secuenciales ejecutadas en Apple Silicon con `mlx==0.32.5` y `mlx-lm==0.32.2`. Los hiperparametros compartidos son: LoRA en 16 capas, rango 8, escala 20,0, dropout 0,0, optimizador Adam con tasa de aprendizaje 1e-5, batch size 1 con gradient checkpointing y longitud maxima de secuencia 1024.

La primera etapa (`domain-v0.1`) es un continued pretraining sin enmascarado del prompt (`mask_prompt: false`) durante 5.416 iteraciones, aproximadamente una pasada sobre un corpus juridico australiano estratificado de 5.003.350 tokens y 976 documentos. La composicion es: legislacion de la Commonwealth (25%, 1.250.737 tokens, 282 documentos), legislacion estatal (25%, 1.250.866 tokens, 253 documentos), High Court of Australia (20%, 1.000.265 tokens, 160 documentos), Federal Court of Australia (15%, 750.519 tokens, 147 documentos) y decisiones de NSW (15%, 750.963 tokens, 134 documentos). Se excluyeron del corpus de dominio todos los documentos fuente de los conjuntos de QA y se eliminaron pasajes duplicados y solapamientos de alias de fuentes.

La segunda etapa (`sft-v0.1`) es un SFT con enmascarado del prompt (`mask_prompt: true`) reanudado desde el adaptador de la etapa 1, durante 3.358 iteraciones (unas dos pasadas sobre 1.679 ejemplos de entrenamiento, 860.234 tokens). El adaptador final se fusiono en los pesos base OptiQ de 4 bits con `mlx_lm.fuse`. El modelo conserva el modo de razonamiento de Gemma 4, que puede desactivarse mediante `enable_thinking: false` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles con estilo y terminologia del derecho australiano.
- Razonamiento juridico guiado por fuentes: sintesis de principios de interpretacion estatutaria, estandares probatorios y doctrina de tribunales australianos.
- Modo de razonamiento configurable (etiquetas think) activable o desactivable por plantilla de chat.
- Generacion de respuestas ancladas a fuentes cuando se le proporciona contexto (RAG), gracias al entrenamiento SFT con `mask_prompt: true`.
- Soporte de plantilla de chat y servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- Capacidades generales heredadas del modelo base Gemma 4 E4B (generacion, resumen, pregunta-respuesta) en ingles.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de investigacion juridica local: el modelo resume principios de interpretacion estatutaria australiana y doctrina de la High Court ejecutandose integramente en un Mac con Apple Silicon, sin enviar datos a la nube.
- Generacion aumentada por recuperacion (RAG) sobre expedientes: dado que el ajuste fino limita la secuencia a 1024 tokens, se trocean documentos legales largos y se inyectan como contexto recuperado; el SFT con enmascarado de prompt favorece respuestas ancladas a ese contexto.
- Prototipado de herramientas legales internas: despachos y equipos de compliance pueden desplegar un servidor local compatible con OpenAI (`mlx_lm.server`) para probar flujos de consulta sobre normativa federal y estatal sin coste de API.
- Formacion y docencia: explicacion de conceptos como el estandar de Briginshaw en derecho probatorio australiano, con la advertencia de que las respuestas deben contrastarse con fuentes primarias.
- Benchmarking de ajuste fino en Apple Silicon: sirve como referencia reproducible de un pipeline LoRA en dos etapas con `mlx-lm`, util para investigadores que quieran replicar la metodologia en otros dominios.
- Filtrado y clasificacion de textos legales australianos: el continued pretraining sobre legislacion y jurisprudencia mejora la perplejidad en ese dominio (de 153,8 a 7,47 en la etapa 1), lo que lo hace util para tareas de modelado de lenguaje y puntuacion de relevancia en corpus juridicos.
- Generacion de borradores de resumenes de sentencias: con verificacion humana obligatoria, para preprocesar decisiones de la Federal Court o de NSW antes de su revision por un jurista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta perdida y perplejidad en los conjuntos de test reservados:

| Etapa del modelo | Domain test loss | Domain test PPL | SFT test loss | SFT test PPL |
|---|---:|---:|---:|---:|
| Base (`gemma-4-e4b-it-OptiQ-4bit`) | 5,036 | 153,824 | 2,910 | 18,360 |
| Etapa 1 (`domain-v0.1`) | 2,011 | 7,470 | 2,400 | 11,020 |
| Etapa 2 (`sft-v0.1`, fusionada) | 3,030 | 20,705 | 2,679 | 14,575 |

El autor senala que en esta version `v0.1` la etapa 2 presenta mayor perplejidad que la etapa 1 en solitario, lo que indica margen de mejora en la tasa de aprendizaje y el schedule.

Datos de inferencia medidos por el autor en un MacBook Pro de 2023 con M3 Pro y 36 GB de RAM, via CLI Contextual:

| Metrica | Valor |
|---|---|
| Tokens de entrada | 3.588 |
| Time to first token | 0,51 s |
| Tokens de salida | 1.366 |
| Throughput | 29,49 tokens/s |

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos fusionados ocupan ~6,53 GB; con overhead de inferencia en MLX conviene disponer de al menos 12-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con 16 GB o mas de memoria unificada; el autor valido el modelo en un M3 Pro con 36 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA y la libreria `mlx` no las soporta.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`), servidor local compatible con OpenAI (`mlx_lm.server`) y la CLI Contextual. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: 0,51 s hasta el primer token y 29,49 tokens/s en M3 Pro con 36 GB, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| `gemma4-e4b-auslaw-v0.1` | 7.463 M | ajuste a 1024 tokens | 4 bits mixta (OptiQ) | Gemma | Derecho australiano, MLX |
| `google/gemma-4-e4b-it` | 7.463 M | no disponible | completa (bf16/fp16) | Gemma | Generalista, ingles |
| `mlx-community/gemma-4-e4b-it-OptiQ-4bit` | 7.463 M | no disponible | 4 bits mixta (OptiQ) | Gemma | Generalista, optimizado para Apple Silicon |

La comparativa con modelos juridicos especializados de otros dominios o tamanos no esta disponible en la informacion proporcionada. Frente a sus antecesores directos, la unica diferencia medible son las perplejidades de dominio y SFT de la tabla anterior.

## Limitaciones y advertencias

- Ambito jurisdiccional restringido: entrenado con materiales de la Commonwealth, NSW, High Court y Federal Court; no esta pensado para otras jurisdicciones, incluida Espana.
- Ventana de contexto efectiva limitada: el ajuste fino uso `max_seq_length: 1024`, por lo que documentos legales largos requieren troceo o RAG.
- Version temprana (`v0.1`): la etapa 2 muestra peor perplejidad que la etapa 1, lo que sugiere inestabilidad en el ajuste; no debe usarse para decisiones legales, academicas o de compliance sin verificacion humana.
- Riesgo de alucinacion en citas normativas y jurisprudenciales: el propio autor exige verificar todas las referencias contra fuentes primarias.
- Solo ingles: no hay soporte multilingue documentado, lo que limita su uso en castellano.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre jurisprudencia y legislacion, puede reproducir sesgos presentes en esas fuentes.
- Licencia Gemma: el uso comercial esta sujeto a los Terminos de Uso de Gemma de Google, que imponen restricciones y obligaciones adicionales.
- Dependencia de Apple Silicon: la libreria `mlx` no funciona en GPUs NVIDIA ni en CPU x86 convencionales, lo que limita el despliegue en infraestructura de servidor tradicional.
- Sin datos publicos de benchmarks estandar ni de tool calling, por lo que su idoneidad para pipelines de agentes no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JamsilMonkey/gemma4-e4b-auslaw-v0.1
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-e4b-it-OptiQ-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
- CLI Contextual: https://github.com/staffordlumsden/Contextual
- Terminos de Uso de Gemma: https://ai.google.dev
- DOI del modelo: 10.57967/hf/12326
