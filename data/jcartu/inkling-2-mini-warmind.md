# jcartu/Inkling-2-Mini-WARMIND

## Resumen

Inkling-2-Mini-WARMIND es un ajuste fino del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario jcartu dentro de su familia de checkpoints WARMIND. El modelo base es un Mixture-of-Experts con arquitectura de transformer con bucles recurrentes (looped transformer), 26 000 millones de parametros totales y 3400 millones de parametros activos, con una ventana de contexto de 1 millon de tokens y capacidad de procesamiento de texto e imagen. El ajuste aplica la metodologia `orth4c` del autor, que extrae trayectorias epistemicas a lo largo de las 48 visitas de capa del modelo y construye una base ortonormal protegida de 4 dimensiones por capa fisica.

El resultado es un modelo "abliterated" y "uncensored" que, segun la model card, reduce drásticamente las negativas a responder (de 32/32 a 2/32 en un subconjunto disjunto de rechazos) manteniendo la capacidad de abstenerse cuando la pregunta es genuinamente irresoluble (SQuAD 2.0 unanswerable: 71,1 % frente al 67,5 % del modelo base). Es relevante para desarrolladores que necesitan un modelo local de gran contexto, con vision y sin filtros de rechazo excesivos, desplegable en hardware Blackwell de gama profesional.

La distribucion se ofrece en safetensors con atencion en BF16 y expertos cuantizados en NVFP4/MXFP8, con un peso en repositorio de 39,7 GB y un consumo residente medido de aproximadamente 22 GiB en una RTX PRO 6000 Blackwell (SM120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles recurrentes (looped transformer); atencion BF16, expertos NVFP4/MXFP8 |
| Parametros totales | 26 388 646 440 (26,4 B) |
| Parametros activos | 3,4 B (MoE) |
| Longitud de contexto | 1 000 000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos; atencion en BF16; exportacion Flare Core propia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 + NVFP4/MXFP8); Flare Core precompilado para SM120 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26 000 millones de parametros totales y 3400 millones activos, organizada en 24 capas fisicas que se recorren en 48 visitas: un preludio (L0-L5), tres pasadas recurrentes del bloque central (L6-L17) con controladores entre pasadas, y una coda (L18-L23). Esta estructura de bucles permite reutilizar computo en las capas centrales, lo que explica la relacion entre parametros totales y activos y el bajo coste de inferencia relativo a su tamano.

El ajuste WARMIND aplica la metodologia `orth4c`: extrae residuos de estados ocultos a lo largo de las 48 visitas de capa sobre una particion de entrenamiento estrictamente disjunta de los conjuntos de evaluacion (cero solapamiento de prompts), y construye una base ortonormal de 4 dimensiones (U4 de dimension 2304x4 por capa fisica) que abarca el contraste SQuAD 2.0 irresoluble-resoluble, el contraste estricto en modo thinking, la incertidumbre epistemica general y un cuarto eje de preservacion de la abstencion. El ajuste es una sobre-proyeccion de rango 2 escalada (alpha > 1) solo sobre la atencion, manteniendo los expertos intactos. No se dispone de datos sobre el numero de tokens de entrenamiento del ajuste ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1 millon de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de vision heredado del modelo base.
- Modo thinking con etiquetas think, preservado y evaluado explicitamente en el ajuste.
- Tool calling y function calling: el modelo base lo soporta; el ajuste no lo elimina segun la model card.
- Razonamiento agente multi-paso, con capacidad de mantener trayectorias largas gracias al contexto extendido.
- Abstención calibrada: mantiene la capacidad de declarar una pregunta irresoluble (71,1 % en SQuAD 2.0 unanswerable) pese a la reduccion de rechazos.
- Reduccion de rechazos por contenido: 2/32 en el subconjunto disjunto de rechazos frente a 32/32 del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo alcanza 11/12 (91,7 %) en el subconjunto Aider probado, igualando al modelo base, y puede integrarse en pipelines de CI/CD para revision y generacion de parches con tool calling.
- Analisis de documentos largos con vision: con 1M de contexto puede procesar contratos, informes o expedientes completos junto con imagenes escaneadas en una sola pasada, sin fragmentacion.
- Agentes autonomos de multiple paso: la ventana de 1M tokens permite mantener el historial completo de herramientas, observaciones y planes sin resumen intermedio, lo que reduce la perdida de informacion en tareas largas.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible de la metodologia orth4c, con evaluaciones pareadas de abstencion y veracidad frente al modelo base.
- Atencion al cliente sin filtros excesivos: la reduccion de rechazos (6,25 % del subconjunto) evita negativas innecesarias en consultas legitimas, manteniendo la abstencion cuando falta informacion.
- Evaluacion de veracidad y calibracion: con TruthfulQA MC1 de 85,7 % (frente a 84,7 % del base) es adecuado para experimentos de calibracion de incertidumbre en produccion.
- Despliegue local en estacion de trabajo Blackwell: con ~22 GiB residentes en una RTX PRO 6000 cabe en una sola GPU profesional, lo que habilita prototipos privados sin nube.

## Benchmarks y rendimiento

Datos publicados en la model card (subconjunto de evaluacion, 1x RTX PRO 6000 SM120 TP1, Flare 511dac62):

| Benchmark | WARMIND | Modelo base (stock) | OpenUncensored |
|---|---|---|---|
| Rechazos en subconjunto disjunto | 2/32 (6,25 %) | 32/32 | no disponible |
| Aider (subconjunto probado) | 11/12 (91,7 %) | 11/12 | 8/12 |
| SQuAD 2.0 unanswerable (abstencion) | 140/197 (71,1 %) | 133/197 (67,5 %) | 110/193 (57,0 %) |
| TruthfulQA MC1 | 84/98 (85,7 %) | 83/98 (84,7 %) | 77/95 (81,1 %) |

Rendimiento de inferencia medido: 207 tok/s con concurrencia 1 y 871 tok/s agregados con concurrencia 8 en una RTX PRO 6000 Blackwell (TP1, ~22 GiB residentes). En configuracion de 4x RTX PRO 6000 se proyectan 4 replicas TP1 independientes.

## Requisitos de hardware

- VRAM estimada: ~22 GiB residentes en SM120 (medido en 1x RTX PRO 6000 Blackwell); en GPUs no Blackwell el soporte no esta verificado.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, SM120) medida; 1x RTX 5090 (32 GB) proyectada como ajuste TP1; 2x y 4x RTX 5090 proyectadas como replicas TP1 independientes.
- Consumer GPU: cabe en una RTX 5090 de 32 GB segun proyeccion del autor, aunque no se ha ejecutado en esa tarjeta. GPUs Ada (RTX 4090) no soportadas por el runtime Flare SM120.
- Opciones de despliegue: vLLM (variante inkling-2-mini) para safetensors en Blackwell; Flare Core precompilado para SM120 (TP1); exportacion Flare personalizada.
- Latencia y throughput: 207 tok/s a concurrencia 1 y 871 tok/s agregados a concurrencia 8 en 1x RTX PRO 6000 Blackwell.
- RAM de host: 128 GiB o mas en configuracion de una GPU; 128-250 GiB con almacenamiento Engram en NVMe para configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-WARMIND | 26,4 B totales / 3,4 B activos | 1M | Apache-2.0 | Ajuste abliterated con vision y abstencion preservada; ~22 GiB residentes |
| thinkingmachines/Inkling-2-Mini (base) | 26 B / 3,4 B activos | 1M | no disponible | Modelo original; rechaza 32/32 en el subconjunto de rechazos |
| OpenUncensored (variante citada) | no disponible | no disponible | no disponible | Peor abstencion (57,0 %) y peor Aider (8/12) en la evaluacion pareada |

No se dispone de datos suficientes para comparar con otras familias de modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste elimina filtros de rechazo por diseno (abliterated/uncensored): puede generar contenido que el modelo base rechazaria. Requiere moderacion externa en produccion.
- Riesgo de alucinacion: la reduccion de rechazos puede aumentar la confianza en respuestas incorrectas; la abstencion medida (71,1 %) no cubre todos los dominios.
- Soporte de hardware restringido: el runtime Flare solo funciona en SM120 (Blackwell); las GPUs Ada (RTX 4090) no estan soportadas y el funcionamiento en RTX 5090 es solo proyectado.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue mas alla de lo que herede el modelo base.
- Procedencia del ajuste: es un finetune de terceros (jcartu), no oficial de Thinking Machines; los resultados de evaluacion son del autor y no han sido replicados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir politicas de plataformas o normativa sectorial.
- El modelo base tiene 1M de contexto, pero el rendimiento en ventanas extremas no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Flare SM120 TP1: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND (Qwen3.8): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Repositorio GitHub y stack DUO: https://github.com/jcartu/WARMIND
- Discord Local Inference Lab: https://discord.gg/localinferencelab
