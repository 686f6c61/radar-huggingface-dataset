# komeijishiki/Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw-H8-V8-NG8

## Resumen

Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw-H8-V8-NG8 es una cuantizacion EXL3 del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario komeijishiki. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales (texto e imagen) al que se le ha aplicado un proceso de abliteration para eliminar la direccion de rechazo ortogonal, seguido de una cuantizacion de alta precision con ExLlamaV3 bajo una receta personalizada.

El modelo base declara 35B parametros en su nomenclatura, aunque el recuento real de safetensors del repositorio cuantizado es de 10.516.133.504 parametros (10,5B), lo que sugiere que la nomenclatura "35B" hace referencia al total del modelo original y que la parte cuantizada corresponde a un subconjunto o que el conteo refleja los pesos efectivamente almacenados. Incorpora un modulo N-gram de 20B (N20B) y un modulo MTP (multi-token prediction), y mantiene las capacidades de vision del modelo original.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: cuantizacion EXL3 con calibracion por expertos (MoE Affinity-Weighted Hessians), abliteration para uso sin restricciones de rechazo, y preservacion de la torre de vision en 8 bits. Esta pensado para despliegue en ExLlamaV3 con GPUs de gama alta, no para uso en produccion convencional con garantias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con modulos GDN / QSA / Indexer, N-gram y MTP |
| Parametros totales | 10.516.133.504 (segun safetensors del repo cuantizado); el nombre indica 35B MoE + 20B N-gram |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: texto 4.22 bpw, head 8 bit, vision 8 bit, MTP 6 bit, N-gram 8 bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con atencion hibrida que combina capas GDN (gated delta network), QSA (query-sparse attention) e Indexer, segun la nomenclatura de la model card. Incluye expertos compartidos y expertos enrutados, un modulo de prediccion multi-token (MTP) y un modulo N-gram de 20B que actua como memoria o predictor auxiliar. La torre de vision permite el procesamiento image-text-to-text.

El proceso aplicado por komeijishiki parte del checkpoint BF16 oficial y realiza primero una abliteration de direccion de rechazo ortogonal, y despues una cuantizacion EXL3 con datos de self-calibration y Hessianos ponderados por afinidad de expertos (`-mae 0.01`) calibrados de forma independiente por experto. El backbone del decodificador de texto promedia 4.22 bpw (excluyendo `lm_head`), mientras que las capas de atencion (GDN / QSA / Indexer), los expertos compartidos, los embeddings de tokens, `lm_head` y el encoder de vision se elevan a 8 bits. Los expertos enrutados en las capas 0 y 3 reciben tratamiento de frontera. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en 8 bits.
- Razonamiento de multiples pasos y modo de pensamiento (etiquetas think), heredado del modelo base.
- Generacion de codigo y matematicas (capacidades del Qwen4 base, no verificadas en esta cuantizacion).
- Soporte de tool calling / function calling segun el modelo base (no confirmado explicitamente en la model card).
- Comportamiento sin rechazo (uncensored/abliterated) ante peticiones que el modelo original declinaria.
- Prediccion multi-token (MTP) para decodificacion especulativa interna.
- Modulo N-gram de 20B para mejorar la coherencia en contexto largo (mecanismo no detallado).

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparando respuestas con el Qwen4-35B-A3B original.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por sus politicas de contenido, en un entorno controlado.
- Procesamiento de documentos con imagenes: al conservar la torre de vision en 8 bits, puede extraer texto y describir graficos, diagramas o capturas en flujos de digitalizacion.
- Evaluacion de cuantizacion EXL3: sirve como referencia para medir la perdida de calidad de la receta SC + MoE Affinity-Weighted Hessians frente al BF16 original en tareas de texto y vision.
- Despliegue local en ExLlamaV3 sobre GPU unica de gama alta: el peso de 41,9 GB permite cargar el modelo en una GPU con 48 GB o en configuraciones multi-GPU, con latencia baja gracias a los 3B parametros activos.
- Asistente conversacional bilingue en/zh para entornos internos donde no se requieran filtros de seguridad corporativos.
- Experimentacion con modulos MTP y N-gram: permite estudiar el impacto de la decodificacion especulativa y del predictor N-gram en el throughput real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 41,9 GB, por lo que la inferencia requiere al menos 48 GB de VRAM para cargar los pesos completos en EXL3.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB) mediante ExLlamaV3.
- No cabe en una GPU consumer de 24 GB en su configuracion actual; seria necesario un reempaquetado a menor bpw.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del repo); no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI al ser un formato EXL3.
- Latencia y throughput: no disponibles. Con 3B parametros activos se espera un throughput alto en H100, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-N20B-A3B-Uncensored-EXL3 (este) | 10,5B en safetensors (35B MoE + 20B N-gram nominal) | no disponible | apache-2.0 | EXL3 safetensors | Abliterated, vision 8 bit, MTP 6 bit |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | apache-2.0 | safetensors BF16 | Modelo original con alineacion estandar |
| Otras cuantizaciones EXL3 del mismo base | variable | no disponible | apache-2.0 | EXL3 | Sin abliteration, receta de cuantizacion estandar |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede producir contenido ofensivo, ilegal o peligroso; no es apta para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion; la perdida de precision a 4.22 bpw puede incrementarlo en tareas de razonamiento largo.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado.
- La cuantizacion EXL3 limita el despliegue a ExLlamaV3; no es portable a otros motores sin conversion.
- El recuento real de parametros (10,5B) difiere de la nomenclatura (35B), lo que puede inducir a error sobre el tamano efectivo y los requisitos de memoria.
- La licencia apache-2.0 permite uso comercial, pero el uso de un modelo abliterated puede contravenir politicas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- No hay datos publicados de benchmarks ni de contexto maximo, por lo que no se puede garantizar su comportamiento en ventanas largas.
- El repositorio tiene 0 descargas y 3 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Uncensored-EXL3-SC-4.22bpw-H8-V8-NG8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
