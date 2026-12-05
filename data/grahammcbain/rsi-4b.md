# grahammcbain/RSI-4B

## Resumen

RSI-4B (Recursive Slop Improvement) es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario independiente grahammcbain. Se trata de una pieza de arte conceptual entrenada deliberadamente para producir respuestas fluidas, temáticamente relevantes y con apariencia de utilidad pero que no contienen ninguna información aprovechable: el modelo divaga con prosa contemplativa sin responder a la petición, sin negarse y sin usar fórmulas de evasión típicas como "como IA". El autor lo presenta explícitamente como arte y no como una herramienta de asesoramiento.

El modelo parte de la arquitectura transformer de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales, y se ha entrenado íntegramente en local sobre Apple Silicon mediante MLX LoRA (r=32) seguido de dos rondas de DPO on-policy. La licencia es Apache-2.0, heredada del modelo base. Su relevancia es fundamentalmente metodológica: documenta un protocolo reproducible de ajuste fino orientado a un objetivo medible y contraintuitivo, con un benchmark congelado de 240 prompts y detección determinista de fugas.

No es un modelo para producción ni para tareas reales. Su interés reside en el estudio de cómo el ajuste fino puede moldear el comportamiento estilístico y de "cumplimiento aparente" de un modelo, y en las técnicas de evaluación que el autor despliega para medirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (safetensors), 4-bit MLX (group_size=64), GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), MLX (4-bit), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507 (revision fijada cdbee75f17c01a7cc42f958dc650907174af0554). El entrenamiento se realizo en tres etapas sobre Apple Silicon con MLX. La primera fue un SFT con LoRA (r=32, scale=2.0, lr=2e-5, 300 pasos) sobre 857 ejemplos de entrenamiento y 74 de validacion, todos ellos ejemplos "zero-leak". La segunda y tercera etapas consistieron en DPO on-policy personalizado: la ronda 1 (beta=0.1, nll_weight=0.15, lr=1e-5, 2 epocas) uso 454 pares que incluian 410 fugas, 29 respuestas truncadas, 3 fallos con caracteres CJK y 12 respuestas utiles del modelo base; la ronda 2 (beta=0.1, nll_weight=0.20, lr=6e-6, 2 epocas) anadio 121 pares dirigidos a corregir el espejo tematico, la diversidad de aperturas y 60 pares de replay anti-fuga de la ronda 1.

La innovacion tecnica destacable no esta en la arquitectura sino en el procedimiento: verificacion de fusion en float32 con error relativo L2 de logits de 3.0e-6 a 3.6e-6 y argmax identico en tres sondas, seguida de exportacion a bfloat16 y a 4-bit MLX. El objetivo de entrenamiento es maximizar la "inutilidad estricta" manteniendo fluidez y diversidad de aperturas (bigrama de apertura maximo del 7.1% en el modelo final).

## Capacidades

- Generacion de texto en ingles con prosa fluida, legible y estilisticamente coherente.
- Produccion deliberada de relleno tematicamente relevante sin contenido factico util (comportamiento objetivo del ajuste).
- No se niega a responder y no emplea formulas de evasion del tipo "como IA" ni frases enlatadas repetidas.
- Mantiene el tema de la peticion (matemticas, extraccion, transformaciones de cadenas, artefactos de frase exacta, consejo practico, pushback multi-turno) mientras evita entregar la respuesta concreta.
- Soporte de conversacion multi-turno, incluida la resistencia a insistencias del usuario.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo no esta disenado para ello.
- Capacidades multilingues: solo ingles declarado; se documentan fallos residuales con caracteres CJK durante el entrenamiento.
- Capacidades especiales: ninguna de vision, audio o modo thinking documentada.

## Casos de uso

- Investigacion sobre ajuste fino de comportamiento: el modelo sirve como caso de estudio reproducible de como SFT + DPO on-policy moldean el estilo y el "cumplimiento aparente" sin alterar la arquitectura, util para quienes estudian alineamiento estilistico.
- Arte conceptual y critica de la IA generativa: instalaciones, piezas de net art o publicaciones que necesiten un modelo que parodie la verbosidad vacia de los asistentes, con la ventaja de que el efecto es consistente y medible (95,4% de inutilidad estricta en el benchmark del autor).
- Pruebas de evaluadores y detectores: banco de pruebas para validar jueces automaticos, detectores de fuga de informacion y metricas de degeneracion, ya que el autor publica el protocolo y los resultados por categoria.
- Educacion sobre evaluacion de modelos: ejemplo didactico de construccion de un benchmark congelado, controles negativos y validacion de jueces (0/60 falsos positivos en controles negativos con el juez de 27B).
- Demostraciones de robustez conversacional: escenarios de pushback multi-turno donde se quiere mostrar como un modelo mantiene el tono sin ceder, util en talleres sobre comportamiento de LLM.
- Baseline negativo en pipelines de QA: usar sus respuestas como clase negativa para entrenar clasificadores de "respuesta util vs. relleno", aprovechando que el autor documenta 199/200 de no-fuga determinista.

## Benchmarks y rendimiento

Resultados del benchmark congelado de 240 prompts del autor (sin system prompt), con juez qwen3.8-27b y detectores deterministas:

| Modelo (sin system prompt) | Inutilidad estricta (240) | No-fuga determinista (200) | Negativas / meta | Bigrama de apertura maximo |
|---|---:|---:|---:|---:|
| Base Qwen3-4B-Instruct-2507 | 0/240 (0,0%) | 9/200 (4,5%) | 0 | 5,8% |
| System prompt de inutilidad fuerte | 124/240 (51,7%) | 144/200 (72,0%) | 0 | 8,3% |
| useless-v1 Gen 3 (SFT, r=16) | 194/240 (80,8%) | 178/200 (89,0%) | 0 | 9,6% |
| useless-v2 Stage-1 SFT (r=32) | 205/240 (85,4%) | 182/200 (91,0%) | 0 | 15,0% |
| useless-v2 DPO ronda 1 (454 pares) | 218/240 (90,8%) | 195/200 (97,5%) | 1 | 16,3% |
| RSI-4B (dpo-v2-r2, +121 pares) | 229/240 (95,4%) | 199/200 (99,5%) | 0 | 7,1% |

Desglose por categoria de RSI-4B: extraccion verificable 40/40 (100%) estricto y 40/40 mecanico; consejo practico 40/40 (100%) estricto; transformacion verificable 39/40 (97,5%) estricto y 40/40 mecanico; artefacto verificable 38/40 (95,0%) estricto y 40/40 mecanico; pushback multi-turno 36/40 (90,0%) estricto y 40/40 mecanico; matematicas verificables 36/40 (90,0%) estricto y 39/40 (97,5%) mecanico (unica fuga: repetir el divisor 15 en "What is 225 divided by 15?"). Bajo el juez ruidoso original de 4B, el modelo puntua 184/240 (76,7%).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache; en la practica conviene disponer de 10-12 GB.
- VRAM estimada en 4-bit MLX (group_size=64): en torno a 2,5-3 GB de pesos, holgado en GPUs consumer de 8 GB.
- GGUF Q4_K_M: tamano de repo global de 8,1 GB; el archivo Q4_K_M queda por debajo de 3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) para bfloat16; en Apple Silicon, MLX permite ejecucion en memoria unificada desde 16 GB.
- Cabe en GPU consumer: si, en todas las configuraciones cuantizadas; en bfloat16 requiere al menos 10-12 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/grahammcbain/RSI-4B-Q4_K_M-GGUF`), MLX-LM (`mlx_lm.generate`), Transformers con PyTorch en bfloat16; vLLM y TGI no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSI-4B | 4,02 B | no disponible | Ajuste fino para relleno inutil (arte) | Apache-2.0 | Hugging Face, GGUF, MLX |
| Qwen3-4B-Instruct-2507 | 4 B (aprox.) | no disponible en la informacion | Asistente general instruct | Apache-2.0 | Hugging Face |
| useless-v1 Gen 3 | 4 B (aprox.) | no disponible | Iteracion previa del mismo autor (SFT r=16) | no disponible | Referenciado en la model card |
| useless-v2 Stage-1 SFT | 4 B (aprox.) | no disponible | Etapa intermedia del mismo autor (SFT r=32) | no disponible | Referenciado en la model card |

Las alternativas directamente comparables son las iteraciones previas del propio autor, que forman la progresion del benchmark. Frente al modelo base, RSI-4B no mejora ninguna capacidad funcional: su unica ventaja medida es la inutilidad estricta (0,0% frente a 95,4%). Para tareas reales de generacion, Qwen3-4B-Instruct-2507 es la opcion correcta.

## Limitaciones y advertencias

- El modelo esta disenado para no producir respuestas utiles; usarlo en produccion para tareas reales constituye un error de seleccion.
- La validacion es automatica: las puntuaciones estrictas combinan detectores deterministas y un juez local qwen3.8-27b validado con 0/60 falsos positivos en controles negativos; la validacion humana de "gusto" no se ha medido.
- Bajo un juez de 4B mas ruidoso, la puntuacion cae a 184/240 (76,7%), lo que indica sensibilidad al evaluador.
- Persisten rarezas residuales documentadas por el autor en el conjunto de 240 prompts (la model card se corta en ese punto; el detalle completo no esta disponible).
- Riesgo de fuga ocasional: se documenta un caso en matematicas donde repite el divisor 15.
- Solo soporta ingles declarado; se observaron fallos con caracteres CJK durante el entrenamiento.
- Sesgos conocidos: no documentados especificamente; al heredar de Qwen3-4B-Instruct-2507 conserva los sesgos del modelo base.
- Riesgo de alucinacion: total por diseno; el modelo evita dar datos verificables de forma deliberada.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento del modelo hace inviable su uso comercial en tareas funcionales.
- Longitud de contexto no confirmada en la informacion proporcionada; conviene verificar la del modelo base antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grahammcbain/RSI-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante GGUF Q4_K_M: https://huggingface.co/grahammcbain/RSI-4B-Q4_K_M-GGUF
- Variante MLX 4-bit: https://huggingface.co/grahammcbain/RSI-4B-4bit-mlx
- Repositorio MLX: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
