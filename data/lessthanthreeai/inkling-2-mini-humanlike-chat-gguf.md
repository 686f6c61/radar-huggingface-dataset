# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF

## Resumen

Inkling-2-Mini-Humanlike-Chat es un ajuste fino conversacional del checkpoint base `thinkingmachines/Inkling-2-Mini-Base`, publicado por LessThanThreeAI en formato GGUF para llama.cpp. Se trata de un modelo MoE con 26.070.385.152 parámetros totales (26,4B según el autor) y aproximadamente 3,4B parámetros activos, con una arquitectura "looped" que repite bloques de cómputo. Su objetivo es doble: conversación con registro humano (respuestas cortas, en minúsculas, sin muletillas de asistente y sin necesidad de system prompt) y fiabilidad en tool calling, partiendo de un base que arrancaba en 0 % en BFCL.

El modelo se distribuye como cuantizaciones GGUF de 16 GB o menos, de modo que cabe en una única GPU de 16 GB de VRAM, con velocidades medidas de 48-59 tok/s en una RTX A4000 y 92-108 tok/s en una L40S. La licencia es Apache-2.0, lo que permite uso comercial. Está orientado a roleplay, escritura creativa, personajes y despliegue en front-ends tipo SillyTavern, pero mantiene capacidades de instrucciones formales, matemáticas y llamadas a herramientas.

Su relevancia actual radica en mostrar que un ajuste fino bien diseñado sobre un base pequeño y MoE puede recuperar decenas de puntos en instrucciones, matemáticas y tool calling manteniendo un coste de inferencia muy bajo, lo que lo hace apto para despliegues en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" (bloques repetidos), transformer disperso |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | ~3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `nvfp4_hybrid_q4` (14,19 GiB), `iq4_xs_imatrix` (13,39 GiB), `dyn_q3_k_xl` (12,63 GiB) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el autor menciona pesos merged para vLLM |
| Modelo base | thinkingmachines/Inkling-2-Mini-Base |
| Pipeline | text-generation |
| Tamano del repo | 43,3 GB |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con 26,4B parámetros totales y unos 3,4B activos por token, sobre una arquitectura descrita por el autor como "looped": el mismo bloque de capas se aplica de forma iterativa, lo que reduce el número de parámetros únicos necesarios para una profundidad efectiva dada. Este diseño explica que un modelo de 26B totales pueda ejecutarse en 16 GB de VRAM con cuantización de 4 bits y mantener velocidades de decenas de tokens por segundo.

El ajuste fino parte de `thinkingmachines/Inkling-2-Mini-Base`, un checkpoint pretrained crudo con 0 % en BFCL simple y multiple y 5 % en When2Call. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se documentan los saltos obtenidos frente al base: IFEval strict de 31,1 % a 74,1 %, IFBench strict de 16,0 % a 33,7 %, GSM8K de 78,1 % a 92,2 % y MMLU-Pro de 53,5 % a 61,5 %. Las cuantizaciones se generaron con imatrix y se verificaron contra el modelo merged.

## Capacidades

- Generación de texto conversacional con registro humano: líneas cortas, minúsculas, respuestas en varios mensajes y sin identificarse como IA.
- Tool calling y function calling: BFCL simple 86-90 %, BFCL multiple 83-89 %, BFCL irrelevance 85-86 %, When2Call 48-51 %.
- Comportamiento de agente: pregunta por datos faltantes en lugar de inventarlos y omite herramientas cuando ninguna encaja.
- Razonamiento y matemáticas: GSM8K 92,2 % y MMLU-Pro 61,5 %.
- Seguimiento de instrucciones: IFEval strict 74,1 % e IFBench strict 33,7 %.
- Roleplay y personajes: mantiene personaje en conversaciones largas con character cards, sin ensayos inflados ni acotaciones escénicas.
- Cambio de registro: puede producir correos formales, pasos numerados o código y volver después al tono conversacional.
- Multilingüe limitado a inglés y ruso.
- Compatible con endpoints y con front-ends tipo SillyTavern; el autor indica que funciona sin system prompt.

## Casos de uso

- Roleplay y personajes en SillyTavern: el modelo mantiene la voz de un personaje a lo largo de conversaciones multi-turno con character cards, sin derivar en párrafos rígidos, gracias a su ajuste específico en registro conversacional.
- Atención al cliente conversacional: puede gestionar hilos de chat informales y cambiar a tono formal cuando se le pide, con una tasa de tool calling del 83-90 % en BFCL que permite invocar APIs de pedidos o reservas de forma fiable.
- Agentes de reserva y agenda: con un 48-51 % en When2Call y capacidad de preguntar por datos faltantes, es adecuado para flujos donde el usuario debe completar hora, fecha o número de comensales antes de ejecutar la acción.
- Asistentes personales en GPU de 16 GB: al ocupar 12,63-14,19 GiB en GGUF, puede desplegarse en una RTX A4000 o similar con 48-59 tok/s, suficiente para uso interactivo de un solo usuario.
- Generación de código y respuestas estructuradas bajo demanda: responde a peticiones de código o pasos numerados y vuelve al registro conversacional, útil en asistentes de desarrollo integrados en chat.
- Escritura creativa y diálogo de ficción: el ajuste prioriza respuestas naturales y multi-burbuja, adecuado para narrativa interactiva y guiones conversacionales.
- Despliegue en servidor con vLLM: el autor ofrece pesos merged para vLLM, lo que permite servir el modelo con throughput agregado en L40S (92-108 tok/s por petición medida).

## Benchmarks y rendimiento

| Benchmark | Inkling-2-Mini-Base | Inkling-2-Mini-Humanlike-Chat |
|---|---|---|
| BFCL simple | 0 % | 86-90 % |
| BFCL multiple | 0 % | 83-89 % |
| BFCL irrelevance | no disponible | 85-86 % |
| When2Call | 5 % | 48-51 % |
| IFEval strict | 31,1 % | 74,1 % |
| IFBench strict | 16,0 % | 33,7 % |
| GSM8K | 78,1 % | 92,2 % |
| MMLU-Pro | 53,5 % | 61,5 % |

Rendimiento de inferencia medido por el autor: 48-59 tok/s en RTX A4000 y 92-108 tok/s en L40S, con los GGUF de 16 GB verificados contra el modelo merged.

## Requisitos de hardware

- VRAM estimada: 12,63 GiB (`dyn_q3_k_xl`), 13,39 GiB (`iq4_xs_imatrix`) y 14,19 GiB (`nvfp4_hybrid_q4`), más overhead de contexto KV.
- GPU recomendadas: RTX A4000 (16 GB) verificada por el autor; L40S para mayor throughput.
- Cabe en GPU consumer de 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB) siempre que se reserve margen para el contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), vLLM con pesos merged, endpoints compatibles y front-ends tipo SillyTavern.
- Latencia y throughput: 48-59 tok/s en RTX A4000 y 92-108 tok/s en L40S según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat | 26,4B | ~3,4B | no disponible | Apache-2.0 | GGUF, merged |
| Inkling-2-Mini-Base | 26,4B | ~3,4B | no disponible | Apache-2.0 | no disponible |
| Alternativas de 20-30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks ni especificaciones de modelos comparables de la misma categoría, por lo que la comparativa se limita al checkpoint base del que deriva.

## Limitaciones y advertencias

- Idiomas: solo inglés y ruso; no hay soporte declarado de castellano.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación: aunque el ajuste mejora el comportamiento de herramientas (pregunta por datos faltantes), no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento conversacional orientado a roleplay puede introducir estilos informales poco adecuados para dominios regulados.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las cuantizaciones deben verificarse por separado en cuanto a avisos de atribución.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema pequeño y poca validación comunitaria independiente.
- El autor ofrece comisiones de ajustes personalizados, lo que sugiere que el modelo puede requerir adaptaciones para dominios concretos.
- Las cifras de rendimiento y benchmarks provienen del propio autor y no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Demo en Hugging Face Space: https://huggingface.co/spaces/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Discord del autor: https://discord.gg/jWbqEqsgAf
- Perfil de contacto del autor: https://discord.com/users/320486798859960322
