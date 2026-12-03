# IN5640-spark/spark-2b-chat

## Resumen

spark-2b-chat es un modelo de chat de 2.034.419.712 parámetros (aproximadamente 2B) especializado en noruego bokmål, desarrollado por el equipo Spark para el curso IN5640 de la Universidad de Oslo. Está construido sobre la arquitectura Qwen3ForCausalLM y se presenta como un asistente de escritura y de solicitudes de empleo: corrige gramática, ofrece retroalimentación sobre textos y ayuda a entender candidaturas laborales noruegas.

El modelo deriva de una cadena de entrenamiento en tres fases: un preentrenamiento base (spark-2b-base, checkpoint iter_0084960), un mid-training con contexto extendido (spark-2b-base-10k, checkpoint iter_0020346) y un ajuste supervisado final sobre el conjunto full-v4 (epoch_2). El resultado es un modelo de chat con formato ChatML, vocabulario de 51.203 tokens y ventana de contexto de 10.240 tokens en mid-training, con muestras de SFT de hasta 8.192 tokens.

Su relevancia radica en ser un modelo pequeño, con licencia Apache 2.0 y publicado también en GGUF cuantizado a 4 bits (1,2 GB), lo que permite ejecutarlo en un teléfono mediante llama.cpp y aplicaciones como PocketPal. Es un caso poco habitual de modelo noruego de escala 2B con foco explícito en corrección gramatical y orientación laboral, y con documentación detallada sobre la fidelidad de la plantilla de chat entre Hugging Face y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.034.419.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens (mid-training); muestras SFT de hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 sin cuantizar y Q4_K_M (4 bits) en GGUF |
| Idiomas soportados | nb (bokmål), no, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

Otras especificaciones de arquitectura:

| Parametro | Valor |
|---|---|
| Capas transformer | 40 |
| Tamano oculto | 2048 |
| Tamano FFN | 6144 |
| Cabezas de query | 16 |
| Cabezas KV | 4 |
| Dimension de cabeza | 128 |
| Base RoPE | 500000 |
| Tamano de vocabulario | 51.203 |
| Tokenizer | NorMistral-11B con tokens de chat adicionales |
| Embeddings | atados (tied) |
| Tamano del repo | 9,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Qwen3, con 40 capas, tamaño oculto de 2048 y FFN de 6144. Usa atención con 16 cabezas de query y 4 cabezas KV (GQA), dimensión de cabeza 128 y base RoPE de 500.000, lo que favorece la extensión de contexto. Los embeddings están atados y el vocabulario parte de 51.200 tokens del tokenizer NorMistral-11B, al que se añaden tres tokens especiales durante el SFT: los tokens de inicio y fin de mensaje de ChatML y un token de padding, elevando el total a 51.203.

El entrenamiento se organiza en tres etapas: preentrenamiento (spark-2b-base, checkpoint iter_0084960), mid-training con contexto de 10.240 tokens (spark-2b-base-10k, checkpoint iter_0020346) y ajuste supervisado sobre el conjunto full-v4, que mezcla corrección gramatical noruega, chat general y retroalimentación de solicitudes de empleo. La configuración de SFT usa learning rate 2e-5, warmup ratio 0,03, micro batch 4, acumulación de gradiente 8, longitud máxima de muestra 8.192, semilla 5640, 31.863 ejemplos de entrenamiento y 457 de validación; se seleccionó el checkpoint epoch_2. No se documentan detalles sobre volumen total de tokens de preentrenamiento ni sobre etapas de RLHF o DPO.

Una innovación destacable es el cuidado en la paridad de tokenización entre Hugging Face y llama.cpp: la plantilla de chat incluida en el GGUF escribe los espacios que el tokenizer de HF normaliza entre tokens especiales, de modo que llama.cpp genera los mismos token ids que en entrenamiento. El autor verifica que las respuestas greedy del GGUF bf16 coinciden con las del modelo HF.

## Capacidades

- Generación de texto conversacional en noruego bokmål (nb/no) e inglés, con formato ChatML.
- Corrección gramatical y ortográfica en noruego bokmål.
- Retroalimentación de escritura: sugerencias de estilo y claridad sobre textos del usuario.
- Asistencia con solicitudes de empleo: interpretación y guía sobre candidaturas laborales noruegas.
- Conversación multi-turno mediante `apply_chat_template()`.
- Ejecución local en dispositivos móviles gracias al GGUF Q4_K_M de 1,2 GB.
- Servidor compatible con API de chat de OpenAI mediante `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección gramatical de textos en bokmål: el modelo recibe una frase o párrafo y devuelve la versión corregida, aprovechando su entrenamiento específico en gramática noruega; encaja en correctores integrados en editores o formularios.
- Revisión de solicitudes de empleo: el usuario pega su carta de presentación o CV y el modelo señala problemas de redacción y sugiere mejoras, dado su entrenamiento en retroalimentación de candidaturas.
- Asistente de escritura para estudiantes noruegos: conversaciones multi-turno para mejorar redacciones, con contexto de hasta 10.240 tokens que permite trabajar con documentos completos.
- Chat local en el móvil: el GGUF Q4_K_M (1,2 GB) se ejecuta con llama.cpp o PocketPal, útil para asistencia de escritura sin conexión y sin enviar datos a la nube.
- Servicio de chat autoalojado: `llama-server` expone una API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Prototipado de asistentes para el mercado noruego: al ser Apache 2.0 y de 2B parámetros, sirve como base para fine-tuning adicional en tareas de atención al cliente o documentación en bokmål con coste de cómputo bajo.
- Filtro o preprocesado de textos: puede normalizar y corregir entradas de usuario antes de pasarlas a un sistema mayor, gracias a su bajo requisito de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,1 GB solo para pesos (2.034.419.712 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 6-8 GB para inferencia cómoda con contexto largo.
- VRAM estimada en Q4_K_M: alrededor de 1,2 GB para los pesos, con un consumo total de aproximadamente 2-3 GB según contexto y backend.
- GPU recomendadas: cualquier GPU con 8 GB o más en bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). En Q4_K_M cabe en GPUs integradas y en la mayoría de móviles modernos.
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 8 GB o más y en Q4_K_M en hardware mucho más modesto, incluidos teléfonos.
- Opciones de despliegue: transformers (con `dtype="bfloat16"`), llama.cpp (`llama-cli`, `llama-server` con `--jinja`), aplicaciones basadas en llama.cpp como PocketPal, y text-generation-inference según los tags del repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spark-2b-chat | 2,03B | 10.240 | nb, no, en | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3 1.7B (referencia de arquitectura) | ~1,7B | no disponible | multilingüe | Apache 2.0 | HF |
| NorMistral-11B (origen del tokenizer) | 11B | no disponible | noruego | no disponible | HF |

La comparación con Qwen3 1.7B se basa únicamente en la arquitectura declarada (Qwen3ForCausalLM) y no en rendimiento medido, ya que no hay benchmarks publicados para spark-2b-chat. NorMistral-11B se incluye por ser el origen del tokenizer, no como alternativa directa de tamaño. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está pensado principalmente para asistencia de escritura en bokmål y orientación sobre solicitudes de empleo; su rendimiento en otras tareas debe validarse de forma independiente.
- La inferencia con contexto largo no está validada más allá de lo indicado en el entrenamiento (10.240 tokens en mid-training, 8.192 en SFT).
- Riesgo de alucinación inherente a un modelo de 2B parámetros; no debe usarse como fuente de verdad en trámites laborales o legales sin verificación humana.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con datos noruegos, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- En llama.cpp, la normalización NFKC del tokenizer no se reproduce, lo que afecta a caracteres inusuales (formas de ancho completo, ligaduras).
- El GGUF imprime espacios al inicio de respuesta y tras cada salto de línea por la normalización de la plantilla; hay que eliminarlos si molestan.
- Es obligatorio usar la plantilla de chat incluida en el GGUF con `--jinja`; la plantilla `chatml` integrada de llama.cpp produce token ids distintos a los de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IN5640-spark/spark-2b-chat
- Modelo base: https://huggingface.co/IN5640-spark/spark-2b-base-10k
- Curso IN5640, Universidad de Oslo: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Aplicación PocketPal: no disponible en la información proporcionada
