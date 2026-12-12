# mradermacher/Pant-4B-GGUF

## Resumen

Pant-4B es un modelo de traduccion automatica especializado en el par de idiomas ingles-galés (en-cy), desarrollado originalmente por hledwards33 y cuantizado a formato GGUF por mradermacher. Con 4.205.751.296 parametros, esta construido sobre una arquitectura derivada de Qwen3.5 y ha sido afinado mediante RS-LoRA y DPO sobre un corpus extenso de datasets bilingues galés-ingles, incluyendo memorias de traduccion institucionales, legislacion del Gobierno del Reino Unido, Wikipedia y HPLT 2.0. Su licencia Apache 2.0 lo hace apto para uso comercial sin restricciones significativas.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas multilingues que tratan el galés como un idioma de bajos recursos, Pant-4B concentra su entrenamiento en pares de traduccion de alta calidad procedentes de fuentes oficiales galesas (cofnodycynulliad, llyw-cymru, bydtermcymru, Cardiff University, Bangor University). El resultado es un modelo compacto de 4B parametros que puede desplegarse en hardware de consumo gracias a las cuantizaciones GGUF disponibles, con tamanos que van desde 2,1 GB en Q2_K hasta 8,5 GB en f16.

El repositorio aqui descrito es la version cuantizada estatica en GGUF del modelo original, con 11 variantes de cuantizacion. Ademas, existe una version con cuantizaciones ponderadas/imatrix en un repositorio separado. El modelo esta etiquetado como compatible con endpoints y con pipeline de traduccion, y soporta los idiomas galés (cy) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tags del autor) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | galés (cy), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 39,2 GB |
| Pipeline | translation |
| Modelo base | hledwards33/Pant-4B |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer derivada de Qwen3.5, segun los tags del autor. El proceso de entrenamiento combina RS-LoRA (Low-Rank Adaptation con rank-stabilized inicializacion) y DPO (Direct Preference Optimization), lo que sugiere un afinamiento eficiente en parametros seguido de una alineacion por preferencias. Esta combinacion es habitual en modelos de traduccion especializados donde se busca adaptar un modelo base multilingue a un par de idiomas concreto sin reentrenar todos los parametros.

El corpus de entrenamiento es notablemente especifico y de alta calidad para el par en-cy. Incluye datasets de Techiaith (cofnodycynulliad_en-cy, llyw-cymru-en-cy-ogl, legislation-gov-uk_en-cy, bydtermcymru-tm-en-cy, cardiff-university-tm-en-cy, banc-trawsgrifiadau-bangor, macsen_intent_parsing), Wikipedia, HPLT 2.0 cleaned, FineWeb-2 y google/civil_comments. La presencia de memorias de traduccion institucionales (bydtermcymru, Cardiff University), legislacion oficial y transcripciones de Bangor aporta terminologia especializada y registros formales que raramente estan representados en corpus web genericos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion porcentual del dataset.

## Capacidades

- Traduccion automatica bidireccional ingles-galés (pipeline declarado: translation).
- Traduccion de texto formal y legislativo, gracias al entrenamiento con legislation-gov-uk y memorias de traduccion institucionales.
- Traduccion de terminologia especializada (bydtermcymru, Cardiff University TM).
- Procesamiento de conversaciones multi-turno (tag conversational en el repositorio).
- Parsing de intenciones (dataset macsen_intent_parsing incluido en el entrenamiento).
- Soporte de los idiomas galés e ingles exclusivamente.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se dispone de informacion sobre tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion oficial y legislacion: el modelo se ha entrenado con legislation-gov-uk_en-cy y memorias de traduccion institucionales, por lo que es adecuado para traducir textos normativos y administrativos del ingles al galés manteniendo terminologia consistente.
- Localizacion de sitios web y aplicaciones al galés: con cuantizaciones Q4_K_M de 2,8 GB, puede desplegarse en servidores modestos para traducir cadenas de interfaz y contenido dinamico en tiempo real.
- Traduccion de material educativo y academico: el corpus incluye memorias de la Universidad de Cardiff y Wikipedia, lo que aporta vocabulario academico y registro formal util para instituciones educativas galesas.
- Atencion al ciudadano en servicios publicos bilingues: el modelo puede gestionar conversaciones multi-turno (tag conversational) para atender consultas en galés e ingles en administraciones publicas de Gales.
- Traduccion de transcripciones y actas: el dataset banc-trawsgrifiadau-bangor (transcripciones de Bangor) sugiere capacidad para trabajar con texto transcrito de reuniones y actas.
- Parsing de intenciones en asistentes conversacionales: el dataset macsen_intent_parsing indica que el modelo puede clasificar intenciones en galés, util para construir asistentes de voz o chat en ese idioma.
- Traduccion en entornos con recursos limitados: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en portatiles o dispositivos con poca VRAM, aunque con perdida de calidad.
- Integracion en pipelines de CI/CD para documentacion bilingue: al ser compatible con endpoints y tener licencia Apache 2.0, puede automatizar la traduccion de documentacion tecnica en repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; Q4_K_S ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,1 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando Q4_K_M; las cuantizaciones Q6_K y Q8_0 requieren 4-6 GB; f16 requiere ~9 GB (RTX 3060 12 GB, RTX 4070, etc.).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mas altas; A100/H100 no son necesarias para un modelo de este tamano, aunque permitirian mayor throughput por batching.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere soporte en plataformas de inferencia gestionada. Para el modelo base en safetensors, vLLM o TGI serian opciones, aunque no se confirma soporte explicito.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pant-4B (este) | 4,2B | no disponible | cy, en | Apache 2.0 | GGUF, safetensors |
| Qwen3.5 base (referencia) | no disponible | no disponible | multilingue | no disponible | safetensors |
| Modelos de traduccion en-cy genericos | no disponible | no disponible | en, cy | variable | variable |

No se dispone de informacion suficiente sobre modelos comparables especificos de traduccion en-cy en la informacion proporcionada. La comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo cubre el par ingles-galés; no es adecuado para otros pares de idiomas ni como modelo generalista.
- Riesgo de alucinacion en terminologia especializada fuera del dominio de entrenamiento (legislacion, terminos institucionales) si el texto de entrada se aleja de los registros vistos.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de traduccion; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos especificos, pero el entrenamiento con google/civil_comments podria introducir sesgos presentes en ese corpus.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las licencias de los datasets de entrenamiento originales (Techiaith, HPLT, FineWeb-2) si se redistribuye el modelo o se usa en productos derivados.
- El repositorio es una cuantizacion de terceros (mradermacher); para fidelidad maxima respecto al modelo original conviene consultar hledwards33/Pant-4B.
- No se confirma soporte de tool calling ni de agentes; no debe asumirse para pipelines agenticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pant-4B-GGUF
- Modelo base original: https://huggingface.co/hledwards33/Pant-4B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Pant-4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Pant-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
