# BSC-LT/salamandraTA-7B-instruct-GGUF

## Resumen

SalamandraTA-7B-instruct-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica SalamandraTA-7b-instruct (v3), desarrollado por el grupo de Traduccion Automatica del Instituto de IA del Barcelona Supercomputing Center (BSC). El modelo deriva de SalamandraTA-7b-base, a su vez obtenido mediante preentrenamiento continuado de Salamandra-7b sobre datos monolingues y paralelos, y ha sido ajustado con instrucciones para tareas de traduccion.

Con 7.768.117.248 parametros en pesos completos, esta orientado a traduccion general a nivel de frase, parrafo y documento en 40 idiomas mas 3 variedades linguisticas, incluyendo lenguas europeas de baja representacion (asturiano, aragones, occitano, gales, irlandes, euskera, gallego, catalan) y no europeas como arabe, japones, hindi, coreano y chino simplificado. La version v3 anade tareas relacionadas con la traduccion: traduccion sensible a terminologia, traduccion de texto estructurado (HTML, XML), posedicion y reconocimiento de entidades nombradas.

La relevancia actual radica en que es un modelo abierto (GPL-3.0) impulsado por proyectos publicos espanoles (ALIA, Aina, ILENIA) que cubre un hueco de traduccion de calidad para lenguas cooficiales y minoritarias europeas, y su version GGUF Q4_K_M (~4,85 GB) permite despliegue autoalojado en hardware modesto con llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Salamandra; detalles de capas y atencion no disponibles) |
| Parametros totales | 7.768.117.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medio); el repositorio base admite FP16 y otras cuantizaciones GGUF |
| Idiomas soportados | 40 idiomas + 3 variedades: bg, ca, cs, cy, da, de, el, en, es, et, eu, fi, fr, ga, gl, hr, hu, it, lt, lv, mt, nl, nb, no, oc, pl, pt, ro, ru, sl, sk, sr, sv, uk, ast, an, ar, ja, hi, ko, zh, is |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (archivo `salamandraTA_7B_v3_q4_k_m.gguf`, ~4,85 GB) |

## Arquitectura y entrenamiento

El modelo parte de Salamandra-7b, un transformer de 7.000 millones de parametros desarrollado por el BSC, sobre el que se aplico preentrenamiento continuado con datos monolingues y paralelos para producir SalamandraTA-7b-base (licencia Apache 2.0). Posteriormente se realizo un ajuste con instrucciones (instruction tuning) para generar SalamandraTA-7b-instruct, cuya version v3 incorpora tareas adicionales de traduccion especializada.

El modelo esta disenado exclusivamente para traduccion y tareas relacionadas: traduccion sensible a terminologia, traduccion de texto estructurado como HTML o XML, posedicion de traducciones y reconocimiento de entidades nombradas. La cuantizacion Q4_K_M se genero con el framework llama.cpp a partir de los pesos FP16, con una perdida estimada de 1 a 2 puntos BLEU respecto al modelo sin cuantizar. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica general a nivel de frase, parrafo y documento entre los 40 idiomas y 3 variedades soportados.
- Traduccion sensible a terminologia (terminology-aware machine translation).
- Traduccion de texto estructurado: HTML, XML y formatos similares.
- Posedicion de traducciones existentes.
- Reconocimiento de entidades nombradas (NER).
- Soporte multilingue amplio, con enfasis en lenguas europeas de baja representacion.
- Interfaz conversacional mediante prompt de sistema/usuario con instrucciones de traduccion (etiquetas de chat estilo Llama).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`) y con vLLM para inferencia local.

## Casos de uso

- Traduccion de sitios web y contenidos HTML/XML: el modelo puede traducir directamente marcado estructurado sin romper etiquetas, lo que lo hace adecuado para pipelines de localizacion de paginas y documentacion tecnica.
- Localizacion de software y documentacion para lenguas cooficiales espanolas: cubre catalan, euskera, gallego, asturiano, aragones y occitano, escenarios donde los modelos comerciales suelen tener menor calidad o cobertura.
- Traduccion de atencion al cliente multilingue: permite desplegar un servicio autoalojado de traduccion de conversaciones con control de privacidad y sin dependencia de APIs externas.
- Posedicion en flujos de traduccion profesional: integrado en un pipeline de gestion de traduccion (TMS) para generar una primera version poseditable, reduciendo el esfuerzo del traductor humano.
- Traduccion con terminologia controlada en entornos juridicos, medicos o tecnicos: la capacidad terminology-aware permite imponer glosarios y mantener consistencia terminologica.
- Extraccion de entidades en corpus multilingues: la tarea de NER integrada facilita la anotacion de entidades en documentos traducidos o multilingues.
- Despliegue autoalojado en infraestructura propia: con el archivo GGUF Q4_K_M (~4,85 GB) y la guia de despliegue con llama.cpp y `mt-wrapper`, se puede ofrecer una API compatible con Google Translate v2 o DeepL v2 en entornos aislados de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la perdida estimada de 1-2 puntos BLEU de la cuantizacion Q4_K_M frente al modelo en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (~4,85 GB de pesos mas overhead de contexto y KV cache). En FP16 serian necesarios del orden de 16 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090; en entornos profesionales, A100, H100 o L40S permiten mayor throughput y contextos mas largos.
- Cabe en consumer GPU: si, en cualquier GPU con 8 GB o mas de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), vLLM (soportado segun la model card, con ejemplo con `vllm==0.7.3`), y despliegue autoalojado con `mt-wrapper` y Docker Compose segun la guia del autor. Tambien es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SalamandraTA-7B-instruct-GGUF | 7,77B | No disponible | Traduccion multilingue (40 idiomas + 3 variedades) | GPL-3.0 | Hugging Face (GGUF) |
| NLLB-200 (Meta) | 600M-54B (segun variante) | No disponible | Traduccion multilingue (200 idiomas) | CC-BY-NC 4.0 | Hugging Face |
| MADLAD-400 (Google) | 3B/7B/10B | No disponible | Traduccion multilingue (400+ idiomas) | Apache 2.0 | Hugging Face |
| TowerLLM / TowerInstruct (Unbabel) | 7B/13B | No disponible | Traduccion y tareas multilingues | Apache 2.0 | Hugging Face |

SalamandraTA-7B se diferencia por su cobertura especifica de lenguas europeas de baja representacion y por las tareas adicionales de posedicion, terminologia y texto estructurado, aunque su licencia GPL-3.0 es mas restrictiva que la Apache 2.0 de MADLAD-400 o Tower.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para traduccion y tareas relacionadas; carece de capacidades de chat y no ha sido entrenado con instrucciones conversacionales generales.
- La cuantizacion Q4_K_M introduce una perdida estimada de 1-2 puntos BLEU frente al modelo en FP16.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a la distribucion de productos derivados; conviene revisar la compatibilidad con el caso de uso comercial.
- Riesgo de sesgos y distorsiones no intencionadas, segun advierte el propio autor en el disclaimer.
- No se dispone de informacion sobre la longitud de contexto maxima soportada ni sobre el rendimiento por idioma.
- El autor declara que los terceros que desplieguen sistemas basados en el modelo son responsables de mitigar riesgos y cumplir la normativa aplicable.
- La calidad puede degradarse en dominios muy especializados o en pares de idiomas con pocos datos paralelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF
- Modelo base (instruct): https://huggingface.co/BSC-LT/salamandraTA-7b-instruct
- Modelo base (base): https://huggingface.co/LangTech-MT/salamandraTA-7b-base
- Salamandra-7b: https://huggingface.co/BSC-LT/salamandra-7b
- Rama v1 de cuantizaciones: https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF/tree/v1
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de vLLM: https://docs.vllm.ai/en/stable/models/engine_args.html
- Herramienta mt-wrapper: https://github.com/langtech-bsc/mt-wrapper
- Guia de despliegue autoalojado (ingles): DEPLOYMENT.md en el repositorio
- Guia de despliegue autoalojado (catalan): DEPLOYMENT.ca.md en el repositorio
- Proyecto Aina: https://projecteaina.cat/
- Proyecto ILENIA: https://proyectoilenia.es/
- Contacto del autor: ai_institute_mt@bsc.es
