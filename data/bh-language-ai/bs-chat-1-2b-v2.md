# BH-Language-AI/bs-chat-1.2b-v2

## Resumen

bs-chat-1.2b-v2 es un modelo de chat conversacional de 1.234 millones de parametros entrenado desde cero en bosnio por BH-Language-AI. Se trata de un ajuste por instrucciones (SFT) sobre el modelo base `bs-base-1.2b-t20b`, que fue preentrenado con aproximadamente 30.000 millones de tokens en lenguas BCS (bosnio, croata, serbio) procedentes de HPLT 3.0, MaCoCu y ParlaMint.

El modelo resuelve un problema concreto y poco cubierto: la generacion de texto conversacional nativo en bosnio con un tamano pequeno (1,2B), desplegable en hardware modesto. Su rasgo diferencial no es el rendimiento bruto, sino la transparencia metodologica: la evaluacion se realiza sobre 452 elementos held-out extraidos de 5.371 articulos de Wikipedia excluidos del entrenamiento, y se publican tambien los resultados malos.

Es relevante ahora porque sustituye a la version v1, que se presentaba con un smoke test de 17 prompts (17/17) mientras que en evaluacion real el mismo tipo de modelo rondaba el 50-60 %. La v2 incorpora un modo de QA fundamentado (grounded QA) que alcanza el 92,9 % en respuestas extraidas literalmente del texto fuente, lo que convierte al modelo en una pieza util dentro de pipelines de recuperacion (retrieval) para bosnio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BsLlmForCausalLM`, estilo Llama: 17 capas, hidden 2304, 18 cabezas x 128, SwiGLU, RMSNorm, RoPE (theta=10000), embeddings atados |
| Parametros totales | 1.233.992.448 (1,234B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bosnio (bs); el modelo base se entreno sobre lenguas BCS |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de estilo Llama, implementado en la clase personalizada `BsLlmForCausalLM`: 17 capas, dimension oculta 2304, 18 cabezas de atencion de 128 dimensiones, activacion SwiGLU, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE) con theta=10000 y pesos de embedding atados (tied embeddings). El vocabulario es de 65.536 tokens con tokenizacion BPE. El contexto maximo es de 1024 tokens.

El modelo base `bs-base-1.2b-t20b` se entreno desde cero con aproximadamente 30.000 millones de tokens en lenguas BCS (HPLT 3.0, MaCoCu, ParlaMint). Sobre ese base se aplica un ajuste por instrucciones (SFT) que la model card describe con cuatro correcciones derivadas de la evaluacion: segmentacion de frases que ya no corta en "1933. godine", filtrado de frases limpias para listas, uso de los 26.797 ejemplos de tool calling completos en lugar de 3.000, y 600 ejemplos de rechazo ante entidades desconocidas. No se menciona RLHF ni DPO. El formato de prompt es texto plano sin chat template: `Korisnik: <pregunta>\nAsistent: <respuesta></s>`, con lineas `Sistem:` para tool calling y un formato especifico para QA fundamentado.

## Capacidades

- Generacion de texto conversacional en bosnio con formato de prompt en texto plano.
- QA fundamentado (grounded QA): dada una pregunta y un texto fuente, responde con una frase literal de ese texto (92,9 % en held-out).
- Resumen extractivo: "Sažmi u jednoj rečenici" devuelve una subcadena literal del parrafo (98,0 %).
- Restauracion de diacriticos bosnios (č/ć/ž/š/đ) de forma determinista (75,0 %).
- Rechazo ante campos inverificables de entidades inexistentes (matični broj, JIB, margen exacto): 100 %.
- Tool calling / function calling con salida JSON en el formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` (50,0 % en evaluacion).
- Identificacion de si mismo, capacidades y limites (58,3 %).
- Extraccion de listas de tres puntos a partir de un parrafo (24,0 %).
- No dispone de vision, audio, modo de razonamiento explicito ni capacidades multilingues mas alla del bosnio.

## Casos de uso

- Atencion al ciudadano con recuperacion documental: el modelo se usa en modo grounded QA alimentado con fragmentos de Wikipedia, normativa o FAQ; con 92,9 % de acierto en respuestas literales del texto, es adecuado para responder preguntas frecuentes siempre que la respuesta se extraiga del contexto recuperado y no de memoria del modelo.
- Resumen extractivo de documentos: para condensar parrafos en una sola frase (98,0 % de exito en devolver una subcadena literal), util en boletines, actas o noticias donde se exige fidelidad al texto original.
- Normalizacion de texto bosnio: restauracion de diacriticos č/ć/ž/š/đ en corpus digitalizados (75,0 %), como paso previo a indexacion o busqueda.
- Asistente de calendario y acciones simples: con el formato de tool calling entrenado, puede emitir llamadas JSON para tareas como crear un evento ("dodaj_u_kalendar" con titulo y fecha); la tasa de acierto del 50 % obliga a validar la salida antes de ejecutarla.
- Filtro de rechazo en formularios: el 100 % de rechazo ante campos inverificables de entidades inexistentes lo hace util como capa de control que evita inventar numeros de identificacion o datos fiscales.
- Extraccion estructurada de listas: conversion de parrafos en listas de tres hechos (24,0 %), aprovechable en pipelines internos con revision humana o validacion posterior.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,2B con cuantizacion Q4_K_M, cabe en CPU y en GPU de consumo, lo que permite asistencia en bosnio en portatiles o servidores sin aceleradores dedicados.

## Benchmarks y rendimiento

Evaluacion held-out de 452 elementos sobre 5.371 articulos de Wikipedia excluidos del entrenamiento, con comprobaciones binarias automaticas, decodificacion greedy y sin penalizaciones de repeticion. La metrica principal es la media macro (cada categoria pesa igual).

| Modelo | FACT 70 | UNKNOWN 70 | COPY 50 | LIST 50 | DIACR 40 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | FACT_CTX 70 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base (sin SFT) | 2,9 | 5,7 | 2,0 | 0,0 | 0,0 | 6,0 | 65,0 | 16,7 | 0,0 | 1,4 | 26/452 | 5,8 | 10,0 |
| v2 (este) | 25,7 | 8,6 | 98,0 | 24,0 | 75,0 | 100,0 | 65,0 | 58,3 | 50,0 | 92,9 | 260/452 | 57,5 | 59,8 |
| v2-prev (v8) | 21,4 | 15,7 | 98,0 | 16,0 | 77,5 | 100,0 | 65,0 | 58,3 | 45,0 | 92,9 | 258/452 | 57,1 | 59,0 |

Progresion en la evaluacion anterior de 382 elementos (sin FACT_CTX):

| Modelo | FACT | UNKNOWN | COPY | LIST | DIACR | REFUSE | BIZ | IDENT | TOOL | Total | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v4 | 14,3 | 12,9 | 94,0 | 10,0 | 70,0 | 98,0 | 75,0 | 66,7 | 50,0 | 181/382 | 54,5 |
| v5 | 11,4 | 12,9 | 92,0 | 16,0 | 70,0 | 100,0 | 70,0 | 58,3 | 40,0 | 178/382 | 52,3 |
| v6 | 12,9 | 32,9 | 94,0 | 42,0 | 70,0 | 100,0 | 70,0 | 58,3 | 60,0 | 211/382 | 60,0 |
| v7 | 18,6 | 31,4 | 96,0 | 36,0 | 75,0 | 100,0 | 70,0 | 58,3 | 50,0 | 212/382 | 59,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16; alrededor de 1,3 GB en GGUF Q8_0 y 0,7-0,9 GB en Q4_K_M (el repo ocupa 4,6 GB porque incluye varios formatos).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (bfloat16), llama.cpp y Ollama con los GGUF Q8_0 y Q4_K_M, vLLM y TGI (compatibilidad declarada con endpoints). El modelo usa `custom_code`, por lo que requiere `trust_remote_code` en transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-chat-1.2b-v2 | 1,234B | 1024 | Chat bosnio con grounded QA y tool calling | cc-by-sa-4.0 | Hugging Face (safetensors y GGUF) |
| bs-chat-1.2b-v1 | 1,234B (clase) | no disponible | Version anterior, evaluada solo con smoke test de 17 prompts | cc-by-sa-4.0 | Hugging Face |
| bs-base-1.2b-t20b | 1,234B (base) | no disponible | Modelo base preentrenado en BCS (~30B tokens), sin SFT | no disponible | Hugging Face |

No hay en la informacion disponible modelos comparables de otros autores con evaluacion publicada en bosnio para esta categoria.

## Limitaciones y advertencias

- Alucinacion en preguntas cerradas: en UNKNOWN (entidades nunca vistas) solo acierta el 8,6 % de los rechazos, es decir, inventa respuesta en la mayoria de los casos. La model card lo senala como su peor propiedad y recomienda usarlo unicamente con contexto recuperado.
- Memoria factual limitada: FACT (closed-book sobre entidades del entrenamiento) es del 25,7 %; a 1,2B de parametros deriva a menudo en fechas y detalles.
- Contexto corto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Listas y tool calling poco fiables: 24,0 % en extraccion de listas y 50,0 % en llamadas de herramienta; exigen validacion de la salida antes de ejecutar acciones.
- BIZ no discrimina: el modelo base tambien obtiene 65,0 %, por lo que esa cifra no debe interpretarse como mejora del ajuste.
- Sin chat template: el integrador debe aplicar manualmente el formato `Korisnik:` / `Asistent:` en texto plano.
- Monolingue: solo bosnio; no hay soporte verificado de otros idiomas.
- Licencia cc-by-sa-4.0: permite uso comercial pero impone atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones si se integra en productos propietarios.
- El modelo requiere `custom_code` (`BsLlmForCausalLM`), lo que anade dependencia de codigo remoto al cargarlo en transformers.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin ecosistema ni soporte comunitario verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2
- Version anterior v1: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v1
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Evaluacion held-out (datos): `eval/eval_heldout.jsonl` (en el repo del modelo)
- Script de evaluacion: `eval/eval_heldout.py` (en el repo del modelo)
- Script de QA con recuperacion: `ask.py` (en el repo del modelo)
