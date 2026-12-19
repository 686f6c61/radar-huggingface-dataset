# ajensenwaud/NemoChonk-Nano-95B-A7B-TFQ

## Resumen

NemoChonk-Nano-95B-A7B-TFQ es una cuantizacion empaquetada para TensorFold del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, desarrollado por Mistral. El paquete lo publica el usuario `ajensenwaud` y esta disenado para ejecutarse en un unico Apple M5 Max con 128 GB de memoria unificada y una ventana de contexto de 1 millon de tokens, con un drafter MTP propio para decodificacion especulativa.

La relevancia de este artefacto es de despliegue: demuestra que un MoE de 95B puede caber en 57,05 GB en disco (53,1 GiB mapeados) manteniendo la calidad estadisticamente equivalente al checkpoint original, con expertos enrutados en MXFP4 (4,25 bits por peso) y capas densas en TFP6. Incluye torre de vision Pixtral servida en Metal, por lo que cubre la modalidad image-text-to-text.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 19 de diciembre de 2026. Es un artefacto muy reciente y de nicho, orientado a inferencia local en Apple Silicon, no a despliegue en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con torre de vision Pixtral y cabeza MTP para decodificacion especulativa |
| Parametros totales | 95B segun el nombre del modelo base; 52.159.725.279 parametros de pesos completos segun los metadatos del Hub |
| Parametros activos | 7B (segun el nombre del modelo) |
| Longitud de contexto | 1M tokens (ventana objetivo declarada en la model card) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (4,25 bpw); capas densas en TFP6 a 4,0 bpw; cabeza de salida en TFP6 a 6,0 bpw; embeddings, routers, norms, gates, torre de vision y tokens especiales en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `license_name: mistral-5-ecosystem-open-weight`) |
| Formato de pesos | safetensors empaquetados para TensorFold (21 archivos, 57,0 GB en disco, 53,1 GiB mapeados) |
| Libreria | tensorfold |
| Pipeline | image-text-to-text |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` (relacion: quantized) |
| Fecha de creacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Mistral con 95B de parametros totales y 7B activos por token, mas una cabeza MTP (multi-token prediction) que este paquete reutiliza como drafter especulativo. La torre de vision es Pixtral y se sirve en Metal con entrada PNG. El paquete TFQ conserva los expertos enrutados exactamente en MXFP4 tal y como se publicaron, cuantiza las capas densas a TFP6 4,0 bpw y la cabeza de salida a TFP6 6,0 bpw, y mantiene en bf16 los componentes sensibles a la precision: embeddings, routers, norms, gates, torre de vision y tokens especiales. La model card indica que la cuantizacion se valido frente al checkpoint fuente en el mismo motor de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo etapas de RLHF, DPO u otros ajustes de alineamiento. Tampoco se detalla el mecanismo de atencion ni si el modelo base incorpora atencion lineal o alguna innovacion concreta de eficiencia, salvo la mencion a la cabeza MTP y a la ventana de 1M tokens.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con nivel de esfuerzo alto (la model card menciona etiquetas think).
- Resolucion de problemas matematicos: la evaluacion reportada en GSM8K alcanza 98,4 %.
- Razonamiento de conocimiento general y profesional: 86,7 % en MMLU-Pro.
- Entrada multimodal image-text-to-text mediante torre de vision Pixtral (entrada PNG).
- Contexto largo de hasta 1M tokens, con lectura de prompts de hasta 1M tokens en el motor de referencia.
- Decodificacion especulativa mediante la cabeza MTP del propio modelo como drafter.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 1M tokens de contexto, el modelo puede ingerir contratos, informes o libros completos en un unico prompt y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa, ejecutandose integramente en un Apple M5 Max de 128 GB.
- Asistente de razonamiento matematico y tecnico: el 98,4 % en GSM8K y el 86,7 % en MMLU-Pro lo hacen adecuado para resolucion de problemas paso a paso con modo thinking activado en estaciones de trabajo Apple Silicon.
- Procesamiento multimodal de capturas y diagramas: al servir la torre Pixtral sobre Metal con entrada PNG, puede extraer texto y relaciones de capturas de pantalla, diagramas tecnicos o documentos escaneados en flujos locales sin enviar datos a la nube.
- Revision de codigo en repositorios grandes: la ventana de 1M tokens permite cargar varios archivos y el historial de un modulo completo; la perplejidad en codigo solo aumenta un 1,5 % respecto al checkpoint fuente, por lo que la calidad se mantiene.
- Prototipado de agentes con contexto largo en entornos de privacidad estricta: al ejecutarse en hardware local con 57 GB de pesos, encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, defensa).
- Evaluacion e investigacion de tecnicas de cuantizacion: el paquete sirve como referencia reproducible de una receta mixta MXFP4/TFP6 con metricas de fidelidad publicadas (KL media 0,03, McNemar sin diferencias significativas).
- Generacion de resumenes y sintesis de transcripciones o corpus de decenas de miles de tokens con throughput de lectura de unos 2.300 tok/s a 20K de contexto.

## Benchmarks y rendimiento

Calidad reportada por el autor frente al checkpoint fuente en el mismo motor, con thinking activado (effort high), temperatura 1,0, top_p 1,0, min_p 0,005 y semilla 1234:

| Tarea | Este paquete | Fuente |
|---|---|---|
| GSM8K (250) | 98,4 % | 98,4 % |
| MMLU-Pro (300) | 86,7 % | 87,3 % |

El autor senala que ninguna diferencia es estadisticamente significativa (McNemar emparejado, p exacta de 1,0 y 0,82). En texto congelado, la perplejidad aumenta un 2,2 % en wiki y un 1,5 % en codigo respecto al original, con una KL media de 0,03.

Rendimiento en un Apple M5 Max de 128 GB, decodificacion greedy, un solo flujo y thinking activado:

| Metrica | Valor |
|---|---|
| Decodificacion, contexto corto, sin drafter | 79 tok/s |
| Decodificacion, contexto corto, con drafter | 73-102 tok/s segun el prompt |
| Decodificacion a 128K de contexto | 64 tok/s |
| Decodificacion a 1M de contexto | 51 tok/s |
| Lectura de prompt a 20K | ~2.300 tok/s |
| Lectura de prompt a 1M | ~1.100 tok/s |
| Prompt frio de 1M tokens | ~16 minutos |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 53,1 GiB mapeados y 57,05 GB en disco; se necesita un equipo con al menos 128 GB de memoria unificada para operar con comodidad a 1M de contexto.
- GPU objetivo: Apple M5 Max de 128 GB, unico hardware validado por el autor. No se documenta soporte en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a Apple Silicon y Metal.
- Motor de despliegue: proyecto `ajensenwaud/nemochonk-nano-m5` con `scripts/prepare.sh`, `scripts/fetch_pack.sh` y `./start.sh`. Requiere TensorFold `main` con el directorio `patches-zig/` de la receta; la version publicada de TensorFold no puede cargarlo todavia.
- No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la seccion anterior (79 tok/s en contexto corto, 51 tok/s a 1M, lectura de 1M en unos 16 minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-TFQ (este paquete) | 95B totales / 7B activos | 1M | GSM8K 98,4 %; MMLU-Pro 86,7 % | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview (fuente) | 95B totales / 7B activos | 1M | GSM8K 98,4 %; MMLU-Pro 87,3 % | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mistral) |
| Modelos MoE abiertos de ~90-100B totales / ~7-8B activos (p. ej. familias Mixtral o Qwen MoE) | ~90-100B totales | variable, no disponible en esta consulta | no disponible | variable | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al checkpoint fuente y a la categoria generica.

## Limitaciones y advertencias

- Licencia Mistral 5 Ecosystem Open-Weight: no es una licencia permisiva tipo Apache 2.0; hay que revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion. La atribucion indicada es "2026 - Mistral".
- Requiere TensorFold `main` con los parches `patches-zig/` de la receta; la version publicada de TensorFold no carga el paquete, lo que anade friccion operativa y riesgo de incompatibilidad.
- Solo validado en Apple M5 Max de 128 GB; no hay evidencia de funcionamiento en GPU NVIDIA ni en configuraciones multi-GPU.
- El paquete se publica con 0 descargas y 0 likes y apenas unas horas desde su creacion: no existe validacion independiente de la comunidad.
- La cuantizacion introduce una perdida medible aunque pequena: +2,2 % de perplejidad en wiki y +1,5 % en codigo, y una caida de 0,6 puntos en MMLU-Pro (no significativa con n=300, pero el tamano de muestra es limitado).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibracion.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano sin evaluacion propia.
- La lectura de un prompt frio de 1M tokens tarda unos 16 minutos, lo que limita su uso interactivo con contextos maximos.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.
- Los benchmarks reportados (GSM8K con 250 ejemplos, MMLU-Pro con 300) son subconjuntos pequenos y no sustituyen una evaluacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/ajensenwaud/NemoChonk-Nano-95B-A7B-TFQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto de inferencia: https://github.com/ajensenwaud/nemochonk-nano-m5
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
