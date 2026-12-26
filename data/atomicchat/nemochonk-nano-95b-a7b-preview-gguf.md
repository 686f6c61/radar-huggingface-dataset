# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es un repositorio de cuantizaciones GGUF del modelo multimodal Mistral 5 Nano Preview (tambien denominado NemoChonk 95B A7B), publicado por AtomicChat a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales, disenado para entrada de texto e imagen y salida de texto (pipeline image-text-to-text). Esta ficha describe la variante GGUF, que es la que esta disponible para ejecucion local en hardware de consumo y estaciones de trabajo.

La relevancia de esta publicacion radica en que ofrece siete builds GGUF con tamaños desde 23,91 GB hasta 59,05 GB, generados con imatrix y con una licencia propia del ecosistema Mistral (mistral-5-ecosystem-open-weight-license). El repositorio acumula 520.692 descargas y 100 likes, con un tamaño total de 281,6 GB, lo que indica un uso activo de la comunidad de inferencia local. El modelo admite entrada de imagenes mediante un proyector de vision BF16 separado de 3,38 GB que se carga con la opcion `--mmproj` de llama.cpp.

Al tratarse de una cuantizacion del modelo base, las capacidades de razonamiento, generacion de codigo y comprension multimodal son las heredadas del modelo original, potencialmente degradadas segun el nivel de cuantizacion elegido. El modelo base esta marcado como "Preview", por lo que su licencia, estabilidad y soporte puede cambiar en versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7.000.000.000 (segun la denominacion A7B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix: IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (texto); el modelo base en safetensors; proyector de vision GGUF BF16 |
| Tamaño de los builds GGUF | 23,91 GB (IQ1_S) a 59,05 GB (Q4_K_M) |
| Tamaño del proyector de vision | 3,38 GB (mmproj BF16) |
| Pipeline | image-text-to-text |
| Creador del repositorio GGUF | AtomicChat |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Tamaño del repositorio Hub | 281,6 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95.192.439.439 parametros con aproximadamente 7B activos por token (denominacion A7B), lo que permite un coste de calculo por token comparable al de un modelo denso de ~7B aunque mantenga la capacidad representacional de un modelo de 95B. La arquitectura es transformer y soporta modalidad de imagen y texto, tal como refleja su etiqueta de pipeline image-text-to-text y la existencia de un proyector de vision dedicado. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o RLVR.

Las cuantizaciones GGUF ofrecidas por AtomicChat se generan con tecnicas de importancia de pesos (imatrix), orientadas a preservar la calidad de los expertos mas sensibles en niveles de baja precision. Los niveles disponibles cubren desde IQ1_S (23,91 GB) y las variantes IQ2 (28,79-34,71 GB) hasta Q3_K_M (47,57 GB), MXFP4_MOE (53,38 GB) y Q4_K_M (59,05 GB). Las variantes IQ2_XXS y IQ2_M han sido verificadas con entrada de imagenes junto al proyector BF16, segun la informacion del autor. No se describe en la model card ninguna innovacion adicional como decodificacion especulativa o attention lineal; la mencion a "Nano" y "Preview" sugiere una linea de modelos pequenos en su clase pero con foco en multimodalidad.

## Capacidades

- Generacion de texto conversacional, con soporte de multiples turnos (tag "conversational").
- Razonamiento y respuesta a instrucciones, coherente con la categoria A7B activos.
- Comprension de imagenes y texto: pipeline image-text-to-text, con entrada de imagen mediante proyector BF16 y texto mediante los pesos cuantizados.
- Generacion de codigo y tareas tecnicas: capacidad esperable del modelo base Mistral, aunque no hay benchmark publicado en la informacion disponible.
- Etiquetas think para razonamiento por etapas, segun la guia de configuracion de razonamiento mencionada por el autor.
- Despliegue local en llama.cpp y aplicaciones compatibles con GGUF, como Atomic Chat.
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling y agentes multi-paso: no disponible en la informacion.
- Multilingue: no disponible (no se especifican idiomas).

## Casos de uso

- Asistencia multimodal en local: un desarrollador puede cargar IQ2_XXS con el proyector BF16 y procesar capturas de pantalla, diagramas tecnicos o imagenes de documentos sin enviar datos fuera de su maquina, cumpliendo requisitos de privacidad y evitando costes de API.
- Bots conversacionales autoalojados: la etiqueta "conversational" y el soporte GGUF permiten integrar el modelo en aplicaciones de chat mediante llama.cpp o Atomic Chat, gestionando conversaciones con contexto del usuario en entornos sin conexion.
- Investigacion sobre cuantizacion MoE: los siete builds (de IQ1_S a Q4_K_M) sirven para evaluar la degradacion de calidad de un MoE de 95B con activos de 7B a distintos niveles de bits, midiendo perplejidad o precision en tareas de vision y texto.
- Despliegue en estaciones de trabajo con GPU de 24-48 GB: las variantes Q3_K_M (47,57 GB) y MXFP4_MOE (53,38 GB) permiten ejecutar un modelo de 95B en una estacion con dos GPU de 24 GB o una GPU profesional de 48 GB, algo inviable en BF16.
- Prototipado de productos on-device: para aplicaciones macOS con Apple Silicon, el autor publica una guia de configuracion; los builds IQ2 y Q3 pueden ejecutarse en memoria unificada de 48-64 GB, lo que facilita demos y POC sin infraestructura cloud.
- Analisis de imagen en pipelines de documentacion: digitalizacion y resumen de capturas o diagramas en flujos internos, usando el proyector BF16 y un modelo cuantizado para reducir huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de KV cache ni activaciones):
  - IQ1_S: 23,91 GB.
  - IQ2_XXS: 28,95 GB; IQ2_S: 28,79 GB; IQ2_M: 34,71 GB.
  - Q3_K_M: 47,57 GB.
  - MXFP4_MOE: 53,38 GB (en dos shards).
  - Q4_K_M: 59,05 GB (en dos shards).
  - Proyector de vision: +3,38 GB (BF16) cuando se procesan imagenes.
- GPU recomendadas: la informacion disponible no lista GPU especificas; por tamaño, los builds pequeños (IQ1_S, IQ2) encajan en una GPU de 32-48 GB (A100 40/80, L40S, RTX A6000) o en dos GPU consumer de 24 GB; los builds Q3_K_M y superiores requieren una GPU de 48 GB o configuraciones de dos GPU.
- Cabe en consumer GPU: parcialmente. En una RTX 4090 (24 GB) no cabe ningun build completo en VRAM; es necesario repartir con offload a RAM/CPU o usar un equipo con dos GPU de 24 GB (48 GB) para IQ2. Para imagen, hay que sumar el proyector.
- Opciones de despliegue: llama.cpp (soporte principal, incluida la opcion `--mmproj` para imagenes), aplicacion Atomic Chat para ejecucion en un solo archivo, y utilidades GGUF compatibles con llama.cpp. vLLM, TGI y Ollama no aparecen en la informacion disponible para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | 95,19 B totales, ~7 B activos | no disponible | si (texto + imagen) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (siete builds) |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,19 B totales, ~7 B activos | no disponible | si (texto + imagen) | mistral-5-ecosystem-open-weight-license | safetensors en Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 95,19 B totales, ~7 B activos | no disponible | si | mismas que el base | otros repositorios de cuantizacion GGUF |
| Alternativas comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de benchmarks comparativos con modelos de la misma clase, por lo que la comparativa se limita al modelo base y a las propias variantes cuantizadas.

## Limitaciones y advertencias

- Modelo en estado "Preview": el comportamiento, la licencia y las especificaciones pueden cambiar en versiones posteriores.
- Cuantizacion agresiva en los builds IQ1_S e IQ2: la precision puede degradarse de forma notable respecto al modelo base en BF16, especialmente en tareas de razonamiento y vision.
- Licencia "mistral-5-ecosystem-open-weight-license": es una licencia "other" propia de Mistral; hay que revisar el archivo LICENSE.md para confirmar condiciones de uso comercial, redistribucion y atribucion antes de llevarlo a produccion.
- Idiomas soportados no disponibles: no se garantiza calidad multilingue; para aplicaciones en castellano conviene validar con pruebas propias.
- Longitud de contexto no disponible: no se puede planificar el uso en escenarios de contexto largo sin consultar la model card del base.
- Riesgo de alucinacion: inherente a modelos de lenguaje generativos; en tareas de imagen puede producir descripciones plausibles pero incorrectas.
- Para uso con imagenes es obligatorio descargar el proyector BF16 (3,38 GB) y cargarlo con `--mmproj`; el modelo de solo texto no basta.
- Consumo de memoria elevado incluso en cuantizacion: el build mas pequeno (IQ1_S) ocupa 23,91 GB, por lo que no es un modelo apto para portatiles sin memoria unificada amplia o GPU con suficiente VRAM.
- Metadatos con nombre de licencia "mistral-5-ecosystem-open-weight-license" y etiqueta base "Mistral 5 Nano" en la model card: verificar la coherencia entre denominaciones (Mistral 5 Nano, NemoChonk) antes de citar el modelo en documentacion tecnica.
- Tags de imagen: la cuantizacion probada por el autor con imagenes es limitada a IQ2_XXS e IQ2_M junto al proyector BF16; no consta validacion publicada para el resto de builds.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyector de vision BF16: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Aplicacion Atomic Chat: https://atomic.chat/
- Guia local de Mistral 5 Nano: https://atomic.chat/blog/guides/how-to-run-mistral-5-nano-locally
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de Atomic Chat en X: https://x.com/atomic_chat_hq

No se han encontrado papers, demos ni otros repositorios adicionales en la informacion disponible.
