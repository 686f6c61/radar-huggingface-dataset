# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF es una cuantizacion a 4 bits de la familia Ornith, generada por el usuario kingjones777 a partir del modelo base ornith-ai/Ornith-1.5-35B-A3B. Se trata de un modelo multimodal (entrada de imagen y texto, salida de texto) con arquitectura MoE y un total de 35.505.251.456 parametros en sus pesos completos, adaptado especificamente al ecosistema AMD mediante tipos de tensor ROCmFP4 y ROCmFPX.

Su relevancia inmediata radica en que ofrece el modelo completo en 18,93 GiB (20,32 GB segun el autor, 4,58 bits por peso de media), aproximadamente el 55 % del tamano de la variante de 8 bits, con velocidades medidas de 1790,3 tok/s de procesamiento de prompt y 70,1 tok/s de generacion sobre un Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada. Incluye tambien una cabecera de borrador integrada para decodificacion especulativa (MTP) y un proyector multimodal BF16 separado.

La contrapartida es una dependencia estricta de un fork de llama.cpp con soporte ROCmFPX (Super Roc / ROCmFPX): los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio, lo que restringe su uso a hardware AMD y a ese runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes y cabecera de borrador MTP integrada (detalles de configuracion del modelo base no disponibles) |
| Parametros totales | 35.505.251.456 (~35,5 B, segun metadatos del Hub) |
| Parametros activos | no disponible (el autor indica nomenclatura A3B, sin cifra confirmada en la informacion proporcionada) |
| Longitud de contexto | 131.072 tokens (contexto cargado y verificado en la medicion) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102), 4,58 BPW promedio; ROCmFP4 4,5 BPW para expertos, atencion, capas recurrentes, expertos compartidos y cabecera de borrador; Q6_K 6,56 BPW para embedding de entrada y head de salida; FP32 para routers; Q8_0 para la cabecera de borrador; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiproposito para llama.cpp/ggml); fichero adicional mmproj BF16 de 0,9 GB para vision |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B presenta una arquitectura Mixture-of-Experts con capas recurrentes y una cabecera de borrador integrada orientada a decodificacion especulativa (multi-token prediction). La cuantizacion se realizo directamente desde el GGUF BF16 publicado por el autor original, evitando una reconversion desde safetensors, y se cuantizaron de forma diferenciada las distintas partes del modelo: los tensores de expertos y atencion en ROCmFP4, las capas recurrentes y los routers en FP32, y el embedding de entrada y el head de salida protegidos en Q6_K. Esta "proteccion de cabecera" se verifico leyendo de nuevo las cabeceras del fichero tras la cuantizacion, dado que `tie_word_embeddings` es falso y `output.weight` es un tensor independiente.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, procesos de RLHF o DPO ni otras innovaciones del modelo base en la informacion proporcionada. Las innovaciones documentadas en esta ficha corresponden a la cuantizacion y al runtime: tipos de tensor FP4/FP8 nativos de AMD (ROCmFP4, con dos escalas por cada 32 pesos) que no existen en llama.cpp mainline, y una cabecera de borrador MTP que permite decodificacion especulativa, aunque las mediciones publicadas muestran una ligera penalizacion con MTP activado (55,84 tok/s frente a 60,34 tok/s, 0,93x).

## Capacidades

- Generacion de texto conversacional en espanol y otros idiomas (idiomas exactos no disponibles).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con proyector BF16 independiente; prueba de vision marcada como "pass" en las mediciones del autor.
- Modo de razonamiento (thinking) conmutable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling: en las mediciones del autor se obtuvieron 7/8 aciertos en llamadas requeridas y 7/8 en automaticas.
- Decodificacion especulativa mediante cabecera de borrador MTP integrada.
- Contexto largo de hasta 131.072 tokens, con cache de prompt verificada (6.962 de 6.986 tokens en el segundo turno).
- Capacidad de generar codigo, con un rendimiento medido de 70,2 tok/s en prompts de codigo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso desde Lemonade mediante configuracion de llama.cpp.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: despliegue del modelo completo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, ocupando menos de 20 GB y dejando margen para otros procesos, gracias al formato ROCmFP4 de 4,58 BPW.
- Asistentes de codigo locales: la generacion de codigo a 70,2 tok/s y el soporte de tool calling lo hacen adecuado para asistentes de programacion en IDE sobre hardware AMD de consumo, sin necesidad de GPU NVIDIA.
- Analisis de imagenes y documentos: la entrada image-text-to-text con proyector BF16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o interpretacion de diagramas dentro de flujos de trabajo locales con contexto largo.
- Agentes multi-paso: la combinacion de tool calling medido (7/8 en ambos modos) y 131.072 tokens de contexto facilita cadenas de razonamiento extensas con multiples llamadas a herramientas y memoria de conversacion amplia.
- Atencion al cliente y conversaciones multi-turno: la cache de prompt verificada (6.962/6.986 tokens en el segundo turno) reduce el coste de reprocesado en conversaciones largas, lo que permite gestionar historiales extensos con latencia estable.
- Procesamiento por lotes de prompts largos: con 1790,3 tok/s de procesamiento de prompt a p1k y 1863,5 tok/s a p8k, el modelo es apto para indexar, resumir o clasificar documentos extensos en lote.
- Integracion en pipelines de desarrollo: el soporte de endpoints y la integracion con Lemonade permiten levantar un servidor compatible con API y conectar herramientas internas al modelo con `superroc serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos publicados por el autor son de velocidad y pruebas funcionales sobre Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.0, una peticion concurrente, medidos el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 1790,3 |
| Prompt tok/s (p8k) | 1863,5 |
| Generacion tok/s (p1k) | 70,1 |
| Generacion tok/s (p8k) | 64,15 |
| Generacion de codigo | 70,2 tok/s (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheado / total) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |
| Decodificacion base / con MTP | 60,34 tok/s / 55,84 tok/s (0,93x) |

## Requisitos de hardware

- Memoria: el fichero principal ocupa 18,93 GiB (20,32 GB, 4,58 BPW) y el proyector multimodal BF16 anade 0,9 GB; con contexto de 131.072 tokens se necesita margen adicional para la cache KV. En configuracion de 128 GB de memoria unificada (Strix Halo) se ha verificado el funcionamiento con 131.072 tokens de contexto.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, el objetivo declarado. Como vista previa, el autor cita compatibilidad con RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esos chips.
- GPU de consumo: no hay datos de consumo para tarjetas discretas AMD ni soporte NVIDIA documentado; el modelo requiere un runtime con ROCmFPX activo.
- Opciones de despliegue: Super Roc (`superroc serve`) y Lemonade con `llamacpp.rocm_bin=/opt/superroc/lemonade`. No funciona en llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: 70,1 tok/s de generacion a p1k y 64,15 tok/s a p8k; 1790,3-1863,5 tok/s de procesamiento de prompt; carga en 21 s.
- Con memoria insuficiente: el autor indica que algunas capas pueden residir en memoria de sistema a menor velocidad.

## Comparativa con modelos similares

| Modelo | Formato / precision | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Q4_0_ROCMFP4_COHERENT) | GGUF, 4,58 BPW | 18,93 GiB (+0,9 GB mmproj) | 131.072 | Apache 2.0 | Requiere llama.cpp con ROCmFPX (Super Roc) |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (ftype 106) | GGUF, ROCmFP4 | no disponible | no disponible | no disponible | Requiere ROCmFPX; segun el autor, con embedding Q5_K y head en 4 bits |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF | GGUF | no disponible (variante 8 bits citada: 34,20 GiB) | no disponible | Apache 2.0 (base) | llama.cpp estandar |
| ornith-ai/Ornith-1.5-35B-A3B (original) | Safetensors/BF16 | ~35,5 B parametros | no disponible | Apache 2.0 | Hub de Hugging Face |

## Limitaciones y advertencias

- Dependencia de runtime no estandar: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en llama.cpp mainline; los ficheros fallan al cargar en llama.cpp estandar, Ollama y LM Studio.
- Restriccion de plataforma: pensado para AMD; las pruebas de RDNA 3, RDNA 3.5 y RDNA 4 son de vista previa y sin velocidades publicadas.
- La decodificacion especulativa con MTP empeora ligeramente el rendimiento medido (0,93x frente a decodificacion base), por lo que debe activarse solo cuando compense.
- El autor advierte que la etiqueta de Hugging Face puede mostrar otro valor de bits por peso porque la plataforma no reconoce los tipos de tensor ROCmFP4; la tabla de precision debe leerse del fichero.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad en la informacion disponible; la cuantizacion a 4 bits puede introducir degradaciones no cuantificadas.
- Sesgos conocidos e idiomas soportados: no disponible, por lo que conviene evaluar con datos propios antes de produccion.
- La cuantizacion prioriza velocidad (60,34 tok/s) sobre precision en atencion; el autor sugiere variantes AGENT si el caso de uso principal es tool calling.
- Uso comercial: la licencia Apache 2.0 lo permite, sujeta a los terminos de la licencia del modelo base y del runtime utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF
- Modelo base (safetensors): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia de pruebas en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (fork de llama.cpp con FP4/FP8 de AMD): https://github.com/charlie12345/ROCmFPX
- Variante ROCmFP4 alternativa: julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (en Hugging Face; no se proporciona URL completa)
