# mbrown-uno/Qwen4-35B-A3B-MLX-4bit-mtp

## Resumen

Qwen4-35B-A3B-MLX-4bit-mtp es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B del equipo Qwen, empaquetada por el usuario mbrown-uno para su ejecucion en Apple Silicon a traves del runtime omlx. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos por token, segun la nomenclatura A3B, y admite entrada de texto e imagen con una ventana de contexto de hasta un millon de tokens. Los pesos cuantizados proceden del build de Unsloth y se complementan con una cabeza nativa de prediccion multi-token (MTP) tomada de un build de mlx-community, lo que habilita decodificacion especulativa Lightning MTP en omlx.

La relevancia de esta ficha radica en que demuestra el estado del arte de la inferencia local en hardware de consumo de Apple: un modelo MoE de gran tamano con vision y contexto de 1M tokens que cabe en memoria unificada de 128 GB y alcanza entre 126 y 159 tokens por segundo con MTP activado. El repositorio incluye ajustes de configuracion especificos (entradas de cuantizacion `block_inject_weight` y conversion de normas RMS del cabezal MTP al convenio de mlx-lm) para que omlx 0.8.5 o superior pueda cargarlo correctamente.

El modelo pesa 35,4 GB en disco y, con la tabla n-gram de 12,8 GB volcada a SSD mediante mmap, carga unos 22,5 GB de pesos en memoria mas la cache KV. La licencia es Apache-2.0, heredada de las tres fuentes (Qwen, Unsloth y mlx-community), lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 55.964.571.376 (segun safetensors); nominal 35B-A3B |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4-bit g64 (grupo de 64), 8-bit en embeddings, atencion y hyper-connections; cabezal MTP: 8-bit atencion y experto compartido, 4-bit expertos enrutados, RMSNorm en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas ficheros Python de tokenizer y procesamiento |
| Tamano en disco | 35,4 GB |
| Memoria en carga | 22,5 GB de pesos (tabla n-gram en SSD) |
| Runtime requerido | omlx >= 0.8.5 |
| Cabeza MTP | mtp-weights.safetensors, 76 tensores, 486 MB |
| Tabla n-gram | 12,8 GB, lectura por mmap desde SSD |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con hyper-connections y una torre de vision integrada, disenado para entrada image-text-to-text. La variante aqui descrita no reentrena nada: parte de los shards cuantizados de Unsloth (receta 4-bit g64 con capas sensibles en 8-bit) y les anade la cabeza MTP procedente del build oQ4e de mlx-community, copiada tensor a tensor y con las normas RMS convertidas al convenio `1 + weight` que espera mlx-lm. El proceso de construccion se realizo con la herramienta interna `graft_mtp_head` de Unosquare.

La innovacion principal es la decodificacion especulativa nativa mediante la cabeza MTP, que redacta varios tokens por paso y los valida contra la distribucion del modelo principal. Segun el autor, la cabeza acepta entre el 65 % y el 84 % de los tokens redactados, y con decodificacion greedy el texto de salida es identico con MTP activado o desactivado. Ademas, la tabla n-gram de 12,8 GB puede mantenerse en SSD y leerse por mmap (`qwen4_ple_ssd_offload`), lo que reduce la huella en RAM a cambio de latencia de disco. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto mediante la torre de vision integrada.
- Decodificacion especulativa Lightning MTP con aceptacion del 65-84 % de tokens redactados.
- Generacion de codigo: el autor reporta pruebas con prompts de funciones Python.
- Procesamiento de documentos largos y resumenes de logs.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo genera funciones Python y otros lenguajes a 159 tokens por segundo con MTP activado en un M5 Max, suficiente para autocompletado interactivo y refactorizacion sin enviar codigo a la nube.
- Analisis de documentos extensos: con 1M tokens de contexto, puede ingerir manuales tecnicos, contratos o bases de codigo completas en una sola pasada y responder preguntas sobre ellos sin fragmentacion.
- Resumen de logs y diagnostico de incidentes: el autor incluye un caso de prueba especifico de resumen de logs; el modelo puede procesar salidas extensas de sistemas y extraer causas raiz en entornos donde los datos no pueden salir del portatil.
- Procesamiento de capturas y diagramas: al aceptar entrada de imagen, sirve para extraer texto de capturas de pantalla, interpretar diagramas de arquitectura o describir interfaces en flujos de documentacion tecnica.
- Prototipado de agentes conversacionales: la ventana de 1M tokens permite mantener historiales largos de conversacion con contexto de herramientas y documentos adjuntos, util para demos y validacion de producto antes de desplegar en servidor.
- Investigacion en decodificacion especulativa: el repositorio publica metricas de divergencia KL y tasas de aceptacion MTP, lo que lo convierte en una referencia practica para estudiar el impacto de MTP en calidad y velocidad sobre hardware Apple.
- Inferencia privada en entornos regulados: al ejecutarse integramente en un equipo local con licencia Apache-2.0, encaja en flujos donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Calidad frente a BF16 (divergencia KL de la distribucion next-token sobre 65.472 posiciones de WikiText-2 raw, 64 ventanas de 1.024 tokens; perplejidad BF16 de referencia 8,109):

| Build | KLD media | Mediana | p90 | p99 | Acuerdo top-1 | Perplejidad vs BF16 |
|---|---|---|---|---|---|---|
| Este repo (pesos Unsloth) | 0,0553 | 0,0189 | 0,118 | 0,607 | 90,53 % | +0,21 % |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 0,0655 | 0,0236 | 0,138 | 0,731 | 89,88 % | +0,31 % |

Velocidad en M5 Max de 128 GB con omlx 0.8.5, decodificacion greedy, mediana de 3 ejecuciones tras warm-up, 245-400 tokens generados:

| Prompt | Este repo, MTP off | Este repo, MTP on | oQ4e, MTP off | oQ4e, MTP on |
|---|---|---|---|---|
| Codigo (funcion Python) | 110,4 tok/s | 159,4 tok/s | 109,6 tok/s | 143,4 tok/s |
| Prosa (~250 palabras) | 109,5 tok/s | 126,9 tok/s | 109,2 tok/s | 126,8 tok/s |
| Resumen de logs | 107,7 tok/s | 130,4 tok/s | 105,2 tok/s | 121,9 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 22,5 GB de pesos cargados en RAM mas cache KV, con la tabla n-gram de 12,8 GB en SSD. Sin volcado a SSD, la tabla ocupa RAM adicional.
- Disco: 35,4 GB de pesos; se recomienda SSD interno por la lectura mmap de la tabla n-gram.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor valida en un M5 Max de 128 GB; no se especifican minimos oficiales, pero 64 GB de memoria unificada parece el umbral practico para pesos mas cache KV de contexto largo.
- GPU NVIDIA: no soportado de forma nativa, ya que el formato es MLX y el runtime es omlx (especifico de Apple Silicon).
- Despliegue: exclusivamente mediante omlx >= 0.8.5 con `trust_remote_code: true`, `mtp_enabled: true` y `qwen4_ple_ssd_offload: true`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Throughput: 126-159 tokens por segundo con MTP activado en M5 Max de 128 GB, segun los prompts de prueba del autor.
- Latencia: no se publican tiempos hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B MLX 4-bit MTP) | 35B-A3B (56B en safetensors) | 1M | 4-bit g64 + 8-bit selectivo | Apache-2.0 | Apple Silicon (omlx) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B-A3B | 1M | oQ4e | Apache-2.0 | Apple Silicon (omlx) |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B-A3B | 1M | 4-bit g64 + 8-bit selectivo | Apache-2.0 | Apple Silicon (mlx-lm/omlx) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | BF16 | Apache-2.0 | GPU NVIDIA / Apple Silicon |

Frente al build oQ4e, este repositorio obtiene menor divergencia KL (0,0553 frente a 0,0655) y mayor velocidad con MTP (159,4 frente a 143,4 tok/s en codigo). Frente al build de Unsloth sin MTP, anade la cabeza de decodificacion especulativa y los ajustes de configuracion para omlx 0.8.5, con un incremento de velocidad de hasta el 44 % en generacion de codigo.

## Limitaciones y advertencias

- Requiere omlx 0.8.5 o superior y `trust_remote_code: true`; no funciona en otros runtimes sin conversion adicional.
- El modelo solo se ejecuta en Apple Silicon; no hay soporte para CUDA ni ROCm en este formato.
- La tabla n-gram en SSD introduce dependencia de la latencia de disco; el autor recomienda SSD interno y advierte de que un SSD externo degrada el rendimiento.
- La cabeza MTP, aunque acelera la decodificacion, no mejora la calidad: con greedy el texto es identico, y su tasa de aceptacion (65-84 %) implica que parte del trabajo especulativo se descarta.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- El repositorio tiene 0 likes y 154 descargas, por lo que la validacion comunitaria es practicamente nula; conviene verificar los pesos antes de usos en produccion.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de tres fuentes conviene revisar las condiciones de cada una por si alguna anade restricciones no reflejadas en la model card.
- El rendimiento medido corresponde a un unico equipo (M5 Max, 128 GB); en configuraciones inferiores el throughput y la viabilidad de contexto largo pueden variar sustancialmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mbrown-uno/Qwen4-35B-A3B-MLX-4bit-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos 4-bit de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Build oQ4e con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime omlx: https://github.com/jundot/omlx
