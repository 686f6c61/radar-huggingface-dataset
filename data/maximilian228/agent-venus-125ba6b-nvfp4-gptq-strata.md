# Maximilian228/Agent-Venus-125BA6B-NVFP4-GPTQ-Strata

## Resumen

Agent-Venus-125BA6B-NVFP4-GPTQ-Strata es una cuantizacion en NVFP4 (mediante GPTQ) del modelo inclusionAI/Agent-Venus-125BA6B, un ajuste fino orientado a agentes del modelo Qwen3.8-Flash-Next de Qwen. La publica el usuario Maximilian228 y no modifica el modelo original, sino unicamente su formato numerico. El checkpoint contiene 51.200.245.761 parametros (segun los metadatos del Hub) y 128,8 GB de archivos en el repositorio.

El modelo base presenta una arquitectura MoE (mixture of experts) y dispone de una longitud de contexto de hasta 262.144 tokens segun los argumentos de ejecucion documentados. La cuantizacion cubre todos los expertos enrutados en NVFP4 (4,5 bits por peso, 63,3 GiB), manteniendo las proyecciones densas, la tabla PLE y los embeddings en sus formatos originales o con cuantizacion dedicada.

Es relevante porque permite ejecutar un modelo de mas de 125 B de parametros en tarjetas graficas de consumo (desde 12 GB de VRAM con contexto reducido) mediante el runtime Strata NVFP4, aunque el uso queda restringido a ese motor: los pesos no cargan en transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados, MTP y capa PLE; base Qwen3.8-Flash-Next |
| Parametros totales | 51.200.245.761 (metadatos del Hub; el nombre indica 125B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (segun configuracion de ejecucion); recomendado 131.072 con 24 GB, 65.536 con 16 GB y 32.768 con 12 GB |
| Tipos de cuantizacion | NVFP4 GPTQ (expertos enrutados, 4,5 bits por peso), Q8_0/BF16 (proyecciones densas), FP8 E4M3 (tabla PLE), BF16 (embeddings), Q2_0 (cabeza MTP) |
| Idiomas soportados | en, zh |
| Licencia | Qwen Community License 1.0 (other) |
| Formato de pesos | Strata NVFP4 (pack/*.bin), GGUF (venus-nvfp4-gptq-dense.gguf, ple-fp8.gguf, token-embd-bf16.gguf, mtp/) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 inclusionAI/Agent-Venus-125BA6B (revision 9a2d2b8b), a su vez un ajuste fino orientado a agentes de Qwen3.8-Flash-Next. La arquitectura presenta MoE con 48 capas y 512 expertos enrutados por capa, junto con capas densas de proyeccion, una tabla PLE (per-layer n-gram) en FP8 E4M3 y una cabeza MTP (multi-token prediction) propia de Agent-Venus.

La cuantizacion se realizo con la herramienta tools/requant.py del fork de Strata: calibracion sobre el propio Agent-Venus (unas 57K tokens de texto en ucraniano e ingles, codigo fuente y respuestas de chat, recogidos de un empaquetado NVFP4 round-to-nearest del mismo checkpoint), GPTQ por experto con Hessianos ponderados por el enrutado y busqueda de escalas de bloque sobre los pesos actualizados. Todos los expertos enrutados estan en NVFP4, sin capas de 8 bits. El error cuadratico de la salida de los expertos respecto a BF16 es de 0,0057 frente a 0,0183 de round-to-nearest (reduccion al 31%), medido en 16 expertos por capa y sobre los propios tokens de calibracion.

La tabla PLE se conserva identica a la de Qwen (se verificaron 128 fragmentos de 16 KiB de los 128 shards BF16 y todos coincidian con la de Qwen). La plantilla de chat es la de Agent-Venus, sin las etiquetas generation de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento, orientado a tareas de agentes por su ajuste fino de Agent-Venus.
- Decodificacion especulativa mediante la cabeza MTP incluida en el repositorio (--mtp, --spec).
- Soporte de API compatible con OpenAI y Anthropic a traves del servidor de Strata NVFP4.
- Capacidad de vision potencial: los tensores de vision del checkpoint coinciden con los de Qwen en las muestras comparadas, aunque no se ha probado.
- Idiomas: ingles y chino.
- Censura heredada del modelo original: rechaza las mismas solicitudes que Agent-Venus.
- No se documentan capacidades de tool calling ni de agentes multi-paso mas alla de la descripcion del modelo base; no disponible en detalle.

## Casos de uso

- Inferencia de un MoE de gran tamano en GPU de consumo: la cuantizacion NVFP4 permite cargar el modelo en tarjetas de 24 GB (contexto de 131.072) o 16 GB (65.536) mediante Strata NVFP4, algo inviable con el checkpoint BF16.
- Servidor de API local compatible con OpenAI y Anthropic: Strata expone el modelo como servidor con el mismo formato de peticiones, adecuado para prototipos de aplicaciones de agentes.
- Generacion de codigo asistida: la calibracion incluye codigo fuente y el modelo base es un ajuste para agentes, por lo que puede usarse en asistentes de programacion locales con contexto largo.
- Decodificacion especulativa de baja latencia: la cabeza MTP incluida (0,77 GiB) permite activar --spec para acelerar la generacion en entornos con VRAM limitada.
- Evaluacion de cuantizacion para investigadores: el repositorio documenta el error frente a BF16 (0,0057 vs 0,0183), lo que sirve como referencia para medir el impacto de NVFP4 en modelos MoE.
- Procesamiento de contextos extensos: con --max-context 262144 y KV en int8 puede atender documentos largos en una tarjeta de 32 GB, util para analisis de repositorios o informes.
- Despliegue con la tabla PLE en SSD: el archivo ple-fp8.gguf (47,68 GiB) se lee desde SSD, lo que reduce la VRAM necesaria en equipos con almacenamiento rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha probado la precision frente al modelo BF16 ni los benchmarks de agentes de esta cuantizacion.

| Metrica | Valor |
|---|---|
| Error cuadratico de salida de expertos vs BF16 | 0,0057 (GPTQ) frente a 0,0183 (round-to-nearest) |
| Capas con menor error que round-to-nearest | 48 de 48 |
| Tamano de expertos | 63,28 GiB (4,5 bits por peso) |

## Requisitos de hardware

- VRAM estimada: depende del contexto configurado; la model card indica 32 GB para 262.144 tokens, 24 GB para 131.072, 16 GB para 65.536 y 12 GB para 32.768.
- GPU recomendadas: NVIDIA (el runtime Strata NVFP4 es para Windows y NVIDIA); no se especifican modelos concretos.
- Cabe en GPU de consumo: si, segun los rangos de VRAM anteriores (desde 12 GB).
- Opciones de despliegue: exclusivamente Strata NVFP4 (strata.exe en modo one-shot o servidor con config/strata-nvfp4.json). No carga en transformers, vLLM ni llama.cpp.
- Latencia y throughput: no disponibles; la model card remite a la ficha de Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata para cifras de velocidad y memoria.
- La tabla PLE (47,68 GiB) se lee desde SSD, por lo que se recomienda almacenamiento rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-NVFP4-GPTQ-Strata | 51,2 B (metadatos Hub) | hasta 262.144 | Strata NVFP4 + GGUF | Qwen Community License 1.0 | Hugging Face (0 descargas, 0 likes) |
| inclusionAI/Agent-Venus-125BA6B (BF16) | no disponible en la informacion | no disponible | BF16 | Qwen Community License 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible en la informacion | no disponible | BF16 | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata | mismo formato y tamano (63,3 GiB de expertos) | no disponible | Strata NVFP4 + GGUF | no disponible | Hugging Face (Maximilian228) |

## Limitaciones y advertencias

- Solo funciona con el runtime Strata NVFP4; no es compatible con transformers, vLLM ni llama.cpp.
- No se ha evaluado la precision frente al modelo BF16 ni los benchmarks de agentes de esta cuantizacion.
- El error medido (0,0057) se calculo sobre los propios tokens de calibracion, por lo que en texto nuevo sera algo mayor.
- La capacidad de vision no esta probada; solo se verifico que los tensores de vision coinciden con los de Qwen en las muestras comparadas.
- El modelo esta censurado tal como lo distribuyen sus autores: rechaza lo mismo que Agent-Venus.
- La licencia Qwen Community License 1.0 exige una licencia separada de Qwen para negocios de Model-as-a-Service o AI Work Assistant.
- Idiomas limitados a ingles y chino; el castellano no esta entre los idiomas declarados.
- El programa de instalacion de Strata no lista este modelo todavia.
- Repositorio con 0 descargas y 0 likes; sin validacion de la comunidad.
- El nombre del modelo indica 125B, pero los metadatos del Hub registran 51.200.245.761 parametros; no se aclara la discrepancia.
- Las etiquetas del repositorio incluyen referencias a qwen3.8, flash-next y mtp, pero no se detalla su significado tecnico en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Agent-Venus-125BA6B-NVFP4-GPTQ-Strata
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Strata NVFP4: https://github.com/sergqwer/strata-nvfp4
- Cuantizacion hermana: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata
