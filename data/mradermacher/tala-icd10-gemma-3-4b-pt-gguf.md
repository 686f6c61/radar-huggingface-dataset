# mradermacher/Tala-ICD10-gemma-3-4b-pt-GGUF

## Resumen

Tala-ICD10-gemma-3-4b-pt es un modelo afinado (fine-tune) sobre Gemma 3 de 4.000 millones de parametros, especializado en codificacion clinica con la clasificacion internacional de enfermedades ICD-10 y orientado al contexto filipino. Lo desarrolla el autor xenix278 y esta disenado para tareas de apoyo a la decision clinica, asignando codigos ICD-10 a descripciones de diagnosticos medicos en ingles y en lenguas filipinas. La version aqui descrita es una cuantizacion GGUF estatica producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de la arquitectura Gemma 3, un transformer decoder-only con 3.880.263.168 parametros totales. Su interes principal radica en la combinacion de un modelo base compacto y moderno con un ajuste especifico de dominio sanitario y multilingue para Filipinas, un nicho poco cubierto por los modelos generalistas. Al estar cuantizado en GGUF, resulta desplegable en entornos con recursos limitados, lo que lo hace atractivo para prototipos de codificacion clinica en hospitales, aseguradoras o sistemas de historia clinica electronica.

La relevancia actual viene de la demanda creciente de asistentes de codificacion medica que reduzcan la carga administrativa del personal sanitario, y de la necesidad de modelos que funcionen en lenguas locales. No obstante, se trata de un modelo con muy poca traccion publica (cero descargas y cero likes en el momento de la consulta) y sin benchmarks publicados en la informacion disponible, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, tl (tagalo), ceb (cebuano), ilo (ilocano), hil (hiligaynon), war (waray) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 3, un transformer decoder-only desarrollado por Google DeepMind. La version de 4.000 millones de parametros emplea atencion por grupos (GQA) y una ventana de contexto que el modelo base original define, aunque la model card de esta cuantizacion no especifica el valor exacto. El ajuste fino se realizo sobre el checkpoint xenix278/Tala-ICD10-gemma-3-4b-pt, orientado a la tarea de asignacion de codigos ICD-10 a partir de texto clinico.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los tags indican un enfoque en codificacion clinica, contexto filipino y "taglish" (mezcla de tagalo e ingles), lo que sugiere un corpus de entrenamiento con descripciones de diagnosticos en esas lenguas. La cuantizacion GGUF es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin variantes ponderadas/imatrix disponibles segun el autor de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y en varias lenguas filipinas (tagalo, cebuano, ilocano, hiligaynon, waray).
- Asignacion de codigos ICD-10 a descripciones de diagnosticos clinicos.
- Apoyo a la decision clinica (decision-support) mediante sugerencias de codificacion.
- Comprension de texto clinico en registro "taglish".
- Conversacion multi-turno (tag conversational en la model card).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Codificacion de diagnosticos en historia clinica electronica: el modelo recibe la descripcion textual del diagnostico y devuelve el codigo ICD-10 candidato, reduciendo el trabajo manual del codificador medico.
- Auditoria de facturacion sanitaria: verificacion automatica de que los codigos ICD-10 asignados en reclamaciones coinciden con las descripciones clinicas registradas.
- Asistencia a personal sanitario en Filipinas: interfaz conversacional en tagalo, cebuano o taglish para consultar la codificacion adecuada de un diagnostico sin necesidad de dominar la terminologia ICD-10 en ingles.
- Triaje y registro en centros de salud con recursos limitados: despliegue en hardware de consumo gracias a las cuantizaciones Q4_K_S o Q4_K_M (2,5-2,6 GB), aptas para equipos sin GPU dedicada.
- Investigacion epidemiologica: normalizacion de registros clinicos en texto libre a codigos ICD-10 para agregacion y analisis estadistico.
- Formacion de codificadores medicos: herramienta de practica que sugiere codigos y permite comparar con la respuesta del alumno en un entorno controlado.
- Preprocesado de datos para pipelines de IA clinica: conversion de notas medicas multilingues a codigos estructurados antes de alimentar otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,6 GB con cuantizaciones Q3_K_S a Q4_K_M; unos 3,3 GB con Q6_K; 4,2 GB con Q8_0; 7,9 GB con f16 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) para las cuantizaciones Q4/Q5; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tala-ICD10-gemma-3-4b-pt (este) | 3,88 B | no disponible | gemma | GGUF en HF |
| Gemma 3 4B (base) | 4 B aprox. | no disponible | gemma | HF, GGUF |
| MedGemma 4B (referencia de dominio medico) | 4 B aprox. | no disponible | gemma | HF |
| Qwen2.5-3B-Instruct | 3 B aprox. | 32 K (segun model card publica) | Apache 2.0 | HF, GGUF |

Nota: los datos de los modelos comparables corresponden a conocimiento general y no se han verificado en la informacion proporcionada; deben confirmarse en sus respectivas model cards. No se dispone de comparativas de rendimiento especificas para la tarea ICD-10.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso real.
- Ausencia total de benchmarks publicados: no hay garantia documentada de precision en la asignacion de codigos ICD-10.
- Riesgo de alucinacion: puede generar codigos ICD-10 inexistentes o incorrectos, especialmente en descripciones ambiguas o fuera de dominio.
- Uso previsto como apoyo a la decision, no como sustituto del juicio clinico ni de un codificador certificado.
- Cobertura linguistica limitada a ingles y lenguas filipinas; el rendimiento en castellano no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision en una tarea sensible como la codificacion clinica; se recomienda Q4_K_M o superior.
- No se documentan salvaguardas especificas frente a sesgos medicos, ni evaluaciones de equidad entre poblaciones.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de actividad sugieren un proyecto incipiente o experimental.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tala-ICD10-gemma-3-4b-pt-GGUF
- Modelo base (fine-tune): https://huggingface.co/xenix278/Tala-ICD10-gemma-3-4b-pt
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tala-ICD10-gemma-3-4b-pt-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
