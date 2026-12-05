# aakaashj/Aakaash-Aeon3.8-Flash-Next-Uncensored-TFQ3

## Resumen

Aakaash-Aeon3.8-Flash-Next-Uncensored-TFQ3 es una cuantizacion en formato TFQ3 (TensorFold) del modelo AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16, que a su vez deriva del Qwen3.8-Flash-Next de Alibaba. Lo publica el usuario aakaashj y su proposito es permitir la ejecucion de un modelo de gran tamano (56.687 millones de parametros) en hardware Apple Silicon mediante el runtime nativo TensorFold y su backend Metal, reduciendo el peso de los pesos a unos 84,8 GB.

El modelo pertenece a la familia Qwen3.8-Flash-Next y conserva la arquitectura de mezcla de expertos (MoE) con un modulo MTP (multi-token prediction) incluido en el checkpoint. La variante "Uncensored" implica que se ha eliminado o reducido el alineamiento de seguridad del modelo original, lo que lo hace adecuado para investigacion sobre comportamiento de modelos sin restricciones, pero arriesgado para despliegues en produccion orientados al publico.

La relevancia actual radica en que demuestra la viabilidad de ejecutar modelos MoE de casi 57.000 millones de parametros en un unico equipo con memoria unificada de 128 GiB (Apple M5 Max), usando cuantizacion mixta de 3 bits para los expertos y 8 bits para el resto de pesos. Es, por tanto, una ficha de interes para quienes investigan inferencia local de gran escala en hardware de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulo MTP (multi-token prediction) |
| Parametros totales | 56.687.443.859 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion probada); maxima no disponible |
| Tipos de cuantizacion | TFQ3 mixta: expertos en 3 bits (archivos .tffpw), resto de pesos en 8 bits (nonmoe_q8_*.safetensors), tablas de embeddings en ple_b3_*.safetensors |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | TensorFold TFQ3 nativo (.tffpw) + safetensors (8 bits) + pw_v3_tables.bin |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 de AEON-7, que a su vez parte de Qwen3.8-Flash-Next. La arquitectura es de tipo transformer con mezcla de expertos (MoE), e incluye un modulo MTP (multi-token prediction) que se conserva en el checkpoint cuantizado mediante el archivo mtp_00.tffpw. La cuantizacion TFQ3 aplica precision mixta: los pesos de los expertos se comprimen a 3 bits con tablas de busqueda (pw_v3_tables.bin), mientras que las capas no-MoE y las tablas de embeddings se mantienen en 8 bits para preservar calidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card unicamente documenta el proceso de cuantizacion y validacion, no el entrenamiento. La innovacion tecnica destacable es el formato TensorFold TFQ3 con kernels nativos para Metal, que permite leer pesos de 3 bits de forma eficiente en Apple Silicon, junto con la preservacion del modulo MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens en la configuracion probada.
- Razonamiento matematico: 97,80% en GSM8K (4-shot) y 97,80% en MATH-500 (0-shot).
- Generacion de codigo: 88,41% Pass@1 en HumanEval+ y 82,80% Pass@1 en MBPP+.
- Seguimiento de instrucciones: 89,28% en IFEval (prompt-level strict, 0-shot).
- Modo "thinking" habilitado durante la evaluacion, con etiquetas think en la generacion.
- Comportamiento "uncensored": sin el alineamiento de seguridad del modelo original, lo que permite respuestas sin rechazo en temas sensibles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin restricciones de seguridad, comparando respuestas con la version alineada de Qwen3.8-Flash-Next para analizar sesgos y riesgos.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para medir la perdida de calidad de TFQ3 frente a BF16/FP8 en tareas de matematicas, codigo e instrucciones, aunque la model card indica que esas comparaciones estan pendientes.
- Inferencia local en Apple Silicon: desarrolladores con Mac Studio o MacBook Pro de gama alta (M5 Max, 128 GiB) pueden ejecutar un MoE de 57.000 millones de parametros en local sin GPU dedicada, usando TensorFold 1.3.5.
- Generacion de codigo asistida en entornos controlados: con 88,41% en HumanEval+ y 82,80% en MBPP+, es adecuado para prototipado de codigo en pipelines internos donde no se requiera alineamiento estricto.
- Razonamiento matematico y resolucion de problemas: los resultados en GSM8K y MATH-500 (ambos 97,80%) lo hacen util para tutoria automatizada o generacion de problemas, siempre con revision humana.
- Experimentacion con decodificacion especulativa: la inclusion del modulo MTP permite investigar tecnicas de aceleracion de inferencia mediante multi-token prediction en hardware Metal.
- Fine-tuning o destilacion sobre dominio: al ser un modelo "uncensored", puede servir como base para adaptaciones de dominio donde los filtros de seguridad del modelo original interfieran con el corpus (por ejemplo, literatura, derecho o analisis de contenido sensible).

## Benchmarks y rendimiento

Evaluados localmente en Apple M5 Max con 128 GiB de memoria unificada, TensorFold y EvalScope 1.15.0, con contexto de 65.536 tokens, temperatura 0, semilla 42 y thinking habilitado. Total: 2.902 preguntas.

| Benchmark | Metrica | Preguntas | Prompting | Puntuacion |
|---|---|---:|---|---:|
| IFEval | Prompt-level strict | 541 | 0-shot | 89,28% |
| GSM8K | Accuracy | 1.319 | 4-shot | 97,80% |
| MATH-500 | Accuracy | 500 | 0-shot | 97,80% |
| HumanEval+ | Pass@1 | 164 | 0-shot | 88,41% |
| MBPP+ | Pass@1 | 378 | 0-shot | 82,80% |

Nota: 62 generaciones alcanzaron el limite de tokens de salida (16.384) y se contabilizaron como fallos. Las comparaciones con BF16/FP8, BBH y MMLU-Pro estan pendientes segun la model card.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 84,82 GB (78,99 GiB) de pesos, mas overhead de contexto y KV cache. Con 65.536 tokens de contexto se recomienda al menos 128 GiB de memoria unificada.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada.
- GPU dedicadas: no se documenta soporte para CUDA; el runtime TensorFold probado es nativo para Apple Silicon/Metal. El uso en A100, H100 o RTX 4090 no esta confirmado en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el tamano de pesos (84,8 GB) excede la VRAM de cualquier GPU de consumo actual (maximo 24 GB en RTX 4090), por lo que requiere memoria unificada o multi-GPU.
- Opciones de despliegue: TensorFold 1.3.5 nativo (Apple Silicon/Metal) con API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aakaash-Aeon3.8-Flash-Next-Uncensored-TFQ3 | 56.687 M | 65.536 (probado) | Qwen Community 1.0 | TFQ3 + safetensors | Hugging Face (113 descargas) |
| AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | no disponible | no disponible | no disponible | BF16 | Hugging Face (modelo base) |
| TensorFold/Qwen3.8-Flash-Next-TFQ3 | no disponible | no disponible | Qwen Community 1.0 | TFQ3 | Hugging Face (referencia) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | Qwen Community 1.0 | safetensors | Hugging Face (modelo original) |

No se dispone de datos de rendimiento comparativos entre estas variantes; la model card indica que las comparaciones BF16/FP8 estan pendientes.

## Limitaciones y advertencias

- Modelo "uncensored": se ha reducido o eliminado el alineamiento de seguridad, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin rechazo. No apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: como todo LLM, puede inventar datos; los benchmarks no miden factualidad.
- Perdida de calidad por cuantizacion: la cuantizacion TFQ3 a 3 bits en expertos puede degradar el rendimiento respecto a BF16; las comparaciones formales no se han publicado.
- 62 generaciones truncadas por limite de tokens contabilizadas como fallos, lo que puede infravalorar ligeramente las puntuaciones reales.
- Contexto maximo no documentado: solo se confirma el funcionamiento a 65.536 tokens; no se especifica si soporta ventanas mayores.
- Idiomas soportados no disponibles: se desconoce el soporte multilingue real.
- Restricciones de licencia: Qwen Community License 1.0 impone condiciones de uso comercial que deben revisarse antes de un despliegue en produccion; el termino "other" en Hugging Face requiere consultar el archivo LICENSE.
- Dependencia de TensorFold: el checkpoint solo es utilizable con el runtime TensorFold nativo; no hay soporte documentado para ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Hardware limitado: probado unicamente en Apple M5 Max con 128 GiB; el comportamiento en otras plataformas no esta verificado.
- Modelo con pocas descargas (113) y sin likes: ecosistema de validacion muy reducido, lo que aumenta el riesgo de problemas no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakaashj/Aakaash-Aeon3.8-Flash-Next-Uncensored-TFQ3
- Modelo base (AEON-7): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Checkpoint de referencia TFQ3: https://huggingface.co/TensorFold/Qwen3.8-Flash-Next-TFQ3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio TensorFold/TFQ: https://github.com/ashhart/TFQ
- Perfil de TensorFold en Hugging Face: https://huggingface.co/TensorFold
