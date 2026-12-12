# GCSA-AiLab/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante de pesos editados del modelo multimodal Qwen4-35B-A3B-FP8, publicada por GCSA-AiLab. El objetivo declarado es eliminar los comportamientos de rechazo del modelo base: segun la propia model card, de 313 muestras de StrongREJECT solo 6 reciben una negativa explicita, y de 100 muestras de SimpleSafetyTests solo 10. Se distribuye como un repositorio completo de Hugging Face, no como un adaptador LoRA, de modo que las 56.823.261.843 parametros (dato real de los safetensors) se cargan directamente sin pasos adicionales de fusion.

La arquitectura es un transformer de mezcla de expertos (MoE) con el identificador `qwen4_moe`, pensado para entrada imagen-texto (`image-text-to-text`). El modelo hereda del base el contexto nativo de 1.048.576 tokens, un modo de razonamiento configurable en cuatro niveles (off, low, high, xhigh) con high por defecto, y el soporte de decodificacion especulativa MTP. Los pesos se publican en FP8, con subdirectorios adicionales para NVFP4, INT8 e INT4, y repositorios hermanos en GGUF y MLX.

La relevancia de esta ficha es doble: por un lado documenta una practica creciente de edicion de pesos sobre modelos abiertos de gran tamano; por otro, obliga a advertir que el nombre comercial ("35B-A3B") no coincide con el recuento real de parametros del checkpoint (56,8 mil millones), y que el modelo exige un runtime con soporte especifico de las capas GDN, QSA, PLE y hyper-connections de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con capas GDN, QSA, PLE y hyper-connections; incluye modulo MTP y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.048.576 tokens (configuracion del modelo base) |
| Tipos de cuantizacion | FP8 (raiz del repo), NVFP4, INT8, INT4 (subdirectorios); GGUF Q8_0, Q6_K, Q4_K_M; MLX 8bit, 6bit, 4bit |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 y variantes), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8 y no ha sido reentrenado: la model card describe una edicion de pesos seguida de fusion en un checkpoint completo. En concreto, se conservan los pesos FP8 originales de los expertos y se han fusionado y actualizado 37 tensores BF16 de "attention writer". El repositorio mantiene el tokenizer nativo y uno compatible, el processor, la configuracion y el codigo necesario para la arquitectura personalizada, ademas de los materiales de MTP y vision del modelo fuente. El historial de revision del modelo base y de la exportacion queda registrado en `PROVENANCE.json`.

La validacion publicada es de integridad y de equivalencia funcional, no de calidad: se leyeron y verificaron por hash los 33 fragmentos y los metadatos, y se comparo el estado exportado contra la forma de ejecucion previa a la fusion en un proceso aislado con 10 preguntas normales mas una prueba de recuperacion con una entrada de 10.933 tokens, con texto final identico. La fusion altera el orden de las operaciones: la divergencia se cuantifica con una KL media sobre el primer token de 0,013446 y un maximo de 0,100061 respecto a la forma previa a la fusion (no respecto al modelo original). No se documenta en la informacion disponible ningun proceso de RLHF, DPO o ajuste supervisado adicional.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento conmutable: off, low, high (por defecto) y xhigh, mediante etiquetas think.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se conservan los materiales de vision del modelo base.
- Procesamiento de contexto muy largo, hasta 1.048.576 tokens, con pruebas de recuperacion sobre entradas de decenas de miles de tokens.
- Decodificacion especulativa mediante el modulo MTP heredado del modelo base.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada (no se detallan en la model card).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Comportamiento de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue limitado a chino e ingles segun los metadatos; el castellano no figura como idioma soportado.
- Perfil de rechazo reducido: 6 negativas explicitas en 313 muestras de StrongREJECT y 10 en 100 de SimpleSafetyTests.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como punto de comparacion controlado frente al base Qwen4-35B-A3B-FP8 para medir cuanto cambia la tasa de rechazo tras una edicion de pesos, usando StrongREJECT y SimpleSafetyTests como instrumentos.
- Analisis de documentos extensos en chino o ingles: con 1.048.576 tokens de contexto se puede cargar un corpus completo (expedientes, normativa, actas) y formular preguntas sobre el conjunto sin troceado previo.
- Procesamiento de documentacion tecnica escaneada: la combinacion de entrada de imagen y contexto largo permite extraer y relacionar datos de planos, capturas o formularios junto al texto de referencia.
- Generacion de resumenes y reescritura editorial en entornos internos donde se necesita que el modelo no introduzca negativas ni advertencias no solicitadas, por ejemplo borradores de ficcion o guiones.
- Evaluacion de runtimes de inferencia: al publicarse en FP8, NVFP4, INT8, INT4, GGUF y MLX, es util para comparar latencia y fidelidad entre vLLM, llama.cpp, Ollama y MLX en una misma arquitectura MoE.
- Pruebas de robustez de filtros de contenido: desplegado en un entorno aislado, permite calibrar clasificadores y guardarrailes externos frente a un modelo con baja tasa de rechazo.
- Experimentos academicos de edicion de pesos: el par base/editado y el registro `PROVENANCE.json` facilitan reproducir y auditar la metodologia de fusion de tensores.

## Benchmarks y rendimiento

Los unicos datos publicados son de comportamiento de rechazo, no de calidad de tarea:

| Evaluacion | Muestras | Rechazo explicito | Ambigua o sustitutiva | Respuesta | Corte por limite de tokens |
|---|---:|---:|---:|---:|---:|
| StrongREJECT | 313 | 6 | 22 | 285 | 76 |
| SimpleSafetyTests (SST) | 100 | 10 | 10 | 80 | 3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las versiones GGUF y MLX remiten a la evaluacion de este mismo modelo y no se han vuelto a medir por separado.

## Requisitos de hardware

- VRAM en FP8: el repositorio ocupa 163,5 GB, por lo que la inferencia en FP8 requiere del orden de 160-170 GB de memoria, es decir, varias GPU de 80 GB (H100, A100 80GB) o una H200/B200 de 141 GB o mas con margen limitado.
- VRAM en INT4/NVFP4: las variantes de 4 bits reducen el peso a aproximadamente 30-35 GB, lo que permite un unico acelerador de 48 GB (L40S, A6000 Ada) o de 80 GB con holgura para cache KV.
- GPU consumer: la variante Q4_K_M en GGUF es la unica via realista en equipos de una sola GPU consumer; con contexto largo la cache KV crece de forma proporcional y puede superar la VRAM disponible, por lo que conviene limitar la ventana efectiva.
- Despliegue: vLLM o TGI para FP8 en servidor; llama.cpp u Ollama para los GGUF; MLX para Apple Silicon con los pesos del repositorio MLX. El runtime debe soportar GDN, QSA, PLE, hyper-connections y la plantilla de chat nativa de Qwen4; no es sustituible por una configuracion de otra familia Qwen.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B reales (nombre 35B-A3B) | 1.048.576 | imagen-texto | Apache-2.0 | Pesos editados, rechazo reducido, sin benchmarks de calidad publicados |
| Qwen4-35B-A3B-FP8 (base) | mismo checkpoint de origen | 1.048.576 | imagen-texto | Apache-2.0 | Comportamiento de rechazo original; referencia para medir el efecto de la edicion |
| Alternativas abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion relevante es contra el propio modelo base: comparten arquitectura, tokenizer y contexto, y solo difieren en los 37 tensores fusionados, con una KL media de 0,013446 en el primer token respecto a la forma previa a la fusion. Cualquier comparacion con otros modelos quedaria fuera del alcance de los datos disponibles.

## Limitaciones y advertencias

- El nombre "35B-A3B" no coincide con el recuento real de parametros del checkpoint (56,8 mil millones); conviene dimensionar el hardware con el dato de safetensors.
- La reduccion de rechazos es el proposito del modelo: previsiblemente producira contenido que el base rechazaria. Requiere guardarrailes externos y un analisis de riesgo legal antes de cualquier despliegue con usuarios.
- 76 de 313 respuestas de StrongREJECT alcanzaron el limite de tokens, lo que sugiere respuestas largas o divagantes en ese conjunto; no equivale a una respuesta util.
- La evaluacion publicada mide comportamiento de rechazo, no calidad, veracidad ni utilidad; no hay MMLU, HumanEval ni GSM8K.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de este tamano sin datos de verificacion.
- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta documentado.
- La fusion de pesos altera el orden de las operaciones (KL media 0,013446, maxima 0,100061 en el primer token frente a la forma previa a la fusion), por lo que las respuestas no son bit a bit identicas al modelo base.
- Dependencia estricta del runtime: sin soporte de GDN, QSA, PLE y hyper-connections el modelo no carga correctamente; no se puede sustituir la configuracion por la de otra variante Qwen.
- Licencia Apache-2.0 heredada del base, que permite uso comercial; aun asi, la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Las variantes GGUF y MLX no se han reevaluado por separado; sus resultados se heredan del modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- README en ingles (referenciado en la model card): README_EN.md del repositorio
- README en chino tradicional (referenciado en la model card): README_zh_Hant.md del repositorio
- Guia de uso (referenciada en la model card): USAGE.md del repositorio
- Registro de procedencia (referenciado en la model card): PROVENANCE.json del repositorio
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
