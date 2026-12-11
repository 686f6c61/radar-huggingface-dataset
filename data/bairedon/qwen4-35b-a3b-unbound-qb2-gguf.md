# BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-QB2-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B-Unbound, un fine-tune sin censura desarrollado por nokeep a partir del modelo base Qwen4-35B-A3B de Alibaba. La cuantización la publica el usuario BaireDon bajo licencia Apache 2.0 y está diseñada específicamente para ejecutarse en una GPU de consumo de 16 a 24 GB de VRAM combinada con memoria del sistema, lo que la convierte en una opción práctica para desarrolladores que quieren desplegar un modelo MoE de gran tamaño en hardware asequible.

El modelo base emplea una arquitectura MoE (mixture of experts) con 55.518.096.512 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el nombre del modelo. Incorpora atención lineal, expertos compartidos, hyper-connections y un bloque MTP (multi-token prediction) para decodificación especulativa, además de un codificador visual que habilita la modalidad image-text-to-text. La cuantización QB2-NVFP4 combina expertos en NVFP4, atención lineal y cabeza de salida en Q6_K, el engram en Q5_0 y el resto de tensores en Q8_0.

La relevancia de esta ficha radica en su enfoque de ingeniería: consigue un modelo de 55.500 millones de parámetros con capacidades multimodales y decodificación especulativa en un espacio de 34,80 GB en disco, con un rendimiento medido de 145,4 tokens por segundo en una RTX 5060 Ti de 16 GB. Es una pieza pensada para experimentación e investigación con modelos sin restricciones de seguridad, no para despliegue directo en producción orientada a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, expertos compartidos, hyper-connections y bloque MTP |
| Parametros totales | 55.518.096.512 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | Hasta 38.836 tokens en la configuración de referencia (PolyStrata) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K (atención lineal y cabeza de salida), Q5_0 (engram), Q8_0 (resto) |
| Idiomas soportados | No disponible (la model card menciona pruebas en coreano, inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55.500 millones de parámetros totales y unos 3.000 millones activos por token. Incorpora mecanismos de atención lineal junto a atención estándar, expertos compartidos que se activan en cada token, hyper-connections para el flujo de información entre capas y un bloque MTP (multi-token prediction) que permite decodificación especulativa. El fine-tune Unbound, realizado por nokeep, modifica los pesos de atención, atención lineal, experto compartido, cabeza de salida y expertos enrutados, mientras que el bloque MTP, el codificador visual, el engram, las hyper-connections, el embedding de tokens y el router de expertos permanecen idénticos a los del modelo original de Qwen.

La cuantización QB2-NVFP4 aplica NVFP4 a los expertos enrutados (gate, up y down de las 40 capas) con importancia derivada de la imatrix de Unsloth para Qwen4-35B-A3B. La atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y la cabeza de salida se cuantizan en Q6_K sin importancia, el engram por capa en Q5_0 y el resto de tensores (atención, experto compartido, hyper-connections, router y embedding) en Q8_0. Los pesos se cuantizaron desde la versión BF16 de nokeep sin modificar nada más. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno con contexto extenso (hasta 38.836 tokens en la configuración de referencia).
- Razonamiento con modo de pensamiento (etiquetas think) activable, con un consumo medio de 514 tokens de pensamiento en las pruebas de IFEval.
- Capacidades multimodales de entrada: pipeline image-text-to-text con codificador visual y proyector incluidos (`mmproj-Q8_0.gguf`).
- Seguimiento de instrucciones complejas, evaluado con IFEval bajo comprobaciones estrictas de lm_eval.
- Decodificación especulativa mediante bloque MTP, con una tasa de aceptación medida de 0,52.
- Capacidades multilingües parciales: las pruebas de rendimiento limitan la salida a coreano, inglés y ruso mediante ficheros de vocabulario.
- Ejecución sin capa de seguridad añadida: el modelo sigue instrucciones dañinas que el modelo original rechaza.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos sin censura en entornos controlados, comparando respuestas con el modelo base Qwen4-35B-A3B para analizar qué instrucciones se aceptan o rechazan y por qué.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a su tamaño de 34,80 GB en disco y su ejecución en una RTX 5060 Ti de 16 GB con memoria del sistema, sirve para prototipado local de asistentes conversacionales sin depender de infraestructura en la nube.
- Evaluación de cuantizaciones: los datos de KLD (0,069 en texto real, 0,065 en texto generado) y de acuerdo top-1 (87,4 % y 93,4 %) permiten usar este modelo como referencia para comparar estrategias de cuantización NVFP4 frente a BF16 en modelos MoE.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados en flujos de investigación donde no se requiera moderación automática.
- Generación de código y texto técnico en inglés, coreano y ruso: el modelo mantiene coherencia multi-turno con contexto largo, adecuado para asistentes de documentación técnica en esos idiomas.
- Experimentación con decodificación especulativa: el bloque MTP incluido y los datos de velocidad (145,4 tok/s con aceptación de 0,52) lo convierten en un banco de pruebas para estudiar el impacto del draft model en el throughput.
- Análisis de rendimiento de inferencia MoE: la configuración con 6.519 expertos en VRAM y el perfil de uso de expertos (`expert-use.txt`) permiten reproducir experimentos de offloading y planificación de memoria.

## Benchmarks y rendimiento

Calidad de cuantización frente a BF16 original (KLD y acuerdo de distribución):

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| Unbound QB2-NVFP4 (texto real) | 0,069 | 87,4 % | 86,4 % | 87,0 % |
| QB2-NVFP4 (texto real) | 0,080 | 87,0 % | 85,3 % | 85,8 % |
| Unbound QB2-NVFP4 (texto generado) | 0,065 | 93,4 % | 88,0 % | 88,0 % |
| QB2-NVFP4 (texto generado) | 0,078 | 92,9 % | 86,6 % | 86,5 % |

Velocidad en RTX 5060 Ti 16 GB con PolyStrata, MTP activo y sampling (temperatura 0,7, top_p 0,8, top_k 20), tres semillas:

| Modelo | Media tok/s | Semillas 1/2/3 | Aceptación MTP | Expertos en VRAM |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 145,4 | 142,5 / 146,8 / 146,9 | 0,52 | 6.519 |
| QB2-NVFP4 | 146,5 | 144,0 / 147,8 / 147,8 | 0,54 | 6.519 |

IFEval (50 prompts, tres ejecuciones, comprobaciones estrictas de lm_eval, thinking activo):

| Modelo | Correctas | Ejecuciones 1/2/3 (de 50) | Tokens medios |
|---|---|---|---|
| Unbound QB2-NVFP4 | 56,0 % | 30 / 28 / 26 | 1.183 |
| QB2-NVFP4 | 58,0 % | 27 / 28 / 32 | 1.680 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 a 24 GB de VRAM más memoria del sistema, según la model card. El modelo ocupa 34,80 GB en disco (20,72 GB el fichero principal y 14,08 GB el engram).
- GPU recomendadas: RTX 5060 Ti de 16 GB (medida en las pruebas), RTX 4090, A100 y H100 para despliegues con mayor margen de memoria.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con memoria del sistema como apoyo, usando offloading de expertos.
- Opciones de despliegue: PolyStrata (rama `qwen4-up` en yunjingyu/PolyStrata) es el runtime de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 145,4 tokens por segundo de media en RTX 5060 Ti 16 GB con MTP activo y 6.519 expertos en VRAM. La aceptación del draft model es de 0,52.
- Componentes adicionales necesarios: bloque MTP (`MTP/mtp-Qwen4-35B-A3B-QB2-4Q.gguf`, 0,52 GB), codificador visual (`mmproj-Q8_0.gguf`, 0,61 GB) y fichero de perfil de expertos (`expert-use/QB2-NVFP4.expert-use.txt`) para la opción `--expert-profile`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Unbound QB2-NVFP4 (este) | 55,5 B totales / ~3 B activos | 38.836 tokens | Apache 2.0 | GGUF | Sin censura, multimodal, MTP, 145,4 tok/s en RTX 5060 Ti |
| QB2-NVFP4 (BaireDon/Qwen4-35B-A3B-QB2-GGUF) | 55,5 B totales / ~3 B activos | No disponible | Apache 2.0 | GGUF | Cuantización del modelo base con censura, 146,5 tok/s, IFEval 58,0 % |
| Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B) | 55,5 B totales / ~3 B activos | No disponible | No disponible | Safetensors BF16 | Modelo original con capa de seguridad, base de ambos fine-tunes |

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el modelo original rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación en la información disponible.
- Idiomas: la información sobre idiomas soportados no está disponible; las pruebas de velocidad limitan la salida a coreano, inglés y ruso mediante ficheros de vocabulario, lo que sugiere cobertura limitada fuera de esos idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de seguridad de nokeep desaconseja el despliegue directo sin moderación. El fichero NOTICE debe conservarse según los términos de la licencia.
- Rendimiento en IFEval moderado: 56,0 % de cumplimiento estricto, con alta variabilidad entre ejecuciones (26 a 30 de 50), lo que limita su fiabilidad en tareas que exigen seguir instrucciones complejas al pie de la letra.
- Dependencia de runtime específico: la configuración de referencia usa PolyStrata con variables de entorno concretas (`STRATA_POLY_CARD_PICKS`, `STRATA_POLY_LM_HEAD_SM120`, `STRATA_QWEN4_DRAFT_HEAD2`, `STRATA_QWEN4_DRAFT_GRAPH`); no se documenta compatibilidad con otros motores de inferencia.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Fecha de creación futura (2026-12-11) en los metadatos de Hugging Face, lo que conviene verificar antes de confiar en la reproducibilidad de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización QB2-NVFP4 del modelo base: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Runtime PolyStrata (rama qwen4-up): https://github.com/yunjingyu/PolyStrata/tree/qwen4-up
- Resultados de calidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/quality
- Resultados de velocidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/polystrata/chat-ko-unbound-limit-sampled.json
- Resultados de IFEval: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/polystrata/ifeval50-x3-graded-unbound.jsonl
- Sitio de nokeep: https://nokeep.ai
