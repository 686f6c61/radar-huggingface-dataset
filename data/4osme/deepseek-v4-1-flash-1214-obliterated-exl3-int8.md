# 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8 es una cuantización de precisión reducida del modelo base DeepSeek-V4.1-Flash-1214-OBLITERATED, publicada por el usuario 4osme en Hugging Face el 26 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un empaquetado cuantizado con EXL3-INT8, LDLQ por bloques de Hessian y refit por columna `svh`, pensado para reducir el espacio en disco y hacer viable la inferencia de un modelo Mixture-of-Experts (MoE) de gran tamaño sobre hardware de consumo y aceleradores Intel Arc Xe2.

El modelo conserva la modalidad image-text-to-text del original y se distribuye en una estructura de repositorio con carpetas compartidas y niveles de cuantización (`IQ1_M/` disponible y `IQ1_S/` previsto). En el nivel disponible `IQ1_M/`, las matrices de expertos enrutados promedian 1,6458 bpw y el tamaño activo excluyendo las tablas Engram es de 130,7 GB, con un total de repositorio de 609,0 GB. La licencia declarada es MIT.

Su relevancia actual radica en que demuestra una técnica de cuantización agresiva (hasta 1,5 bpw en matrices críticas y ninguna capa a 1,0 bpw) para modelos MoE multimodales, con perfil de sensibilidad por capa tomado de ISTA-DASLab y formato compatible con `exllamav3` 1.6 y `project-maya`, lo que permite offload de RAM y decodificación especulativa con el drafter MTP incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; el repo menciona capas densas, expertos enrutados, tablas Engram N-gram, visión y MTP/DSpark (arquitectura exacta del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 con tasas `k2 ∈ {3, 4, 5}` (1,5 / 2,0 / 2,5 bpw) en expertos enrutados; Q8_0 en capas densas y LM head; Q6_K en tablas Engram; BF16 en torre de visión; MTP a 4,0 bpw (por defecto) o 2,0 bpw (opcional) |
| Idiomas soportados | no disponible (el calibrado incluye texto multilingüe, pero no se enumeran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado propietario de tiles EXL3-INT8 con `mul24 = 0x00DCD12D`); no se distribuye GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal (DeepSeek-V4.1-Flash-1214) con 40 capas enrutadas identificadas en el índice (`model-layer-00-routed` a `model-layer-39-routed`), tablas Engram N-gram de gran tamaño, torre de visión separada y un módulo MTP/DSpark para decodificación especulativa. Este repositorio no contiene entrenamiento nuevo: su aportación es la cuantización. El perfil de asignación de bits RCO se toma directamente de ISTA-DASLab (`tensor-allocation/IQ1_M.txt`), traduciendo los umbrales de GGUF a tasas EXL3-INT8: 90 matrices a 1,5 bpw (`k2=3`), 25 matrices a 2,0 bpw (`k2=4`) y 5 matrices críticas a 2,5 bpw (`k2=5`), entre ellas los `down_proj` YOCO/Indexer en las capas L08, L11, L20, L24 y L39. No queda ninguna matriz enrutada a 1,0 bpw.

La calibración se realizó sobre 16.384 tokens que cubren código, documentación técnica, C4, Wikipedia, texto multilingüe y diálogos de tool-calling DSML. Para `w1`/`w3` se usa un Hessian amortiguado compartido de 5120×5120 en FP64 (regularización `sigma_reg = 0,025`), descomposición Block-LDL en FP64 con bloques de tamaño 16, LDLQ en GPU (`g_scale = 0,90`) y refit exacto `svh` por columna. Para `w2` se calcula un Hessian SwiGLU por experto de 2304×2304 de forma progresiva a partir de las salidas cuantizadas de `w1_q`/`w3_q`, con encogimiento diagonal Ledoit-Wolf (`alpha = n/(n+4096)`, `sigma_reg = 0,10`). Las tablas Engram se empaquetan en superbloques GGML Q6_K de 256 valores y 210 bytes, reduciéndolas de 203,07 GB en FP8 a 161,28 GB.

## Capacidades

- Generación de texto y conversación multimodal (image-text-to-text): el pipeline declarado es `image-text-to-text` y el repositorio incluye torre de visión opcional de 0,97 GB en BF16.
- Razonamiento y generación de código, según lo indicado por la composición del calibrado (código, documentación técnica).
- Tool calling y diálogos de agentes: el calibrado emplea diálogos DSML de tool-calling y terminación.
- Decodificación especulativa mediante el módulo MTP/DSpark incluido (4,0 bpw por defecto, 2,0 bpw opcional).
- Capacidad de memoria extendida mediante tablas Engram N-gram transmitidas desde SSD (161,28 GB en Q6_K).
- Capacidades multilingües presumibles por el corpus de calibrado, si bien no hay lista de idiomas soportados.
- No se dispone de datos sobre modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Servicio de asistencia multimodal en producción: el modelo procesa imagen y texto en una misma conversación y puede desplegarse con `exllamav3` 1.6, usando la torre de visión del paquete (`pack/`); la variante `pack-novision/` ahorra 0,97 GB si solo se requiere texto.
- Agentes con tool calling: el calibrado incluye diálogos DSML de herramientas, y la compatibilidad con `project-maya` facilita integrar el modelo en bucles de agente con múltiples pasos y terminación explícita.
- Generación de código asistida sobre documentación técnica: el modelo ha sido calibrado con código y documentación, y el empaquetado EXL3-INT8 permite ejecutarlo en estaciones con GPUs de consumo o Intel Arc Xe2 donde el modelo base en BF16 no cabría.
- Despliegue con decodificación especulativa de baja latencia: el drafter MTP de 2,0 bpw (3,41 GB) cabe completo en VRAM de Intel B70 y acelera la generación con `reconstruct_rows` en prefill, según la documentación del repositorio.
- Investigación en cuantización extrema de MoE: el repositorio documenta asignación RCO, Hessian LDLQ, refit `svh` por columna y formato Q6_K para tablas Engram, lo que lo convierte en material reproducible para estudiar pérdida de precisión a 1,5–2,5 bpw.
- Recuperación de conocimiento factual desde disco: las tablas Engram Q6_K se transmiten por streaming desde SSD en una sola lectura por fila, útil en escenarios con memoria masiva y GPU limitada.
- Evaluación comparada frente a las cuantizaciones GGUF de ISTA-DASLab: el perfil RCO replica el de `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`, permitiendo comparar calidad entre EXL3-INT8 y GGUF IQ1_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un gráfico de throughput con offload a RAM en B70 + B580 (`assets/benchmark_b70_b580.png`), pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Tamaño de despliegue: el paquete `IQ1_M/` ocupa 130,7 GB activos excluyendo Engram (129,8 GB en la variante solo texto), más 161,28 GB de tablas Engram transmitidas desde SSD, 10,39 GB en `shared/`, 0,97 GB de visión y 6,81 GB de MTP a 4,0 bpw.
- No cabe íntegramente en una GPU de consumo; el diseño asume offload a RAM y streaming de Engram desde SSD.
- VRAM estimada para inferencia: no disponible; el autor indica que el drafter MTP de 2,0 bpw (3,41 GB) cabe con residencia completa (384/384) en VRAM de Intel Arc B70.
- GPUs recomendadas: el repositorio cita Intel Arc Xe2 (B70 y B580) con decodificación ESIMD `dp4a` nativa y prefill `reconstruct_rows`; para NVIDIA/AMD no hay recomendaciones en la información disponible.
- Opciones de despliegue: `exllamav3` 1.6 / `project-maya` con los packs `ds4.txt` del repositorio (`pack/`, `pack-novision/`, `pack-mtp2bpw/`, `pack-novision-mtp2bpw/`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato EXL3-INT8.
- Latencia y throughput: no disponibles más allá de la existencia del gráfico B70 + B580.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | BPW expertos enrutados | Capas a 1,0 bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (IQ1_M) | EXL3-INT8 (safetensors, tiles EXL3) | 130,7 GB activos + 161,28 GB Engram | 1,6458 (1,5 / 2,0 / 2,5) | 0 | MIT | Disponible |
| Este repo (IQ1_S, planificado) | EXL3-INT8 | ~112,3 GB activos | 1,375 | 52 | MIT | Previsto |
| ISTA-DASLab DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | GGUF IQ1_M / IQ1_S | no disponible | perfil RCO de referencia | no disponible | no disponible | Disponible |
| DeepSeek-V4.1-Flash-1214 (base) | safetensors | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base |

No se dispone de datos de contexto, benchmarks ni parámetros totales para completar una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantización a 1,5–2,5 bpw en expertos enrutados implica pérdida de calidad no cuantificada: no hay benchmarks publicados que validen la degradación frente al modelo base.
- El paquete `IQ1_S/` está solo planificado y no disponible; además deja 52 capas a 1,0 bpw, lo que introduce mayor riesgo de degradación.
- El repositorio ocupa 609 GB en total y requiere streaming de tablas Engram de 161,28 GB desde SSD, por lo que el espacio y el ancho de banda de disco son un requisito operativo, no opcional.
- Solo se documenta compatibilidad con `exllamav3` 1.6 / `project-maya` y hardware Intel Arc Xe2; el despliegue en otras stacks o GPUs no está soportado en la información disponible.
- La licencia MIT se aplica al repositorio de cuantización; la licencia del modelo base DeepSeek-V4.1-Flash-1214-1214 debe verificarse antes de uso comercial, ya que no se indica en la información disponible.
- No se enumeran idiomas soportados ni longitud de contexto máxima, lo que impide garantizar comportamiento en produccion en estos ejes.
- El modelo es una derivación de un proyecto comunitario ("OBLITERATED") de origen no oficial respecto de DeepSeek; el calibrado y la cuantización no han pasado por una validación formal del desarrollador original.
- Riesgo de alucinación y sesgos: no disponible; no se documentan evaluaciones de seguridad ni filtros de contenido.
- El repositorio no incluye GGUF; usuarios de llama.cpp u otras herramientas que esperen GGUF deben usar la cuantización de ISTA-DASLab en su lugar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8
- Cuantización GGUF de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Gráfico de rendimiento B70 + B580: `assets/benchmark_b70_b580.png` dentro del repositorio
- Asignación por capa: `tensor-allocation/IQ1_M.txt` dentro del repositorio
- Modelo base referenciado: DeepSeek-V4.1-Flash-1214 (sin URL proporcionada en la información disponible)
- Papers, blogs, demos o repositorios adicionales: no disponibles en la información proporcionada
