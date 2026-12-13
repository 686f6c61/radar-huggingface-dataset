# mradermacher/ngo-nepali-llm-4b-GGUF

## Resumen

ngo-nepali-llm-4b es un modelo de lenguaje especializado en nepalí (escritura devanagari) y en tareas empresariales, desarrollado originalmente por nepalgetonline. Esta ficha describe la version GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y otros motores compatibles. El modelo parte de una base Gemma y se ha afinado con LoRA sobre datasets especificos de nepalí y transliteracion romanizada.

El modelo resuelve la brecha de cobertura del nepalí en los LLM genericos, incorporando tratamiento de honorificos, terminologia de negocios y transliteracion entre devanagari y alfabeto latino. Es relevante para equipos que necesitan procesamiento de texto en nepalí en produccion sin depender de APIs propietarias, y para investigadores que trabajan en lenguas de bajos recursos.

La nomenclatura "4b" del nombre no coincide con el recuento real de parametros del safetensors (7.518.069.290), lo que sugiere que el identificador comercial no refleja el tamano efectivo. El repositorio GGUF ocupa 76,7 GB e incluye cuantizaciones desde Q2_K hasta f16, ademas de un proyector multimodal mmproj que indica soporte de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma (tag gemma4), afinada con LoRA |
| Parametros totales | 7.518.069.290 (segun safetensors); el nombre comercial indica 4b |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | ne, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es nepalgetonline/ngo-nepali-llm-4b, construido sobre una arquitectura de la familia Gemma (etiqueta gemma4 en la model card) y ajustado mediante LoRA. El entrenamiento utiliza dos conjuntos de datos: CohereLabs/aya_dataset, un corpus multilingue de instrucciones, y Saugatkafley/Nepali-Roman-Transliteration, orientado a la conversion entre escritura devanagari y romanizacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La publicacion de mradermacher es una conversion estatica a GGUF (convert_type hf) con cuantizacion de tensores de salida. No se han generado cuantizaciones con imatrix ni ponderadas, segun indica el propio autor. El repositorio incluye un proyector multimodal (mmproj) en Q8_0 y f16, lo que implica que el modelo base incorpora capacidad de vision, aunque la model card no describe el componente visual.

## Capacidades

- Generacion de texto conversacional en nepalí y en ingles.
- Procesamiento de escritura devanagari y transliteracion a alfabeto latino.
- Manejo de honorificos y registro formal propios del nepalí.
- Terminologia orientada a negocios y contextos empresariales.
- Capacidad multimodal: el repositorio incluye proyector mmproj para entrada de imagenes.
- Formato conversacional (tag conversational) compatible con endpoints.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion (la model card no menciona etiquetas think).

## Casos de uso

- Atencion al cliente en nepalí: el modelo puede gestionar conversaciones multi-turno con registro formal y honorificos adecuados, un requisito habitual en el trato comercial nepalí.
- Traduccion y transliteracion documental: conversion de textos entre devanagari y romanizacion para sistemas de busqueda, formularios o bases de datos que solo admiten caracteres latinos.
- Procesamiento de documentacion empresarial: extraccion y resumen de contratos, facturas o correspondencia en nepalí gracias al ajuste sobre terminologia de negocios.
- Digitalizacion de archivos historicos: transcripcion y normalizacion de textos en devanagari con salida en formato romanizado para su indexacion.
- Asistentes locales sin conexion: despliegue con llama.cpp u Ollama en equipos de oficina con GPU de consumo, sin enviar datos a servicios externos.
- Analisis de imagenes con texto en nepalí: uso del proyector mmproj para tareas de descripcion o extraccion de contenido visual combinado con texto.
- Generacion de contenido localizado: redaccion de comunicaciones comerciales y material de marketing adaptado al registro y honorificos nepaleses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,5 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB.
- El proyector multimodal anade ~0,7 GB (Q8_0) o ~1,1 GB (f16) si se usa entrada de imagenes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M o Q5_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ngo-nepali-llm-4b (esta ficha) | 7.518.069.290 reales | no disponible | ne, en | Apache 2.0 | GGUF, safetensors |
| Gemma 2 9B | 9B | 8K | multilingue | Gemma license | safetensors, GGUF |
| Aya 23 8B | 8B | 8K | 23 idiomas (sin nepalí especifico) | CC-BY-NC | safetensors |
| Qwen2.5 7B | 7,6B | 128K | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa con modelos genericos es aproximada: ngo-nepali-llm-4b se distingue por su especializacion en nepalí y terminologia empresarial, mientras que las alternativas ofrecen mayor contexto o cobertura multilingue pero sin ajuste especifico para devanagari ni honorificos.

## Limitaciones y advertencias

- El nombre "4b" no coincide con los 7.518.069.290 parametros reales del safetensors; conviene verificar el tamano antes de dimensionar infraestructura.
- No se documenta la longitud de contexto, lo que impide garantizar ventanas largas en produccion.
- Solo se declaran nepalí e ingles; el rendimiento en castellano u otras lenguas no esta evaluado.
- Riesgo de alucinacion inherente a los LLM de este tamano, agravado por la escasez de datos de alta calidad en nepalí.
- Posibles sesgos derivados de los datasets de instrucciones (aya_dataset) y de la composicion limitada del corpus nepalí.
- La model card no detalla el proceso de alineacion ni si se aplicaron filtros de seguridad.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad; el autor recomienda Q4_K_S, Q4_K_M o superiores.
- No hay cuantizaciones imatrix ni ponderadas disponibles, lo que limita la optimizacion de calidad por tamano.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Gemma y sus pesos cumplan las condiciones de la licencia de Google.
- El tag "endpoints_compatible" sugiere compatibilidad con la API de endpoints, pero no se detalla la configuracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ngo-nepali-llm-4b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#ngo-nepali-llm-4b-GGUF
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset de transliteracion: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
