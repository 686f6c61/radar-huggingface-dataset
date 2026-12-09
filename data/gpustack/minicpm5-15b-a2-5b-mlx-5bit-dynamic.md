# gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-5bit-dynamic es una cuantizacion de 5 bits con precision mixta y esquema dinamico del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenBMB. La version aqui descrita la publica gpustack y esta empaquetada de forma nativa para MLX, el framework de Apple para ejecutar modelos sobre silicio de la serie M. El objetivo es claro: permitir que un modelo MoE de 15.000 millones de parametros totales con unos 2.500 millones de parametros activos se ejecute en un Mac con memoria unificada, algo inviable con los pesos originales en BF16.

El checkpoint emplea cuantizacion afin de grupo (`group_size = 64`, metodo RTN) con overrides de precision por modulo: las capas de embedding y `lm_head` se conservan en BF16, 196 modulos de proyeccion (atención y MLP) pasan a 8 bits y el resto de proyecciones cuantizadas quedan en 5 bits, mientras que las normas y los routers del MoE se mantienen en BF16. El resultado son aproximadamente 10,57 GiB de pesos repartidos en 6 shards, lo que reduce de forma notable el espacio respecto al modelo base.

Es relevante ahora porque el ecosistema de inferencia local en Apple Silicon esta madurando rapido y este tipo de cuantizaciones dinamicas permiten desplegar arquitecturas MoE eficientes en hardware de consumo. La licencia Apache 2.0 del modelo base facilita su uso comercial, y el empaquetado esta pensado para el motor Genie de gpustack, que enruta kernels de Metal y gestiona cache de prefijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`minicpm5_moe`) |
| Parametros totales | 15.002.556.640 (~15,0 B) |
| Parametros activos | ~2,5 B (segun nombre del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits dinamico con precision mixta (BF16, Q8G64, Q5G64); `group_size = 64`, metodo `rtn`, empaquetado `affine` de MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 shards, ~10,57 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (`minicpm5_moe`). Los routers del MoE (`mlp.gate` y `e_score_correction_bias`) se conservan en BF16 en esta cuantizacion, lo que preserva la fidelidad del enrutamiento de expertos, un punto critico en arquitecturas MoE donde un router degradado afecta a la seleccion de expertos y, por tanto, a la calidad global. Las normas tambien quedan sin cuantizar. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta ficha reside en el propio esquema de cuantizacion: una politica dinamica que asigna 8 bits a las proyecciones mas sensibles (q, k, o, gate, up, down) y 5 bits al resto, manteniendo embedding, `lm_head`, normas y routers en BF16. El empaquetado usa safetensors alineados a cabecera de 64 bytes y sin claves de relleno virtual, lo que facilita la carga en MLX. El motor recomendado, Genie, aporta kernels de Metal enrutados por hardware, dimensionado automatico de contexto sobre memoria unificada y cache de prefijos radix sin copia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de generacion de una funcion de Fibonacci en Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en el repo).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: ejecutar el modelo en un Mac con Genie para autocompletar y generar funciones, como el ejemplo de Fibonacci de la model card, sin enviar codigo a servicios externos.
- Prototipado de chatbots sobre Apple Silicon: servir el modelo con `genie serve` y consumir el endpoint local para conversaciones multi-turno durante el desarrollo, aprovechando la cache de prefijos radix para prompts repetidos.
- Evaluacion de arquitecturas MoE en hardware de consumo: usar este checkpoint para medir el rendimiento real de un MoE de 15 B en memoria unificada y comparar con alternativas densas del mismo orden.
- Inferencia privada y offline: desplegar en portatiles o equipos de sobremesa Mac donde los datos no pueden salir del dispositivo, gracias a la licencia Apache 2.0 y al formato local.
- Integracion en pipelines de desarrollo con Node.js: Genie se instala via npm y expone comandos `serve`, `start`, `generate`, lo que facilita incorporarlo a scripts y flujos de CI en entornos macOS.
- Demos y pruebas de concepto en ferias o entornos sin GPU dedicada: un Mac con suficiente memoria unificada puede ejecutar el modelo de forma autonoma, sin depender de servidores remotos.
- Investigacion sobre cuantizacion dinamica: el esquema con overrides por modulo sirve como referencia para estudiar el impacto de mezclar 5 y 8 bits en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 10,57 GiB de pesos; el consumo real anadira overhead de contexto y cache KV, por lo que conviene reservar margen adicional sobre la memoria unificada.
- Hardware objetivo: Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado segun la model card); no esta pensado para GPU NVIDIA.
- Cabe en Mac con memoria unificada de 16 GB o superior, aunque 24-32 GB ofrece mas holgura para contextos largos.
- Despliegue: motor Genie de gpustack (recomendado, instalacion via npm), con comandos `serve`, `start`, `generate`; otros runners MLX no estan documentados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic (este) | 15,0 B totales / ~2,5 B activos | no disponible | safetensors MLX 5-bit mixto | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0 B totales / ~2,5 B activos | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Alternativas MLX de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otras cuantizaciones MLX del mismo modelo o con modelos de tamano equivalente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con prompts largos.
- Dependencia del ecosistema MLX y de Apple Silicon: no es ejecutable en GPU NVIDIA ni en entornos x86 convencionales sin conversion.
- El motor recomendado (Genie) requiere Node.js 18+ y macOS 14.0+; conviene validar la version de macOS antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias explicitas sobre el comportamiento del checkpoint cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Genie (gpustack): https://github.com/gpustack/genie
