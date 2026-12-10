# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF

## Resumen
Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF es una cuantizacion GGUF publicada por DavidAU sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 56.376 millones de parametros totales (35B activos segun la nomenclatura del autor). El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta version anade un conjunto de plantillas de sistema y "constructs" (instrucciones preconfiguradas) que el autor denomina Turbo-Brilliance V2.0, con modos de instruccion, razonamiento bajo, alto y muy alto, ademas de constructos de agente, profesor, coder y creativo.

La relevancia de esta publicacion es practica: ofrece pesos en formato GGUF listos para llama.cpp y derivados (LMStudio, Unsloth Studio, llama-server), con varias cuantizaciones que permiten ejecutar un modelo de 56B totales en GPU de consumo mediante offload parcial a SSD/RAM. El autor reporta velocidades de 170-195 tokens por segundo en una RTX 5090 con Q4_K_M y ventanas de contexto de hasta 100k tokens sin comprimir en torno a 23,3 GB de VRAM.

Se trata de una modificacion no oficial del modelo base: no cambia los pesos del transformer, sino que empaqueta plantillas de prompt, modos de razonamiento y archivos auxiliares (mmproj para vision, tensores ngram intercambiables) para orientar el comportamiento del modelo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | 35B (denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 1.000.000 de tokens segun el autor; se recomienda minimo 32k y 100k+ para casos complejos |
| Tipos de cuantizacion | GGUF: IQ2_S, IQ4_XS, Q4_K_M, Q6, Q8, ademas de GSQ-RCO (4 variantes) y Neo quants; tensor ngram intercambiable en q4_0, q5_0, Q8_0 y BF16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por cuantizacion en GSQ-RCO y Neo), con archivo mmproj separado para vision |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 56,4B parametros totales con aproximadamente 35B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no aparece en la model card proporcionada.

La capa anadida por DavidAU no modifica los pesos: consiste en plantillas de sistema ("constructs") que activan modos de instruccion o razonamiento mediante etiquetas en el prompt o a nivel de API, un sistema de ayuda interactivo que se invoca escribiendo "help" en un chat nuevo, y archivos GGUF divididos que permiten intercambiar en caliente el tensor ngram entre RAM/SSD para ajustar calidad o consumo. El autor menciona cuatro modos de razonamiento de Qwen 4 (instruct sin tokens de razonamiento, razonamiento estandar, alto y muy alto) y mas de 200 modos combinados de instruccion y razonamiento, ademas de 21 constructos AGI.

## Capacidades
- Generacion de texto conversacional multi-turno con ventanas de contexto de hasta 1M de tokens (32k minimo recomendado).
- Razonamiento en cuatro niveles seleccionables: instruct (cero tokens de razonamiento), razonamiento estandar, alto y muy alto.
- Soporte de tool calling y function calling, con recomendacion del autor de usar cuantizaciones Q6 o Q8 y modos de razonamiento medio o alto.
- Capacidades de agente y razonamiento multi-paso, con constructos especificos de agente ("007" y versiones AGI) para flujos automatizados.
- Entrada de imagen: el pipeline declarado es image-text-to-text y se distribuye un archivo mmproj para vision.
- Generacion de codigo, con un constructo "Coder AI" dedicado.
- Escritura creativa, ficcion, roleplaying y generacion por generos, con constructos creativos.
- Multilingue en 16 idiomas, incluido el espanol.
- Constructos especializados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI y Agent AI.

## Casos de uso
- Atencion al cliente automatizada: con 100k tokens de contexto el modelo mantiene historiales largos de conversacion y documentacion de producto en la misma ventana, y el modo instruct reduce latencia al evitar tokens de razonamiento.
- Generacion de codigo en produccion: el soporte de tool calling y el constructo Coder permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, usando Q8 para maximizar la fiabilidad del formato de llamada a herramientas.
- Agentes autonomos multi-paso: los constructos Agent y AGI estan pensados para tareas encadenadas con uso de herramientas; conviene validar el modo "007" por su impacto en velocidad.
- Analisis de documentos largos con imagen: el pipeline image-text-to-text y el archivo mmproj permiten procesar capturas, diagramas o PDF escaneados junto con texto extenso en una sola ventana.
- Asistencia educativa: el constructo Universal Teacher AI orienta al modelo a explicar conceptos por niveles, adecuado para plataformas de formacion con usuarios de distintos perfiles.
- Escritura creativa y guiones: los modos creativos y de roleplaying permiten generar ficcion por generos y mantener coherencia de personajes en contextos largos.
- Despliegue en estacion de trabajo con GPU de consumo: con Q4_K_M e IQ2_S el modelo cabe en tarjetas de 24 GB y 16 GB respectivamente mediante offload parcial, lo que habilita prototipado local sin infraestructura de datacenter.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta cifras de velocidad de inferencia: 170-195 tokens por segundo en una RTX 5090 con Q4_K_M, y mas de 200 tokens por segundo en el mismo cuantizado segun la descripcion general.

## Requisitos de hardware
- VRAM estimada: Q4_K_M con contexto de 100k en BF16 sin comprimir ocupa aproximadamente 23,3 GB, con unos 14 GB del modelo offloadados a SSD o RAM.
- IQ2_S cabe en tarjetas de 16 GB con contexto de 50k a 100k, aplicando el mismo esquema de offload.
- GPU recomendadas: RTX 5090 (170-195 t/s con Q4_K_M), RTX 4090 y GPUs de 24 GB para Q4_K_M, GPUs de 16 GB para IQ2_S.
- Despliegue: llama.cpp, llama-server, LMStudio y Unsloth Studio; el autor exige versiones actualizadas de la aplicacion y de llama.cpp.
- Almacenamiento: el repositorio ocupa 346 GB; cada cuantizacion se distribuye en dos archivos que deben descargarse en la misma carpeta.
- Parametros de muestreo sugeridos: temperatura 0,5-1, top-k 64, top-p 0,95, min-p 0,05, sin penalizacion de repeticion y sin cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-200x (este) | 56,4B totales / 35B activos | Hasta 1M | Apache 2.0 | GGUF | Constructos y modos de razonamiento anadidos por la comunidad |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 35B activos | No disponible en la informacion | Apache 2.0 | safetensors y derivados | Sin plantillas ni constructos adicionales |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Es una modificacion no oficial: los constructos y modos son plantillas de prompt, no mejoras verificadas de los pesos; el rendimiento real depende del modelo base.
- El autor no aporta benchmarks; las afirmaciones de mejora de calidad ("extra IQ", "SOTA") no estan respaldadas por mediciones publicadas.
- Riesgo de alucinacion propio de un modelo de lenguaje de gran tamano, agravado si se usan modos de razonamiento muy alto con contextos mal delimitados.
- El tool calling puede degradarse con cuantizaciones bajas; el propio autor recomienda Q6 o Q8 para estas tareas.
- El contexto maximo de 1M de tokens no esta verificado de forma independiente y su uso practico exige mucha VRAM o compresion.
- El modelo ocupa 346 GB en repositorio y requiere descargar dos archivos por cuantizacion; una descarga incompleta impide la carga.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y el autor de la cuantizacion no ofrece garantias adicionales.
- Los constructos AGI y de agente pueden reducir la velocidad y no sustituyen a una validacion en produccion.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad en la model card proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos del autor en tendencia: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes del autor: https://huggingface.co/DavidAU/support
- Modelo de referencia con la documentacion de modos: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
