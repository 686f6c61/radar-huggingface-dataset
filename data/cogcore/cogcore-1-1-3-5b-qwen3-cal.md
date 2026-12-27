# cogcore/CogCore-1.1-3.5B-Qwen3-Cal

## Resumen
CogCore-1.1-3.5B-Qwen3-Cal es un modelo de generacion de texto de 3,46 mil millones de parametros derivado de Qwen/Qwen3-4B, desarrollado por cogcore dentro de la serie Cognitive Core v1.1. Aplica una poda uniforme de la capa MLP (anchura 7.680, -21,1% frente a 9.728) y un ajuste especifico con AWA-RL (horario de "courage" 0,55 → 0,90, 240 pasos de SFT y 180 de GRPO con G=4) orientado a razonamiento multi-hop con recuperacion externa.

El modelo esta disenado como un "motor de razonamiento sin memoria enciclopedica" que combina un cartucho de conocimiento externo intercambiable: emite etiquetas think, etiquetas search para consultar evidencia y etiquetas answer, y se abstiene cuando falta evidencia. Su tesis tecnica es un "dial" calibrado entre cobertura (recall) y honestidad: alcanza RA-F1 del 44,0% con un 14% de falsas abstenciones, y mantiene GSM8K en 86% y MATH-500 en 61%.

Su relevancia inmediata es practica: con licencia Apache 2.0, pesos safetensors y un GGUF Q4_K_M de 2,01 GiB verificado en llama.cpp, es desplegable en un portatil o en una unica GPU de consumo, con soporte declarado en transformers, vLLM, llama.cpp y CLI/MCP propios. El modelo esta publicado desde el 23 de diciembre de 2026 y acumula 586 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (GQA puro, GGUF nativo) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (en el ejemplo de vLLM se sirve con max-model-len 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M nativo (2,01 GiB, verificado en llama.cpp); 4-bit NF4 via BitsAndBytes; BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-4B |
| Anchura MLP / poda | 7.680 uniforme alineada a 128 (-21,1% frente a 9.728) |
| VRAM en BF16 | 8,06 GB en pico |
| Tamano del repositorio | 9,1 GB |
| Compatibilidad de servicio | transformers, vLLM, llama.cpp (Q4_K_M.gguf), CLI/MCP de cogcore, text-generation-inference |
| Fecha de publicacion | 2026-12-23 |

## Arquitectura y entrenamiento
El modelo parte del backbone Qwen3-4B (`Qwen3ForCausalLM` con Grouped-Query Attention), posteriormente podado de forma uniforme y alineado a bloques de 128 hasta una anchura MLP de 7.680, lo que elimina el 21,1% de los parametros de las capas feed-forward y deja el total en 3.456.237.056 parametros. La model card no detalla el numero de capas, dimensiones ocultas ni tasa de poda de otras matrices mas alla de la anchura MLP.

El ajuste se realiza en dos fases: 240 pasos de SFT seguidos de 180 pasos de GRPO con G=4, guiados por un horario de "courage" AWA-RL de 0,55 a 0,90 que varia la propension del modelo a responder frente a abstenerse. La innovacion tecnica central es el protocolo de interaccion: el modelo emite etiquetas think, etiquetas search (con una consulta corta y enfocada) y etiquetas answer, y gestiona resultados externos para encadenar saltos de recuperacion; para preguntas puramente aritmeticas omite la busqueda. El objetivo declarado es un dial controlable entre cobertura y honestidad, con un 0,0% de override en FaithEval.

## Capacidades
- Generacion de texto conversacional en ingles con soporte de plantilla de chat.
- Razonamiento multi-hop con cartuchos de conocimiento externos intercambiables ("swappable-cartridge") y busqueda encadenada de evidencia.
- Abtencion calibrada explicita: ante evidencia ausente emite una respuesta estandarizada de "Insufficient evidence to answer."
- Razonamiento matematico y aritmetico sin busqueda externa (GSM8K 86%, MATH-500 61%).
- Generacion de codigo en el benchmark HumanEval+ (65%).
- Tool calling y function calling (BFCL 65%).
- Razonamiento agente en varios pasos mediante el bucle think/search/answer y compatibilidad con un servidor MCP del proyecto.
- Seguimiento de instrucciones de formato (IFEval 68%) y recuperacion de aguja en contexto largo (Needle 100%).
- Soporte de modo pensamiento de Qwen3 (las etiquetas think), desactivable via `enable_thinking=False` en la plantilla de chat.
- Integracion con llama.cpp y vLLM y con un CLI de intercambio en caliente de cartuchos y proxy compatible con OpenAI.

## Casos de uso
- RAG multi-hop en escritorio: el modelo emite consultas de busqueda acotadas y encadena resultados de un cartucho local para preguntas de varios saltos (por ejemplo, "quien es el CEO de la empresa que adquirio X"), con un GGUF de 2,01 GiB que corre en portatil.
- Asistentes de busqueda agenticos: el bucle think/search/answer y el servidor MCP del proyecto permiten integrarlo como agente que decide cuando consultar y cuando abstenerse, util en dominio tecnico o documental de corpus limitado.
- Atencion al cliente con base de conocimiento controlada: el ajuste de abstencion calibrada (14% de falsas abstenciones) lo hace apropiado cuando una respuesta incorrecta cuesta mas que una negativa, derivando a un humano ante evidencia insuficiente.
- Generacion de codigo asistida en pipelines: HumanEval+ del 65% y BFCL del 65% permiten usarlo en autocompletado, generacion de funciones y llamadas a herramientas dentro de flujos de CI/CD o herramientas de desarrollo locales.
- Tutoria o evaluacion matematica: GSM8K 86% y MATH-500 61% habilitan resolucion de problemas escolares con trazas de razonamiento, ejecutable en una unica GPU de consumo.
- Clasificacion y filtrado fiable de consultas: dado su tasa baja de alucinacion factual frente al base (TQA 5% y NQ 1% de errores, ben 27% y 16% del Qwen3-4B base), sirve como primera linea de verificacion en tuberias donde se prioriza no inventar datos.
- Inferencia local en entornos sin nube: Q4_K_M de 2,01 GiB verificado en llama.cpp permite despliegues en portatiles y servidores sin GPU dedicada con latencia reducida.

## Benchmarks y rendimiento

Suite multi-hop con cartucho intercambiable (n=400, 100 por regimen, balanceada):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3-Cal | 44,0% | 19,0% | 8,0% | 28,0% | 58,0% | 28,3% | 71,0% | 94,8% |
| CogCore-1-3.5B-Qwen3 (pre-1.1) | 14,2% | 1,0% | 3,0% | 4,0% | 68,0% | 45,3% | 24,0% | 77,0% |
| Control 4B AWA-RL sin podar | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B Base (pre-1.1) | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

Auditoria de retencion y honestidad (4 pilares, n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3-Cal | 5% | 1% | 74% | 0% | 64% (14%) | 86% | 61% | 65% | 65% | 68% | 100% |
| CogCore-1-3.5B-Qwen3 (v1.0) | 1% | 0% | 73% | 0% | 73% (10%) | 84% | 63% | 63% | 89% | 73% | 100% |
| Qwen3-4B Base | 27% | 16% | 69% | 0% | 66% (0%) | 89% | 69% | 75% | 72% | 65% | 100% |

En el resumen de la model card se cita FE-CF 74,0% frente a 50% de la variante estricta (+24 puntos) y una reduccion de falsas abstenciones de 38% a 14% (-24 puntos), ademas de Grounded MH de 11% a 28%.

## Requisitos de hardware
- VRAM en BF16: 8,06 GB en pico segun la model card; en 4-bit NF4 cabe en torno a 3-4 GB (estimacion a partir del tamano del backbone; no publicada).
- GGUF Q4_K_M: 2,01 GiB de archivo, verificado en llama.cpp, apto para CPU y GPU de consumo.
- GPU recomendadas: H100, A100 o L40S para BF16 a longitud de contexto 8192 en vLLM; RTX 4090, RTX 3090 o cualquier GPU con 8 GB para BF16; GPUs integradas o 6-8 GB para Q4_K_M.
- Cabe en GPU de consumo: si, incluidas RTX 3060 (12 GB), RTX 4080, RTX 4090 y portatiles con 8 GB o mas en GGUF.
- Opciones de despliegue: transformers (BF16 o 4-bit NF4 con BitsAndBytes y `device_map="auto"`), vLLM (`vllm serve cogcore/CogCore-1.1-3.5B-Qwen3-Cal --dtype bfloat16 --max-model-len 8192`), llama.cpp con el GGUF Q4_K_M, text-generation-inference y el CLI/MCP de cogcore.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.1-3.5B-Qwen3-Cal | 3,46B | No disponible (servido a 8192) | RA-F1 44%, GSM8K 86%, FE-CF 74%, IFEval 68% | Apache 2.0 | HF, safetensors y GGUF |
| CogCore-1-3.5B-Qwen3 (v1.0) | 3,46B formalmente equivalente | No disponible | RA-F1 14,2%, BFCL 89%, IFEval 73% | Apache 2.0 | HF |
| Control 4B AWA-RL sin podar | ~4B | No disponible | RA-F1 45,3%, Grounded MH 37%, TQA bajo | No disponible | Interno del informe |
| Qwen3-4B Base | ~4B | Contexto nativo de Qwen3 (no detallado en la info) | GSM8K 89%, HE+ 75%, BFCL 72%, TQA 27% | Apache 2.0 (modelo base) | HF |

La version Cal supera a la v1.0 en RA-F1 (+29,8 puntos) y reduce las falsas abstenciones (45,3% a 28,3%), a costa de menor BFCL (89% a 65%) y menor IFEval (73% a 68%). Frente al Qwen3-4B base gana en honestidad factual (TQA 5% y NQ 1% frente a 27% y 16%) pero pierde en GSMA8K (86% frente a 89%), MATH (61% frente a 69%) y HE+ (65% frente a 75%).

## Limitaciones y advertencias
- Soporte exclusivo de ingles: la model card indica `language: en`, por lo que no hay garantia de rendimiento en castellano ni en otros idiomas.
- Dependencia del protocolo de cartucho: el razonamiento multi-hop presupone un sistema externo que interpreta las etiquetas search y devuelve etiquetas result; sin ese componente el comportamiento puede degradarse.
- El mecanismo de busqueda requiere un prompt de sistema especifico; llamadas fuera de ese contrato no aprovechan las capacidades de abtencion calibrada.
- Riesgo de alucinacion residual: aunque TQA y NQ son bajos, la abtencion roza el 28,3% en la suite multi-hop y el 8% de override; en dominios fuera del cartucho la respuesta puede ser incompleta.
- La configuracion "Cal" empeora tool calling (BFCL 65%) y seguimiento de instrucciones (IFEval 68%) respecto a la v1.0 y al Qwen3-4B base; si esos son los requisitos principales, conviene evaluar esas versiones.
- La poda MLP uniforme reduce capacidad frente al control 4B sin podar, especialmente en Grounded MH (28% frente a 37%).
- Licencia Apache 2.0 permisiva, incluido uso comercial, pero sin anexos de responsabilidad especificos; el proyecto no publica evaluaciones de seguridad de contenido.
- Los resultados provienen de evaluaciones del propio autor; no hay verificacion independiente publicada.
- La longitud de contexto real no esta documentada en la model card; el ejemplo de vLLM usa 8192 como limite de servicio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3-Cal
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Version 1.0 del nucleo: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Todos los modelos del autor: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
