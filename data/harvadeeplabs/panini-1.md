# harvadeeplabs/Panini-1

## Resumen

Panini-1 es un modelo de traducción automática neuronal (NMT) multilingüe de 1.800 millones de parámetros desarrollado por HarVa Literary & Linguistic Systems Lab (HLLS), bajo el paraguas de Asimov Super Intelligence. Está diseñado específicamente para traducir entre el inglés y 14 lenguas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, urdu, punyabí, canarés, malabar, oriya, asamés, sindi y sánscrito), y se distribuye principalmente en formato GGUF cuantizado para despliegue en hardware de gama baja.

A diferencia de los sistemas NMT encoder-decoder convencionales, Panini-1 incorpora siete modos nativos de traducción guiada por instrucciones: imposición de terminología mediante glosarios, control de registro y estilo, preservación de estructuras de datos (JSON, XML, HTML, YAML) con claves bloqueadas y marcadores `{{placeholder}}`, preservación de delimitadores, reglas de personalización y desambiguación contextual. Esto lo aleja del traductor de texto plano y lo acerca a una herramienta integrable en pipelines de localización de software.

El modelo se presenta como el primer modelo de "Recursive Self-Development & Improvement (RSI)" de la India, una afirmación de marketing que el autor respalda con una metodología de construcción descrita como SDS/SHM (Self-Development Systems / Synthetic Heritage Modeling). Su licencia Apache 2.0 y su reducido tamaño (aproximadamente 1,35 GB en Q4_K_M) lo hacen relevante para equipos que necesitan traducción de lenguas indias en entornos con recursos limitados, aunque con un ecosistema de validación todavía muy incipiente (154 descargas y 1 like en el momento de redactar esta ficha).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el autor no detalla la arquitectura interna; se describe como modelo NMT multilingüe) |
| Parámetros totales | 1.791.080.448 (1,8B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF; se documenta explícitamente Q4_K_M (~1,35 GB); otras variantes no disponibles |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, ur, pa, kn, ml, or, as, sd, sa (15 en total) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp); safetensors no disponible |
| Pipeline | translation |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La información pública no especifica la arquitectura interna del modelo (no se confirma si es un transformer encoder-decoder, decoder-only o una variante híbrida). El autor describe el proceso de construcción como un "clean-room build from scratch" orquestado por un harness interno basado en DeepSeek que coordina un sistema basado en Gemma, enmarcado en el paradigma que denominan SDS (Self-Development System) / SHM (Synthetic Heritage Modeling). Todo el entrenamiento se realizó, según el autor, en una única NVIDIA GeForce RTX 3050 de 6 GB de VRAM con un AMD Ryzen 5 5500 y 16 GB de RAM, con un tiempo total de build de aproximadamente 5 horas (excluyendo la evaluación de benchmarks).

Los datos de entrenamiento no se detallan en la model card más allá de los conjuntos de evaluación citados (FLORES+, IN22-Gen e IN22-Conv). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. La model card menciona etiquetas como `recursive-self-improvement`, `synthetic-heritage-modeling` y `structured-translation`, pero no aporta detalles técnicos verificables sobre estos mecanismos.

## Capacidades

- Traducción multilingüe bidireccional entre inglés y 14 lenguas indias, con evaluación específica en seis direcciones (inglés ↔ hindi, canarés y tamil).
- Traducción guiada por instrucciones con siete modos nativos: imposición de terminología exacta, control de registro y estilo (formal, prensa, conversacional), preservación de payloads estructurados (JSON, XML, HTML, YAML), preservación de delimitadores, reglas de personalización y desambiguación contextual.
- Preservación de claves y marcadores `{{placeholder}}` en cargas estructuradas, orientada a localización de software.
- Capacidad conversacional (etiqueta `conversational`), con evaluación específica en el dominio conversacional IN22-Conv.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Localización de software y aplicaciones: el modelo puede traducir ficheros JSON, YAML o XML preservando claves y marcadores `{{placeholder}}`, lo que permite integrarlo en pipelines de internacionalización sin romper la estructura de los recursos.
- Traducción de documentación técnica con terminología controlada: mediante el modo de imposición de glosario, un equipo puede fijar la traducción de términos de producto y mantener consistencia terminológica entre versiones.
- Atención al cliente en lenguas indias: el modo conversacional y el control de registro permiten adaptar el tono (formal o coloquial) en respuestas automatizadas dirigidas a usuarios de hindi, tamil o canarés.
- Traducción de contenido editorial y prensa: el control de registro "newsroom" permite generar versiones estilísticamente adecuadas de notas de prensa y artículos para medios en lenguas indias.
- Despliegue en edge y entornos con recursos limitados: con ~1,35 GB en Q4_K_M y un arranque en frío de 12,16 s, puede ejecutarse en portátiles o servidores modestos sin GPU dedicada de gama alta, lo que facilita su uso en organizaciones con infraestructura limitada.
- Traducción de conversaciones y subtítulos: el rendimiento evaluado en IN22-Conv (42,75 chrF++, 15,97 SacreBLEU) lo hace apto para transcripciones de diálogo y subtitulado entre inglés y lenguas del sur de la India.
- Procesamiento de formularios y datos estructurados multilingües: la preservación de delimitadores y estructuras permite traducir campos de texto libre dentro de bases de datos o formularios sin alterar el esquema.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index). Evaluación sobre 900 segmentos emparejados por modelo (50 segmentos/dirección × 6 pares bidireccionales: eng_Latn ↔ hin_Deva, kan_Knda, tam_Taml).

| Dataset | Métrica | Valor Panini-1 (1.8B Q4_K_M) |
|---|---|---|
| FLORES+ (devtest, 6 direcciones) | chrF++ | 54,34 |
| FLORES+ (devtest, 6 direcciones) | SacreBLEU | 24,19 |
| IN22-Gen (test, 6 direcciones) | chrF++ | 47,64 |
| IN22-Gen (test, 6 direcciones) | SacreBLEU | 17,47 |
| IN22-Conv (test, 6 direcciones) | chrF++ | 42,75 |
| IN22-Conv (test, 6 direcciones) | SacreBLEU | 15,97 |

Comparaciones declaradas por el autor en la model card:

| Comparación | Resultado declarado |
|---|---|
| IN22-Gen chrF++ vs. NLLB-200 Distilled (600M) | 47,64 vs. 46,91 (Panini-1 superior) |
| IN22-Gen chrF++ vs. IndicTrans2 (1B) | 47,64 vs. 43,52 (Panini-1 superior) |
| IN22-Conv eng_Latn→tam_Taml chrF++ vs. NLLB-200 600M | 39,33 vs. 34,30 (+5,03; IC 95% [+1,69, +8,87]; p_holm = 0,034) |
| Paridad con NLLB-200 600M FP32 | Indistinguible estadísticamente en 16/18 pares dirección-dataset (p_holm ≥ 0,288) |
| Arranque en frío | 12,16 s vs. 27,28 s (NLLB-200 600M) |
| Delta de RAM del proceso Python | 0,10 GB vs. 1,72 GB (NLLB-200 600M) |
| Suite de capacidades de 7 modos | 11/13 (84,6%) de acierto; 100% en algún subconjunto no especificado |

Estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,35 GB para la cuantización Q4_K_M documentada; otras cuantizaciones no disponibles.
- GPU recomendadas: no se especifican; el propio autor entrenó y construyó el modelo en una RTX 3050 de 6 GB, lo que sugiere que la inferencia en Q4_K_M cabe holgadamente en GPUs consumer de gama baja (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M; también es viable en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles; no se documenta soporte explícito de vLLM, TGI u Ollama, aunque al ser GGUF debería poder cargarse en Ollama y en llama.cpp.
- Latencia y throughput: arranque en frío declarado de 12,16 s y delta de RAM de 0,10 GB; no se publican cifras de tokens por segundo ni latencia por segmento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento declarado (IN22-Gen chrF++) |
|---|---|---|---|---|---|
| Panini-1 | 1,8B | No disponible | Apache 2.0 | GGUF | 47,64 |
| NLLB-200 Distilled | 600M | No disponible | CC-BY-NC 4.0 | Safetensors, GGUF (comunitario) | 46,91 |
| IndicTrans2 | 1B | No disponible | MIT (según versión) | Safetensors | 43,52 |

Nota: los valores de NLLB-200 e IndicTrans2 son los citados por el autor de Panini-1 en su model card; no se han verificado de forma independiente. La licencia Apache 2.0 de Panini-1 es más permisiva para uso comercial que la CC-BY-NC de NLLB-200. No se dispone de datos de contexto para ninguno de los tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor con `verified: false`; no hay evaluación independiente que los respalde.
- La evaluación se limita a seis direcciones (inglés ↔ hindi, canarés, tamil); el rendimiento en las otras once lenguas declaradas (bengalí, telugu, maratí, guyaratí, urdu, punyabí, malabar, oriya, asamés, sindi, sánscrito) no está cuantificado.
- No se especifica la longitud de contexto, lo que impide planificar su uso en documentos largos sin pruebas empíricas.
- La arquitectura interna no está documentada, lo que dificulta evaluar riesgos técnicos y reproducibilidad.
- El modelo se construyó en una única GPU consumer en aproximadamente 5 horas; el volumen y la calidad de los datos de entrenamiento no se detallan, lo que genera dudas razonables sobre la cobertura y los sesgos del corpus.
- Riesgo de alucinación en traducción: no se documentan mecanismos de control de fidelidad más allá de la preservación estructural; la traducción de texto libre puede sufrir omisiones o adiciones no detectadas.
- Las afirmaciones de "Recursive Self-Development" y "Synthetic Heritage Modeling" no vienen acompañadas de evidencia técnica verificable en la model card; deben tratarse como afirmaciones de marketing hasta que se publiquen detalles.
- El ecosistema es muy incipiente: 154 descargas y 1 like en el momento de redactar esta ficha, lo que implica poca validación comunitaria.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar los términos de los datasets de evaluación citados si se redistribuyen derivados.
- No se documentan sesgos específicos por lengua, género o registro; se recomienda auditoría propia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/Panini-1
- GitHub: https://github.com/harvatechs/Panini-1
- Benchmarks oficiales: https://github.com/harvatechs/Panini-1/blob/main/BENCHMARKS.md
- Informe técnico: https://github.com/harvatechs/Panini-1/blob/main/benchmark/reports/TECHNICAL_REPORT.md
- Licencia: https://github.com/harvatechs/Panini-1/blob/main/LICENSE.txt
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset IN22-Gen: https://huggingface.co/datasets/ai4bharat/IN22-Gen
- Dataset IN22-Conv: https://huggingface.co/datasets/ai4bharat/IN22-Conv
