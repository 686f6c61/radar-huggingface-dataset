# 1theabhimanyu/sarvam-105b

## Resumen

Sarvam-105B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 106.031.767.424 parámetros totales y 10,3B parámetros activos, desarrollado por Sarvam AI. Esta pensado para tareas complejas de razonamiento, con enfasis en capacidades agenticas, matematicas y generacion de codigo, y con un foco explicito en el contexto y los idiomas de India: cubre 22 idiomas indios ademas del ingles.

El modelo emplea una pila de atencion de estilo MLA (Multi-head Latent Attention) con dimensiones de cabeza desacopladas para QK, y una ventana de contexto de 128K tokens extendida mediante escalado YaRN con factor 40. Su arquitectura MoE enruta cada token a 8 de 128 expertos, con un experto compartido y un factor de escalado de ruteo de 2,5, lo que mantiene el coste de activacion bajo pese al tamano total.

Es relevante porque se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones, y porque declara un rendimiento competitivo frente a modelos cerrados y fronterizos en benchmarks de razonamiento y agentes, ademas de un rendimiento de referencia en los 22 idiomas indios soportados para su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion MLA |
| Parametros totales | 106.031.767.424 (~106B) |
| Parametros activos | 10,3B |
| Longitud de contexto | 128K tokens (escalado YaRN, factor 40) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | 22: en, hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, ur, sa, ne, sd, kok, mai, doi, mni, sat, ks, bo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

Datos adicionales de arquitectura: hidden size de 4096, `intermediate_size` de 16384, `moe_intermediate_size` de 2048, `q_head_dim` de 192 (dividido en componentes RoPE y noPE), `v_head_dim` de 128, `head_dim` de 576, 128 expertos con ruteo top-8, un experto compartido y factor de escalado de ruteo de 2,5. Tamano del repositorio: 424,2 GB.

## Arquitectura y entrenamiento

Sarvam-105B es un transformer de tipo Mixture-of-Experts con una pila de atencion MLA (Multi-head Latent Attention) y dimensiones de cabeza desacopladas para Q y K. El `q_head_dim` de 192 se reparte entre componentes con RoPE y sin RoPE, mientras que `v_head_dim` es de 128 y `head_dim` alcanza 576, lo que aumenta el ancho de banda representacional por cabeza manteniendo el hidden size en 4096. La extrapolacion de contexto largo se consigue con escalado YaRN (factor 40) hasta 128K tokens.

En la capa MoE, cada token se enruta a 8 de 128 expertos, con un experto compartido y un factor de escalado de ruteo de 2,5. El balanceo del router se realiza sin funcion auxiliar de perdida (auxiliary-loss-free router balancing), lo que evita penalizaciones que degraden la calidad. El modelo expone un modo de razonamiento controlable mediante etiquetas think en el chat template (`enable_thinking=True`).

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento complejo con modo de pensamiento activable mediante etiquetas think.
- Generacion de codigo, con resultados destacados en Live Code Bench v6.
- Matematicas y razonamiento numerico: Math500, AIME 25, HMMT, Beyond AIME.
- Capacidades agenticas: uso de herramientas, busqueda web (BrowseComp), resolucion de tareas de ingenieria (SWE Bench Verified con SWE-Agent Harness) y tareas de interaccion (τ² Bench).
- Soporte de tool calling / function calling, evidenciado por los resultados de AIME 25 con herramientas (88,3 sin herramientas frente a 96,7 con herramientas).
- Multilingue: 22 idiomas indios (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punjabi, oriya, assames, urdu, sanscrito, nepali, sindhi, konkani, maithili, dogri, manipuri, santali, kashmiri, bodo) ademas de ingles.
- Instrucciones complejas: IF Eval y Writing Bench.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo puede gestionar conversaciones multi-turno en cualquiera de los 22 idiomas indios soportados, con una ventana de 128K tokens que permite mantener el historial completo de la interaccion y documentacion de referencia sin truncar.
- Agentes de busqueda web y recuperacion de informacion: su resultado en BrowseComp (49,5) lo hace adecuado para pipelines agenticos que consultan la web, sintetizan resultados y responden con citas.
- Generacion de codigo en produccion: con tool calling y un resultado de 45,0 en SWE Bench Verified, puede integrarse en flujos de CI/CD para revision de codigo, generacion de parches y resolucion de issues sobre repositorios reales.
- Razonamiento matematico y tutorizacion: los resultados en Math500 (98,6), AIME 25 (88,3) y HMMT (85,8) lo hacen util para asistentes educativos que resuelven problemas paso a paso con modo de pensamiento activado.
- Automatizacion de tareas administrativas y de back-office: el rendimiento en τ² Bench (68,3) indica capacidad para seguir procedimientos multi-paso con llamadas a herramientas y gestion de estado.
- Analisis de documentos largos en varios idiomas: la ventana de 128K tokens permite procesar informes extensos, contratos o expedientes completos en ingles o en idiomas indios en una sola pasada.
- Generacion de contenido creativo y redaccion: Writing Bench (80,5) y Arena Hard v2 (71,0) respaldan su uso en tareas de redaccion y comparacion de respuestas.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con GLM-4.5-Air, GPT-OSS-120B y Qwen3-Next-80B-A3B-Thinking:

| Benchmark | Sarvam-105B | GLM-4.5-Air | GPT-OSS-120B | Qwen3-Next-80B-A3B-Thinking |
|---|---|---|---|---|
| Math500 | 98,6 | 97,2 | 97,0 | 98,2 |
| Live Code Bench v6 | 71,7 | 59,5 | 72,3 | 68,7 |
| MMLU | 90,6 | 87,3 | 90,0 | 90,0 |
| MMLU Pro | 81,7 | 81,4 | 80,8 | 82,7 |
| Writing Bench | 80,5 | 83,8 | 86,5 | 84,6 |
| Arena Hard v2 | 71,0 | 68,1 | 88,5 | 68,2 |
| IF Eval | 84,8 | 83,5 | 85,4 | 88,9 |
| GPQA Diamond | 78,7 | 75,0 | 80,1 | 77,2 |
| AIME 25 | 88,3 (96,7 con herramientas) | 83,3 | 90,0 | 87,8 |
| Beyond AIME | 69,1 | 61,5 | 51,0 | 68,0 |
| HMMT (Feb 25) | 85,8 | 69,2 | 90,0 | 73,9 |
| HMMT (Nov 25) | 85,8 | 75,0 | 90,0 | 80,0 |
| BrowseComp | 49,5 | 21,3 | - | 38,0 |
| SWE Bench Verified (SWE-Agent Harness) | 45,0 | 57,6 | 50,6 | 60,9 |
| τ² Bench (avg.) | 68,3 | 53,2 | 65,8 | 55,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 212 GB (106B parametros a 2 bytes), por lo que se requiere inferencia distribuida en varios aceleradores. El repositorio completo ocupa 424,2 GB, lo que sugiere pesos y artefactos adicionales en precision completa o mixta.
- GPU recomendadas: el ejemplo oficial de SGLang usa `tp_size=4` con `mem_fraction_static=0.70` y `dtype="bfloat16"`, lo que apunta a 4 GPU de clase H100 (80 GB) o A100 (80 GB) como configuracion minima practica. Con cuantizacion a 8 bits o 4 bits el requisito baja, pero no se publican recetas oficiales de cuantizacion.
- GPU de consumo: no cabe en una GPU consumer (RTX 4090 de 24 GB) en precision nativa; requeriria cuantizacion agresiva no documentada y aun asi seria inviable por el tamano total.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; SGLang (con `moe_runner_backend="flashinfer_cutedsl"`, `prefill_attention_backend="fa3"` y `decode_attention_backend="flashmla"`); vLLM (referenciado en el indice de la model card, sin ejemplo detallado en la informacion disponible). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos clave |
|---|---|---|---|---|
| Sarvam-105B | 106B totales / 10,3B activos | 128K | Apache 2.0 | Fuerte en idiomas indios, agentes (BrowseComp 49,5), matematicas |
| GLM-4.5-Air | no disponible en la informacion | no disponible | no disponible | Mejor en SWE Bench Verified (57,6); peor en BrowseComp (21,3) |
| GPT-OSS-120B | 120B (aproximado por nombre) | no disponible | no disponible | Mejor en Arena Hard v2 (88,5) y Writing Bench (86,5) |
| Qwen3-Next-80B-A3B-Thinking | 80B totales / 3B activos (aproximado por nombre) | no disponible | no disponible | Mejor en SWE Bench Verified (60,9) e IF Eval (88,9) |

Sarvam-105B destaca en tareas agenticas de busqueda (BrowseComp), matematicas (Beyond AIME, HMMT) y conocimiento general (MMLU 90,6), mientras queda por detras en SWE Bench Verified y en tareas de escritura frente a sus competidores citados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto; los resultados de benchmarks no garantizan fiabilidad en dominios abiertos. No se publican tasas de alucinacion.
- Limitaciones de contexto o idioma: el contexto maximo es de 128K tokens mediante YaRN; no se detalla el comportamiento mas alla de esa longitud. Los 22 idiomas indios estan declarados, pero no se publican metricas desglosadas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo requiere `trust_remote_code=True` (codigo personalizado), lo que implica revisar el codigo remoto antes de desplegar. El despliegue exige multiples GPU de 80 GB en bfloat16. No se publican guias de cuantizacion ni de despliegue en entornos de menos recursos.
- El repositorio consultado es `1theabhimanyu/sarvam-105b` (0 descargas, 0 likes), un espejo o copia no oficial; el repositorio oficial referenciado en la model card es `sarvamai/sarvam-105b`.

## Enlaces

- Repositorio en Hugging Face (espejo consultado): https://huggingface.co/1theabhimanyu/sarvam-105b
- Repositorio oficial referenciado en la model card: https://huggingface.co/sarvamai/sarvam-105b
- Modelo hermano Sarvam-30B: https://huggingface.co/sarvamai/sarvam-30b/
- Blog de Sarvam AI sobre Sarvam-30B y Sarvam-105B: https://www.sarvam.ai/blogs/sarvam-30b-105b
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
