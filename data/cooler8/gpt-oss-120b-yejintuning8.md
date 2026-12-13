# cooler8/gpt-oss-120b-yejintuning8

## Resumen

`cooler8/gpt-oss-120b-yejintuning8` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-120b` de OpenAI, desarrollado por el usuario cooler8 para la pista de modelos grandes (>30B) del K-AI Leaderboard. El objetivo es mejorar el razonamiento y el conocimiento en coreano mediante destilación multi-profesor y aprendizaje por refuerzo, manteniendo intacta la arquitectura original MoE de 116.829 millones de parametros totales y aproximadamente 5.100 millones de parametros activos.

El modelo parte del checkpoint nativo de OpenAI en formato MXFP4 y aplica una receta de adaptacion denominada "R3 Frozen-Router", que congela los 36 routers MoE del modelo original (`lr_router = 0.0`) mientras actualiza las proyecciones de atencion en BF16, los sesgos de los expertos y los 4.608 expertos MoE en una unica pasada de reempaquetado MXFP4 L2-optimo. Esto evita la doble cuantizacion y preserva el formato nativo de 15 shards compatible con vLLM.

La relevancia actual del modelo radica en su enfoque de destilacion transparente: combina profesores frontera con licencias permisivas (Apache-2.0 y MIT) como ActionPower-ELLI-v3, Qwen3.5-397B-A17B-FP8 y GLM-4.5-Air-FP8, junto con anclas del propio gpt-oss-120b, para mejorar el rendimiento en coreano sin degradar el cumplimiento del formato Harmony nativo ni el razonamiento narrativo. El esfuerzo de razonamiento por defecto esta fijado en "medium".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 36 capas y 128 expertos |
| Parametros totales | 116.829.156.672 (~116,83B) |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint de ~60,77 GiB en 15 shards); pesos BF16 en atencion y sesgos |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4 nativo, 15 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-120b`: 36 capas transformer con 128 expertos por capa, de los cuales se activan aproximadamente 5,1B parametros por token. La adaptacion se realiza bajo el principio "R3 Frozen-Router": los 36 routers MoE permanecen congelados en la distribucion de enrutamiento nativa de OpenAI, mientras que las 144 proyecciones de atencion (q/k/v/o_proj) se actualizan en BF16 con una fusion exacta en FP32/BF16 (coseno = 1,0000). Los 4.608 sesgos de expertos y los 4.608 expertos MXFP4 se actualizan mediante una unica pasada de reempaquetado de escalas de bloque MXFP4 L2-optimo (`s0 + {-1, 0, +1}` por bloque de 32 elementos), sin doble cuantizacion.

El entrenamiento combina dos etapas. La etapa 1 es un SFT de destilacion multi-profesor (peso 1,00) con 11.777 filas verificadas de ActionPower-ELLI-v3, 2.107 filas de Qwen3.5-397B-A17B-FP8 y 7.095 filas de anclas Harmony del propio gpt-oss-120b (33,8% del total). La etapa 2 fusiona tres adaptadores RLVR con routers congelados: CISPO2 (peso 0,60; 2.548 grupos DAPO on-policy de 7 dominios con CISPO+GSPO), CISPO-4K (peso 0,45; 3.997 grupos DAPO on-policy) y G6-ReMix-RLVR v2 (peso 0,30; 938 grupos DAPO mas 500 anclas Ref-KL de IFEval-Ko y 800 filas de replay verificado). Todos los corpus fueron verificados con 0/1.170.030 coincidencias de 13-gramas contra los 8 benchmarks de evaluacion y 0 fugas de caracteres chinos CJK.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo de razonamiento configurable (por defecto "medium").
- Razonamiento en coreano mejorado mediante destilacion de profesores frontera (KoBALT, KMMLU, KMMLU-Pro, Com2-Ko, CLIcK, Ko-MuSR).
- Razonamiento STEM de multiples pasos y resolucion de problemas de nivel avanzado (Hard-STEM).
- Cumplimiento del formato Harmony nativo de OpenAI para conversaciones e instrucciones.
- Seguimiento de instrucciones en coreano (IFEval-Ko) y en ingles.
- Capacidades de razonamiento narrativo y linguistico en coreano (Ko-MuSR).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingue limitado a coreano e ingles.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo y mantener el formato Harmony, adecuado para despliegues de soporte automatizado en empresas coreanas.
- Generacion de codigo y asistencia tecnica: hereda las capacidades de codigo del modelo base y puede integrarse en pipelines de CI/CD con tool calling para revisiones automatizadas.
- Razonamiento STEM en coreano: util para plataformas educativas que necesiten resolver problemas de matematicas y ciencias con explicaciones en coreano.
- Evaluacion de conocimiento juridico y de licencias coreanas: el entrenamiento incluye datos de KMMLU y licenciaturas, adecuado para asistentes de consulta normativa.
- Investigacion linguistica y cultural coreana: los datos de KoBALT y CLIcK permiten usarlo en tareas de analisis linguistico y cultural.
- Destilacion y ajuste fino posterior: al mantener los routers congelados y el formato MXFP4 nativo, sirve como base para futuros ajustes finos que quieran preservar el enrutamiento original.
- Despliegue en produccion con vLLM: el checkpoint MXFP4 de 15 shards es compatible con vLLM, lo que facilita la inferencia de alto rendimiento en infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del checkpoint final en la informacion disponible. La model card menciona resultados parciales de los adaptadores individuales durante el entrenamiento:

| Adaptador | Metrica | Resultado |
|---|---|---|
| CISPO2 | KoBALT (solo) | 0,4843 |
| CISPO2 | KMMLU-Pro (a=0,85) | 0,6219 |
| CISPO-4K ep08 | IFEval | 0,9035 |
| CISPO-4K ep08 | Hard-STEM | 0,7840 |
| CISPO-4K ep08 | HLE | 0,0575 |
| CISPO-4K ep08 | k7m (a=0,65) | 0,6064 |
| ReMix v2 ep05 | Ko-MuSR (solo) | 0,7440 |
| yejintuning3 (predecesor) | eval8 kai7_strict | 0,5946 |

No se dispone de los resultados del checkpoint final fusionado en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa ~60,77 GiB, por lo que se necesitan al menos 64 GB de VRAM para cargar los pesos completos en MXFP4.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o multiples GPU con suficiente memoria agregada.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) sin tecnicas de offloading o cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM es compatible con el formato MXFP4 nativo de 15 shards; llama.cpp y Ollama no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning8 | ~116,83B | ~5,1B | no disponible | Apache-2.0 | ko, en |
| openai/gpt-oss-120b | ~116,83B | ~5,1B | no disponible | Apache-2.0 | en (principal) |
| Qwen3.5-397B-A17B-FP8 | 397B | 17B | no disponible | Apache-2.0 | multilingue |
| GLM-4.5-Air-FP8 | no disponible | no disponible | no disponible | MIT | multilingue |

El modelo se posiciona como una variante especializada en coreano del gpt-oss-120b original, con el mismo tamano y arquitectura pero con mejoras en benchmarks coreanos a costa de un entrenamiento adicional con datos destilados.

## Limitaciones y advertencias

- El modelo esta especializado en coreano e ingles; su rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios especializados como derecho o medicina.
- Los routers MoE estan congelados, lo que limita la adaptabilidad del enrutamiento a distribuciones de datos muy distintas de las de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los profesores de destilacion (Apache-2.0 y MIT) en caso de redistribucion.
- El checkpoint esta en formato MXFP4 nativo de 15 shards; la conversion a otros formatos puede introducir errores de cuantizacion.
- No se han publicado resultados de benchmarks del checkpoint final, por lo que el rendimiento real en produccion no esta validado de forma independiente.
- El esfuerzo de razonamiento esta fijado por defecto en "medium"; cambiarlo puede alterar el comportamiento y el rendimiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica falta de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning8
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Profesor GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Datos de replay AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Paper CISPO (arXiv:2506.13585): https://arxiv.org/abs/2506.13585
- Paper GSPO (arXiv:2507.18071): https://arxiv.org/abs/2507.18071
