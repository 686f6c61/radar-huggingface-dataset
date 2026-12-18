# mradermacher/QVan-30B-GGUF

## Resumen

QVan-30B es un modelo multimodal de vision-lenguaje y voz (texto a voz y voz a texto) orientado a patrimonio cultural vietnamita, con soporte para chino y para escrituras históricas como chu nom y han nom. Lo desarrolla el usuario vantbhp y esta ficha corresponde a la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware local mediante llama.cpp y derivados.

El modelo parte de una base tipo Qwen3 con unos 27.000 millones de parametros (etiquetado comercialmente como 30B) e incorpora componentes multimodales (archivos mmproj) para procesar imagen y audio. Su interes actual radica en ser una de las pocas propuestas abiertas centradas en lenguas y escrituras minoritarias del sudeste asiatico, con licencia no comercial que restringe su uso en produccion comercial.

La ficha se centra en la version GGUF, que ofrece un rango amplio de cuantizaciones (desde Q2_K de 11,3 GB hasta Q8_0 de 28,8 GB) para adaptarse a distintos presupuestos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3, segun tags) con componentes de vision y audio |
| Parametros totales | 27.016.584.704 (~27,0B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | vietnamita (vi), chino (zh); escrituras chu nom y han nom |
| Licencia | cc-by-nc-sa-4.0 (no comercial, compartir igual) |
| Formato de pesos | GGUF (safetensors en el modelo base vantbhp/QVan-30B) |

## Arquitectura y entrenamiento

La informacion disponible indica que QVan-30B se construye sobre una arquitectura de tipo Qwen3 (tag `qwen3`), con extensiones multimodales para vision-lenguaje, reconocimiento de voz (speech-to-text) y sintesis de voz (text-to-speech). Los tags mencionan tambien `turboquant` y `triton`, lo que sugiere el uso de kernels optimizados en Triton y alguna tecnica de cuantizacion propia, aunque no se detalla su funcionamiento. Existe una referencia a un articulo en arXiv (arxiv:2612.20962) asociada al modelo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se especifica la innovacion tecnica concreta que diferencia a QVan de su base Qwen3 mas alla del enfoque en patrimonio cultural vietnamita.

## Capacidades

- Generacion de texto conversacional en vietnamita y chino.
- Procesamiento de escrituras historicas chu nom y han nom, orientado a documentos de patrimonio cultural.
- Capacidades de vision-lenguaje mediante los archivos mmproj (interpretacion de imagenes).
- Reconocimiento de voz (speech-to-text).
- Sintesis de voz (text-to-speech), indicada como pipeline principal en los metadatos.
- Soporte multimodal combinado (imagen, audio y texto).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion y transcripcion de documentos historicos en chu nom y han nom: el modelo puede procesar imagenes de manuscritos y generar transcripciones o traducciones al vietnamita moderno, aprovechando su entrenamiento especifico en estas escrituras.
- Museos y archivos patrimoniales: generacion de fichas descriptivas y catalogacion asistida de piezas a partir de imagenes y textos, con salida en vietnamita.
- Aplicaciones de accesibilidad linguistica: conversion de texto a voz en vietnamita para lectores de pantalla o guias turisticas interactivas en espacios culturales.
- Asistentes conversacionales locales para investigacion linguistica: despliegue en estaciones de trabajo con llama.cpp para consultas sobre corpus historicos sin depender de la nube.
- Prototipado de pipelines voz-texto-voz: el modelo cubre ambas direcciones (STT y TTS), lo que permite construir demos integradas de interaccion hablada en vietnamita.
- Analisis de imagenes de artefactos culturales: descripcion automatica de fotografias de objetos de museo mediante el componente de vision.
- Evaluacion academica de modelos multilingues en lenguas de bajos recursos: uso como referencia en estudios comparativos sobre vietnamita y escrituras historicamente marginadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): aproximadamente 11,3 GB en Q2_K, 15,8 GB en Q4_K_S, 17,0 GB en Q4_K_M, 22,3 GB en Q6_K y 28,8 GB en Q8_0.
- Los archivos mmproj anaden entre 0,7 GB (Q8_0) y 1,0 GB (f16) cuando se usa el modo multimodal.
- Cabe en GPU de consumo: si en tarjetas de 16 GB con Q4_K_S o Q3_K_M (con margen limitado para contexto), en 24 GB (RTX 3090, RTX 4090) con Q4_K_M o Q5_K_M, y en 32 GB o mas con Q6_K o Q8_0.
- GPU de datacenter recomendadas para cuantizaciones altas y contexto largo: A100 40/80 GB, H100, L40S.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si soportan la arquitectura Qwen3 multimodal.
- Latencia y throughput estimados: no disponibles. El repo pesa 190,7 GB en total porque incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QVan-30B (GGUF) | ~27,0B | no disponible | Multimodal vietnamita/chu nom | cc-by-nc-sa-4.0 | Hugging Face (mradermacher) |
| Qwen3-30B-A3B | ~30B (MoE) | no disponible | Texto generalista multilingue | Apache 2.0 (segun publicacion de Qwen) | Hugging Face |
| Qwen2.5-VL-32B | ~32B | no disponible | Vision-lenguaje generalista | Apache 2.0 (segun publicacion de Qwen) | Hugging Face |

La comparativa se limita a modelos de la familia Qwen3/Qwen2.5 por ser la base declarada; no hay datos de benchmarks publicados para QVan-30B que permitan comparar rendimiento numerico. La diferencia clave es el enfoque especializado en vietnamita y escrituras historicas frente a los modelos generalistas, a cambio de una licencia no comercial.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir igual; no apta para productos en produccion comercial sin permiso del autor.
- El modelo esta orientado a vietnamita y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera limitado.
- No hay benchmarks publicados, por lo que la calidad real frente a modelos generalistas es desconocida.
- Riesgo de alucinacion en transcripciones de escrituras historicas poco representadas en los datos de entrenamiento.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El pipeline declarado es text-to-speech, pero el uso real depende de la configuracion multimodal (mmproj) y del runner; la documentacion de la cuantizacion es generica y no detalla el procedimiento exacto.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.
- El tamano total del repositorio (190,7 GB) puede dificultar la descarga; conviene seleccionar archivos individuales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-GGUF
- Modelo base: https://huggingface.co/vantbhp/QVan-30B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/QVan-30B-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#QVan-30B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Articulo referenciado en tags: arxiv:2612.20962 (no se proporciona URL directa)
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
