# mradermacher/Breshna-ABI-Nazo-12B-GGUF

## Resumen
Breshna-ABI-Nazo-12B-GGUF es la version cuantizada en formato GGUF del modelo nassimjp/Breshna-ABI-Nazo-12B, un modelo de lenguaje de 12.000 millones de parametros orientado a pashto (ps) e ingles (en), con capacidades multimodales de vision-lenguaje (image-text-to-text). La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema GGUF por generar versiones estaticas de modelos para su uso en llama.cpp y Ollama. 

El modelo base se presenta como un modelo de razonamiento con "3-level-reasoning" y esta construido sobre una arquitectura que las etiquetas identifican como gemma4-unified, con entrenamiento mediante fine-tuning LoRA, instruction-tuning y herramientas como Unsloth y TRL. Su relevancia principal radica en que cubre un nicho poco servido: modelos de razonamiento de tamano medio con soporte nativo de pashto y capacidad vision-lenguaje. 

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio pesa 83,7 GB, e incluye varios niveles de cuantizacion que van desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), ademas de ficheros mmproj para el procesamiento multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4-unified segun etiquetas); detalles internos no disponibles |
| Parametros totales | 12B (indicado en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16 (etiquetas de la model card) |
| Idiomas soportados | Pashto (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
Las etiquetas del modelo indican que se basa en una arquitectura "gemma4-unified" con capacidades de vision-lenguaje (image-text-to-text) y un mecanismo denominado "3-level-reasoning". Se trata de un modelo instruido mediante fine-tuning con LoRA, usando Unsloth y TRL, y con un paso de instruction-tuning y conversational fine-tuning. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo base se distribuye en safetensors con precision fp16, y la version GGUF se ha generado con la herramienta de cuantizacion de mradermacher (quantize_version 2, output_tensor_quantised). Para el modo multimodal se proporcionan ficheros mmproj separados: mmproj-f16 (0,2 GB) y mmproj-Q8_0 (0,3 GB).

## Capacidades
- Generacion de texto y conversacion multi-turno (instruction-tuned y conversational).
- Razonamiento de varios niveles ("3-level-reasoning", segun las etiquetas del autor).
- Procesamiento de imagen y texto (vision-language, image-text-to-text).
- Soporte nativo de pashto e ingles.
- Cuantizacion en multiples niveles para despliegue en hardware consumer.
- No se documenta explicitamente soporte de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso
- Atencion al ciudadano en pashto: el modelo puede gestionar conversaciones en pashto para servicios publicos o ONG en Afganistan y comunidades de la diaspora, un ambito con muy pocos modelos disponibles que cubran este idioma.
- Traduccion y mediacion pashto-ingles: util en contextos humanitarios, periodisticos o de refugiados donde se requiere traduccion bidireccional con comprension de contexto conversacional.
- Analisis de imagenes con texto en pashto: gracias a la capacidad vision-language, puede describir o interpretar imagenes acompanadas de consultas en pashto, por ejemplo en tareas de accesibilidad o documentacion de campo.
- Educacion y tutoria en pashto: el razonamiento en varios niveles permite generar explicaciones paso a paso en pashto para estudiantes, algo escaso en el ecosistema open source.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_S (7,1 GB) y Q3_K_M (6,2 GB) permiten ejecutar el modelo en portatiles con GPU consumer de 8-12 GB mediante llama.cpp u Ollama.
- Investigacion linguistica sobre pashto: el modelo puede emplearse para generar corpus sintetico, anotacion asistida o analisis de textos en pashto en pipelines de investigacion academica.
- Integracion en endpoints compatibles: la etiqueta endpoints_compatible indica que puede servirse a traves de APIs compatibles con la interfaz de Hugging Face o con servidores GGUF (llama.cpp server, Ollama).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~5-6 GB de VRAM.
  - Q3_K_S: ~6-7 GB de VRAM.
  - Q4_K_S: ~8 GB de VRAM (recomendado para GPUs de 8 GB).
  - Q8_0: ~13-14 GB de VRAM.
  - x-f16: ~24-25 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o x-f16; RTX 4070/4080 (12-16 GB) para Q6_K/Q8_0; RTX 3080/4060 Ti (8-12 GB) para Q4_K_S.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_S o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). Para el modo multimodal se necesita cargar el fichero mmproj correspondiente junto al GGUF principal.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han identificado en la informacion disponible modelos comparables especificos para pashto con capacidad vision-lenguaje y razonamiento de 12B. Alternativas generalistas de tamano similar (12-14B) existen en el ecosistema open source, pero no se dispone de datos de benchmarks que permitan comparar rendimiento real.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Breshna-ABI-Nazo-12B-GGUF | 12B | no disponible | Apache 2.0 | Hugging Face | Pashto + ingles, multimodal, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; dado el entrenamiento bilingue pashto-ingles, puede heredar sesgos de los datasets subyacentes.
- Riesgo de alucinacion: no se han publicado evaluaciones de consistencia o tasa de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el modelo solo cubre pashto e ingles, sin soporte documentado de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la model card.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una validacion de la comunidad practicamente inexistente; se recomienda evaluar exhaustivamente antes de usarlo en produccion. La model card no documenta el proceso de entrenamiento completo (dataset, tokens, RLHF/DPO), lo que dificulta auditar su calidad.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/mradermacher/Breshna-ABI-Nazo-12B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-Nazo-12B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Breshna-ABI-Nazo-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
