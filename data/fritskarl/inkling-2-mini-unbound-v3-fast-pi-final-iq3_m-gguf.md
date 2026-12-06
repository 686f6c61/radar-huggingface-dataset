# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF

## Resumen
Inkling-2-Mini-Unbound-v3-Fast-pi-final · IQ3_M es una cuantización GGUF de 12 GiB del modelo Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) con 26.070.385.152 parámetros totales, preparado por fritskarl para su uso como agente de programación local en tarjetas de 16 GB de VRAM. El modelo parte de la base de Thinking Machines y acumula tres adaptaciones: Unbound v3 de nokeepai (elimina rechazos y añade el complemento Prime para forzar la acción), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y el adaptador pi final de harness-hub (entrenado por RL para el agente de programación pi con esfuerzo de razonamiento alto).

La relevancia de esta ficha radica en que empaqueta un MoE de 26B en un único archivo de 12 GiB con pérdida de calidad mínima frente al original en BF16: divergencia KL media de 0.0231, 96,3 % de coincidencia en top-1 y un incremento de perplejidad de solo el 0,78 %. Según la model card, el adaptador pi aporta +12,7 puntos en Terminal-Bench 2.1 bajo un límite de una hora y entre un 38 % y un 40 % menos de tokens de salida por tarea resuelta.

Se distribuye bajo licencia Apache 2.0, en formato GGUF con diseño `inkling2_loop`, compatible con llama.cpp, LM Studio y Splash. Es un modelo solo de texto, sin visión en esta build, y explícitamente sin censura (uncensored), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), diseño `inkling2_loop` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K recomendado en GPU de 16 GB; hasta 128K en Splash (Mac) |
| Tipos de cuantizacion | IQ3_M (esta build); el autor referencia también oQ4e MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12,0 GiB), imatrix incluida, `mtp.safetensors` con drafter DSpark |

## Arquitectura y entrenamiento
El modelo es un transformer MoE derivado de Inkling-2-Mini de Thinking Machines, con expertos en NVFP4/MXFP8 y atención en BF16 en su versión original. Sobre esa base se aplicaron tres modificaciones secuenciales documentadas en la model card: primero Unbound v3 de nokeepai (revisión `14d5c3e`), que elimina los rechazos y fusiona el complemento Prime para reducir la deliberación; después el adaptador pi final de harness-hub (revisión `610e917`, LoRA de rango 32 y alpha 64), fusionado como `W + (α/r)·B·A` sobre los 96 tensores de atención q/k/v/o y entrenado por RL para el agente pi con esfuerzo de razonamiento alto; y por último el delta Fast de Lucebox, aplicado sobre `attn.wo_ud` en las 24 capas, que recorta aproximadamente a la mitad los tokens de pensamiento.

La cuantización a IQ3_M se realizó con una imatrix propia (`imatrix-v3-fast-pi-final.gguf`, 86 MiB) y se validó con `llama.cpp --kl-divergence` sobre 60 secuencias de 512 tokens de código y documentación reservados, comparando contra el GGUF BF16 del mismo checkpoint. El resultado es una KL media de 0.0231, KL en el percentil 99 de 0.285, 96,3 % de coincidencia en top-1 y +0,78 % de perplejidad respecto a la fuente. El repositorio incluye además `mtp.safetensors` (606 MiB) con el drafter oficial DSpark para runtimes que lo aprovechen como decodificación especulativa.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento configurable mediante esfuerzo de razonamiento (`high` es el valor para el que fue entrenado el adaptador pi).
- Programación y uso como agente de código: el adaptador pi está entrenado por RL para tareas de terminal y edición de archivos con el agente pi.
- Tool calling y function calling: la model card reporta llamadas bien formadas en 10 de 10 comprobaciones.
- Razonamiento multi-paso y bucles de agente: la prueba de galería de fotos completó 10/10 en dos ejecuciones, con 38 y 40 llamadas a herramientas y sin bucles.
- Razonamiento conciso gracias al delta Fast, que reduce aproximadamente a la mitad los tokens de pensamiento.
- Sin rechazos (uncensored): sigue instrucciones que otros modelos rechazarían, incluidas potencialmente dañinas.
- Solo texto en esta build; la visión está disponible únicamente en la variante oQ4e MLX para Apple Silicon.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Agente de programación local: integrado con el agente pi mediante API compatible con OpenAI (`openai-completions`), el modelo edita archivos, ejecuta comandos y resuelve tareas de terminal en una GPU de 16 GB, con un contexto de 64K que permite mantener el estado del repositorio en memoria.
- Automatización de tareas de CI/CD: sus llamadas a herramientas bien formadas y su capacidad multi-paso permiten encadenarlo en pipelines que ejecutan tests, interpretan fallos y proponen parches sin intervención humana.
- Asistente de terminal en estaciones de trabajo con una sola GPU consumer: al ocupar 12 GiB en IQ3_M, cabe en tarjetas de 16 GB y deja margen para el contexto con `-ub 128`, lo que lo hace viable en equipos de desarrollo individuales.
- Refactorización y análisis de código en repositorios grandes: la ventana de 64K y el razonamiento conciso de Fast reducen el coste por tarea (38-40 % menos tokens de salida según harness-hub), lo que abarata el procesamiento por lotes.
- Investigación sobre alineación y robustez: al ser uncensored y con rechazos eliminados, sirve para estudiar comportamientos que otros modelos bloquean, siempre con el filtrado adecuado en la aplicación.
- Despliegue en Apple Silicon con decodificación especulativa: mediante Splash y el drafter DSpark, con contexto de hasta 128K y esfuerzo de razonamiento alto por defecto, para prototipado rápido en Mac.
- Evaluación comparativa de cuantizaciones: la imatrix y los datos de KL publicados permiten reproducir el análisis de pérdida de calidad frente a BF16 en pipelines de investigación.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Contexto |
|---|---|---|
| Terminal-Bench 2.1 (adaptador pi) | +12,7 puntos | Límite de 1 hora, medido por harness-hub |
| Tokens de salida por tarea resuelta | -38 % a -40 % | Frente a la build previa sin adaptador pi |
| KL media vs BF16 (IQ3_M) | 0.0231 | 60 × 512 tokens, código y documentación |
| KL percentil 99 | 0.285 | Misma medición |
| Coincidencia top-1 | 96,3 % | Misma medición |
| Perplejidad vs fuente | +0,78 % | Misma medición |
| Prueba de bucle de galería de fotos | 10/10 en 2 ejecuciones | 38 y 40 llamadas, 2,7 y 2,4 min (M3 Max, oQ4e) |
| Verificación de tool call | 10/10 llamadas bien formadas | Build oQ4e |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: 12,0 GiB para los pesos en IQ3_M; con contexto de 64K y caché KV en q8_0 cabe en una GPU de 16 GB usando `-ub 128` (con `-ub 512` se desborda la VRAM).
- GPU recomendadas: tarjetas NVIDIA de 16 GB (por ejemplo RTX 4080, RTX 4070 Ti Super, RTX 5070 Ti) para el contexto completo; A100 y H100 sobradas para mayor contexto o concurrencia; Apple Silicon vía Splash con hasta 128K.
- Cabe en GPU consumer de 16 GB; en tarjetas de 12 GB no cabría a contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Splash en Mac; el drafter DSpark (`mtp.safetensors`) se usa en runtimes que lo soportan.
- Ajustes recomendados: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -b 512 -c 65536 -np 1 --jinja --temp 0.6 --top-p 1.0`; esfuerzo de razonamiento por petición con `"chat_template_kwargs": {"reasoning_effort": "high"}`.
- Latencia y throughput: la prueba de agente en M3 Max completó tareas de 38-40 llamadas en 2,4-2,7 minutos; no se publican cifras de tokens por segundo para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-Fast-pi-final IQ3_M (este) | 26,07B totales | 64K-128K | IQ3_M, 12 GiB | Apache 2.0 | Adaptador pi final, razonamiento conciso, uncensored |
| Inkling-2-Mini-Unbound-v3-Fast-pi IQ3_M (preview) | 26,07B totales | 64K-128K | IQ3_M, 12 GiB | Apache 2.0 | Misma receta con adaptador pi preview; KL 0.0227, top-1 96,4 % |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final oQ4e (MLX) | 26,07B totales | no disponible | oQ4e | Apache 2.0 | Añade visión en Apple Silicon; usado para las pruebas de agente |
| Inkling-2-Mini (Thinking Machines, base) | 26,07B totales | no disponible | BF16 y otras | no disponible | Modelo original sin Unbound, Fast ni pi |

## Limitaciones y advertencias
- Modelo uncensored: Unbound elimina los rechazos y sigue instrucciones dañinas; la responsabilidad del filtrado recae en la aplicación.
- Riesgo de bucles de pensamiento con temperatura 0; el autor recomienda temperatura 0.6 y top_p 1.0.
- Pruebas limitadas: esta build GGUF solo se validó en calidad de cuantización; las pruebas de agente y API se hicieron sobre la variante oQ4e MLX, no sobre este archivo.
- Solo texto: no incluye visión en esta build.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- El adaptador pi no fue entrenado con la Responses API; debe usarse `openai-completions` y ajustar `contextWindow` al `-c` del servidor para que pi compacte a tiempo.
- Con `-ub 512` el modelo se desborda de la VRAM en tarjetas de 16 GB; requiere `-ub 128`.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las implicaciones del contenido sin censura deben evaluarse antes de desplegar en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build previa IQ3_M (preview): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Variante oQ4e MLX con visión: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Modelo base Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Delta Fast de Lucebox: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi de harness-hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador pi en GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Utilidad pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
