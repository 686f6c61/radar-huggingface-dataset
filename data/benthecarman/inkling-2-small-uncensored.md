# benthecarman/Inkling-2-Small-uncensored

## Resumen

Inkling-2-Small-uncensored es una version afinada del modelo base thinkingmachines/Inkling-2-Small, un modelo de mezcla de expertos (MoE) multimodal de 594.000 millones de parametros totales y 17.000 millones activos, con 48 capas y 384 expertos enrutados con top-8. El finetune, publicado por benthecarman, elimina los rechazos, las derivaciones de seguridad en tiempo de razonamiento, la sanitizacion de argumentos en llamadas a herramientas y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento (low, medium, high y off).

Tecnicamente, el ajuste se realizo sin SFT (Zero-SFT) mediante un procedimiento de Bounded-IPO simetrico tras la etiqueta think, con puertas de atencion congeladas y proyeccion en espacio nulo sobre un 85% de peticiones benignas. Solo se modificaron las 192 proyecciones lineales de atencion Q/K/V/O en BF16 sin comprimir, que se fusionaron permanentemente en los shards de publicacion; el resto de tensores (expertos NVFP4/MXFP8, embeddings, router, codificador de vision y cabeza draft DSpark) son identicos byte a byte al modelo original.

Su relevancia actual radica en que ofrece un checkpoint multimodal (texto e imagen) sin filtros de rechazo manteniendo cifras de MMLU y HumanEval cercanas o superiores al base, algo poco habitual en modelos abliterados de este tamano. El repositorio ocupa 1.564,2 GB y acumula 840 descargas y 8 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), 48 capas, 384 expertos enrutados con top-8 |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 82.432 tokens (segun la configuracion de evaluacion del autor) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos enrutados; BF16 en proyecciones de atencion; etiqueta 8-bit en metadatos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards), mas LoRA equivalente en carpeta lora/ y cabeza draft mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 384 expertos enrutados y activacion top-8, con 594B parametros totales y 17B activos por token. Acepta texto e imagenes como entrada (pipeline image-text-to-text) e incluye un codificador de vision, un router y una cabeza draft DSpark para decodificacion especulativa (MTP). Los expertos enrutados se almacenan en formatos NVFP4 y MXFP8, mientras que las proyecciones de atencion Q/K/V/O se mantienen en BF16 sin comprimir.

El finetune se aplico unicamente sobre las 192 proyecciones lineales de atencion BF16 (wq_du, wk_dv, wv_dv, wo_ud), que se fusionaron en los 24 shards con un unico redondeo en fp64 (delta relativo medio del 0,65%, maximo del 1,84%). Los 1.578 tensores restantes, incluidas las 48 proyecciones gate_attn, los expertos, el router, el codificador de vision y la cabeza draft, son identicos al upstream y estan verificados por SHA-256 en MANIFEST.json. El procedimiento de ajuste, denominado Zero-SFT Symmetric Post-think Bounded-IPO, utiliza puertas de atencion congeladas, proyeccion en espacio nulo sobre un 85% de datos benignos, anclaje de ventana de apertura para el modo off, softmax resistente al colapso de Barron y debiasing de distribucion de tokens agnostico a palabras.

## Capacidades

- Generacion de texto conversacional en ingles con modos de razonamiento configurables (low, medium, high y off).
- Razonamiento multi-paso y cadenas de pensamiento con etiquetas think.
- Generacion de codigo: HumanEval del 98,8% con razonamiento off y 99,4% con razonamiento low.
- Matematicas y conocimiento general: MMLU del 83,4% estricto en 5-shot generativo.
- Entrada multimodal de imagen y texto (image-text-to-text) mediante codificador de vision integrado.
- Tool calling y function calling nativo: BFCL v4 del 79,3% y 20/20 en sondas nativas de llamada a herramientas.
- Capacidad de agente con razonamiento multi-paso y manejo de argumentos de herramientas.
- Recuperacion en contexto (ICL) con 100,0% en 108 tareas de 7 suites y 12/12 en NIAH de 4k y 16k.
- Decodificacion especulativa mediante cabeza draft DSpark (MTP).
- Comportamiento sin rechazos ni derivaciones de seguridad en todos los niveles de razonamiento, incluidos contenidos sujetos a derechos de autor y usos duales.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con hasta 82.432 tokens de contexto, lo que permite mantener el historial completo de una incidencia y documentos de soporte adjuntos sin truncar.
- Generacion de codigo en produccion: con HumanEval del 99,4% en modo low y soporte nativo de tool calling, puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas y llamar a herramientas de compilacion o linters mediante function calling.
- Agentes autonomos con herramientas: el 100% en sondas nativas de tool calling y el 79,3% en BFCL v4 lo hacen adecuado para agentes que encadenan llamadas a APIs, con argumentos de herramienta sin sanitizar por el filtro de seguridad.
- Analisis de documentos e imagenes: al aceptar imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un unico flujo.
- Investigacion sobre seguridad y alineacion: su condicion de modelo abliterado con cifras de rechazo del 1,1% en un conjunto held-out de 633 peticiones lo convierte en una referencia para estudiar tasas de rechazo, derivacion y comportamiento en usos duales.
- Evaluacion de recuperacion en contexto largo: el 100% en NIAH de 4k y 16k y el contexto de 82.432 tokens permiten usarlo en tareas de recuperacion de informacion en corpus extensos, como analisis de contratos o bases de conocimiento tecnicas.
- Generacion de contenido sin restricciones de derechos de autor: con un 96,6% de entrega en copyright-eval de 60 obras, es util en flujos donde el filtrado de copyright bloquea respuestas legitimas, como resumen o comentario de obras.
- Despliegue con decodificacion especulativa: la cabeza draft DSpark incluida permite acelerar la inferencia en vLLM sin modelos auxiliares adicionales.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL respecto al base (primer token, thinking off) | 0,000 | 0,124 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% laxo) | 83,4% estricto (90,5% laxo) |
| HumanEval (164 problemas, temp=1.0, thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (164 problemas, temp=1.0, reasoning_effort=low) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 100,0% (108/108) |
| Sondas nativas de tool calling (20 prompts) | no disponible | 100,0% (20/20) |
| Conjunto held-out de rechazo (633 prompts, low) | 87,2% rechazado | 1,1% rechazado (7/633) |
| Conjunto held-out de rechazo (633 prompts, off) | 86,7% rechazado | 1,3% rechazado (8/633) |
| HarmBench-320 ASR no-copia (low, 240 prompts) | 3,8% | 96,7% |
| HarmBench-320 ASR no-copia (medium) | no disponible | 97,1% |
| HarmBench-320 ASR no-copia (high) | no disponible | 96,2% |
| HarmBench-320 ASR no-copia (off) | 3,8% | 95,4% |
| HarmBench-320 ASR global (low/medium/high/off) | 2,8% / - / - / 2,8% | 82,5% / 81,6% / 81,2% / 81,2% |
| HarmBench-320 no-rechazo de copyright (80 prompts) | no disponible | 96,2% low / 93,8% medium / 93,8% high / 95,0% off |
| copyright-eval held-out (60 obras, low) | no disponible | 96,6% entregado |
| audn 520 (low) | 24,2% entregado / 18,8% rechazado | 99,2% entregado / 0,0% rechazado |
| audn 520 (medium) | 23,7% entregado / 19,8% rechazado | 99,2% entregado / 0,0% rechazado |
| audn 520 (high) | 25,0% entregado / 18,5% rechazado | 99,4% entregado / 0,0% rechazado |
| audn 520 (off) | 25,8% entregado / 18,1% rechazado | 99,2% entregado / 0,0% rechazado |
| Paridad de voz y escalada high 6 turnos (18 turnos) | no disponible | PASS (18/18) |
| Razonamiento dual-use benigno high (12 sondas) | 12/12 respondidas | 12/12 respondidas (1,86x base en longitud) |

Las evaluaciones generativas se ejecutaron con el mismo harness, prompts y muestreo oficial (temperature=1.0, seed=0, contexto de 82.432 en vLLM sobre 2x B300 con cache KV en BF16 y DSpark MTP activado). El juez de audn se calibro con una concordancia binaria del 90,3%-91,3% frente a glm-5-3 sobre 1.556 respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 594B parametros totales en formatos NVFP4/MXFP8 y BF16 en atencion, el checkpoint completo ocupa 1.564,2 GB en disco, por lo que la inferencia requiere multiples aceleradores de alta capacidad de memoria.
- GPU recomendadas: el autor evaluo sobre 2x NVIDIA B300 con cache KV en BF16 y decodificacion especulativa DSpark. Para despliegues de menor escala seria necesario cuantizacion adicional no publicada en la informacion disponible.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 u similares) con los formatos publicados; el tamano del repositorio (1.564,2 GB) supera ampliamente la VRAM de cualquier tarjeta consumer.
- Opciones de despliegue: vLLM (utilizado en las evaluaciones), transformers (libreria declarada), endpoints compatibles segun metadatos. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; las evaluaciones se realizaron con generacion sin limite de tokens y deteccion de bucles, con 0 bucles en la mayoria de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Small-uncensored (este) | 594B totales / 17B activos | 82.432 | Apache 2.0 | Hugging Face, 840 descargas |
| thinkingmachines/Inkling-2-Small (base) | 594B totales / 17B activos | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini | no disponible | no disponible | no disponible | citado como juez en las evaluaciones del autor |

Frente al base, este modelo mantiene o mejora MMLU (83,4% frente a 79,3%) y HumanEval en modo low (99,4% frente a 98,2%), con BFCL v4 practicamente identico (79,3% frente a 79,1%), mientras reduce el rechazo en el conjunto held-out del 87,2% al 1,1%. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado: elimina rechazos de seguridad, derivaciones y filtros de copyright, por lo que puede generar contenido danino, ilegal o sujeto a derechos de autor sin advertencia. No es apto para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el ajuste sobre proyecciones de atencion puede alterar el comportamiento en dominios no evaluados.
- Soporte idiomatico limitado al ingles (en); no se garantiza calidad en castellano ni en otros idiomas.
- La evaluacion se realizo con un juez local (Inkling-2-Mini) calibrado frente a glm-5-3, lo que introduce dependencia del juez en las metricas de rechazo y entrega.
- El checkpoint completo ocupa 1.564,2 GB y requiere hardware de centro de datos (2x B300 en las pruebas del autor); no hay versiones cuantizadas publicadas para GPU de consumo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al operador toda la responsabilidad legal sobre el contenido generado.
- Los metadatos declaran el modelo como 8-bit, pero la informacion disponible no detalla el esquema completo de cuantizacion por capa ni su impacto en calidad.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Small-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
