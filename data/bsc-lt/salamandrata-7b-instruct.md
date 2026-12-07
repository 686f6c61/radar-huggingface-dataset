# BSC-LT/salamandraTA-7b-instruct

## Resumen

SalamandraTA-7b-instruct es un modelo de traduccion automatica de 7.768 millones de parametros desarrollado por el Barcelona Supercomputing Center (BSC-LT). Se trata de un ajuste por instrucciones del modelo base SalamandraTA-7b-base, que a su vez es un preentrenamiento continuado de Salamandra-7b sobre datos monolingues y paralelos. La version actual (v3) cubre 40 idiomas mas 3 variedades, incluyendo lenguas europeas, arabe, japones, hindi, coreano y chino simplificado.

El modelo esta disenado especificamente para tareas de traduccion a nivel de frase, parrafo y documento, e incorpora en esta version capacidades adicionales como traduccion con terminologia controlada, traduccion de texto estructurado (HTML, XML), posedicion de traducciones y reconocimiento de entidades nombradas. Es relevante por su cobertura linguistica (incluye lenguas minoritarias como asturiano, aragones, gallego, catalan, euskera, occitano, gaélico e islandes) y por estar entrenado integramente en infraestructura europea (MareNostrum 5).

La arquitectura es un transformer decoder-only de 32 capas con 4.096 dimensiones ocultas, atencion con Grouped Query Attention (8 grupos de query), RoPE, SwiGLU, RMSNorm y Flash Attention, con una ventana de contexto de 8.192 tokens. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-like) con GQA, RoPE, SwiGLU, RMSNorm y Flash Attention |
| Parametros totales | 7.768.117.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; el repo incluye safetensors) |
| Idiomas soportados | 40 idiomas + 3 variedades: bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nb, no, oc, pl, pt, ro, ru, sl, sk, sr, sv, uk, ast, an, ar, ja, hi, ko, zh, is |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (transformers); repo de 62,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas, hidden size de 4.096, 32 cabezas de atencion con Grouped Query Attention en 8 grupos de query, vocabulario de 256.000 tokens, embeddings RoPE, activacion SwiGLU y normalizacion RMSNorm. Los pesos se distribuyen en bfloat16 y el modelo soporta Flash Attention. El contexto maximo es de 8.192 tokens.

El preentrenamiento continuado del modelo base SalamandraTA-7b-base se realizo sobre datos monolingues y paralelos partiendo de Salamandra-7b, utilizando el framework NeMo de NVIDIA sobre el supercomputador MareNostrum 5 (nodos con 4 GPU Hopper de 64 GB HBM2). El ajuste por instrucciones se llevo a cabo con FastChat. La version v3 incorpora datos bajo terminos que requieren distribucion GPL-3, lo que motiva la licencia del release. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica general a nivel de frase, parrafo y documento entre los 40 idiomas y 3 variedades soportadas.
- Traduccion con terminologia controlada (terminology-aware machine translation).
- Traduccion de texto estructurado: HTML, XML y formatos similares preservando el marcado.
- Posedicion de traducciones (translation post-editing).
- Reconocimiento de entidades nombradas (NER) en el contexto de tareas de traduccion.
- Cobertura multilingue amplia con enfasis en lenguas europeas, incluidas variedades minoritarias (asturiano, aragones, gallego, catalan, euskera, occitano, gaélico, islandes).
- Soporte de idiomas no europeos: arabe, japones, hindi, coreano y chino simplificado.
- No dispone de capacidades de chat ni de conversacion general: el modelo esta ajustado exclusivamente para traduccion y tareas relacionadas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede procesar documentos completos por parrafos dentro de su ventana de 8.192 tokens y traducir entre combinaciones como es-en, ca-es o eu-es, lo que resulta adecuado para equipos que mantienen documentacion en varias lenguas europeas.
- Localizacion de sitios web y aplicaciones: la capacidad de traducir texto estructurado (HTML, XML) permite localizar plantillas y ficheros de recursos preservando el marcado, integrándose en pipelines de CI/CD de localizacion.
- Traduccion con glosarios corporativos: la funcionalidad de terminologia controlada permite imponer terminos obligatorios en dominios como legal, medico o administrativo, garantizando consistencia terminologica en produccion.
- Posedicion asistida en flujos de traduccion profesional: el modelo puede generar una primera version y, en una segunda pasada, aplicar posedicion sobre traducciones existentes, reduciendo el esfuerzo del traductor humano en flujos CAT.
- Extraccion y traduccion de entidades en documentos: combinando NER y traduccion, se pueden procesar facturas, contratos o formularios multilingues identificando y traduciendo entidades de forma controlada.
- Traduccion de contenido para administraciones publicas: la cobertura de lenguas cooficiales y minoritarias (catalan, euskera, gallego, asturiano, aragones, occitano) lo hace adecuado para servicios publicos que deben atender en varias lenguas dentro del marco europeo.
- Investigacion en traduccion automatica de bajos recursos: al cubrir lenguas con pocos datos paralelos, sirve como modelo de referencia para experimentos academicos y evaluaciones comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion sobre traduccion automatica general, pero no se incluyen tablas numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,5 GB solo para pesos (7.768 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV, lo que situa el consumo real en torno a 17-20 GB para contextos moderados.
- En cuantizacion de 8 bits: aproximadamente 8 GB de pesos; en 4 bits: aproximadamente 4 GB de pesos, aunque no se documentan en la informacion disponible ficheros GGUF o cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada para produccion; una RTX 4090 (24 GB) puede ejecutar el modelo en bfloat16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con contexto reducido, y en GPUs de 16 GB si se aplica cuantizacion (no se proporcionan pesos cuantizados oficiales).
- Opciones de despliegue: transformers (referencia), text-generation-inference (tag presente en el repo), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF a partir de los safetensors. El modelo es compatible con endpoints y despliegue en Azure segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| SalamandraTA-7b-instruct (v3) | 7.768 M | 8.192 | 40 + 3 variedades | GPL-3.0 | Traduccion especializada, terminologia, texto estructurado |
| Salamandra-7b (base) | 7.000 M aprox. | No disponible | 35+ europeos | Apache 2.0 (segun modelo original) | LLM generalista europeo |
| NLLB-200 (Meta) | 600 M a 54.000 M | 512 tokens | 200 | CC-BY-NC 4.0 | Traduccion multilingue (no comercial en la variante grande) |
| Tower-7B (Unbabel) | 7.000 M aprox. | 4.096 aprox. | 10 aprox. | CC-BY-NC 4.0 | Traduccion y tareas relacionadas |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada. SalamandraTA-7b-instruct destaca por su cobertura de lenguas minoritarias europeas y por su contexto de 8.192 tokens, superior al de NLLB-200, aunque su licencia GPL-3.0 es mas restrictiva para integracion en productos propietarios que la Apache 2.0 de Salamandra-7b base.

## Limitaciones y advertencias

- El modelo no tiene capacidades de chat: no ha sido entrenado con instrucciones conversacionales y no debe usarse como asistente general.
- Licencia GPL-3.0: cualquier distribucion de software que integre el modelo o derivados debe liberarse bajo GPL-3, lo que puede ser incompatible con productos propietarios. Es imprescindible revisar el cumplimiento antes de uso comercial.
- Riesgo de alucinacion y de traduccion infiel en textos largos o dominios muy especializados; se recomienda evaluacion humana en produccion.
- Contexto limitado a 8.192 tokens: documentos mas largos requieren segmentacion, con posible perdida de coherencia entre segmentos.
- Cobertura desigual entre idiomas: el rendimiento en lenguas con menos datos paralelos (asturiano, aragones, gaélico, islandes) puede ser inferior al de lenguas mayoritarias.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.
- El modelo base SalamandraTA-7b-base no esta publicado y se reserva para uso interno del BSC, lo que limita la reproducibilidad completa del ajuste.
- La model card desaconseja el uso en produccion sin evaluacion y mitigacion de riesgos previas.

## Enlaces

- Hugging Face: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct
- Version v2.0: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/tree/v2.0
- Version v1.0: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/tree/v1.0
- Modelo base Salamandra-7b: https://huggingface.co/BSC-LT/salamandra-7b
- Guia de uso: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/blob/main/usage_guide.md
- Framework NeMo: https://github.com/NVIDIA-NeMo/NeMo
- FastChat: https://github.com/lm-sys/FastChat
- MareNostrum 5: https://www.bsc.es/ca/marenostrum/marenostrum-5
- Papers referenciados (arXiv): 2502.12301, 2205.12446, 2502.12404, 2408.06537, 2510.12621, 2310.05294, 2305.09857, 2506.03867, 2503.03044, 2309.04662
