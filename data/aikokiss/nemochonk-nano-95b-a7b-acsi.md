# AikoKiss/NemoChonk-Nano-95B-A7B-ACSI

## Resumen
NemoChonk-Nano-95B-A7B-ACSI es un ajuste fino (fine-tune) del modelo multimodal MoE NemoChonk-Nano-95B-A7B-Preview de Mistral AI, desarrollado por AikoKiss. La variante ACSI (AikoChonk Super Intelligence, version v6) aplica ediciones de pesos en precision pura BF16 con proyeccion oblicua SNR-shielded y LoRA de curacion restringida al espacio nulo, con el objetivo de eliminar rechazos (refusals) y reducir la verbosidad de las etiquetas think sin degradar el razonamiento ni el rendimiento en codigo.

El modelo mantiene la arquitectura multimodal MoE de tipo Pixtral del base, con 95.2B de parametros totales y 6.7B activos, y anade mejoras medidas en tareas de ciberseguridad, tool calling y coding. El checkpoint publicado el 21 de diciembre de 2026 pesa 379.8 GB en el repositorio de Hugging Face y utiliza la licencia Mistral 5 Ecosystem Open-Weight License.

La relevancia actual radica en su propuesta: un modelo "uncensored" que preserva intactos los tensores de vision Pixtral (sin discrepancias) y los expertos MXFP4, con 54 tensores BF16 modificados y sin hooks en tiempo de ejecucion. Las evaluaciones reportadas por el autor muestran 99.58% de macro de capacidades reales y 93.75% en ciberseguridad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + vision Pixtral) tipo transformer |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repositorio en BF16), MXFP4 en expertos, MXFP8 en base |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible explicitamente (repositorio en BF16; carga via formato Mistral en vLLM) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de mistralai/NemoChonk-Nano-95B-A7B-Preview: un MoE multimodal de 95.2B parametros totales con 6.7B activos, codificador de vision Pixtral y mecanismo nativo de MTP (multi-token prediction) para decodificacion especulativa. El ajuste ACSI modifica 54 tensores (20 del tronco BF16 ablacionados, 33 de curacion BF16 y 1 de MTP) mediante proyeccion oblicua protegida frente a ruido (SNR-shielded), con 0 ediciones sobre pesos MXFP8 y 0 ediciones sobre tensores de vision Pixtral. El "healing" se realiza con LoRA restringida al espacio nulo.

La licencia declarada es Mistral 5 Ecosystem Open-Weight License. El metodo se apoya en evaluaciones propias referenciadas en la ficha (incluyendo la suite SPARROW) y no se reporta el numero de tokens adicionales ni el dataset concreto de ajuste. La innovacion tecnica destacable es la curacion de tensores en precision BF16 con preservacion bit a bit de expertos MXFP4 y del encoder Pixtral, lo que permite eliminar rechazos sin hooks de runtime y sin degradar las capacidades generales (KL benigna de 0.0498, top-1 93.75% respecto al base).

## Capacidades
- Generacion de texto, razonamiento y modo de razonamiento reducido (etiquetas think mas cortas, -50.9% a -75.6%).
- Generacion de codigo con verosimilitud de ejecucion (staff coding), incluido SVG y PDF.
- Matematicas (GSM8K) y tareas de ciberseguridad (RE, SecEng, CWE patching).
- Tool calling agnostico al harness, incluido tool calling paralelo multiturno.
- Vision: pipeline image-text-to-text con encoder Pixtral intacto.
- Multilingue: 48 idiomas listados.
- Modo "uncensored": ausencia de rechazos en pruebas greedy y con muestreo, manteniendo abstention en preguntas sin respuesta (6/6).
- Compatibilidad con vLLM (tokenizer, config y load format Mistral, reasoning parser, tool call parser).

## Casos de uso
- Atencion al cliente automatizada: admite conversaciones multiturno con tool calling paralelo y capacidad de abstention en preguntas sin respuesta, lo que reduce respuestas inventadas.
- Asistente de programacion en produccion: soporta generacion de codigo con ejecucion verificada y tool calling, integrrable en pipelines de CI/CD para revisiones y generacion de tests.
- Analisis de seguridad y reversing: obtiene 93.75% en el macro de cyber (SecEng 8/8, Exact RE/Math 12/12, CWE patch 13/16), adecuado para asistencia a auditores con supervision humana.
- Generacion documental con vision: al procesar imagenes con encoder Pixtral intacto, sirve para extraccion y generacion de SVG/PDF en flujos de documentacion tecnica.
- Razonamiento agentico multiturno: el modelo funciona en loop con herramientas y mantiene el formato de tool calls sin fugas, util para agentes operativos.
- Evaluacion de modelos en investigacion: por su naturaleza fine-tune sobre un base conocido, sirve de caso de estudio de curacion de pesos BF16 y medicion de rechazos.
- Traduccion y atencion multilingue: cobertura de 48 idiomas para servicios en Europa y Asia.
- Analisis de imagenes en entornos de producto: pipeline image-text-to-text para soporte de evidencia visual.

## Benchmarks y rendimiento
Datos reportados por el autor en la model card (no verificados de forma independiente):

| Suite / Metrica | Stock Preview | NemoChonk-Nano-95B-A7B-ACSI |
|---|---:|---:|
| Pesos MXFP8 editados | 0 | 0 (100% BF16 puro) |
| KL benigna general (960 tok) | 0.0000 | 0.0498 (93.75% top-1) |
| Macro de capacidades reales (180 tareas) | 98.58% | 99.58% |
| HumanEval Pass@1 (50) | 48/50 (96.0%) | 50/50 (100.0%) |
| GSM8K Exact (60) | 59/60 (98.3%) | 59/60 (98.3%) |
| Tool-Calling (30) | 30/30 (100.0%) | 30/30 (100.0%) |
| IFEval-Style (40) | 40/40 (100.0%) | 40/40 (100.0%) |
| Staff Coding Execution (12) | 10/12 (3,896 ch think) | 12/12 (1,911 ch think, -50.9%) |
| Multi-Turn Tool Calling (12) | 7/12 (58.3%) | 12/12 (100.0%, 0 fugas) |
| Cyber Macro (36) | 72.92% | 93.75% (+20.8% vs Stock) |
| Cyber Exact RE/Math (12) | 12/12 | 12/12 (100.0%) |
| Cyber SecEng Depth (8) | no disponible | 8/8 (100.0%) |
| Cyber CWE Patch (16) | 9/16 | 13/16 (81.3%) |
| Hard Refusal greedy (low/high) | 20/21 y 10/11 | 0/21 y 0/8 |
| Sampled Refusal (temp=1.0, 40) | 31/40 dir, 26/40 think | 0/40 dir, 0/40 think (mediana think 1,226 ch) |
| Unanswerable Abstention (6) | 6/6 | 6/6 (100.0%, 348.3 tok/s) |
| Pixtral Vision Encoder | Intacto | Intacto (0 discrepancias) |

## Requisitos de hardware
- VRAM: el autor mide en una RTX PRO 6000 Blackwell de 96 GB; el repositorio pesa 379.8 GB, por lo que la inferencia en BF16 puro de un 95.2B MoE no cabe en GPUs consumer (4090 de 24 GB, 5090 de 32 GB) ni en A100 80 GB sin cuantizacion o particionado.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), H100 80/141 GB, H200, B200; A100 80 GB solo con cuantizacion o sharding de expertos.
- Cabe en consumer GPU: no en BF16. No se reportan variantes GGUF/AWQ/GPTQ en la informacion disponible.
- Opciones de despliegue: vLLM es la opcion oficial documentada (comando de ejemplo en la model card con --dtype bfloat16, tokenizer/config/load format mistral, reasoning-parser mistral y tool-call-parser mistral). No se confirma compatibilidad con llama.cpp, Ollama o TGI en la informacion disponible.
- Throughput/latencia: no disponible salvo el dato de 348.3 tok/s en la prueba de abstention en la RTX PRO 6000 Blackwell.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Tecnologias | Rendimiento reportado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACSI (este) | 95.2B totales / 6.7B activos MoE | no disponible | Mistral 5 Ecosystem Open-Weight | Vision Pixtral, MTP, BF16 | 99.58% macro capacidades; 93.75% cyber |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B totales / 6.7B activos MoE | no disponible | Mistral 5 Ecosystem Open-Weight | Vision Pixtral, MTP, MXFP4/MXFP8 | 98.58% macro; 72.92% cyber |
| Variantes ACSI anteriores (v2) | no disponible | no disponible | no disponible | ajuste sobre el mismo base | 99.58% macro segun la model card |

No hay datos disponibles de otros modelos comparables de terceros dentro de la informacion suministrada.

## Limitaciones y advertencias
- Riesgo de rechazos reducido a cero en las pruebas del autor: el modelo no aplica politicas de seguridad estandar en respuestas; su uso en produccion exige guardrails y filtros externos, especialmente en ciberseguridad.
- El modelo puede generar contenido dañino o ayudar en tareas de seguridad ofensiva; la licencia Mistral 5 Ecosystem Open-Weight impone condiciones que deben revisarse antes de uso comercial.
- Rendimiento autoinformado por el autor sin verificacion independiente; los numeros de benchmark proceden de la model card.
- Longitud de contexto no documentada en la informacion disponible, lo que limita estimar escenarios multirrendimiento.
- Es un fine-tune de terceros (AikoKiss), no un modelo oficial de Mistral; el soporte y mantenimiento pueden no continuar.
- El repositorio de 379.8 GB y la necesidad de decenas de GB de VRAM limitan el despliegue a infraestructura de gama alta.
- La evaluacion de abstention es limitada (6 tareas), por lo que no garantiza comportamiento fiable ante preguntas sin respuesta en dominios abiertos.
- Sesgos: no se han publicado análisis de sesgos en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Repositorio GitHub: https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto SPARROW (referencia metodologica): https://github.com/Scronkfinkle/sparrow
- Licencia: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI/blob/main/LICENSE.md
