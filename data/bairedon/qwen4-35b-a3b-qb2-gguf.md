# BaireDon/Qwen4-35B-A3B-QB2-GGUF

## Resumen

Qwen4-35B-A3B-QB2-GGUF es una compilación cuantizada en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantización la firma BaireDon, que publica dos variantes (QB2-NVFP4 y QB2-Mixed) orientadas a ejecutar un modelo MoE de gran tamaño en una única GPU de consumo de 16 a 24 GB, apoyándose en la RAM del sistema para los expertos que no caben en VRAM.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 55.518.089.600 parámetros totales y una activación parcial por token; la ficha del repositorio no detalla el número exacto de parámetros activos ni la longitud de contexto. Incluye un bloque MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa, tanto en el motor PolyStrata como en llama.cpp.

La relevancia de esta publicación radica en la ingeniería de cuantización: los expertos se almacenan en NVFP4 (aproximadamente 4,5 bits por peso), lo que reduce los bytes leídos por token y permite velocidades de decodificación de 166 tokens/s de media en una RTX 5060 Ti de 16 GB, con una divergencia KL de 0,080 frente a los pesos BF16 oficiales. Es una opción práctica para desplegar un modelo multimodal de gran tamaño en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); incluye bloque MTP para decodificacion especulativa y codificador de vision |
| Parametros totales | 55.518.089.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QB2-NVFP4 (expertos en NVFP4, 4,5 bits por peso); QB2-Mixed (NVFP4 en 31 capas, Q5_K en las 9 capas mas sensibles); mmproj en Q8_0 |
| Idiomas soportados | no disponible en la ficha del modelo; la model card documenta pruebas en coreano, ingles y ruso |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien empaquetado Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 55.518.089.600 parámetros totales, según los datos de safetensors del repositorio. La model card menciona 40 capas y 10.496 expertos enrutados, de los cuales una fracción se calcula en CPU cuando no caben en VRAM. La variante QB2-NVFP4 cuantiza los pesos de los expertos (gate, up y down) en NVFP4 en las 40 capas; QB2-Mixed mantiene NVFP4 en 31 capas y eleva a Q5_K las 9 capas más sensibles para reducir la pérdida de calidad. El codificador de visión y el proyector van en un fichero mmproj-Q8_0.gguf compartido por ambas variantes.

La innovación principal es el uso del bloque MTP (multi-token prediction) como modelo borrador para decodificación especulativa. El fichero MTP/mtp-Qwen4-35B-A3B-QB2-4Q.gguf (0,52 GB) se comparte entre las dos compilaciones y deriva de los pesos MTP oficiales de Qwen del 7 de diciembre de 2026. En llama.cpp se activa con los parámetros `--spec-type draft-mtp --spec-draft-model`. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable; la model card documenta respuestas con cadenas de razonamiento de hasta 4.364 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido en mmproj-Q8_0.gguf.
- Razonamiento matemático y resolución de problemas (las pruebas de benchmark usan problemas de matemáticas, programación y razonamiento en inglés).
- Generación de código, según la composición de los problemas del benchmark interno.
- Decodificación especulativa mediante MTP, que acelera la generación entre un 16 % y un 18 % según la variante y el motor.
- Capacidad multilingüe: la model card incluye una pregunta en coreano y limita la salida a coreano, inglés y ruso mediante listas de vocabulario (vocab/ko-en-ru.ids.txt y vocab/ko-en-ru.guard.txt).
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo MoE de 55.500 millones de parámetros en una única GPU de consumo: con QB2-NVFP4 (34,80 GB) repartido entre una GPU de 16-24 GB y la RAM del sistema, se obtienen 166 tokens/s de media en una RTX 5060 Ti, lo que hace viable la inferencia local de un modelo de esta escala.
- Asistentes conversacionales con razonamiento largo: el modo thinking y la ventana de generación de miles de tokens permiten respuestas elaboradas; la model card documenta respuestas de 3.017 a 4.364 tokens con su razonamiento incluido.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, gráficos o páginas escaneadas usando el codificador de visión Q8_0.
- Generación de código en pipelines locales: la cuantización mantiene una tasa de acierto top-1 del 87,0 % frente a BF16, suficiente para tareas de autocompletado y generación de código en entornos sin GPU de datacenter.
- Atención al cliente multilingüe en coreano, inglés y ruso: las listas de vocabulario incluidas restringen la salida a esos tres idiomas, lo que reduce respuestas en idiomas no deseados en producción.
- Investigación sobre cuantización: los datos de KLD, top-1 y velocidad publicados en bench/ permiten comparar estrategias de cuantización (NVFP4 frente a IQ3_XXS y Q4_K_M) con mediciones reproducibles.
- Servicio de inferencia con decodificación especulativa: integrar el bloque MTP en llama-server o PolyStrata para reducir la latencia por token en despliegues con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

Velocidad de decodificación en RTX 5060 Ti 16 GB, modo greedy, thinking activado, sobre 90 respuestas de 512 a 2.048 tokens:

| Modelo | Min (t/s) | Media (t/s) | Max (t/s) | Media sin MTP | KLD | Top-1 |
|---|---|---|---|---|---|---|
| QB2-NVFP4 | 151 | 166 | 187 | 97 | 0,080 | 87,0 % |
| QB2-Mixed | 148 | 162 | 179 | 96 | 0,073 | 87,4 % |
| GSQ IQ3_XXS (ISTA-DASLab) | 153 | 164 | 185 | 114 | 0,203 | 79,8 % |
| UD-Q4_K_M (Unsloth) | 125 | 141 | 163 | 86 | 0,062 | 88,3 % |

Prueba conversacional (pregunta en coreano sobre Navier-Stokes, tres repeticiones por modelo, RTX 5060 Ti 16 GB):

| Modelo | Tokens/s | Respuestas (t/s) | Aceptacion MTP | Expertos en VRAM |
|---|---|---|---|---|
| QB2-NVFP4 | 146,5 | 144,0 / 147,8 / 147,8 | 0,54 | 6.519 |
| GSQ IQ3_XXS | 165,4 | 162,3 / 166,3 / 167,3 | 0,56 | 9.877 |
| UD-Q4_K_M | 119,2 | 118,0 / 117,6 / 121,6 | 0,62 | 5.661 |

Rendimiento en llama.cpp sobre RTX 3090 (QB2-NVFP4, temperatura 0,7, top_p 0,8, top_k 20):

| Configuracion | Tokens/s | Aceptacion MTP |
|---|---|---|
| MTP desactivado | 118,5 | — |
| MTP activado | 139,8 | 0,43 |

La model card indica que los cuatro modelos acertaron 10 de 10 veces tres problemas públicos cortos en todos los modos. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: los expertos que no caben en VRAM se calculan en CPU; en una GPU de 16 GB la variante QB2-NVFP4 mantiene 6.519 expertos en VRAM y el resto en RAM del sistema.
- Tamaño en disco: QB2-NVFP4 ocupa 34,80 GB; QB2-Mixed, 35,74 GB; el bloque MTP, 0,52 GB; el codificador de visión, 0,61 GB; el paquete Basalt, 37,75 GB.
- GPU probadas en la model card: RTX 3090 (24 GB) y RTX 5060 Ti (16 GB).
- GPU recomendadas: cualquier GPU con 16-24 GB de VRAM (RTX 3090, RTX 4090, RTX 5060 Ti, A100 40 GB) acompañada de suficiente RAM del sistema para alojar los expertos no residentes.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más, con el resto de expertos en RAM.
- Opciones de despliegue: PolyStrata (strata-poly), llama.cpp y llama-server; el formato Basalt empaqueta la variante NVFP4 en un único fichero.
- Throughput medido: 166 tokens/s de media en RTX 5060 Ti con MTP y 97 tokens/s sin MTP; 139,8 tokens/s en RTX 3090 con MTP en llama.cpp.
- Latencia: no disponible de forma desagregada; la model card aporta únicamente tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad media (t/s, RTX 5060 Ti) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QB2-NVFP4 (este) | 55,5 B totales (MoE) | no disponible | 166 | 0,080 | apache-2.0 | GGUF y Basalt en Hugging Face |
| QB2-Mixed (este) | 55,5 B totales (MoE) | no disponible | 162 | 0,073 | apache-2.0 | GGUF en Hugging Face |
| GSQ IQ3_XXS (ISTA-DASLab) | mismo modelo base | no disponible | 164 | 0,203 | apache-2.0 | GGUF en Hugging Face |
| UD-Q4_K_M (Unsloth) | mismo modelo base | no disponible | 141 | 0,062 | apache-2.0 | GGUF en Hugging Face |

Las tres alternativas son cuantizaciones del mismo Qwen4-35B-A3B, por lo que la comparación se centra en el equilibrio velocidad/calidad: QB2-NVFP4 es un 16 % más rápido que UD-Q4_K_M con MTP, mientras que UD-Q4_K_M conserva mayor fidelidad al original (KLD 0,062 frente a 0,080). GSQ IQ3_XXS iguala en velocidad a QB2-NVFP4 pero se aleja más del modelo original.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente al modelo base; la cuantización NVFP4 introduce además una divergencia medible (KLD 0,080, top-1 87,0 %), por lo que la fidelidad no es total respecto a BF16.
- Los idiomas soportados no están declarados en la ficha; las pruebas se limitan a coreano, inglés y ruso, y las listas de vocabulario incluidas restringen la salida a esos tres idiomas.
- La longitud de contexto no se especifica en la información disponible; conviene consultar la model card del modelo base Qwen/Qwen4-35B-A3B antes de desplegarlo con contextos largos.
- El rendimiento depende de la RAM del sistema: los expertos no residentes en VRAM se calculan en CPU, lo que puede degradar la latencia si la memoria del sistema es lenta o insuficiente.
- El bloque MTP deriva de pesos publicados el 7 de diciembre de 2026; su disponibilidad y compatibilidad con versiones futuras de llama.cpp no está garantizada.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse que la licencia del modelo base Qwen4-35B-A3B sea compatible y se mantengan los avisos de atribución correspondientes.
- El repositorio tiene 2 likes y 14.448 descargas en la fecha de consulta; es una publicación reciente (creada el 10 de diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor PolyStrata: https://github.com/VecSzn/PolyStrata
- Benchmarks de velocidad en llama.cpp: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/bench/llamacpp
- Índice de benchmarks: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/bench/README.md
- Benchmarks de calidad (KLD, top-1): https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/bench/quality
- Prueba conversacional en coreano: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/bench/polystrata/chat-ko-3models-limit-sampled.json
