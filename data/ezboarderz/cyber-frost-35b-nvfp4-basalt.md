# ezboarderz/Cyber-Frost-35B-NVFP4-Basalt

## Resumen

Cyber-Frost-35B-NVFP4-Basalt es un empaquetado cuantizado en un unico fichero del modelo Blackfrost-AI/Cyber-Frost-35B, publicado por el usuario ezboarderz. Se trata de una compilacion para el motor de inferencia Basalt que combina expertos enrutados en NVFP4, proyecciones densas en int8 por filas, cabeza de salida en int8, hiperconexiones en FP8 (E4M3) y la tabla n-gram (PLE) en Q8_0, ademas de incluir el torre de vision y dos drafters especulativos (la capa MTP propia del modelo y el DFlash 2 de Blackfrost). El resultado es un unico fichero de 44,62 GB que prioriza velocidad de prompt y compacidad frente a la maxima fidelidad de cuantizacion.

El modelo base es un Qwen4 de 35B de parametros (segun las etiquetas del autor) con arquitectura Mixture of Experts, del que se derivan 30,2B de parametros en expertos enrutados. La cuantizacion se realizo directamente desde la release BF16 (113,65 GB en 33 shards de safetensors), sin pasar por un intermedio GGUF, redondeando los expertos de BF16 a NVFP4 de forma no calibrada.

La relevancia de este pack reside en que permite ejecutar un modelo de 35B con tecnicas de decodificacion especulativa y streaming de expertos en GPUs tan pequenas como 12 GB de VRAM, a cambio de una mayor divergencia (KLD) respecto a la referencia BF16 que la release NVFP4 oficial. Esta restringido exclusivamente al motor Basalt v0.7.2 o superior, por lo que no es utilizable en vLLM, SGLang, llama.cpp ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con hiperconexiones, capa MTP y torre de vision |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 30,2B en expertos enrutados (40 capas x 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), int8 por filas (proyecciones densas y cabeza), FP8 E4M3 (hiperconexiones), Q8_0 (tabla n-gram, embedding, drafters), Q2_0 (expertos del drafter MTP), BF16/F32 (routers, convoluciones, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`), no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Cyber-Frost-35B emplea una arquitectura transformer de tipo Mixture of Experts con 40 capas y 256 expertos enrutados por capa, ademas de proyecciones compartidas, mecanismos de atencion con GDN (gated delta network) y QSA, hiperconexiones y una torre de vision para entrada multimodal. Incluye una capa MTP (multi-token prediction) propia y admite el drafter especulativo DFlash 2 de Blackfrost. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La innovacion tecnica de este pack es el proceso de cuantizacion: los expertos enrutados se redondearon de BF16 a NVFP4 sin calibracion, usando por cada grupo de 16 valores la escala UE4M3 de minimo error cuadratico entre 25 candidatas (de la mitad a cuatro veces `amax/6`), codigos E2M1 al vecino mas cercano y escala de matriz en `amax/(6*448)`, sin GPTQ ni realimentacion de error. Las proyecciones densas de atencion, GDN, QSA y expertos compartidos se almacenan como filas int8 con una escala FP32 por fila, la cabeza de salida igual, las hiperconexiones en E4M3 con escala BF16 por fila y la tabla n-gram en Q8_0. El pack integra ademas decodificacion especulativa mediante dos drafters (MTP y DFlash 2) y permite tiering y streaming de expertos MoE.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base Qwen4 de 35B.
- Procesamiento de vision gracias a la torre de vision incluida (`vision/mmproj`, 902 MB).
- Decodificacion especulativa con dos drafters: la capa MTP del propio modelo y el DFlash 2 de Blackfrost, orientada a reducir latencia en generacion.
- Streaming y tiering de expertos MoE, que permite ejecutar el modelo con menos VRAM que el peso total del fichero.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo con VRAM limitada: gracias al tiering y streaming de expertos, el pack puede ejecutarse en tarjetas de hasta 12 GB, almacenando en disco o RAM los expertos no activos y cargandolos bajo demanda.
- Inferencia de baja latencia en local: la combinacion de decodificacion especulativa con los drafters MTP y DFlash 2 reduce el coste por token en generacion autoregresiva, adecuada para asistentes interactivos en estacion de trabajo.
- Procesamiento de documentos con imagenes: la torre de vision integrada permite tareas de descripcion de imagenes o extraccion de informacion de capturas y PDFs escaneados dentro del mismo fichero.
- Investigacion sobre cuantizacion: el pack documenta de forma exhaustiva el proceso de redondeo NVFP4 no calibrado, las formas por tensor y los tamanos en bytes, lo que lo convierte en material de referencia para estudiar el impacto de la cuantizacion mixta en MoE.
- Evaluacion de decodificacion especulativa: al incluir dos drafters distintos en un mismo fichero, permite comparar el rendimiento de MTP frente a DFlash 2 sobre el mismo modelo base en el motor Basalt.
- Entornos Windows x64 y Linux de proposito unico: el pack esta probado en ambas plataformas con el motor Basalt, lo que facilita su uso en laboratorios con estaciones Windows sin necesidad de infraestructura Linux dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de calidad mediante KLD con la suite `basalt-bench --qua`, pero el texto proporcionado se interrumpe antes de mostrar los valores numericos. La unica comparacion cualitativa disponible indica que este pack tiene un KLD mayor que la release NVFP4 oficial de Blackfrost-AI, que a su vez tiene el KLD mas bajo de las tres variantes, mientras que la referencia BF16 tiene KLD cero por definicion.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo ocupa 44,62 GB; con tiering y streaming de expertos puede ejecutarse en GPUs de hasta 12 GB de VRAM.
- GPU recomendadas: no disponibles de forma explicita; el streaming de expertos habilita tarjetas de 12 GB en adelante. Para cargar el modelo completo en memoria se requiere una GPU con al menos 48 GB (A100 80GB, H100, RTX 6000 Ada, etc.).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas mediante streaming de expertos; en tarjetas de 24 GB (RTX 4090, RTX 3090) con mayor comodidad.
- Opciones de despliegue: exclusivamente el motor Basalt v0.7.2 o superior (commit probado `c696074aa1`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card indica que el pack ofrece una ruta de prompt mas rapida gracias a las filas densas int8 con tensor cores y a las hiperconexiones FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | KLD relativo | Runtime | Licencia |
|---|---|---|---|---|---|---|
| Cyber-Frost-35B (BF16) | 35B | safetensors (33 shards, 113,65 GB) | BF16 | 0 (referencia) | Cualquier runtime | Apache 2.0 |
| Cyber-Frost-35B-NVFP4 (oficial) | 35B | checkpoint NVFP4 | NVFP4 solo en expertos; resto BF16 | El mas bajo de las tres variantes | vLLM / SGLang / transformers | Apache 2.0 |
| Cyber-Frost-35B-NVFP4-Basalt (este pack) | 35B | Basalt (44,62 GB) | NVFP4 + int8 + FP8 + Q8_0 | Mayor que el NVFP4 oficial | Solo Basalt >= 0.7.2 | Apache 2.0 |

## Limitaciones y advertencias

- Dependencia exclusiva del motor Basalt v0.7.2 o superior: no funciona en vLLM, SGLang, llama.cpp, Ollama ni transformers, lo que limita enormemente su portabilidad.
- Mayor KLD que la release NVFP4 oficial: la cuantizacion adicional de proyecciones densas, cabeza, hiperconexiones y tabla n-gram introduce mas divergencia respecto a la referencia BF16. Para maxima fidelidad debe usarse el checkpoint NVFP4 oficial.
- Cuantizacion de expertos no calibrada: el redondeo NVFP4 se realizo sin datos de calibracion ni GPTQ, lo que puede degradar la calidad en dominios alejados de la distribucion de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos de este tamano.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los drafters adjuntos (DFlash 2 de Blackfrost) antes de explotacion comercial.
- El fichero incluye un SHA-256 publicado (`2b136194fe05a9e638e45aea3b9c6dcaedd78e12a4737032119577fffd49ab43`) que debe verificarse tras la descarga.
- Rendimiento real dependiente del streaming de expertos: en GPUs pequenas, el throughput estara limitado por el ancho de banda de memoria y el almacenamiento donde residan los expertos no activos.

## Enlaces

- Hugging Face del pack: https://huggingface.co/ezboarderz/Cyber-Frost-35B-NVFP4-Basalt
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Release NVFP4 oficial: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
