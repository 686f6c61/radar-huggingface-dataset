# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k es un checkpoint cuantizado en formato FITQ 1.0 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. El objetivo del cuantizador es reducir el peso del modelo hasta una huella de 13,86 GB (2,93 bits por peso) para que quepa en 16 GiB de VRAM con una ventana de contexto de 32.000 tokens, usando una GPU de referencia NVIDIA RTX A4000 (sm_86). El repositorio incluye tambien un drafter de decodificacion especulativa DFlash-2 en GGUF de 1,49 GB para habilitar decodificacion especulativa sin perdida.

La relevancia practica del modelo es que permite ejecutar un modelo etiquetado como "30B" en hardware de gama media, gracias a la portabilidad del formato FITQ 1.0, que segun la model card funciona sobre CUDA sm_70 a sm_120 y Apple Metal sin reconversion por arquitectura. El modelo base es un modelo multimodal de imagen y texto ("image-text-to-text") con pipeline conversacional, derivado de un modelo sin censura y con licencia Apache 2.0.

La informacion disponible es limitada: no se documentan arquitectura interna, numero real de parametros efectivos, datos de entrenamiento ni resultados de benchmarks. Los metadatos del Hub reportan 2.772.159.744 parametros de pesos completos, cifra muy inferior a los 30B sugeridos por el nombre, por lo que hay que tratar la nomenclatura "30B" como denominacion del modelo base y no como un recuento verificado de parametros en este snapshot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el pipeline es image-text-to-text; no se detalla el transformer o backbone interno) |
| Parametros totales | No disponible de forma fiable: los metadatos del Hub reportan 2.772.159.744 parametros de pesos completos, mientras que el nombre del modelo indica "30B" |
| Parametros activos | No disponible (no se especifica que sea MoE) |
| Longitud de contexto | 32.000 tokens (objetivo de cuantizacion "32k") |
| Tipos de cuantizacion | FITQ 1.0 (Fewest-Instruction Trellis Quantization), 2,93 bpw, KV cache q8; el drafter DFlash-2 usa VTQ_T4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .fitq (FITQ 1.0) + GGUF para el drafter DFlash-2 |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo (numero de capas, dimensiones, mecanismo de atencion ni composicion del bloque multimodal). La model card solo indica que es un checkpoint cuantizado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored mediante FITQ 1.0, un formato trellis-based con un presupuesto fijo de 16 GiB de VRAM, contexto de 32k y KV cache en q8. El proceso de cuantizacion se realizo en "EPYC2 FITQ Model Factory" con 3x Tesla V100 (sm_70) usando el fork de Volta wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq.

El unico componente tecnico adicional documentado es el drafter especulativo `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` (5 capas, B=16, 1,49 GB, VTQ_T4), compatible con los runtimes AmpereXceed-Dense (axd) y VoltaXceed-Dense (vxd), que habilita decodificacion especulativa sin perdida (`--no-relax`). No se publican detalles sobre datos de entrenamiento, tokens, RLHF/DPO ni composicion del dataset.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline conversacional).
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con texto y probablemente imagenes.
- Contexto de hasta 32.000 tokens, adecuado para conversaciones largas y documentos extensos.
- Decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido, compatible con los runtimes axd y vxd.
- Portabilidad de hardware: el mismo .fitq se ejecuta en CUDA sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y Apple Metal.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades multilingues: no disponibles (idiomas no documentados).
- Modo de pensamiento (thinking): no disponible en la informacion.

## Casos de uso
- Inferencia multimodal con presupuesto de 16 GiB: usar el checkpoint en una RTX A4000 o GPU equivalente para tareas de descripcion de imagenes y dialogo imagen-texto, aprovechando que el formato FITQ ha sido optimizado para ese presupuesto de VRAM.
- Despliegue en estaciones de trabajo existentes: al caber en 16 GiB con contexto de 32k, se puede ejecutar en equipos con Ampere (RTX 30, A100) o Ada (RTX 40) sin reintentar conversiones por arquitectura, gracias a la neutralidad del formato .fitq.
- Asistente conversacional con memoria extendida: los 32.000 tokens de contexto permiten sostener sesiones largas de chat y analizar documentos extensos (informes, transcripciones) sin troceado agresivo.
- Aceleracion de la generacion mediante decodificacion especulativa: cargar el drafter DFlash-2 junto al modelo con `axd run --drafter ... --no-relax` para reducir el coste por token manteniendo la salida identica a la decodificacion autoregresiva.
- Investigacion sobre cuantizacion trellis y formatos portables: el repositorio sirve como referencia reproducible (incluye SHA256SUMS y verificacion `fitq verify PASS`) para estudiar el impacto de 2,93 bpw en calidad y latencia.
- Prototipado de aplicaciones sin censura: al estar basado en un modelo "Uncensored", se puede usar para estudiar y auditar comportamientos de modelos sin filtros en entornos controlados de investigacion, siempre bajo la licencia Apache 2.0.
- Evaluacion comparativa de runtimes de inferencia: permite comparar axd, vxd y otras implementaciones que soporten FITQ o GGUF sobre el mismo checkpoint y drafter.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales en la model card ni en los metadatos del Hub.

## Requisitos de hardware
- VRAM estimada para inferencia: 16 GiB de VRAM con KV cache q8 y contexto de 32k es el presupuesto objetivo declarado. El archivo principal ocupa 13,86 GB con 2,93 bpw.
- GPU recomendadas: NVIDIA RTX A4000 16GB (referencia de conversion, sm_86); tambien soportadas CUDA sm_70 (V100), sm_80 (A100), sm_89 (Ada/RTX 40), sm_90 (H100), sm_100, sm_120 (Blackwell/RTX 50) y Apple Metal.
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas, como RTX 4090 (24 GB, sm_89), RTX 4080 (16 GB), RTX 3090/3080 Ti (24/12 GB; la 3080 de 12 GB no llegaria con contexto 32k). En 12 GB habria que reducir contexto o cuantizacion del KV.
- Opciones de despliegue: runtimes FITQ — AmpereXceed-Dense (`axd`) y VoltaXceed-Dense (`vxd`) — con SOPORTE de decodificacion especulativa (`--drafter`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el formato .fitq; el drafter DFlash-2 si esta en GGUF, pero es un componente auxiliar, no el modelo principal.
- Latencia y throughput estimados: no disponibles (no se publican mediciones de tokens/serni).
- Requisitos adicionales: el drafter consume 1,49 GB extra en disco; en VRAM comparte presupuesto con el modelo principal.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k | 13,86 GB (2,93 bpw) | 32k | .fitq | Apache 2.0 | Versión cuantizada portable, con drafter DFlash-2 incluido |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Denominal "30B", sin cuantizar | No disponible | Safetensors (asumido para base) | Apache 2.0 | Modelo base original; requiere mas VRAM que el presupuesto de 16 GiB |
| OpenUncensored/Muse-Glimmer-1.5-30B (original, mencionado en la card) | No disponible | No disponible | No disponible | No disponible | Se cita como compatible con el mismo drafter DFlash-2 |

No se dispone de datos de rendimiento (benchmarks) para comparar numericamente con alternativas de la misma categoria. La comparativa se limita a formato, licencia, contexto y disponibilidad.

## Limitaciones y advertencias
- La nomenclatura "30B" no coincide con los 2.772.159.744 parametros de pesos completos reportados por el Hub; conviene verificar contra el modelo base antes de confiar en el tamano nominal.
- La cuantizacion a 2,93 bpw puede implicar perdida de calidad frente al modelo en precision completa; la model card no reporta evaluaciones de degradacion con `--quality fast`.
- El modelo es "Uncensored" (derivado de un modelo sin censura): puede generar contenido sensible sin filtros por defecto. Para produccion, anadir capas de moderacion propias.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion. Es un riesgo abierto.
- Idiomas soportados no documentados: no se garantiza el rendimiento multilingue, menos aun en castellano.
- Restricciones de licencia: la licencia es Apache 2.0 en este derivado y se hereda del modelo base; se conserva el fichero LICENSE. Uso comercial permitido segun Apache 2.0, pero el aviso "Uncensored" puede suscitar requisitos regulatorios especificos en el entorno de uso.
- Compatibilidad de runtimes: el formato .fitq solo se ejecuta con las herramientas especificas (axd, vxd). No se indica soporte en llama.cpp, vLLM ni Ollama, lo que limita la integracion en infraestructura estandar.
- La verificacion de integridad requiere comprobar los ficheros SHA256SUMS.txt y el resultado `fitq verify PASS` antes de desplegar.
- La model card esta parcialmente redactada en coreano; algunos campos de configuracion (num de capas, dimensiones) no estan publicados en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense (axd): https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense (vxd): https://github.com/wjsghk7664/VoltaXceed-Dense
- Ficheros de integridad (en el repositorio): SHA256SUMS.txt y LICENSE
