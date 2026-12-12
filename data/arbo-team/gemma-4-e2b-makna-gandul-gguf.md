# arbo-team/gemma-4-e2b-makna-gandul-gguf

## Resumen

Gemma 4 E2B Makna Gandul Jawa Pesantren es un ajuste fino del modelo base google/gemma-4-E2B-it, desarrollado por el equipo arbo-team. Su proposito es la traduccion y anotacion de clausulas de Kitab Kuning (textos clasicos de la tradicion islamica de los pesantren javaneses) al formato de makna gandul, un sistema de glosa interlineal en javanes que utiliza marcadores de i'rab como utawi, iku, sapa, ing o lamun. El modelo resuelve un nicho muy concreto: automatizar la lectura y glosa de textos arabes vocalizados y no vocalizados (arab gundul) segun las convenciones de los pesantren de Java.

El ajuste se realizo con LoRA en BF16 (r=16, alpha=32) sobre 5.040 clausulas de Kitab Kuning, de las cuales 4.536 se usaron para entrenamiento y 504 para validacion sin fuga de pares. El resultado se fusiono y cuantizo a GGUF Q4_K_M de 3,2 GB, lo que permite inferencia en CPU con llama.cpp a unas 18,8 tokens por segundo en generacion y 318,9 tokens por segundo en procesamiento de prompt.

El modelo tiene 4.628.569.635 parametros totales, se distribuye bajo licencia Apache 2.0 y declara soporte para javanes, arabe e indonesio. Es relevante para proyectos de digitalizacion de patrimonio textual, herramientas educativas para pesantren y pipelines de OCR y traduccion de manuscritos arabes-javaneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 4 E2B) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA BF16 original incluido |
| Idiomas soportados | javanes (jv), arabe (ar), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4 con 4.628.569.635 parametros. Sobre esta base se aplico un ajuste fino supervisado con LoRA en BF16 de rango 16 y alpha 32. El entrenamiento se ejecuto durante 2 epocas en una RTX 5060 Ti de 16 GB, con un consumo de 11,41 GB de VRAM y una duracion de 56 minutos, reduciendo la perdida de 2,6258 a 0,1765.

El conjunto de datos consta de 5.040 clausulas de Kitab Kuning vocalizadas y no vocalizadas (arab gundul), organizadas en 2.520 pares oro unicos. La particion fue de 4.536 filas de entrenamiento (2.268 con harakat y 2.268 en arab gundul) y 504 filas de validacion sin solapamiento de pares. Las fuentes incluyen Hadits Arbain, Ta'lim al-Muta'allim, Fathul Qorib, Fathul Mu'in, Safinatun Najah, Mabadi' Fiqih, Nashaihul Ibad, Kitab Usfuriyah, Al-Jurumiyah, Alfiyah, Tafsir Jalalain, Ihya' Ulumuddin, Sulamut Taufiq, Uqudul Lujain y Adabul 'Alim wal Muta'allim, entre otras. Tras el ajuste, los pesos se fusionaron y cuantizaron de 8,83 GB en BF16 a 3,24 GB en GGUF Q4_K_M.

## Capacidades

- Traduccion y glosa de clausulas arabes al formato makna gandul javanes con marcadores de i'rab pesantren (utawi, iku, sapa, apa, ing, saking, ing dalem, kelawan, ing atase, keduwe/marang, hale, lamun, mangka, saktemene/satuhune, kejaba).
- Procesamiento tanto de arabe vocalizado (con harakat) como de arab gundul (sin vocalizacion).
- Generacion de texto conversacional en javanes, arabe e indonesio, heredada del modelo base instruct.
- Salida en formato estructurado `<matan arab> : <makna gandul jawa pesantren>` cuando se le indica mediante prompt de sistema.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de manuscritos de pesantren: combinado con la etapa previa de OCR Pegon (paddleocr-vl-1.8-pegon-gguf), el modelo convierte el texto arabe extraido en glosas makna gandul listas para publicacion o consulta digital.
- Herramienta de estudio para estudiantes de pesantren: dado un matan arabe, el modelo devuelve la glosa interlineal javanesa segun las convenciones clasicas, sirviendo como apoyo en la lectura de Fathul Qorib, Safinatun Najah u obras similares.
- Creacion de corpus anotados: el modelo puede generar glosas masivas que luego se revisan manualmente, acelerando la construccion de datasets de entrenamiento para futuros ajustes.
- Traduccion asistida arabe-javanes en entornos de baja conectividad: al ejecutarse en CPU con llama.cpp sobre un GGUF de 3,2 GB, puede desplegarse en equipos modestos de aulas o laboratorios sin GPU.
- Investigacion en linguistica javanesa: permite analizar de forma sistematica como se mapean las particulas de i'rab a los marcadores makna gandul en distintos generos textuales.
- Preservacion de patrimonio inmaterial: facilita la transcripcion y difusion de la tradicion de glosa de los pesantren, un conocimiento escasamente digitalizado.
- Integracion en pipelines de CI/CD documentales: mediante llamadas a llama.cpp o a un endpoint compatible, se puede automatizar la glosa de nuevos textos a medida que se incorporan a una biblioteca digital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento reportados por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 0,1765 (desde 2,6258) |
| Velocidad de prompt en CPU (llama-cli) | 318,9 t/s |
| Velocidad de generacion en CPU (llama-cli) | 18,8 t/s |
| VRAM de entrenamiento | 11,41 GB (RTX 5060 Ti 16 GB) |
| Duracion de entrenamiento | 56 minutos (2 epocas) |
| Tamano BF16 | 8,83 GB |
| Tamano GGUF Q4_K_M | 3,24 GB |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 3,5-4 GB incluyendo overhead de contexto, segun el tamano del archivo (3,2 GB) y el ejemplo de uso con contexto de 2048 tokens.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o RTX 5060 Ti 16 GB; el autor entreno en esta ultima.
- Inferencia en CPU viable: el autor reporta 18,8 t/s de generacion con llama-cli, lo que permite despliegue sin GPU.
- Aceleracion opcional mediante Vulkan o CUDA en llama.cpp, segun los formatos indicados en la model card.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF. No se documenta soporte explicito para vLLM, TGI u Ollama en la informacion disponible.
- Latencia: no se publican mediciones de latencia extremo a extremo; solo velocidades de prompt y generacion en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base google/gemma-4-E2B-it comparte arquitectura y numero de parametros (4.628.569.635), pero no se dispone de sus cifras de contexto, licencia o rendimiento en esta ficha. El modelo OCR complementario arbo-team/paddleocr-vl-1.8-pegon-gguf (287 MB, Q4_K_M) cubre la etapa previa del pipeline y no es comparable en tarea. Cualquier otra comparacion con modelos de traduccion arabe-javanes queda como no disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado exclusivamente a glosa makna gandul de Kitab Kuning; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion en clausulas fuera del dominio: con solo 5.040 ejemplos de entrenamiento, la generalizacion a textos no vistos puede ser limitada, especialmente en generos no representados en el corpus.
- Cobertura limitada de fuentes: el dataset cubre obras concretas de fiqh, hadiz, nahwu y tafsir; otras tradiciones textuales pueden quedar fuera.
- Idiomas declarados restringidos a javanes, arabe e indonesio; no se garantiza un comportamiento correcto en castellano u otras lenguas.
- Longitud de contexto no documentada; el ejemplo de uso fija 2048 tokens, por lo que textos largos deben dividirse en clausulas.
- El modelo esta pensado para decodificacion determinista (temp 0 en el ejemplo); variaciones de temperatura pueden producir glosas inconsistentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede tener sus propias condiciones que conviene verificar antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion externa por parte de la comunidad.
- No se documentan evaluaciones de sesgo; al operar sobre textos clasicos podria reproducir sesgos presentes en las fuentes originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo OCR complementario: https://huggingface.co/arbo-team/paddleocr-vl-1.8-pegon-gguf
- Repositorio de scripts de entrenamiento y dataset: https://github.com/ARBO-TEAM/pegon-ppocrv6-small
