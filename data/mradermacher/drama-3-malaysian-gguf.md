# mradermacher/Drama-3-Malaysian-GGUF

## Resumen

Drama-3-Malaysian-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo de sintesis de voz Scicom-intl/Drama-3-Malaysian, publicada por mradermacher el 23 de diciembre de 2026. El modelo base es un sistema de text-to-speech expresivo orientado a malayo y malasio-ingles (incluye manglish), lo que lo convierte en una pieza relevante para aplicaciones de voz en ese mercado linguistico, donde las alternativas comerciales y open source son escasas.

El repo original cuenta con 34.676.863.616 parametros segun los metadatos del Hub y un tamano de repositorio de 242,9 GB, lo que indica un modelo de gran escala con componentes multimodales (el propio repo incluye ficheros mmproj). mradermacher ofrece 13 cuantizaciones estaticas de 13,1 GB (Q2_K) a 37,0 GB (Q8_0), ademas de dos variantes mmproj, para permitir su ejecucion en hardware con distintas capacidades de VRAM.

La ficha se centra en el paquete GGUF cuantizado, que es el objeto del repositorio aqui evaluado; la informacion tecnica detallada de arquitectura, datos de entrenamiento y benchmarks no esta disponible en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de sintesis de voz/text-to-speech; se infiere componente multimodal por los ficheros mmproj, sin confirmaciond e tipo exacto) |
| Parametros totales | 34.676.863.616 |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Malayo (ms) e ingles (en), con malasio-ingles y manglish |
| Licencia | fish-audio-community-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas del modelo base en formato transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base: la model card del repositorio cuantizado no aporta datos sobre tipo de red (por ejemplo, si usa un transformer, un modelo basado en codecs o una arquitectura hibrida), numero de capas, dimensiones o mecanismos de atencion. La presencia de ficheros mmproj (de 2,3 GB en Q8_0 y 3,5 GB en f16) sugiere un componente multimodal, aunque no se especifica su funcion exacta ni como se combina con el modelo principal.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni las innovaciones tecnicas del modelo. La cuantizacion, por su parte, es estatica y generada con la herramienta de mradermacher (quantize_version: 2 segun los metadatos); el autor indica que no hay versiones imatrix o weighted disponibles en el momento de la publicacion.

## Capacidades

- Sintesis de voz (text-to-speech) con caracter "expresivo", segun las etiquetas del repositorio.
- Soporte de malayo estandar (ms) e ingles (en), con enfasis en malasio-ingles y manglish (mezcla de malayo e ingles habitual en Malasia).
- Interfaz conversacional (etiqueta "conversational" en los tags del Hub), lo que sugiere uso en dialogos o interacciones de voz.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, razonamiento multiturno, vision o audio mas alla de la generacion de voz.
- No hay confirmacion de modo de pensamiento ni de control fino de prosodia, emociones o estilo vocal en la informacion disponible.

## Casos de uso

- Atencion al cliente automatica en Malasia: el modelo puede sintetizar respuestas en malayo, malasio-ingles y manglish, lo que permite atender a usuarios que alternan idiomas en una misma conversacion, algo frecuente en ese contexto.
- Locucion de noticias o contenidos corporativos en malayo: con una cuantizacion Q4_K_M o Q5_K_M se puede desplegar en servidores con GPU de consumo para generar audio de divulgacion con una voz natural en el idioma local.
- Integracion en asistentes de voz embebidos: las cuantizaciones Q2_K (13,1 GB) y Q3_K_S (15,3 GB) reducen el peso para servidores con VRAM limitada, permitiendo su uso en demos o prototipos de asistente en malayo.
- Generacion de audiolibros y narraciones: el caracter "expresivo" del modelo lo hace apto para lecturas con entonacion variable; los ficheros mmproj pueden aportar contexto adicional si el modelo base lo requiere.
- Investigacion en TTS multilingue para lenguas de bajos recursos: el modelo sirve como punto de partida para estudiar transferencia entre ingles y malayo y para comparar cuantizaciones en calidad percibida.
- Doblaje o locucion para videojuegos y medios locales: se puede generar voz en manglish para personajes o anuncios dirigidos al publico malasio, desplegando el modelo en vLLM/llama.cpp segun el entorno de inferencia disponible.
- Evaluacion comparativa de cuantizaciones GGUF en TTS: el repositorio permite medir el impacto de Q2_K a Q8_0 en calidad de audio y latencia, util para decidir el tamano optimo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de audio (MOS, WER, CER), latencia ni throughput, ni comparaciones con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos de fichero del repo): Q2_K ~13,1 GB; Q3_K_S ~15,3 GB; Q3_K_M ~16,9 GB; Q3_K_L ~18,2 GB; IQ4_XS ~19,1 GB; Q4_K_S ~20,0 GB; Q4_K_M ~21,3 GB; Q5_K_S ~24,1 GB; Q5_K_M ~24,8 GB; Q6_K ~28,6 GB; Q8_0 ~37,0 GB. A estos valores hay que sumar el mmproj (2,3 GB en Q8_0 o 3,5 GB en f16) si se utiliza, mas el overhead de inferencia.
- GPU recomendadas: el modelo base de 34,7B parametros no cabe en GPUs de consumo salvo en cuantizaciones muy agresivas. Para Q8_0 se recomienda A100 80GB, H100 80GB o varias GPUs; para Q4_K_M/Q5_K_M, una A100 40GB o dos GPUs de 24GB (por ejemplo, RTX 4090) en configuracion multi-GPU.
- GPU de consumo: Q2_K y Q3_K_S pueden caber en una RTX 4090 de 24GB con margen limitado, siempre que no se cargue el mmproj en la misma GPU o se use offload a CPU. En GPUs de 16GB no es viable sin offload agresivo a RAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; tambien compatible con endpoints por el tag endpoints_compatible. No se documenta vLLM ni TGI para esta variante, y el modelo base esta etiquetado como transformers, por lo que puede requerir una capa especifica para TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos TTS en malayo ni de benchmarks del modelo base, por lo que no es posible construir una comparativa rigurosa con cifras. Cualquier comparacion con alternativas (por ejemplo, modelos TTS comerciales o de otros repositorios open source) quedaria sin datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drama-3-Malaysian-GGUF | 34.676.863.616 | No disponible | fish-audio-community-license | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al tratarse de un modelo entrenado para malayo y malasio-ingles, es previsible un sesgo hacia variedades y voces de esas comunidades; no hay informacion sobre diversidad de acentos o genero.
- Riesgo de alucinacion: en TTS el riesgo se traduce en pronunciaciones erroneas, prosodia artificial o inestabilidad en entradas fuera de dominio; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: cobertura limitada a malayo e ingles; no se garantiza el comportamiento en otros idiomas. La longitud de contexto no esta especificada.
- Restricciones de licencia: la licencia fish-audio-community-license (categoria "other") debe revisarse antes de cualquier uso comercial; no se detallan en la model card las condiciones exactas de atribucion, redistribucion o uso en productos. El modelo base debe cumplir la misma licencia.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad del audio sintetizado; el autor recomienda Q4_K_S y Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para mejor calidad. El repositorio pesa 242,9 GB en total, por lo que la descarga selectiva de ficheros es imprescindible. No hay versiones imatrix/weighted disponibles en la fecha de publacion. La falta de benchmarks y de documentacion de arquitectura dificulta la validacion en entornos productivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Drama-3-Malaysian-GGUF
- Modelo base: https://huggingface.co/Scicom-intl/Drama-3-Malaysian
- Lista de descargas del autor: https://hf.tst.eu/model#Drama-3-Malaysian-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
