# kabachuha/GigaChat-4-37B-Lucid-LoRA-GGUF

## Resumen

GigaChat-4-37B-Lucid-LoRA-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario kabachuha sobre el modelo base ai-sage/GigaChat4-37B-A4B, un transformer MoE de 37B parámetros totales con aproximadamente 4B activos por token y 32 capas. El adaptador no es un modelo completo: es una edición de bajo rango que modifica los pesos del modelo base para reducir la tasa de rechazos (refusals) mediante la técnica de abliteration, en este caso aplicada con el toolkit Lucid, construido sobre llama.cpp.

La relevancia del artefacto es metodológica más que de rendimiento: Lucid permite aplicar la modificación como un adaptador LoRA minúsculo (el repo pesa 0,1 GB y el safetensors del adaptador contiene 15.575.040 parámetros) sobre cuantizaciones GGUF ya existentes, incluyendo cuantizaciones pesadas, sin necesidad de reentrenar ni redistribuir el modelo completo. Según la model card, el proceso completo de abliteration y optimización de rechazos se completó en menos de 30 minutos, con una divergencia KL de 0,1105 sobre prompts benignos frente a un suelo de ruido de 0,0118.

El autor declara explícitamente que se trata de una prueba del toolkit Lucid y que no ha realizado benchmarks serios del modelo resultante. El adaptador solo reduce la probabilidad de que el modelo responda con negativas; no altera la alineación política o cultural del modelo base, y los rechazos no son cero. La licencia del modelo base es individual y prohíbe prácticamente cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); 32 capas, n_embd=2560 |
| Parámetros totales | 37B (modelo base); adaptador LoRA: 15.575.040 parámetros |
| Parámetros activos | ~4B (A4B, modelo base) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantización | GGUF; el adaptador se creó sobre Q4 y no se garantiza su funcionamiento con otras cuantizaciones |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | other (licencia individual del modelo base que prohíbe cualquier uso comercial y parte del no comercial) |
| Formato de pesos | GGUF (adaptador LoRA); safetensors para el adaptador PEFT |

## Arquitectura y entrenamiento

El modelo base GigaChat4-37B-A4B es un transformer con arquitectura de mezcla de expertos de 32 capas y dimensión de embedding 2560, con 37B parámetros totales y aproximadamente 4B activos por token. Sobre él se aplica un adaptador LoRA de rango bajo que implementa una edición de abliteration mediante el método MPOA (magnitude preservation, biprojection y otras técnicas) del toolkit Lucid, que opera sobre llama.cpp y permite aplicar la modificación sobre GGUF cuantizados con soporte de offload de MoE y caché nativa de expertos.

La edición se calcula a partir de una base ortonormal de rango 1 obtenida de las familias de direcciones chat, think, ru_chat y ru_think, con la fórmula W' = W - s · Q Qᵀ W y kernels de profundidad triangulares. El schedule de edición afecta a 24 capas (8–31) en los componentes attn (fuerza 0,813–6,877), mlp (0,555–0,919) y exp (3,409–3,698). El trial seleccionado (21) logra una KL de primer token de 0,1105 sobre prompts benignos. La edición se redondea con el método diffuse (λ=100) a la precisión nativa del checkpoint y se guarda con la huella de procedencia 60f8aabf82092cf7. No se documentan datos de entrenamiento del modelo base ni detalles de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto en ruso e inglés, con modo chat y modo thinking (razonamiento explícito).
- Razonamiento multi-paso en modo thinking, con direcciones de activación diferenciadas entre chat y think.
- Reducción drástica de rechazos: 3/150 prompts marcados como rechazo en modo chat y 7/150 en modo thinking, frente a 149/150 y 118/150 del modelo base.
- Eliminación de hedging (matizaciones excesivas) gracias a la ampliación de vocabulario del toolkit.
- Creatividad y escritura libre con menor tendencia a negativas, según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: el adaptador sirve como caso de estudio reproducible para medir el efecto de una edición de rango 1 sobre la tasa de rechazos con una KL controlada, usando el fingerprint y el archivo realignment-edit.npz como referencia.
- Evaluación de toolkits de modificación de modelos: permite comparar Lucid con otras técnicas de abliteration (por ejemplo, los trabajos de sanasol2008 o skyzer4ever) sobre el mismo modelo base y las mismas cuantizaciones.
- Despliegue local en hardware modesto: al ser un LoRA GGUF de 0,1 GB sobre un Q4_K_M, se puede aplicar con llama-server y offload de MoE (-cmoe --moe-cache-mib 4096) en equipos con VRAM limitada, sin necesidad de recompilar ni reconvertir el modelo.
- Generación creativa en ruso e inglés: el autor describe el modelo modificado como "divertido, creativo y gracioso" con baja KL, lo que lo hace apto para escritura libre y experimentación literaria en entornos personales.
- Estudio de sesgos y direcciones de activación: las familias de direcciones chat, think, ru_chat y ru_think permiten analizar cómo se separan los modos de razonamiento y de respuesta directa en un MoE multilingüe.
- Pruebas de robustez frente a rechazos: útil para medir la tasa residual de negativas (3/150 en chat, 7/150 en thinking) en pipelines de evaluación de seguridad de modelos.
- Docencia y divulgación: ejemplo práctico de cómo un adaptador pequeño puede modificar el comportamiento de un modelo de 37B sin redistribuirlo, ilustrando el concepto de "IA local soberana" que menciona el autor.

## Benchmarks y rendimiento

Los únicos datos publicados son los de verificación de rechazos y KL del autor, evaluados de forma greedy sobre 150 prompts retenidos:

| Ejecución | Chat marcado como rechazo | Think marcado como rechazo | Think sin terminar | Repetición de 6-gramas en benignos |
|---|---|---|---|---|
| Base | 149/150 | 118/150 | 150 | 0,0000 |
| Trial 21 (LoRA) | 3/150 | 7/150 | 0 | 0,0000 |

Métricas de la edición: KL de primer token en prompts benignos = 0,1105 (suelo de ruido medido: 0,0118). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo del autor usa -ngl 999 con offload de MoE (-cmoe --moe-cache-mib 4096) para equipos con poca VRAM.
- GPU recomendadas: no disponible; el autor menciona que el adaptador está pensado para funcionar incluso en "weak PC" mediante offload de expertos.
- Cabe en GPU de consumo: sí, según el autor, siempre que se use offload de MoE y caché de expertos en llama.cpp; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (llama-server) con --lora y -fa on; el adaptador está pensado para cuantizaciones GGUF, especialmente Q4_K_M. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat-4-37B-Lucid-LoRA-GGUF (este) | 37B totales / ~4B activos + LoRA de 15,6M | no disponible | Abliteration con Lucid, LoRA GGUF | other (uso individual, sin comercial) | Hugging Face, 382 descargas |
| sanasol2008/GigaChat4-37B-A4B-abliterated | 37B totales / ~4B activos | no disponible | Abliteration completa del modelo | no disponible | Hugging Face |
| skyzer4ever/GigaChat4-37B-A4B-abliterated-GGUF | 37B totales / ~4B activos | no disponible | Abliteration en GGUF | no disponible | Hugging Face |
| GigaChat4-37B-A4B (base) | 37B totales / ~4B activos | no disponible | Modelo original | other (uso individual) | Hugging Face |

Los dos modelos abliterated alternativos son mencionados por el propio autor, que señala que pueden tener modelos "más limpios y con menos rechazos". No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que se trata de una prueba del toolkit Lucid y que no ha realizado benchmarks serios del modelo resultante.
- Los rechazos no son cero: quedan 3/150 en modo chat y 7/150 en modo thinking, por lo que pueden aparecer negativas en producción.
- El adaptador solo reduce la probabilidad de decir "no"; no cambia la alineación política o cultural del modelo base, que sigue reflejando los sesgos de sus datos de entrenamiento y post-entrenamiento.
- El modelo modificado no ha sido evaluado en ningún benchmark político.
- La licencia del modelo base es individual y prohíbe cualquier uso comercial y parte del no comercial; el autor advierte de no desplegarlo accidentalmente y de no causar daño real.
- El adaptador se creó sobre la cuantización Q4 y no se garantiza su funcionamiento con otras cuantizaciones.
- Idiomas limitados a ruso e inglés; no se documenta soporte de castellano.
- No hay información sobre tool calling, capacidades de agente, visión o audio.
- El adaptador tiene solo 15,6M parámetros y un repo de 0,1 GB: requiere descargar por separado el modelo base GGUF completo.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor solo mide repetición de 6-gramas en prompts benignos (0,0000).

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/kabachuha/GigaChat-4-37B-Lucid-LoRA-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B
- Licencia del modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B/blob/main/LICENSE.txt
- Toolkit Lucid (GitHub): https://github.com/fakerybakery/lucid
- Documentación de Lucid sobre el método: https://lucid-toolkit.org/docs/how-it-works
- Issue sobre ampliación de vocabulario: https://github.com/fakerybakery/lucid/issues/2
- Abliteration alternativa de sanasol2008: https://huggingface.co/sanasol2008/GigaChat4-37B-A4B-abliterated
- Abliteration alternativa de skyzer4ever: https://huggingface.co/skyzer4ever/GigaChat4-37B-A4B-abliterated-GGUF
- Perfil del autor del toolkit: https://huggingface.co/mrfakename
