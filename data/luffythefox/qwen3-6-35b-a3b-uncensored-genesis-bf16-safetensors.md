# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 35.951.822.704 parámetros totales (~3B activos por paso forward), derivado del linaje Qwen3.6-35B-A3B en su variante sin censura. Lo publica el usuario LuffyTheFox como reconstrucción en BF16/Safetensors del checkpoint FP16 de khoi11, a su vez basado en la versión "Aggressive" de HauhauCS. El pipeline declarado es `image-text-to-text`, por lo que cubre texto e imagen de entrada.

Su relevancia radica en dos aspectos. Por un lado, mantiene las cifras de la arquitectura subyacente: 256 expertos con 8 enrutados por token, 40 capas, arquitectura híbrida de atención lineal y atención softmax completa en proporción 3:1, y una ventana de contexto nativa de 262K tokens. Por otro, aplica un procedimiento denominado "Genesis", descrito por el autor como una reconstrucción numérica de bloques de pesos corruptos que ajusta escalas y estabiliza el espectro tensorial sin reentrenamiento, con un presupuesto declarado de preservación del conocimiento dentro del 1% de la norma de Frobenius.

El modelo se publica bajo una licencia personalizada (`apache-2.0-with-hauhaucs-attribution`) y el autor lo orienta a casos de uso de agentes, programación, conversación y roleplay sin filtros de contenido. Es un proyecto de autor individual, sin evaluación de benchmarks publicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: atención lineal + atención softmax completa (ratio 3:1), 40 capas, 256 expertos con 8 enrutados por token |
| Parametros totales | 35.951.822.704 (~35,9B) |
| Parametros activos | ~3B por paso forward |
| Longitud de contexto | 262K tokens (contexto nativo declarado) |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor referencia además una versión GGUF del proyecto Genesis |
| Idiomas soportados | Inglés (en) y chino (zh) en los tags; la model card menciona "multilingual", el campo oficial de idiomas solo lista "en" |
| Licencia | `apache-2.0-with-hauhaucs-attribution` (etiquetada como "other" en Hub) |
| Formato de pesos | Safetensors (BF16) |
| Pipeline | image-text-to-text (multimodal: texto, imagen y vídeo según la model card) |
| Librería | transformers; compatible con vLLM y runtimes de safetensors |
| Tamaño del repositorio | 71,9 GB |
| Fecha de creación | 2026-12-25 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido con 40 capas que alterna atención lineal y atención softmax completa en proporción 3:1, con 256 expertos y 8 expertos enrutados por token, lo que da ~3B parámetros activos sobre un total de ~35,9B. El modelo es multimodal de forma nativa (texto, imagen y vídeo como entradas). La model card menciona además soporte de MTP (multi-token prediction) en los tags, aunque no se aportan detalles de su implementación.

No hay información sobre el corpus de entrenamiento, el número de tokens vistos ni sobre fases de RLHF, DPO o cualquier otro algoritmo de alineación. El checkpoint no entrena los pesos: el autor describe el proceso como una "cirugía numérica" sobre los bytes del archivo, aplicada sobre el checkpoint FP16 de khoi11. Según su descripción, el algoritmo Genesis detecta y corrige bloques de ceros no dispersos, desajustes de escala entre capas, deriva de la media de las distribuciones de pesos y saturación de activaciones, trabajando en una base tensorial "normalized-sylvester-walsh-hadamard" y aplicando multiplicadores de escala (α) y desplazamientos aditivos (δ) acotados. El log de reparación documenta ejemplos en tensores `linear_attn.conv1` de las capas 36 a 38, con reducciones de saturación sigmoidea (por ejemplo, de 0,0025 a 0,0009) y de deriva 1-Wasserstein (de 0,0038 a 0,0009).

## Capacidades

- Generación de texto conversacional multi-turno con soporte de modo "thinking" y modo sin razonamiento (la model card recomienda parámetros de muestreo distintos para cada uno).
- Entrada multimodal: texto, imagen y vídeo (pipeline image-text-to-text).
- Programación y tareas de desarrollo orientadas a agentes; los tags incluyen `coding` y `agentic`.
- Roleplay y conversación abierta sin filtros de contenido, enfoque declarado del checkpoint (`uncensored`, `roleplay`, `rp`).
- Capacidades multilingües: inglés y chino declarados; la model card menciona multilingüismo genérico sin detallar idiomas.
- Se recomienda acompañar el uso con plantillas de system prompt proporcionadas por el autor (System_Prompt_Base.txt, System_Prompt_Deep.txt) para que el modelo siga las instrucciones del sistema.

## Casos de uso

- **Atención al cliente multi-turno**: con 262K tokens de contexto nativo, el modelo puede mantener sesiones largas con histórico de conversación, documentación de producto y trazas previas sin segmentar el contexto en trozos.
- **Agentes autónomos de automatización de tareas**: el modelo está orientado a flujos agenticos; ~3B parámetros activos reducen el coste por token frente a un modelo denso de 35B, lo que abarata bucles largos de planificación y ejecución.
- **Asistentes de código en IDE**: etiquetado como `coding` y compatible con transformers/vLLM; puede integrarse detrás de una API local para autocompletado, explicación de código o refactorización con contexto amplio de repositorio.
- **Procesamiento de documentos con imágenes**: al aceptar texto e imagen en el mismo pipeline, sirve para extracción de información de capturas, formularios o diagramas acompañados de preguntas en lenguaje natural.
- **Investigación en alineación y seguridad**: por ser un checkpoint "uncensored", es útil como objeto de estudio para evaluar la eficacia de filtros, sesgos y comportamientos bajo prompts adversarios antes de desplegar modelos filtrados.
- **Generación de narrativa interactiva y roleplay**: orientado explícitamente a conversación sin rechazos, adecuado para motores de ficción interactiva o juegos de texto donde se necesita consistencia de personaje en contextos extensos.
- **Prototipado local con cuantización**: el autor publica también una rama GGUF del proyecto Genesis, lo que permite probar el modelo en estaciones de trabajo sin GPU de centro de datos (con las pérdidas de fidelidad propias de la cuantización).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparativas frente a otros checkpoints Qwen. El único log cuantitativo es el registro de reparación de tensores (saturación sigmoidea y deriva 1-Wasserstein antes y después), que mide la corrección de pesos, no la calidad de tarea.

## Requisitos de hardware

- **VRAM para BF16**: ~72 GB de pesos en BF16 (coherente con el tamaño de repositorio de 71,9 GB), más memoria para caché KV, activaciones y buffers de expertos. En la práctica exige, como mínimo, dos aceleradores de 80 GB (A100/H100) en BF16, o un H200/B200 de 141 GB para dejar margen.
- **GPU recomendadas**: H100 80 GB, H200 141 GB o A100 80 GB en configuraciones múltiples. Con 262K de contexto la memoria de activación crece de forma apreciable, por lo que las configuraciones de una sola GPU de 80 GB solo son viables con contexto reducido.
- **Uso en GPU de consumo**: no cabe en RTX 4090 (24 GB) ni en GPUs con 32-48 GB en BF16. Solo sería viable mediante cuantización, y la información disponible no incluye una versión cuantizada de este checkpoint concreto (aunque el autor publica una rama GGUF del proyecto Genesis).
- **Opciones de despliegue**: vLLM (mencionado explícitamente en la model card) y runtimes compatibles con safetensors; transformers como vía de referencia.
- **Latencia y throughput**: no disponible en la información proporcionada. Con ~3B parámetros activos sobre 256 expertos se espera un coste por token bastante menor que el de un modelo denso de 35B, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Genesis BF16 Safetensors) | ~35,9B totales, ~3B activos | 262K | apache-2.0-with-hauhaucs-attribution | Hugging Face, 371 descargas | Multimodal, reconstrucción numérica Genesis |
| khoi11/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16 | ~35,9B totales | No disponible | No disponible | Hugging Face | Predecesor directo en FP16 |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35,9B totales | No disponible | No disponible | Hugging Face | Base original de la cadena de finetune |
| Runtimes Qwen3.6-35B-A3B estándar | ~35B totales | 262K (según la model card) | No disponible | No disponible | Modelo de referencia sin modificaciones de "des-censura" |

No hay datos de rendimiento comparativos en la información disponible, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- **Sin evaluación objetiva**: no existe ningún benchmark publicado; la afirmación del autor de que el modelo "escucha" las instrucciones del system prompt se sustenta en una métrica de estabilidad de pesos, no en evaluaciones de tarea.
- **Riesgo de alucinación**: no se ha medido. Un modelo con 262K de contexto y sin RLHF documentado tiene un riesgo alto de generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- **Contenido sin filtros**: el checkpoint se promociona explícitamente como `uncensored`. Esto implica que puede producir contenido sensible sin rechazarlo; su uso requiere una capa de moderación propia si se expone a usuarios finales.
- **Licencia personalizada**: no es Apache 2.0 pura, sino `apache-2.0-with-hauhaucs-attribution`, con requisito de atribución a HauhauCS. Hay que revisar el archivo LICENSE del repositorio antes de un uso comercial; el campo del Hub la etiqueta como "other".
- **Procedimiento de reparación no verificado**: la reconstrucción Genesis es un método propietario del autor, aplicado sin reentrenamiento. El impacto sobre la calidad real de generación (frente al checkpoint FP16 original) no está medido; el presupuesto declarado de "1% de la norma de Frobenius" acota el cambio de los pesos, no su efecto sobre las capacidades.
- **Idiomas**: los tags declaran en/zh y el campo oficial solo lista inglés. El español no está declarado; no hay evaluación que respalde su uso en castellano.
- **Reproducibilidad**: el modelo procede de un autor individual con fecha de creación reciente (2026-12-25), 371 descargas y 0 likes. No hay un proceso de revisión ni de soporte establecido.
- **Hardware**: el peso BF16 de 71,9 GB impide el despliegue en una sola GPU de 80 GB con contexto completo de 262K.
- **Dependencia de plantillas de prompt**: el autor indica que el comportamiento esperado depende de usar sus plantillas de system prompt; sin ellas el rendimiento puede degradarse de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base (FP16): https://huggingface.co/khoi11/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16
- Base original: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16
- Perfil del autor del finetune: https://huggingface.co/HauhauCS
- Log de reparación: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors/blob/main/Qwen3.6-35B-A3B_Uncensored_Genesis_safetensors.log
- Repositorio GGUF del proyecto Genesis: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Plantilla de system prompt (base): https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt (profunda): https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Artículo de referencia citado por el autor: https://arxiv.org/pdf/2605.29843
- Comunidad Discord del autor: https://discord.gg/SZ5vacTXYf
