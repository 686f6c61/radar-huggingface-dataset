# dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX del checkpoint synthetic0x/Qwen4-35B-A3B-Heretic, que a su vez es una ablacion de rechazo (refusal ablation) del modelo Qwen/Qwen4-35B-A3B de Alibaba. El autor, dsif2012, publica esta build orientada a inferencia en Apple Silicon mediante la libreria oMLX, e incluye una cabeza MTP (multi-token prediction) injertada para habilitar decodificacion especulativa en chips de Apple.

El modelo parte de una arquitectura MoE con 56.823.261.843 parametros totales almacenados y una activacion de aproximadamente 3B por token (segun la nomenclatura A3B del nombre), con capacidad multimodal image-text-to-text. El checkpoint original en BF16 ocupa 112 GB; esta version cuantizada reduce el peso en disco a 35,2 GB con una media de aproximadamente 4,96 bits por peso sobre los 56,8B parametros almacenados, incluyendo la tabla n-gram (PLE) y la torre de vision en BF16.

La relevancia de esta ficha es doble: por un lado documenta una build practica para ejecutar un MoE multimodal de gran tamano en un Mac Studio con 64 GB o mas de memoria unificada; por otro, advierte de que el modelo tiene el comportamiento de rechazo eliminado (abliterated/heretic), lo que implica riesgos legales y de seguridad en produccion. La licencia declarada es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (oMLX enhanced, 4 bits, group size 64); media de aproximadamente 4,96 bits/peso; cabeza MTP mayoritariamente 4 bits con algunos modulos en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con shard adicional model-mtp.safetensors para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo qwen4_moe, con atencion completa (full_attention) y una cabeza MTP que predice varios tokens futuros para decodificacion especulativa. La build aqui descrita no entrena el modelo: parte del checkpoint BF16 de synthetic0x/Qwen4-35B-A3B-Heretic (112 GB) y aplica cuantizacion oMLX v0.8.5 con el metodo oQe (enhanced), group size 64 y calibracion mediante imatrix oQe con 1024 muestras de 512 tokens del conjunto oqe_code_multilingual, seguida de refinamiento por error de salida sobre las 40 capas. El proceso completo tardo unos 25 minutos en un Mac Studio M5 Max con 128 GB.

Una innovacion tecnica destacable es el injerto manual de la cabeza MTP: el checkpoint fuente no incluia los tensores MTP pese a lo que indicaba su model card, de modo que el autor cuantizo sin MTP y luego anadio la cabeza original de Qwen (76 tensores, 510 MB) procedente de su build Uncensored-oQ4e-mtp, que a su vez la conservaba byte-identica a la oficial. Como el combinador MTP de oMLX aun no soporta qwen4_moe, la fusion se hizo a mano: los tensores MTP van en un shard separado model-mtp.safetensors con entradas de cuantizacion por modulo en config.json. Ademas, se sustituyeron config.json, generation_config.json y processor_config.json por las versiones oficiales de Qwen/Qwen4-35B-A3B para corregir campos renombrados (indexed_attention por full_attention, campos MTP renombrados, ausencia de partial_rotary_factor). No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens ni las etapas de RLHF/DPO del modelo Qwen4 subyacente.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con soporte de modo thinking (etiquetas think) segun la practica habitual de la familia Qwen; la model card mide con thinking off.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada (pipeline declarado image-text-to-text, torre de vision en BF16).
- Generacion de codigo y matematicas: el conjunto de calibracion oqe_code_multilingual sugiere enfasis en codigo y multilingue, aunque no se publican metricas especificas.
- Decodificacion especulativa mediante cabeza MTP, con ganancias de velocidad medidas en Apple Silicon (por ejemplo, 134 a 174 tok/s en esta build).
- Capacidades multilingues: probablemente heredadas del modelo Qwen4 base, pero no documentadas en la informacion disponible.
- Comportamiento de rechazo eliminado (abliterated/heretic): responde a peticiones que el modelo original declina.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE multimodal de casi 57B parametros almacenados en un Mac Studio con 64 GB o mas de memoria unificada, usando oMLX y la cabeza MTP para obtener entre 134 y 174 tok/s en contextos cortos.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para experimentar con descripcion de imagenes, respuesta a preguntas visuales y dialogos multi-turno en un equipo de sobremesa.
- Investigacion sobre alineacion y seguridad: al ser una ablacion de rechazo, es util para estudiar como varia el comportamiento del modelo al eliminar las capas de rechazo, comparandolo con el Qwen4 original.
- Generacion de codigo en local: la calibracion orientada a codigo y multilingue sugiere un rendimiento razonable en tareas de programacion, adecuado para entornos de desarrollo sin conexion.
- Evaluacion de tecnicas de cuantizacion: la build documenta con detalle el pipeline oQe (imatrix, refinamiento por error de salida, group size 64) y sirve como referencia para comparar oQ3e, oQ4e, oQ5e y oQ6e en terminos de velocidad y memoria.
- Despliegue de decodificacion especulativa en hardware de Apple: el injerto de la cabeza MTP permite medir el impacto de MTP en throughput (por ejemplo, de 139 a 175 tok/s en la build Uncensored-oQ4e) en un entorno MLX.
- Experimentacion con contenido sensible en entornos controlados: util para estudiar respuestas sin rechazo, siempre con las salvaguardas y el cumplimiento legal correspondientes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de velocidad de decodificacion y memoria en un Mac Studio M5 Max con 128 GB, con oMLX, una peticion a la vez, contextos cortos y thinking off, mediana sobre 3 prompts por 2 ejecuciones:

| Build | Ablacion | Disco | Memoria sirviendo | Decode MTP off a on | Mac sugerido |
|---|---|---:|---:|---:|---|
| Uncensored-oQ3e-mtp | OpenUncensored | 30,9 GB | aprox. 30 GB (est.) | 143 a 160 tok/s | 48 GB+ |
| Uncensored-oQ4e-mtp | OpenUncensored | 35,2 GB | 34 GB (medido) | 139 a 175 tok/s | 64 GB+ |
| Uncensored-oQ5e-mtp | OpenUncensored | 41,9 GB | aprox. 41 GB (est.) | 129 a 156 tok/s | 64 GB+ |
| Heretic-oQ4e-mtp (esta build) | Heretic | 35,2 GB | aprox. 34 GB (est.) | 134 a 174 tok/s | 64 GB+ |
| Heretic-oQ6e-mtp | Heretic | 48,5 GB | 47 GB (medido) | 122 a 151 tok/s | 96 GB+ |

Las cinco builds pasaron una comprobacion interna de 9 casos (9/9, 0 rechazos). No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 34 GB de huella del proceso oMLX con la tabla n-gram (PLE) residente en contexto corto; los contextos largos requieren mas memoria para la cache KV.
- Mac recomendado: 64 GB o mas para esta build oQ4e; 48 GB o mas para oQ3e; 96 GB o mas para oQ6e.
- Limite de memoria GPU de macOS: por defecto aproximadamente el 75% de la RAM (48 GB da unos 36 GB utiles, 64 GB unos 48 GB, 96 GB unos 72 GB). Se puede elevar con `sudo sysctl iogpu.wired_limit_mb=...` bajo responsabilidad del usuario.
- GPU dedicadas: no se documenta soporte para CUDA en esta build; esta pensada para MLX en Apple Silicon.
- Opciones de despliegue: oMLX (libreria declarada, con kernels nativos); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 134 a 174 tok/s en decodificacion (MTP off a on) en Mac Studio M5 Max 128 GB, contextos cortos y una peticion a la vez.
- Advertencia de rendimiento: si el guardia de memoria de oMLX esta por debajo de lo que necesita la build, mueve la tabla n-gram a SSD y la decodificacion se vuelve aproximadamente 2,5 veces mas lenta. Conviene dejar varios GB de margen.
- Nota sobre precision: con MTP, la aceptacion del borrador cae al bajar la precision, de modo que oQ3e resulta mas lento que oQ4e con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Heretic-oQ4e-mtp) | 56,8B almacenados, aprox. 3B activos | No disponible | 134 a 174 tok/s en M5 Max 128 GB | Apache 2.0 | Hugging Face, formato MLX |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B almacenados, aprox. 3B activos | No disponible | 139 a 175 tok/s en M5 Max 128 GB | Apache 2.0 | Hugging Face, formato MLX |
| dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp | 56,8B almacenados, aprox. 3B activos | No disponible | 122 a 151 tok/s en M5 Max 128 GB | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (original) | 56,8B almacenados, aprox. 3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, BF16 |

No se dispone de datos de benchmarks academicos que permitan comparar el rendimiento de calidad frente a modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo eliminado (abliterated/heretic): responde a peticiones que el modelo original declina. Es responsabilidad del usuario cumplir la ley y la licencia de Qwen, y no debe desplegarse ante usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser una cuantizacion de 4 bits, puede degradar ligeramente la calidad respecto al BF16 original.
- Idiomas soportados no documentados; el soporte multilingue se infiere del modelo base pero no esta confirmado.
- Longitud de contexto no disponible; los contextos largos incrementan la memoria necesaria para la cache KV y pueden provocar que oMLX mueva la tabla n-gram a SSD, con la consiguiente penalizacion de velocidad.
- La cabeza MTP es un injerto manual: su precision afecta a la velocidad, no a la salida, porque cada borrador se verifica con el modelo principal; aun asi, el proceso de fusion manual anade un riesgo de configuracion.
- La build esta orientada a MLX y Apple Silicon; no se documenta compatibilidad con CUDA, vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 se hereda del modelo Qwen original; conviene revisar los terminos de Qwen/Qwen4-35B-A3B antes de uso comercial.
- No se publican benchmarks academicos ni evaluaciones de sesgo; no hay datos para estimar su comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Modelo base (Heretic): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build Uncensored-oQ3e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build Uncensored-oQ4e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build Uncensored-oQ5e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Build Heretic-oQ6e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
