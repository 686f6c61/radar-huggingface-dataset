# mradermacher/A3RP-7B-GGUF

## Resumen

A3RP-7B-GGUF es la version cuantizada en formato GGUF del modelo zrone/A3RP-7B, un modelo multimodal de 7.615.616.512 parametros orientado al analisis de reacciones quimicas (reaction parsing) y a tareas de quimica asistidas por ordenador. Lo publica mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, y deriva del modelo base de zrone, que a su vez esta construido sobre la familia Qwen2.5-VL, segun las etiquetas del repositorio.

El modelo resuelve un problema muy concreto: interpretar y estructurar informacion quimica, presumiblemente a partir de diagramas de reacciones, imagenes de moleculas o texto tecnico, tarea en la que los modelos generalistas suelen fallar por falta de dominio. Su relevancia radica en que ofrece una via ligera (7B, cuantizable hasta ~3 GB) para integrar parsing de reacciones en pipelines de quimioinformatica sin depender de modelos propietarios.

La ficha se centra en la version GGUF distribuida por mradermacher, pero incluye datos del modelo base cuando estan disponibles. La informacion publicada es escasa: no hay datos de entrenamiento, benchmarks ni especificaciones detalladas de contexto, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (segun etiquetas del repo) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen2.5-VL, segun las etiquetas del repositorio (`qwen2_5_vl`). Esto implica un codificador de vision acoplado a un modelo de lenguaje de ~7B, con capacidad de procesar imagenes ademas de texto. El repositorio incluye ficheros `mmproj` (multi-modal projection) en Q8_0 y f16, lo que confirma el soporte multimodal en la version GGUF.

El entrenamiento se realizo sobre el dataset zrone/A3RP, segun los metadatos. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. La cuantizacion la realiza mradermacher mediante su pipeline estandar de conversion a GGUF con cuantizaciones estaticas; no hay cuantizaciones ponderadas/imatrix publicadas en el momento de la consulta.

## Capacidades

- Parsing de reacciones quimicas: interpretacion de diagramas y representaciones de reacciones para extraer reactivos, productos y condiciones.
- Procesamiento multimodal: al estar basado en Qwen2.5-VL e incluir ficheros mmproj, puede recibir imagenes ademas de texto.
- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Comprension de texto tecnico en ingles, orientada a dominio quimico.
- Integracion con endpoints compatibles (etiqueta `endpoints_compatible`).
- No hay evidencia publicada de soporte de tool calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Extraccion estructurada de reacciones desde literatura cientifica: el modelo puede procesar figuras de articulos (esquemas de reaccion) y devolver representaciones estructuradas de reactivos, productos y condiciones, aprovechando su naturaleza multimodal.
- Digitalizacion de cuadernos de laboratorio: conversion de esquemas dibujados a mano o escaneados en formato procesable para bases de datos quimicas.
- Enriquecimiento de bases de datos de patentes: extraccion masiva de reacciones descritas en figuras de patentes para construir datasets de quimioinformatica.
- Asistente de validacion en sintesis: comprobacion de coherencia entre una reaccion propuesta y su representacion grafica, util en revision de protocolos.
- Preprocesado para modelos de retrosintesis: generar entradas limpias y estructuradas que alimenten modelos especializados de planificacion sintetica.
- Despliegue ligero en local: gracias a las cuantizaciones Q4_K_M (~4,8 GB) puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de parsing por lotes sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (Q2_K) y ~4,8 GB (Q4_K_M, recomendada) hasta ~8,2 GB (Q8_0) y ~15,3 GB (f16); sumar ~1,0-1,5 GB si se usa la proyeccion multimodal mmproj.
- GPU recomendadas: cualquier GPU con >=6 GB para Q4_K_M; RTX 3060/4060 (8-12 GB) suficientes para Q4_K_M y Q5; RTX 4090 o A100/H100 para f16 y cargas concurrentes.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizaciones Q3/Q4; la variante f16 requiere ~16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de ~7B multimodales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| A3RP-7B-GGUF | ~7,6B | No disponible | Si (Qwen2.5-VL) | Apache 2.0 | Si |
| Qwen2.5-VL-7B | ~7,6B | No disponible en esta ficha | Si | Apache 2.0 (segun familia Qwen2.5) | Si (comunidad) |
| Llama 3.1 8B | ~8B | 128K (segun documentacion publica) | No | Llama Community License | Si |
| Mistral 7B | ~7,2B | 32K (segun documentacion publica) | No | Apache 2.0 | Si |

La ventaja diferencial de A3RP-7B es su especializacion en quimica y reaction parsing, que los modelos generalistas no cubren sin ajuste fino. Como contrapartida, no hay benchmarks que permitan verificar esa ventaja.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en ingles y en dominio quimico, el sesgo de dominio es esperable.
- Riesgo de alucinacion: alto en tareas de extraccion estructurada si no se valida la salida; los modelos de ~7B tienden a inventar reactivos o condiciones plausibles pero incorrectas.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no documentada, lo que impide planificar cargas con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base zrone/A3RP-7B y de Qwen2.5-VL subyacente.
- Caveats para produccion: cuantizaciones estaticas sin imatrix ponderada (calidad inferior a IQ en tamanos pequenos); no hay benchmarks publicados; el repositorio tiene 0 descargas y 0 likes, lo que sugiere nula validacion comunitaria; el tamano del repo (70,4 GB) incluye todas las cuantizaciones, no solo una.
- La informacion sobre arquitectura y capacidades proviene de etiquetas del repositorio, no de documentacion tecnica detallada.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/A3RP-7B-GGUF
- Modelo base: https://huggingface.co/zrone/A3RP-7B
- Dataset: https://huggingface.co/datasets/zrone/A3RP
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#A3RP-7B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
