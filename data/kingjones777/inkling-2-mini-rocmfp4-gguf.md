# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling-2-Mini-ROCmFP4-GGUF es una cuantizacion del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario kingjones777. Se trata de una build especifica para hardware AMD Strix Halo (Ryzen AI Max+ 395 con GPU integrada Radeon 8060S, arquitectura gfx1151) que utiliza el motor de inferencia Super Roc y un tipo de tensor propio denominado ROCmFP4. El modelo base es un mixture-of-experts con vision, de 26.070.385.152 parametros totales (26,07 mil millones) y aproximadamente 3,4 mil millones activos por token, con una arquitectura de tipo "looped MoE".

La relevancia de esta publicacion es doble. Por un lado, demuestra la viabilidad de ejecutar un MoE multimodal de 26B en una APU de consumo con memoria unificada de 128 GB, algo impensable hace unos anos. Por otro, introduce una ruta de cuantizacion FP4 especifica para ROCm que no es compatible con llama.cpp ni con otras herramientas estandar, lo que la convierte en una opcion de nicho pero tecnicamente interesante para quienes trabajan con hardware AMD.

El archivo GGUF pesa 15,26 GB y combina capas en ROCmFP4 (expertos y proyecciones de atencion), Q8_0 (embeddings, cabeza de salida y proyecciones menores) y F32 (controladores de bucle, router y normalizaciones). Requiere Super Roc 0.21.0 o superior y no carga en otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con vision y bucles (looped MoE), transformer |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | 32.768 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (expertos y proyecciones de atencion), Q8_0 (embeddings, output head, proyecciones pequenas), F32 (loop controllers, router, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variante ROCmFP4 A4H8X, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con mecanismo de bucles (looped MoE) y capacidad de vision (pipeline image-text-to-text). Con 26,07B parametros totales y unos 3,4B activos, se situa en la categoria de modelos eficientes en inferencia: cada token solo activa una fraccion del total, lo que reduce el coste computacional por token a costa de requerir la memoria completa del modelo residente.

La cuantizacion ROCmFP4 es una innovacion del autor de esta build: un tipo de tensor disenado para aprovechar las capacidades FP4 de las GPU AMD bajo ROCm. Segun la model card, las proyecciones de atencion y los expertos se almacenan en ROCmFP4, mientras que los componentes sensibles (embeddings, cabeza de salida, router, normas y controladores de bucle) se mantienen en Q8_0 o F32 para preservar calidad. El resultado es un archivo de 15,26 GB que, segun las mediciones del autor, alcanza una perplejidad de 7,745 frente a 7,654 del BF16 en llama.cpp y 7,662 del UD-Q4_K_XL, es decir, una degradacion muy contenida (aproximadamente 1,2 % respecto al BF16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. La model card de esta cuantizacion no lo detalla.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat embebida.
- Razonamiento con niveles de esfuerzo configurables: none, minimal, low, medium, high (por defecto), xhigh, max, o un valor numerico entre 0.0 y 0.99.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector de vision mmproj-F16.gguf.
- Tool calling / function calling: la model card reporta 6 de 7 llamadas correctas tanto con tool_choice required como con auto.
- Generacion de codigo: medida a 51,1 tok/s de media en 6 prompts de codigo.
- Decodificacion especulativa mediante el drafter DSpark (dspark-Inkling-2-Mini-Q8_0_Old.gguf), con una tasa de aceptacion del 79 % en las pruebas del autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local multimodal en estacion de trabajo AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada y permite conversaciones con imagenes y texto sin depender de la nube, usando el proyector mmproj-F16 y una ventana de 32K tokens.
- Generacion de codigo en entornos de desarrollo con GPU integrada: los 51,1 tok/s medidos en generacion de codigo y el soporte de tool calling lo hacen util para autocompletado y refactorizacion asistida en local.
- Automatizacion de agentes con llamadas a herramientas: la tasa de acierto de 6/7 en tool calling (tanto en modo required como auto) permite construir pipelines de agentes que invocan APIs o funciones del sistema.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Razonamiento con esfuerzo ajustable: los niveles de reasoning strength permiten usar el modelo en modo rapido (none o minimal) para tareas simples y en modo profundo (high o max) para problemas complejos, optimizando latencia segun el caso.
- Despliegue de servidor compatible con endpoints: la etiqueta endpoints_compatible y el servidor superroc serve con --served-model-name permiten exponer el modelo como API compatible con clientes de chat.
- Experimentacion con cuantizacion FP4 en ROCm: util para investigadores que quieran evaluar el impacto de ROCmFP4 frente a Q4_K_XL o BF16 en tareas concretas, con las metricas de perplejidad ya publicadas como referencia.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.21.0, una peticion a la vez, temperatura 0, cache de prompt en frio:

| Medicion | Resultado |
|---|---:|
| Procesamiento de prompt, 1.617 tokens | 1.513,8 tok/s |
| Generacion tras ese prompt (256 tokens) | 41,3 tok/s |
| Procesamiento de prompt, 14.257 tokens | 1.569,5 tok/s |
| Generacion tras ese prompt (256 tokens) | 38,5 tok/s |
| Procesamiento de prompt, 28.642 tokens | 1.541,3 tok/s |
| Generacion tras ese prompt (256 tokens) | 35,6 tok/s |
| Generacion de codigo, 6 prompts, 256 tokens, media (rango) | 51,1 tok/s (47,3-55,5) |
| Tokens draft aceptados en esos prompts | 527 de 664 (79 %) |
| Tool calls correctas, tool_choice required / auto | 6/7 / 6/7 |

Calidad (misma particion de 8 x 512 tokens de texto en ingles, posiciones 256-510):

| Comprobacion | Este archivo (Super Roc) | BF16 (llama.cpp) | UD-Q4_K_XL (llama.cpp) |
|---|---:|---:|---:|
| Perplejidad | 7,745 | 7,654 | 7,662 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 15,26 GB; se necesita ademas el proyector de vision mmproj-F16.gguf y, opcionalmente, el drafter DSpark (402 MB). En la configuracion medida se usaron 128 GB de memoria unificada en una APU.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo declarado. No hay informacion sobre otras GPU AMD o NVIDIA.
- GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no se ha verificado en GPU discretas de consumo.
- Opciones de despliegue: exclusivamente Super Roc 0.21.0 o superior (superroc serve). No carga en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 35,6-41,3 tok/s de generacion con prompts de 1.617 a 28.642 tokens; 1.513-1.569 tok/s de prefill; 51,1 tok/s en generacion de codigo con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-ROCmFP4-GGUF (este) | 26,07B totales / ~3,4B activos | 32.768 tokens (configurado) | 35,6-51,1 tok/s en Strix Halo; perplejidad 7,745 | Apache-2.0 | Solo Super Roc |
| Inkling-2-Mini BF16 (llama.cpp) | 26,07B totales / ~3,4B activos | no disponible | Perplejidad 7,654 | Apache-2.0 | llama.cpp |
| Inkling-2-Mini UD-Q4_K_XL (llama.cpp) | 26,07B totales / ~3,4B activos | no disponible | Perplejidad 7,662 | Apache-2.0 | llama.cpp |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo carga en Super Roc 0.21.0 o superior; no funciona en llama.cpp, Ollama, vLLM, TGI ni otras herramientas estandar.
- Hardware objetivo muy especifico: disenado para gfx1151 (Strix Halo); no se ha validado en otras GPU.
- Perdida de calidad por cuantizacion: la perplejidad sube de 7,654 (BF16) a 7,745, una degradacion de aproximadamente 1,2 %; aceptable pero no nula.
- Decodificacion especulativa limitada: el drafter DSpark solo actua en peticiones greedy (temperatura 0); las peticiones con muestreo usan el paso de decodificacion normal.
- Idiomas soportados no disponibles: no se puede confirmar el alcance multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe.
- Sesgos: no documentados en la model card.
- Tool calling imperfecto: 6 de 7 llamadas correctas, lo que implica un 14 % de fallo en las pruebas del autor; en produccion conviene validar y reintentar.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y del motor Super Roc por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release Super Roc 0.21.0: https://github.com/kingjones30/superroc/releases/tag/v0.21.0
- Model card en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/inkling-2-mini/README.md
