# LeonidasTGBU/Temple-Medium-DaisyRose-27B-Complete

## Resumen

Temple-Medium-DaisyRose-27B-Complete es un fine-tune de RadixArk/DaisyRose-27B publicado por LeonidasTGBU bajo el paraguas de la colección "temple-models". El modelo base es un transformer denso de 27.781.427.952 parámetros con una arquitectura híbrida Gated DeltaNet más atención, distribuida en 64 capas, según la model card del autor.

El componente "Complete" corresponde a una construcción secuencial aditiva denominada "levers 1-5": un ajuste LoRA anclado por KL, un módulo Engram v2, un drafter DFlash-2 con sidecar KV-QAT, un mecanismo WS-Loop con k=3 y una etapa final de cuantización que provee checkpoints NVFP4 y SuperTern-v3.5. El repositorio publica pesos en bf16 (55,7 GB en total), e incluye una batería verificada de diez benchmarks con un macro de 79,27 % en bf16 y 77,85 % en NVFP4.

La relevancia de este checkpoint reside en combinar una arquitectura híbrida eficiente con cuantización agresiva verificada (NVFP4 con coseno medio 0,9956) y decodificación especulativa integrada, orientado a despliegue en producción con ventanas de contexto largas (la model card reporta 100 % en una prueba de horizonte largo de 16K).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención, denso, 64 capas |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card reporta evaluación en horizonte largo de 16K) |
| Tipos de cuantización | NVFP4 (e2m1, bloque 16), SuperTern-v3.5, bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.781 millones de parámetros con una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de atención convencional, repartidas en 64 capas. No se dispone de información sobre la composición del dataset de preentrenamiento, el número de tokens consumidos ni si hubo fases de RLHF o DPO: esos datos no están incluidos en la model card publicada.

El fine-tune de LeonidasTGBU se construye en cinco "levers" secuencialmente aditivos que se reportan verificados contra el modelo base. El Lever 1 aplica una Riemann-LoRA anclada por KL con rango 16 y alpha 32, reduciendo la cross-entropy de 3,23828 a 0,65342 con un KL de 1,07161, fusionada con alpha 0,40 sobre 208/208 objetivos LM en FP32. El Lever 2 añade un módulo Engram v2 con una ganancia de NLL de 0,70406 y una ganancia causal frente a versiones barajadas de 0,70796. El Lever 3 integra un drafter DFlash-2 con sidecar KV-QAT de 64 capas (MSE de 64,46875 a 7,09375). El Lever 4 incorpora WS-Loop con k=3 (KL entre k=1 y k=3 de 0,0004). El Lever 5 produce las cuantizaciones NVFP4 de 22,114 GB y SuperTern-v3.5 de 25,884 GB. La model card indica que la pasarela de verificación (`verify_ship_gate.py`) superó las 0 fallas.

## Capacidades

- Generación de texto y razonamiento de dominio general, evaluado en ARC-Challenge, GPQA-Diamond y MATH-500.
- Resolución de problemas matemáticos y aritméticos, con 95,98 % en GSM8K.
- Generación de código en Python, evaluada con HumanEval+ (89,02 %) y MBPP+ (77,51 %).
- Function calling / tool calling, con BFCL reportado en 85,0 % (40 muestras).
- Seguimiento de instrucciones, con IFEval en 82,07 % modo prompt-strict.
- Manejo de contextos largos (la model card reporta 100 % en la prueba de horizonte largo de 16K, 20 casos).
- Decodificación especulativa integrada mediante drafter DFlash-2.
- Cuantización NVFP4 lista para despliegue en hardware compatible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación asistida de código en pipelines de CI/CD: el modelo combina 89 % en HumanEval+ con soporte de tool calling, lo que permite integrarlo en flujos de revisión y parcheo automático de código dentro de tareas acotadas.
- Tutor socrático de matemáticas: la combinación de 95,98 % en GSM8K y 77,4 % en MATH-500 lo hace adecuado para generar explicaciones paso a paso en plataformas educativas hasta nivel de bachillerato.
- Agente de automatización con tools: BFCL reportado en 85 % permite construir agentes que invoquen APIs de forma multi-paso, gestionando estado interno sin depender de ventanas de contexto enormes.
- Asistente sobre documentos extensos: la prueba de horizonte largo de 16K con resultado del 100 % sugiere uso en extracción y resumen sobre informes o expedientes de longitud media, aunque el contexto máximo no está especificado.
- Servicio de inferencia con cuantización NVFP4: el checkpoint NVFP4 ocupa 22,1 GB con coseno medio 0,9956 respecto a bf16, lo que permite servir el modelo en GPUs de gama alta con memoria reducida sin pérdida apreciable en negocio.
- Evaluación de seguimiento de instrucciones en herramientas de prompting: el 82,07 % en IFEval prompt-strict sirve para validar plantillas de sistema antes de desplegar otros modelos más pequeños en cascada.
- Prototipado de razonamiento estructurado con WS-Loop: el mecanismo de bucle con k=3, con KL de 0,0004 respecto a k=1, ofrece una vía para generar razonamiento iterativo sin degradar la distribución.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, con el tamaño de cada conjunto entre paréntesis:

| Benchmark | BF16 (Complete) | NVFP4 |
|---|---:|---:|
| ARC-Challenge (1172) | 55,55 % | 55,72 % |
| GPQA-Diamond (198) | 34,85 % | 29,29 % |
| GSM8K (1319) | 95,98 % | 96,21 % |
| MATH-500 (500) | 77,40 % | 74,80 % |
| IFEval (541) | 82,07 % | 82,44 % |
| HumanEval+ (164) | 89,02 % | 87,20 % |
| MBPP+ (378) | 77,51 % | 79,10 % |
| BFCL (40) | 85,00 % | 80,00 % |
| Coherency-64 (0 leaks) | 95,31 % | 93,75 % |
| 16K Long-Horizon (20) | 100,00 % | 100,00 % |
| Macro de 10 benchmarks | 79,27 % | 77,85 % |

No se han publicado comparaciones con modelos rivales en la información disponible.

## Requisitos de hardware

- VRAM estimada: bf16 ronda los 55,6 GB solo en pesos (27,78 mil millones × 2 bytes), sin margen para activaciones ni caché KV; NVFP4 reduce los pesos a 22,114 GB; SuperTern-v3.5 a 25,884 GB.
- GPUs recomendadas: A100 80 GB y H100 SXM para bf16 con holgura; L40S o A100 40 GB viables para NVFP4.
- GPU de consumo: una RTX 4090 (24 GB) solo puede ejecutar las variantes cuantizadas NVFP4 o SuperTern-v3.5 con margen ajustado y contexto corto; en bf16 no cabe.
- Opciones de despliegue: al publicarse pesos en safetensors, son aplicables vLLM, TGI y backends que soporten Gated DeltaNet; la model card no detalla una receta concreta de servidor. El formato GGUF no está presente en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la información proporcionada para modelos de la misma familia o tamaño, por lo que no se incluye una comparativa cuantitativa. Como referencia estructural, el modelo pertenece a la clase de transformers densos de 27-28 mil millones de parámetros, categoría en la que suelen situarse fichas como Gemma 2 27B o Mistral Large, aunque sus especificaciones no han sido verificadas contra esta fuente.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Temple-Medium-DaisyRose-27B-Complete | 27,78 B | no disponible | Apache 2.0 | Disponible en HF |
| Alternativas de 27-28 B | no disponible | no disponible | no disponible | no disponible en esta búsqueda |

## Limitaciones y advertencias

- La model card está orientada a resultados de validación interna y detalla métricas por benchmark, pero no documenta composición del dataset ni proceso de entrenamiento, lo que dificulta evaluar sesgos.
- GPQA-Diamond con 34,85 % en BF16 y 29,29 % en NVFP4 indica que el razonamiento de nivel posgrado sigue siendo un punto débil.
- La muestra de BFCL es muy reducida (40 elementos), por lo que el 85 % tiene alta incertidumbre estadística.
- La cuantización SuperTern-v3.5 omite `linear_attn` y `self_attn` (solo afecta proyecciones MLP densas) y reduce el coseno medio a 0,94696, con una caída esperable en tareas sensibles.
- La longitud máxima de contexto efectiva no está declarada; solo se certifica comportamiento hasta 16K.
- Los idiomas soportados no están documentados; no se recomienda asumir cobertura multilingüe amplia.
- Licencia Apache 2.0: uso comercial permitido, con obligaciones de atribución y sin garantías de idoneidad por parte del autor.
- Checkpoint publicado el mismo día de su creación, con 0 descargas y 0 likes: no hay validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-DaisyRose-27B-Complete
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Perfil del autor: https://huggingface.co/LeonidasTGBU
