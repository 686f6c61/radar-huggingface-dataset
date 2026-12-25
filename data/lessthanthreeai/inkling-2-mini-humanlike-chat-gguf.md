# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF

## Resumen

Inkling-2-Mini-Humanlike-Chat es un ajuste fino (finetune) del checkpoint base `thinkingmachines/Inkling-2-Mini-Base` (Apache-2.0), publicado por el usuario LessThanThreeAI en formato GGUF y orientado a conversacion natural, roleplay, escritura creativa y llamada a herramientas. El modelo emplea una arquitectura MoE con 26.070.385.152 parametros totales (entorno a 26,4B) y aproximadamente 3,4B parametros activos, con un mecanismo de "looping" propio de la familia Inkling-2 que reduce el coste de inferencia frente a un transformer denso de tamano comparable.

La propuesta del autor es que el modelo "escriba como una persona" sin necesidad de system prompt, alternando respuestas cortas de estilo mensajeria con respuestas formales cuando la tarea lo exige, y manteniendo capacidad de tool calling y function calling entrenada desde cero (el base parte de 0% en BFCL). El repo agrupa varias cuantizaciones GGUF de 12,63 a 14,19 GiB pensadas para caber en una GPU de 16 GB, con velocidades medidas de 46-59 tok/s en una RTX A4000 y 92-108 tok/s en una L40S.

Es relevante ahora porque combina tres cosas poco frecuentes en un mismo artefacto: un MoE con solo 3,4B activos, cuantizaciones verificadas contra el modelo fusionado para hardware de consumo, y un ajuste conversacional que corrige el tono "asistente" del base sin sacrificar instruction following ni tool calling. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), familia Inkling-2 |
| Parametros totales | 26.070.385.152 (aprox. 26,4B) |
| Parametros activos | 3,4B (aprox.) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `nvfp4_hybrid_q4` (14,19 GiB), `iq4_xs_imatrix` (13,71 GiB, atencion en Q8_0), `dyn_q3_k_xl` (12,63 GiB); calibracion imatrix |
| Idiomas soportados | en, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el autor menciona tambien pesos fusionados para vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini-Base`: un MoE con 26,4B parametros totales y 3,4B activos que incorpora un mecanismo de "looping" (etiquetado en el repo como `inkling2-loop`), es decir, reutilizacion iterativa de bloques para aumentar la profundidad efectiva sin multiplicar el coste de inferencia. No se detallan en la informacion disponible el numero de capas, el numero de expertos, la dimension del modelo ni la longitud de contexto nativa.

El entrenamiento del ajuste Humanlike-Chat no documenta el volumen de tokens ni la composicion exacta del dataset. Si se aportan cifras de partida del base: BFCL simple y multiple al 0%, When2Call al 5%, IFEval strict al 31,1%, IFBench strict al 16,0%, GSM8K al 78,1% y MMLU-Pro al 53,5%. Tras el ajuste (v1.1) esos valores suben a 88-94% en BFCL simple, 82-87% en BFCL multiple, 90-94% en BFCL irrelevance, 57-60% en When2Call, 74,7% en IFEval strict (75,0% en `iq4_xs_imatrix`), 33,3% en IFBench strict, 90,6-92,2% en GSM8K y 64,5% en MMLU-Pro. El autor menciona "voice checks" con cero "assistant tells" y cero autoidentificaciones como IA, y que las GGUFs v1.1 incluyen la plantilla de chat con thinking desactivado directamente en los metadatos del GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con estilo humano: lineas cortas, minusculas y respuestas en varios mensajes, sin system prompt.
- Roleplay y personajes persistentes: mantiene una character card a lo largo de conversaciones largas sin derivar en ensayos ni acotaciones teatrales.
- Escritura creativa: historias, reescrituras y textos extensos, con cambio limpio entre registro coloquial y registro formal (correo formal, pasos numerados, codigo).
- Tool calling y function calling: BFCL simple 88-94%, multiple 82-87%, irrelevance 90-94%; pregunta por detalles faltantes en lugar de adivinar y omite herramientas cuando ninguna encaja.
- Decision de cuando llamar a una herramienta (When2Call): 57-60%.
- Instruction following: IFEval strict 74,7-75,0%, IFBench strict 33,3%.
- Razonamiento y matematicas: GSM8K 90,6-92,2%, MMLU-Pro 64,5%.
- Capacidades multilingues limitadas a ingles y ruso.
- Modo de pensamiento ("thinking") desactivado por defecto en la plantilla embebida; el autor menciona la variante con etiquetas think pero no la documenta en detalle.
- No se declaran capacidades de vision, audio ni agentes autonomos multi-paso mas alla del encadenado de tool calls.

## Casos de uso

- Atencion al cliente conversacional: el modelo mantiene hilos multi-turno con registro informal y cambia a tono formal cuando se pide, sin system prompt, lo que simplifica el despliegue en canales de mensajeria (Slack, WhatsApp, chat web) donde el prompt de sistema no es viable.
- Asistentes de roleplay y compania: con una character card, sostiene personajes a lo largo de muchas turnos y evita derivar hacia "terapia" o disclaimers, adecuado para plataformas tipo SillyTavern o apps de personajes.
- Agentes de tool calling en produccion: con 88-94% en BFCL simple y 90-94% en irrelevance, sirve para pipelines donde el modelo debe elegir entre llamar a una API o responder directamente, con menor riesgo de invocar herramientas irrelevantes.
- Generacion de codigo asistida en editores: responde peticiones de codigo y pasos numerados y vuelve al registro conversacional, util en asistentes de IDE que alternan charla y generacion de fragmentos.
- Chat de soporte tecnico multilingue EN/RU: cubre los dos idiomas declarados, con 92,2% en GSM8K para calculos sencillos de facturacion o cuotas dentro de la conversacion.
- Despliegue en hardware de consumo: las tres cuantizaciones de 12,63-14,19 GiB caben en una GPU de 16 GB (RTX A4000, RTX 4080/4090 con margen) con 46-59 tok/s en A4000 y 92-108 tok/s en L40S, lo que permite prototipado local y equipos de desarrollo sin cluster.
- Evaluacion de modelos en investigacion: al ser un MoE de 3,4B activos con pesos abiertos y Apache-2.0, es una referencia practica para estudiar el efecto del ajuste conversacional sobre tool calling e instruction following frente al base.

## Benchmarks y rendimiento

Datos publicados por el autor (v1.1 frente al base `Inkling-2-Mini-Base`):

| Benchmark | Base | Humanlike-Chat v1.1 | Notas |
|---|---|---|---|
| BFCL simple | 0% | 88-94% | El autor cita 94,0% fusionado |
| BFCL multiple | 0% | 82-87% | 87,0% fusionado |
| BFCL irrelevance | no disponible | 90-94% | 91,0% fusionado |
| When2Call | 5% | 57-60% | 59,0% fusionado |
| IFEval strict | 31,1% | 74,7% | 75,0% en `iq4_xs_imatrix` |
| IFBench strict | 16,0% | 33,3% | no disponible en cuantizados |
| GSM8K | 78,1% | 90,6-92,2% | no disponible en cuantizados |
| MMLU-Pro | 53,5% | 64,5% | no disponible en cuantizados |

Rendimiento de inferencia medido por el autor: 46-59 tok/s en una RTX A4000 fisica y 92-108 tok/s en una L40S, con las tres cuantizaciones de 16 GB. No se publican resultados de benchmarks frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada: 12,63 GiB (`dyn_q3_k_xl`), 13,71 GiB (`iq4_xs_imatrix`) y 14,19 GiB (`nvfp4_hybrid_q4`), todas verificadas contra el modelo fusionado.
- GPU recomendadas: RTX A4000 (16 GB) como referencia medida; L40S para throughput; cualquier GPU con 16 GB o mas de VRAM puede ejecutar las cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores (RTX 4080, RTX 4090, RTX A4000). En 12 GB no entran las cuantizaciones publicadas sin offload.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con plantilla de chat embebida en metadatos), vLLM con los pesos fusionados que menciona el autor, y endpoint gratuito en Hugging Face. No se documenta soporte de Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 46-59 tok/s en RTX A4000 y 92-108 tok/s en L40S, segun mediciones del autor. No se publican latencias de primer token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para construir una comparativa cuantitativa. A nivel de categoria, las alternativas naturales serian MoE abiertos de ~26B totales y ~3-4B activos con licencia permisiva, o modelos densos de ~3-4B, pero no se han facilitado cifras de esos modelos en la fuente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | GGUF en Hugging Face, Space y endpoint gratuito |
| Inkling-2-Mini-Base (referencia) | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el ajuste conversacional puede reforzar estilos coloquiales y abreviaturas poco adecuados para contextos formales si no se instruye lo contrario.
- Riesgo de alucinacion: no se publican evaluaciones especificas de factualidad; MMLU-Pro al 64,5% indica un conocimiento moderado, insuficiente para tareas que exijan precision factual alta sin verificacion externa.
- Cobertura de idiomas limitada a ingles y ruso; el espanol no esta declarado y su rendimiento no esta medido.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones muy largas ni en tareas de recuperacion sobre documentos extensos.
- Tool calling: aunque los porcentajes son altos, BFCL multiple (82-87%) y When2Call (57-60%) dejan margen de error; en produccion conviene validar los argumentos de las llamadas antes de ejecutarlas.
- Las cuantizaciones de menor tamano (`dyn_q3_k_xl`) pueden degradar instruction following y tool calling respecto al modelo fusionado; solo `iq4_xs_imatrix` publica cifras equivalentes (75,0% IFEval strict).
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini-Base` (tambien Apache-2.0) y citar la procedencia.
- El modelo esta publicado por un autor individual (LessThanThreeAI) como finetune comunitario, no por el desarrollador del base; no hay garantia de mantenimiento ni de soporte a largo plazo.
- Las etiquetas de razonamiento tipo think estan desactivadas por defecto en la plantilla embebida; activarlas puede cambiar el registro conversacional y el rendimiento de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Demo en Hugging Face Space: https://huggingface.co/spaces/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Discord del autor: https://discord.gg/jWbqEqsgAf
- Perfil de Discord del autor (encargos): https://discord.com/users/320486798859960322
