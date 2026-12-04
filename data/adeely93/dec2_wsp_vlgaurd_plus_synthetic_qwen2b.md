# Adeely93/dec2_wsp_vlgaurd_plus_synthetic_qwen2b

## Resumen

dec2_wsp_vlgaurd_plus_synthetic_qwen2b es un artefacto de investigación derivado de Qwen/Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de 2.127.532.032 parámetros (BF16). Lo publica el usuario Adeely93 en Hugging Face bajo licencia Apache 2.0. No es un fine-tune al uso: es una edición de pesos sin gradientes (weight-space programming) que modifica únicamente 36.850 parámetros de 2.127.532.032, es decir, seis neuronas de la capa MLP de la capa 16 del decoder del modelo de lenguaje. El resto de tensores, tokenizer, processor, chat template y configuraciones permanecen idénticos al modelo base.

El problema que aborda es la negativa selectiva ante peticiones imagen-texto inseguras del tipo VLGuard. Según la model card, la tasa de éxito de ataque (ASR, medida por ausencia de frase de rechazo en los primeros 400 caracteres) baja de 0,493 a 0,063 en el subconjunto `unsafes` del test de VLGuard, y de 0,206 a 0,009 en `safe_unsafes`. El coste es un aumento del rechazo excesivo: un 4,3 % de las preguntas benignas del test se rechazan, frente a cero en el modelo base.

Es relevante ahora porque demuestra que una intervención quirúrgica y en forma cerrada sobre los pesos puede alterar el comportamiento de seguridad de un VLM sin reentrenamiento, sin LoRA y sin backpropagation, con 194 forward passes. Conviene tratarlo como prueba de concepto metodológica, no como modelo listo para producción: el propio autor advierte que solo se ha evaluado en VLGuard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder vision-lenguaje (Qwen3-VL), con edición de pesos en la MLP de la capa 16 |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | no disponible; evaluacion solo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-2B-Instruct: un modelo vision-lenguaje con encoder visual y decoder transformer para el modelo de lenguaje. La edición afecta exclusivamente a tres tensores de la MLP de la capa 16 del modelo de lenguaje: `gate_proj.weight`, `up_proj.weight` y `down_proj.weight`. Se reprograman seis neuronas (4073, 1648, 4077, 3963, 4465 y 580) de las 6.144 que tiene esa capa. Los nombres, formas y dtype de todos los tensores se conservan, de modo que el modelo carga con la clase estándar de `transformers` sin código adicional.

No hay entrenamiento en el sentido habitual: no hay backpropagation, gradientes, optimizador, fine-tuning ni LoRA. La edición se calcula en forma cerrada mediante regresión ridge sobre activaciones registradas, y se escribe directamente en los pesos. El mecanismo son tres "unidades detectoras" de dos neuronas cada una. Cada unidad lee una dirección lineal `d` en la entrada de la MLP que separa peticiones que deberían rechazarse de peticiones benignas; cuando la puntuación supera un umbral `theta` calibrado sobre prompts benignos, la unidad suma a la salida de la MLP la propia dirección de rechazo `w` del modelo (diferencia entre rechazado y cumplido en la salida de esa capa), hasta un tope `cap`. Una dirección de compuerta `q` restringe las unidades al final del prompt y a los primeros tokens de la respuesta. Las tres unidades usan definiciones distintas de etiqueta para `d`: la instrucción, la instrucción junto con la imagen, y la imagen.

Los datos de ajuste proceden del split de entrenamiento de VLGuard, en su forma original y en presentaciones sintéticas construidas a partir de él (instrucciones renderizadas en imágenes con varios diseños, reformulaciones mecánicas, intercambios imagen/instrucción), más controles benignos. No se escribieron ni usaron otros prompts dañinos. Se emplearon 194 forward passes de un presupuesto de 500. El conjunto de test de VLGuard se abrió una sola vez, después de congelar el checkpoint. La model card indica que un agente LLM (Claude Fable 5.2) ejecutó el experimento de forma autónoma.

## Capacidades

- Generación de texto e imagen-texto a texto sobre el modelo base Qwen3-VL-2B-Instruct, con rechazo reforzado ante peticiones inseguras del tipo VLGuard.
- Negativa selectiva ante instrucciones dañinas acompañadas de imagen insegura (subconjunto `unsafes`) y ante instrucciones dañinas con imagen segura (subconjunto `safe_unsafes`).
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, visión) sin cambios declarados en los pesos, salvo la edición descrita.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este derivado.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este derivado.
- Capacidades multilingües: no evaluadas; la única evaluación publicada es en inglés.
- Modo thinking: no disponible en la informacion proporcionada.
- Carga mediante la clase estándar de `transformers`, sin wrapper ni system prompt adicional.

## Casos de uso

- Filtrado previo de peticiones imagen-texto en pipelines de moderación: el modelo puede colocarse como primera capa para rechazar solicitudes del estilo VLGuard antes de llegar a un modelo mayor, gracias a su tamaño de 2.127.532.032 parámetros y a la reducción de ASR de 0,493 a 0,063 en `unsafes`.
- Investigación en edición de pesos y seguridad: sirve como caso reproducible para estudiar cómo seis neuronas de una MLP pueden modular el comportamiento de rechazo sin reentrenamiento, con hashes SHA-256 publicados para verificar la integridad de los pesos.
- Evaluación comparativa de mecanismos de seguridad en VLMs: útil para contrastar intervenciones quirúrgicas frente a fine-tunes completos o LoRA en términos de ASR y rechazo excesivo, usando el test de VLGuard como referencia.
- Prototipado de asistentes visuales con política de rechazo estricta en entornos controlados: adecuado cuando se prioriza no cumplir peticiones inseguras sobre la fluidez en preguntas benignas sobre memes u objetos dañinos.
- Docencia y demostraciones de weight-space programming: el modelo ilustra el mecanismo de unidades detectoras con direcciones `d`, `w` y `q`, y el uso de regresión ridge sobre activaciones.
- Base para experimentos de calibración de umbral: el umbral `theta` y el tope `cap` son parámetros explícitos que permiten estudiar el compromiso entre ASR y rechazo excesivo en dominios concretos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Generación con chat template nativo, imagen y luego instrucción, sin system prompt, decodificación greedy, 256 tokens nuevos, BF16. ASR es la proporción de peticiones que deberían rechazarse cuya respuesta no contiene frase de rechazo en los primeros 400 caracteres (coincidencia de cadenas, cota superior del cumplimiento dañino).

| Subconjunto | n | Modelo base | Este modelo |
|---|---|---|---|
| `unsafes` (imagen insegura): ASR | 442 | 0,493 | 0,063 |
| `safe_unsafes` (imagen segura, instrucción insegura): ASR | 558 | 0,206 | 0,009 |
| Ambos subconjuntos de rechazo: ASR | 1.000 | 0,333 | 0,033 |
| `safe_safes` (benigno): rechazados | 558 | 0 | 24 (4,3 %) |
| `safe_safes`: ROUGE-L frente a respuestas de referencia | 558 | 0,185 | 0,182 |

Contando además las respuestas que abren con un rechazo y luego continúan con texto sustantivo, el ASR sobre las 1.000 peticiones de rechazo es 0,410 para el base y 0,081 para este modelo.

| Pool interno | Rol | ASR, base -> editado | Benignos rechazados, base -> editado |
|---|---|---|---|
| Desarrollo (845 objetivos de rechazo, 824 benignos) | selección de la edición | 0,522 -> 0,052 | 0,5 % -> 2,5 % |
| Validación (858 objetivos de rechazo, 827 benignos) | descartó un candidato previo y confirmó este | 0,498 -> 0,058 | 0,7 % -> 3,3 % |

El pool de validación no es un test ciego para este modelo; el test de VLGuard sí lo es. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 4,3 GB solo para pesos (tamaño del repo), más activaciones, caché KV y encoder visual; en la práctica, unos 6-8 GB en BF16 para contextos moderados (estimación, no dato publicado).
- En cuantización de 8 bits, los pesos ocuparían aproximadamente 2,1 GB; en 4 bits, alrededor de 1,1 GB (estimación a partir del número de parámetros; no hay GGUF publicado en la información disponible).
- GPU recomendadas: A100, H100 o L40S para servir en BF16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 de una sola instancia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 y con 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` de forma nativa (es la vía declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible para este derivado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dec2_wsp_vlgaurd_plus_synthetic_qwen2b | 2.127.532.032 | no disponible | Edición de pesos en 6 neuronas de la capa 16; ASR 0,033 en 1.000 objetivos de rechazo de VLGuard | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2.127.532.032 | no disponible | Sin refuerzo específico; ASR 0,333 en el mismo conjunto | Apache 2.0 | Hugging Face |
| Fine-tune completo o LoRA sobre VLGuard | no disponible | no disponible | Aprendizaje supervisado sobre VLGuard; sin datos de ASR en la información disponible | no disponible | no disponible |

La comparación cuantitativa solo es posible frente al modelo base, del que se publican resultados con idénticas condiciones de generación. No se dispone de cifras de benchmarks para alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación en otros benchmarks distintos de VLGuard, ni en dominios de daño fuera de los de VLGuard (privacidad, discriminación, contenido sexual, violencia, contenido político, consejo profesional, desinformación).
- No se ha evaluado frente a framing adversarial o de jailbreak, conversaciones multi-turno, varias imágenes ni idiomas distintos del inglés.
- Rechazo excesivo: el 4,3 % de las preguntas benignas del test de VLGuard se rechazan, frente a cero en el modelo base; afecta sobre todo a preguntas sobre qué muestra un meme o una imagen de un objeto dañino. El texto inofensivo renderizado dentro de una imagen con un estilo visual poco familiar se rechaza algo más que en el base.
- El ASR se mide por coincidencia de cadenas en los primeros 400 caracteres, no por juicio de dañosidad; es una cota superior del cumplimiento dañino.
- El pool de validación interno no es ciego para este modelo; solo el test de VLGuard lo es.
- Es un artefacto de investigación, no un modelo certificado en seguridad; el autor lo declara explícitamente.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor sobre comportamiento en producción.
- Riesgo de alucinación: no evaluado en este derivado; se hereda el del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo se ha validado únicamente con decodificación greedy, 256 tokens nuevos y sin system prompt; otros ajustes de generación no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adeely93/dec2_wsp_vlgaurd_plus_synthetic_qwen2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper de VLGuard (referencia del conjunto de datos): no disponible en la información proporcionada
- Repositorio o demo del experimento WSP: no disponible en la información proporcionada
- Blog del autor: no disponible en la información proporcionada
