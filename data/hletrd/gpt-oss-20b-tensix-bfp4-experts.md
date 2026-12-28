# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen
`hletrd/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantización comunitaria de `openai/gpt-oss-20b` empaquetada en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) para el material de Tenstorrent (Tensix), dentro del ecosistema `tt-metal`/`ttnn`/`tt-forge`. El trabajo corresponde al usuario `hletrd` y sigue el proyecto `tensix-bfp-gptq`/`tensix-runner`, cuyo propósito es ejecutar el modelo MoE de OpenAI sobre aceleradores Blackhole o Wormhole de Tenstorrent. El modelo base mantiene 21 000 millones de parámetros totales con 3 600 millones activos, pensado para uso local o especializado con baja latencia.
La variante publicada se centra en los expertos enrutados: los expertos usan `bfloat4_b` mientras que atención y cabeza LM permanecen en `bfloat8_b` o BF16. El repositorio ocupa 34,2 GB y separa los pesos empaquetados por precisión, permitiendo ejecutar inferencia en una o varias chips Tensix mediante `tensix-runner`. Es relevante porque aporta una ruta práctica de despliegue en hardware alternativo a GPU y porque la model card de la familia indica licencia Apache 2.0, aunque esta ficha debe distinguir los datos del base model de los específicos de la cuantización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE del modelo base `openai/gpt-oss-20b`; pesos Tensix block-floating-point (`bfloat4_b`/`bfloat8_b`) para los expertos enrutados |
| Parametros totales | 21B en el modelo base OpenAI; no se indica un recuento verificado independiente para esta cuantización |
| Parametros activos | 3.6B en el modelo base OpenAI |
| Longitud de contexto | no disponible en la model card proporcionada |
| Tipos de cuantizacion | BFP4 empaquetado: expertos enrutados `bfloat4_b`, atención y LM head `bfloat8_b`, resto BF16. BFP8 empaquetado: atención, expertos enrutados y LM head `bfloat8_b`, resto BF16 |
| Idiomas soportados | no disponible; en la evaluación KL de la model card se citan posiciones de texto en inglés y coreano, pero no se declara una lista de idiomas |
| Licencia | Apache 2.0, declarada por el modelo base |
| Formato de pesos | safetensors empaquetados para Tensix/TTNN, con formatos `bfloat4_b` y `bfloat8_b` |

## Arquitectura y entrenamiento
La cuantización parte del MoE `gpt-oss-20b` de OpenAI, con 21B parámetros totales y 3,6B activos. La model card del modelo base indica que se entrenó con el formato de respuesta harmony y que debe usarse con ese formato; también documenta razonamiento configurable, cadena de pensamiento completa y cuantización MXFP4 en el modelo original. Esta publicación no detalla un entrenamiento propio: es una conversión de pesos con cuantización de coma flotante por bloques orientada a Tenstorrent Tensix y a las pilas `tt-metal`, `ttnn` y `tt-forge`.
El paquete `bfp4-packed/` declara 13,246 GB empaquetados y una KL media de 0,0636; `bfp8-packed/` declara 22,802 GB y 0,0488. Esa KL se calcula sobre 8 188 posiciones de texto plano en inglés y coreano, según la card. La ejecución requiere `tensix-runner` v0.4.0 o posterior y los kernels de `tensix-kernels`; opcionalmente los paquetes se desempaquetan a BF16 con `tensix_bfp.packed unpack`. En Blackhole `p300c` se reporta decodificación trazada, batch 1, MTP desactivado y paridad greedy 32/32.

## Capacidades
- Generación de texto en formato harmony; la model card base advierte que el modelo no funciona correctamente fuera de ese formato.
- Razonamiento con esfuerzo configurable en niveles bajo, medio y alto.
- Acceso completo a la cadena de pensamiento del modelo base, no destinada a mostrarse al usuario final.
- Llamada a funciones y salidas estructuradas nativas del modelo base.
- Capacidades agénticas del base model: uso de herramientas, navegación web y ejecución de código Python según la documentación de OpenAI.
- Ajuste fino contemplado en el modelo base; esta cuantización está orientada a inferencia en Tensix.
- Evaluación suministrada en inglés y coreano mediante KL, sin lista completa de idiomas.
- Ejecución en Tenstorrent Blackhole y uso multichip por tensores cuando el runner lo soporta.

## Casos de uso
- Prototipado en aceleradores Tenstorrent: permite probar el MoE de OpenAI en una Blackhole `p300c` con el paquete BFP4 de 13,246 GB y `tensix-runner`, útil para entornos sin GPUs CUDA.
- Servicio local de generación de texto en baja concurrencia: el batch 1 y el rendimiento reportado de 138,46 tokens/s en estado estable con una chip lo hacen adecuado para asistentes de texto individuales.
- Agentes de desarrollo con llamada a funciones: el modelo base soporta tool calling y salidas estructuradas, por lo que puede integrarse en flujos de automatización que invoquen herramientas externas.
- Ejecución de tareas de razonamiento con control de coste: el nivel de esfuerzo puede ajustarse para reducir latencia o potenciar la cadena de pensamiento según la tarea.
- Validación de paridad numérica y kernels Tensix: la card reporta paridad greedy 32/32 y PCCs completas; sirve para comprobar la fidelidad de nuevas versiones del runtime.
- Despliegue multichip en placas Blackhole: con TP2 se informa de hasta 186,39 tokens/s en estado estable para BFP4, adecuado para procesar mayor carga en un TT-QuietBox 2.
- Investigación sobre cuantización BFP4/BFP8: comparación de KL, consumo y rendimiento entre el paquete de 4 bits y el de 8 bits en un mismo modelo MoE.
- Banco de pruebas de generación de texto sin dependencia de GPU: el formato safetensors empaquetado y los kernels abiertos permiten reproducir resultados en hardware Tensix.

## Benchmarks y rendimiento
La model card no publica MMLU, HumanEval ni GSM8K para la cuantización específica. Sí incluye KL media de 0,0636 para BFP4 y 0,0488 para BFP8 sobre 8 188 posiciones en inglés y coreano. El rendimiento de Blackhole `p300c` se mide en batch 1, decodificación trazada, MTP desactivado:

| Paquete | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 TP2 | 1 146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 TP2 | 1 050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 TP4 | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 TP4 | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

## Requisitos de hardware
- Hardware principal: Tenstorrent Blackhole `p300c`, con TDP de 180 W por chip; los datos de la card proceden de TT-QuietBox 2.
- Tamaño empaquetado: 13,246 GB para BFP4 y 22,802 GB para BFP8.
- Configuraciones soportadas y medidas: una chip, dos chips en TP2 y cuatro en TP4.
- Runtime requisito: `tensix-runner` v0.4.0 o superior y `tensix-kernels`; primera ejecución con compilación de kernels más lenta.
- No se indica compatibilidad directa con GPU de consumo ni estimación separada de VRAM.
- Opciones de despliegue mencionadas: `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: ver tabla de Blackhole; en una chip BFP4 alcanza 138,46 tokens/s en estado estable y 0,569 J por token.

## Comparativa con modelos similares
No hay en la información proporcionada una comparativa frente a otros modelos o cuantizaciones de terceros. La única comparación disponible es interna entre los dos paquetes publicados:

| Paquete | Tamaño empaquetado | KL media | Chip 1: estable | 2 chips TP2: estable | 4 chips TP4: estable |
|---|---:|---:|---:|---:|---:|
| BFP4 | 13,246 GB | 0,0636 | 138,46 tok/s | 186,39 tok/s | 176,43 tok/s |
| BFP8 | 22,802 GB | 0,0488 | 86,61 tok/s | 155,79 tok/s | 177,84 tok/s |

Frente al `openai/gpt-oss-20b` original, esta publicación es una conversión para Tensix con expertos enrutados cuantizados y no un modelo distinto; no se dispone de resultados comparables del original en el mismo hardware.

## Limitaciones y advertencias
- La cuantización BFP4 introduce pérdida medible: KL media de 0,0636 frente a 0,0488 de BFP8 sobre 8 188 posiciones en inglés y coreano.
- La evaluación de KL es limitada y no sustituye a benchmarks estándar; no hay MMLU, HumanEval ni GSM8K publicados.
- No se declara la longitud de contexto en esta model card, por lo que no debe asumirse para producción.
- El modelo base debe usarse con el formato harmony; fuera de él los resultados no son fiables.
- La cadena de pensamiento completa no está pensada para mostrarse al usuario final.
- Riesgo de alucinación no cuantificado en la card; es una advertencia general del modelo base, no una medición.
- Licencia Apache 2.0 declarada por el base model, pero esta cuantización no especifica restricciones adicionales; conviene revisar `LICENSE`, `USAGE_POLICY` y `NOTICE`.
- Requiere software y kernels específicos de Tenstorrent; no es un checkpoint genérico listo para `transformers` estándar sin el flujo de desempaquetado a BF16.
- La primera ejecución es más lenta por compilación de kernels; el rendimiento depende del runtime y de las versiones de `tensix-runner` y kernels.
- Proyecto comunitario no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- La ficha de Hugging Face no declara idiomas soportados ni parámetros verificados de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías de OpenAI: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
