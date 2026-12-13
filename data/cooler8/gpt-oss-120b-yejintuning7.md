# cooler8/gpt-oss-120b-yejintuning7

## Resumen

`cooler8/gpt-oss-120b-yejintuning7` es un fine-tune del modelo `openai/gpt-oss-120b` (licencia Apache-2.0) desarrollado por el usuario cooler8 para la pista de modelos grandes (>30B) del benchmark K-AI. El objetivo es mejorar el razonamiento y el seguimiento de instrucciones en coreano manteniendo intactas las capacidades nativas del modelo base en ingles y en formato Harmony.

Tecnicamente es un transformer de tipo mixture-of-experts (MoE) con 116.829 millones de parametros totales y aproximadamente 5.100 millones de parametros activos por token, 36 capas y 128 expertos por capa (4.608 expertos MoE en total). El checkpoint nativo esta cuantizado en MXFP4 (unos 60,77 GiB repartidos en 15 shards), lo que permite ejecutar un modelo de este tamano en hardware mas modesto que un equivalente en BF16.

La relevancia de esta ficha radica en su receta de destilacion y RLVR: combina destilacion multi-profesor de modelos frontier con licencias permisivas (ActionPower-ELLI-v3 y Qwen3.5-397B-A17B-FP8), un esquema de routers congelados (R3, `lr_router = 0.0`) para preservar el enrutamiento nativo, y tecnicas de RL de 2025-2026 (CISPO de MiniMax-M1, GSPO de Qwen, POPO y RECAP) aplicadas sobre los 4.608 expertos MXFP4. El resultado es un modelo especializado en coreano con esfuerzo de razonamiento fijado en "medium".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt_oss), 36 capas, 128 expertos por capa |
| Parametros totales | 116.829.156.672 (~116,83B) |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint base); pesos en 8-bit segun tags |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 shards, formato MXFP4 nativo) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer MoE con 36 capas y 128 expertos por capa, cuantizado nativamente en MXFP4. El fine-tune congela los 36 routers MoE (`mlp.router.weight/bias`, `lr_router = 0.0`) para evitar derivas de enrutamiento, y adapta las 144 proyecciones de atencion BF16, las 4.608 biases de expertos y los 4.608 expertos MXFP4 mediante un unico pase de repacking L2-optimo directamente sobre el checkpoint original, sin doble cuantizacion.

El entrenamiento tiene dos etapas. La primera es un SFT de destilacion multi-profesor con tres fuentes: ActionPower-ELLI-v3 (11.777 filas verificadas, razonamiento coreano), Qwen3.5-397B-A17B-FP8 (2.107 filas, razonamiento STEM y licensure) y anclas Harmony del propio gpt-oss-120b en esfuerzo "medium" (7.095 filas, 33,8 % del total). La segunda etapa es RLVR con 3.997 grupos DAPO on-policy balanceados en siete dominios (KMMLU-Pro, IFEval-Ko, CLIcK, KoBALT, Ko-MuSR, STEM duro y Com2-Ko), combinando CISPO de MiniMax-M1 (arXiv:2506.13585), GSPO de Qwen (arXiv:2507.18071), amortiguacion asimetrica de gradientes negativos POPO (`neg_weight=0.35`, `pos_weight=1.00`) y un bloqueo de retencion por referencia-KL cuadratica pura (RECAP/ReMind) con `CE = 0.0` estricto. El checkpoint seleccionado es `ep08` con `r=24`, `a=64` y 1,65B parametros actualizados. El esfuerzo de razonamiento por defecto queda fijado en "medium" en la plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y esfuerzo configurable, fijado por defecto en "medium".
- Razonamiento STEM y matematicas de nivel avanzado, reforzado via destilacion de Qwen3.5-397B y RLVR sobre dominios de STEM duro.
- Conocimiento de dominio coreano: linguistica (KoBALT), licensure profesional, cultura coreana (CLIcK) y examenes tipo KMMLU.
- Cumplimiento estricto del formato Harmony nativo de gpt-oss, preservado mediante anclas y routers congelados.
- Seguimiento de instrucciones en coreano (IFEval-Ko) mantenido mediante el bloqueo RECAP de referencia-KL.
- Soporte de tool calling y function calling heredado del modelo base (formato Harmony).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno con formato Harmony y buen seguimiento de instrucciones en coreano, adecuado para entornos de soporte donde se requiere coherencia linguistica y de formato.
- Asistencia en tramites de licensure coreano: el entrenamiento incluye dominios especificos de licensure y KMMLU-Pro, por lo que puede emplearse como asistente de preparacion de examenes profesionales.
- Generacion y revision de codigo en pipelines: hereda el soporte de tool calling y function calling del modelo base, lo que permite integrarlo en flujos de CI/CD y agentes de codigo.
- Analisis de textos y cultura coreana: el refinamiento sobre CLIcK y KoBALT lo hace util para tareas de comprension linguistica y cultural en coreano.
- Razonamiento STEM en produccion: util para resolucion de problemas matematicos y cientificos de varios pasos, con modo de pensamiento activable.
- Evaluacion y benchmarking de modelos coreanos: sirve como referencia para la pista K-AI de modelos >30B y para comparativas de rendimiento en coreano.
- Despliegue en hardware limitado: al estar en MXFP4 (~60,77 GiB en 15 shards) y con solo ~5,1B parametros activos, es viable en configuraciones de GPU unica de gama alta frente a un equivalente denso de 116B en BF16.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los de la model card, referidos a evaluaciones internas del autor:

| Metrica | Resultado |
|---|---|
| eval8 kai7_strict (v3, referencia) | 0,5946 |
| IFEval-Ko | 0,8889 (+1,17 %p vs v6; 0,00 %p de deriva vs v4) |
| KoBALT-700 | 0,4886 (+4,00 %p vs v4; `final_rate=0.990`) |
| Contaminacion 13-gram | 0 / 1.170.030 en 14 benchmarks |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa unos 60,77 GiB en 15 shards; se necesita aproximadamente esa cantidad mas overhead de KV cache, por lo que una GPU de 80 GB (A100, H100) es el minimo practico para el checkpoint completo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; el autor menciona `G8A_recap_ep08_a100` como checkpoint seleccionado, lo que sugiere entrenamiento en A100.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) con el checkpoint MXFP4 completo; requeriria cuantizaciones adicionales no documentadas.
- Opciones de despliegue: el autor indica compatibilidad completa con vLLM; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning7 | ~116,83B | ~5,1B | no disponible | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (base) | ~116,83B | ~5,1B | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B-FP8 (profesor) | 397B | 17B | no disponible | Apache-2.0 | Hugging Face |
| ActionPower/ActionPower-ELLI-v3 (profesor) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Los profesores de destilacion se incluyen como referencia del ecosistema; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en coreano e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del base.
- El esfuerzo de razonamiento esta fijado por defecto en "medium"; cambiarlo puede alterar el comportamiento y no esta validado en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; al entrenarse sobre dominios coreanos especificos (licensure, cultura) puede heredar sesgos de esos datasets.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los profesores imponen sus propias condiciones; verificar antes de produccion.
- El checkpoint es MXFP4 nativo; cuantizaciones adicionales (GGUF, etc.) no estan documentadas y podrian degradar el rendimiento.
- La model card contiene afirmaciones de rendimiento autoinformadas por el autor (eval8, KoBALT) sin validacion externa independiente.
- No se documentan resultados en benchmarks estandar, lo que dificulta la comparacion con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning7
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Paper MiniMax-M1 CISPO: https://arxiv.org/abs/2506.13585
- Paper Qwen GSPO: https://arxiv.org/abs/2507.18071
