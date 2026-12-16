# BSC-LT/salamandraTA-7b-instruct

## Resumen
SalamandraTA-7b-instruct es un modelo de lenguaje de 7.768 millones de parámetros desarrollado por el Barcelona Supercomputing Center (BSC-LT) y especializado en traducción automática. Se obtiene mediante ajuste por instrucciones (instruction tuning) del modelo base SalamandraTA-7b-base, que a su vez es un preentrenamiento continuado de Salamandra-7b sobre datos monolingües y paralelos. La versión actual (v3.0) cubre 40 idiomas más 3 variedades, incluyendo lenguas europeas de baja representación (asturiano, aragonés, gallego, occitano, euskera, galés, gaélico) y también árabe, japonés, hindi, coreano y chino simplificado.

A diferencia de los modelos conversacionales generalistas, este modelo está diseñado específicamente para tareas de traducción a nivel de frase, párrafo y documento, además de tareas relacionadas como traducción con terminología controlada, traducción de texto estructurado (HTML, XML), posedición y reconocimiento de entidades nombradas. No dispone de capacidades de chat: no ha sido entrenado con instrucciones conversacionales. Su relevancia radica en ofrecer cobertura multilingüe amplia para lenguas europeas minoritarias con un modelo abierto entrenado íntegramente en el supercomputador MareNostrum 5 del BSC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), con RoPE, SwiGLU, RMS Norm, Flash Attention y Grouped Query Attention (8 grupos de consulta) |
| Parámetros totales | 7.768.117.248 (7,77 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 40 idiomas + 3 variedades: bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nb, no, oc, pl, pt, ro, ru, sl, sk, sr, sv, uk, ast, an, ar, ja, hi, ko, zh, is |
| Licencia | GPL-3.0 (los datos usados en esta versión obligan a distribución GPL-3; el modelo base SalamandraTA-7b-base se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (transformers) |
| Pipeline declarado | translation |
| Parámetros de embedding | 1.048.576.000 |
| Capas | 32 |
| Tamaño oculto | 4.096 |
| Cabezas de atención | 32 |
| Tamaño de vocabulario | 256.000 |
| Precisión | bfloat16 |
| Tamaño del repositorio | 62,2 GB |

## Arquitectura y entrenamiento
SalamandraTA-7b-instruct sigue la arquitectura de la familia Llama: transformer decoder-only de 32 capas, dimensión oculta de 4.096, 32 cabezas de atención con Grouped Query Attention (8 grupos de consulta), activación SwiGLU, normalización RMS Norm y embeddings posicionales rotatorios (RoPE). El vocabulario es de 256.000 tokens, considerablemente mayor que el de Llama estándar, lo que favorece la cobertura de lenguas europeas de baja representación. El contexto máximo es de 8.192 tokens.

El entrenamiento se realizó en dos fases. Primero, SalamandraTA-7b-base se obtuvo mediante preentrenamiento continuado de Salamandra-7b sobre datos monolingües y paralelos, usando el framework NeMo de NVIDIA con PyTorch Lightning. Después, el ajuste por instrucciones se llevó a cabo con FastChat para producir la versión instruct. Todo el cómputo se ejecutó en MareNostrum 5, supercomputador pre-exascale EuroHPC del BSC, con nodos equipados con 4 GPU Nvidia Hopper de 64 GB HBM2. La versión v3.0 añade tareas de traducción con terminología controlada, texto estructurado (HTML, XML), posedición y reconocimiento de entidades nombradas respecto a v2.0, manteniendo el rendimiento en traducción general. No se documenta el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Traducción automática general entre los 40 idiomas y 3 variedades soportados, a nivel de frase, párrafo y documento.
- Traducción con terminología controlada (terminology-aware machine translation).
- Traducción de texto estructurado: HTML, XML.
- Posedición de traducciones (translation post-editing).
- Reconocimiento de entidades nombradas (NER) en el contexto de tareas de traducción.
- Cobertura amplia de lenguas europeas de baja representación: asturiano, aragonés, gallego, occitano, euskera, galés, gaélico, islandés, esloveno, serbio, entre otras.
- Cobertura de idiomas no europeos: árabe, japonés, hindi, coreano y chino simplificado.
- No dispone de capacidades de chat ni de conversación multi-turno: no ha sido entrenado con instrucciones conversacionales.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso
- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales, guías y documentación de producto entre cualquiera de los 40 idiomas soportados, con contexto de hasta 8.192 tokens que permite procesar secciones completas manteniendo coherencia terminológica.
- Localización de sitios web y aplicaciones: gracias al soporte de traducción de texto estructurado (HTML, XML), puede traducir ficheros de localización y plantillas web preservando las etiquetas del marcado.
- Traducción institucional y administrativa en lenguas cooficiales: su cobertura de euskera, gallego, catalán, asturiano, aragonés y occitano lo hace adecuado para administraciones públicas que necesitan traducir comunicados y formularios a lenguas regionales.
- Traducción con glosarios y terminología controlada: en dominios como medicina, derecho o ingeniería, la capacidad de terminology-aware translation permite imponer términos obligatorios y mantener consistencia terminológica en documentos largos.
- Posedición automática en flujos de traducción profesional: el modelo puede recibir una traducción existente y una referencia en el idioma origen para producir una versión revisada, integrándose en pipelines de gestión de traducción (TMS) para reducir el esfuerzo de revisión humana.
- Extracción de entidades en corpus multilingües: la capacidad de NER permite identificar personas, organizaciones y lugares en textos en cualquiera de los idiomas soportados, útil para indexación y análisis de corpus documentales.
- Traducción de atención al ciudadano y soporte multilingüe: para organismos que atienden consultas en varios idiomas, el modelo puede traducir mensajes y respuestas en ambos sentidos con un único modelo desplegado, reduciendo la infraestructura necesaria frente a soluciones por par de idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en bfloat16, aproximadamente 16 GB de pesos más memoria para el KV cache; con contexto de 8.192 tokens y GQA de 8 grupos, el KV cache añade varios GB adicionales. En cuantización de 8 bits rondaría los 8-9 GB y en 4 bits unos 4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: para bfloat16 completo, GPU con 24 GB o más (A10G, L4, RTX 4090, A100 40/80 GB, H100). Para cuantizaciones de 4-8 bits, GPU consumer de 8-12 GB podrían ser suficientes.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bfloat16; en tarjetas de 8-12 GB requeriría cuantización no oficial.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles con TGI, despliegue en Azure (según metadatos del Hub). No se documenta soporte oficial en llama.cpp, Ollama ni vLLM, aunque la arquitectura Llama facilita su conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| SalamandraTA-7b-instruct (v3) | 7,77 mil millones | 8.192 | 40 + 3 variedades | GPL-3.0 | Traducción especializada |
| SalamandraTA-7b-base | 7,77 mil millones | 8.192 | 40 + 3 variedades | Apache 2.0 | Base para ajuste |
| Salamandra-7b | 7 mil millones (aprox.) | No disponible | Multilingüe europeo | Apache 2.0 | LLM generalista |
| NLLB-200 (Meta) | Hasta 54 mil millones | No disponible | 200 | CC-BY-NC 4.0 (no comercial) | Traducción |

La principal ventaja diferencial de SalamandraTA-7b-instruct frente a NLLB-200 es la licencia GPL-3.0 (permite uso comercial, a diferencia de la licencia no comercial de NLLB) y el tamaño manejable de 7,77 mil millones de parámetros, que permite inferencia en una sola GPU. Frente a modelos generalistas como Salamandra-7b, está especializado en traducción y tareas asociadas, pero carece de capacidades conversacionales.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente para traducción y tareas relacionadas; no tiene capacidades de chat ni de conversación multi-turno, y no debe usarse como asistente generalista.
- Licencia GPL-3.0: cualquier uso o distribución derivada debe cumplir las obligaciones de copyleft de la GPL-3, lo que puede ser restrictivo para productos propietarios. El modelo base SalamandraTA-7b-base sí está bajo Apache 2.0.
- Riesgo de alucinación y errores de traducción en dominios muy especializados o con terminología no vista durante el entrenamiento.
- Contexto limitado a 8.192 tokens: documentos muy largos deben segmentarse, con el riesgo de perder coherencia entre segmentos.
- No se documentan evaluaciones de sesgos ni de seguridad; el modelo puede reflejar sesgos presentes en los datos de entrenamiento.
- La cobertura de idiomas es amplia pero desigual: las lenguas con menos datos (asturiano, aragonés, occitano, galés, gaélico) probablemente tengan menor calidad que los pares de idiomas mayoritarios.
- No se publican benchmarks en la información disponible, por lo que la calidad real debe validarse en el dominio de uso concreto.
- El aviso del autor desaconseja el uso en producción sin una evaluación y mitigación de riesgos adecuadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct
- Modelo base: https://huggingface.co/LangTech-MT/salamandraTA-7b-base
- Salamandra-7b: https://huggingface.co/BSC-LT/salamandra-7b
- Versión v2.0: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/tree/v2.0
- Versión v1.0: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/tree/v1.0
- Guía de uso: https://huggingface.co/BSC-LT/salamandraTA-7b-instruct/blob/main/usage_guide.md
- MareNostrum 5: https://www.bsc.es/ca/marenostrum/marenostrum-5
- NeMo Framework: https://github.com/NVIDIA-NeMo/NeMo
- FastChat: https://github.com/lm-sys/FastChat
- Papers referenciados en metadatos: arXiv:2502.12301, arXiv:2205.12446, arXiv:2502.12404, arXiv:2408.06537, arXiv:2510.12621, arXiv:2310.05294, arXiv:2305.09857, arXiv:2506.03867, arXiv:2503.03044, arXiv:2309.04662
