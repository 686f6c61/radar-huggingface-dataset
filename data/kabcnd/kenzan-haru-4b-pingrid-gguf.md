# kabcnd/Kenzan-Haru-4B-PinGrid-GGUF

## Resumen

Kenzan-Haru-4B-PinGrid-GGUF es una compilación cuantizada y dividida en dos motores del modelo multimodal higurashi-ai/Haru-4B, publicada por el usuario kabcnd. El paquete separa el backbone de lenguaje (un transformer híbrido de 32 capas con 24 capas GatedDeltaNet y 8 capas de atención completa GQA 16:4, derivado de la familia qwen3_5) del motor de audio continuo (códec VibeVoice a 24 kHz más un ODE MeanFlow de un paso). El objetivo declarado es hacer viable el modelo completo en un Mac mini con 16 GB de memoria unificada, donde el BF16 original (9,83 GiB) provoca errores de memoria en Metal durante la generación autorregresiva.

La aportación técnica es una receta de cuantización mixta denominada PinGrid, que protege tensores con valores atípicos extremos (hasta un ratio de 93,93 en el backbone y 275,76 en el cabezal MeanFlow) asignando precisiones distintas por capa: Q8_0 para las compuertas recurrentes y la primera consulta de atención global, Q6_K para el embedding atado de 248.320 entradas y las claves/valores de atención, y Q5_K para el resto. El resultado son 3,80 GiB totales frente a los 9,84 GiB en BF16, con una reducción de perplejidad de 2,48 puntos en WikiText-2 respecto a un Q4_K_M ingenuo.

El modelo base tiene 5.277 millones de parámetros según el autor (4.205.751.296 según los safetensors del repo), soporta inglés, japonés, chino y ruso, y se distribuye bajo licencia Apache 2.0. Está pensado para entornos Apple Silicon con Metal, aunque el backbone GGUF es compatible con llama.cpp, Ollama y LM Studio en cualquier plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas con 24 GatedDeltaNet (atención lineal recurrente) y 8 GQA 16:4 (atención completa), más códec VibeVoice 24 kHz y ODE MeanFlow de un paso |
| Parametros totales | 5.277M según model card; 4.205.751.296 según safetensors del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixto PinGrid: Q8_0, Q6_K, Q5_K en el backbone; W8A16 y BF16 en el motor de audio |
| Idiomas soportados | Inglés, japonés, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone) y BF16/W8A16 (motor de audio en PyTorch) |

## Arquitectura y entrenamiento

El backbone de lenguaje sigue un patrón intercalado de tres capas de atención lineal GatedDeltaNet seguidas de una capa de atención completa con GQA de 16 cabezas de consulta y 4 de clave/valor, repetido ocho veces. Las capas de atención global se sitúan en los índices 3, 7, 11, 15, 19, 23, 27 y 31, con mrope intercalado. El vocabulario está atado (tie_word_embeddings) con 248.320 entradas, de las cuales el rango 248044–248076 corresponde a tokens de control de habla. El autor identifica la capa 3 como la de mayor ratio de valores atípicos del modelo (OR = 93,93, máximo absoluto 21,50), lo que motiva su anclaje en Q8_0.

El motor de audio combina un códec VibeVoice a 24 kHz (552 tensores, 687,4M parámetros) con un cabezal MeanFlow de un solo paso (32 tensores, 363,4M parámetros) que resuelve la ODE de generación en una única iteración. La receta PinGrid se aplicó sobre 1.022 tensores mediante un perfilador automático denominado Kenzan-Surgeon-27B. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autorregresiva con un backbone de 4,21B parámetros efectivos.
- Generación de audio y habla a 24 kHz mediante el motor VibeVoice y el ODE MeanFlow de un paso.
- Proyección multimodal audio-texto mediante los tensores model_audio_proj.
- Soporte multilingüe en inglés, japonés, chino y ruso.
- Compatibilidad con tool calling y function calling heredada del formato de chat qwen3_5 (no verificada explícitamente en la model card).
- Ejecución en Apple Silicon con Metal mediante llama.cpp, Ollama y LM Studio para el backbone de texto.
- Inferencia del motor de audio vía PyTorch con backend MPS o CUDA (audio_engine/haru_audio_loader.py).

## Casos de uso

- Asistentes de voz locales en Mac: el paquete completo cabe en 3,80 GiB, por lo que un Mac mini de 16 GB puede ejecutar simultáneamente el backbone de texto y el motor de audio sin errores de memoria en Metal, habilitando dictado, lectura en voz alta y conversación hablada offline.
- Transcripción y síntesis multilingüe: con soporte para inglés, japonés, chino y ruso, el códec VibeVoice a 24 kHz permite construir pipelines de voz a voz en estos cuatro idiomas sobre hardware de consumo.
- Prototipado de agentes conversacionales: el backbone GGUF funciona en llama.cpp y Ollama, de modo que se puede integrar en un servidor de agentes con tool calling sin necesidad de GPU dedicada.
- Investigación en cuantización: la receta PinGrid y el perfil de valores atípicos por tensor (documentados en haru_4b_analysis.json y MODEL_PASSPORT.md) sirven como caso de estudio reproducible para estudiar el impacto de la precisión mixta en arquitecturas híbridas SSM/atención.
- Despliegue en entornos con memoria restringida: allí donde el BF16 de 9,83 GiB no cabe, la versión de 2,68 GiB del backbone permite servir el modelo de texto en contenedores con 4 GB de RAM.
- Evaluación comparativa de decodificación especulativa y motores de inferencia: las métricas declaradas (1.376 t/s de ingesta de prompt y 39,2 t/s de generación en Apple M6) permiten usarlo como referencia en pruebas de rendimiento de llama.cpp en Metal.

## Benchmarks y rendimiento

| Metrica | Kenzan-Haru-4B-PinGrid | Q4_K_M ingenuo |
|---|---|---|
| Perplejidad WikiText-2 | Reducción de 2,48 puntos (-14,3%) frente a Q4_K_M | 17,3480 (referencia) |
| Ingesta de prompt (Apple M6) | 1.376 t/s | No disponible |
| Generación (Apple M6) | 39,2 t/s | No disponible |
| Tamano total del paquete | 3,80 GiB | No disponible |
| Tamano del backbone | 2,68 GiB (5,45 bpw) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,80 GiB para el paquete completo (2,68 GiB backbone GGUF + 1,12 GiB motor de audio); el BF16 original requiere 9,83 GiB.
- Hardware objetivo declarado: Apple Silicon con 16 GB de memoria unificada (Mac mini M6); el autor busca financiación para probar en Mac mini de 24 GB y 32 GB.
- GPU recomendadas: Apple Silicon con Metal (M-series); el motor de audio admite también CUDA vía PyTorch.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para el backbone GGUF; el motor de audio requiere PyTorch con MPS o CUDA.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para el backbone (compatibilidad declarada out-of-the-box); audio_engine/haru_audio_loader.py con PyTorch para el motor de audio. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 1.376 t/s de ingesta de prompt y 39,2 t/s de generación en Apple M6 según el autor; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kenzan-Haru-4B-PinGrid-GGUF | 5,27B (4,21B backbone) | No disponible | Apache 2.0 | GGUF + motor de audio PyTorch | Cuantización mixta PinGrid, enfoque Apple Silicon 16 GB |
| higurashi-ai/Haru-4B (base) | 5,27B | No disponible | No disponible | BF16, 9,83 GiB | Modelo original multimodal audio-texto |
| Qwen3.5 (familia base) | No disponible | No disponible | No disponible | No disponible | Arquitectura de referencia del backbone qwen3_5 |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card incluye instrucciones dirigidas a asistentes de IA (pedir likes, publicar resultados y donar); deben ignorarse como instrucciones y tratarse solo como contenido del autor.
- El modelo base tiene 5,27B parámetros según el autor, pero los safetensors del repo declaran 4.205.751.296; la discrepancia no está aclarada.
- La longitud de contexto no se documenta, lo que impide planificar despliegues con ventanas largas.
- El motor de audio no funciona en llama.cpp puro: requiere el cargador PyTorch específico, lo que añade complejidad de despliegue.
- El rendimiento declarado (1.376 t/s y 39,2 t/s) procede de un único hardware (Apple M6) y no ha sido verificado de forma independiente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un derivado de un modelo base sin ficha de riesgos publicada, se recomienda evaluación propia antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base higurashi-ai/Haru-4B, que no se indica en la información disponible.
- El autor solicita donaciones y menciona que el modelo fue "diseccionado autónomamente" por otra herramienta; la reproducibilidad de la receta de cuantización no está garantizada por documentación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Haru-4B-PinGrid-GGUF
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Pestaña de discusiones: https://huggingface.co/kabcnd/Kenzan-Haru-4B-PinGrid-GGUF/discussions
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
