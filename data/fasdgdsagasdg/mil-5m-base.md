# fasdgdsagasdg/mil-5m-base

## Resumen

MIL-5M-Base es un modelo de lenguaje autoregresivo compacto de 5.033.216 parámetros (~5,03 M) desarrollado por Veyra AI (publicado en Hugging Face bajo la cuenta `fasdgdsagasdg`, con la model card referenciando el identificador `veyrai/mil-5m-base`). Está entrenado desde cero sobre textos en turco e inglés y sigue la arquitectura Llama, implementada como `LlamaForCausalLM` en la librería Transformers. Su propósito no es competir con modelos generativos de gran escala, sino servir como punto de partida reproducible para investigación en modelos de lenguaje compactos, ajuste fino, cuantización y experimentación con bajo coste computacional.

El modelo se ha preentrenado sobre 3.000 millones de tokens durante 22.888 pasos, alcanzando una pérdida final de entrenamiento en el rango aproximado de 2,78 a 2,86. Con 6 capas, un tamaño oculto de 256 y un vocabulario de 4.096 tokens, el checkpoint ocupa alrededor de 20,1 MB, lo que permite ejecutarlo en CPU a velocidades de entre 100 y 153 tokens por segundo en float32 según las pruebas del autor. Es, por tanto, un modelo pensado para entornos con recursos muy limitados y para estudiar dinámicas de entrenamiento y generación a pequeña escala.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos "from scratch" de tamaño mínimo que sirven como bancos de pruebas didácticos y como base para experimentos de eficiencia (cuantización, destilación, ajuste con instrucciones). No obstante, al ser un modelo base sin ajuste supervisado ni instrucciones, sus capacidades prácticas de generación son limitadas y no debe evaluarse con los mismos criterios que un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only causal |
| Parametros totales | 5.033.216 (~5,03 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no especifica ventana de contexto) |
| Tipos de cuantizacion | no disponible (el autor menciona que es apto para cuantización, sin detallar tipos) |
| Idiomas soportados | Turco e inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers); no se indica GGUF ni otros formatos |
| Capas | 6 |
| Tamano oculto (hidden size) | 256 |
| Tamano de vocabulario | 4.096 |
| Tamano del modelo | ~20,1 MB |
| Tokens de entrenamiento | 3.000 millones (3.00B) |
| Pasos de entrenamiento | 22.888 |
| Perdida final de entrenamiento | ~2,78–2,86 |

## Arquitectura y entrenamiento

MIL-5M-Base es un transformer decoder-only de tipo causal con arquitectura Llama, compuesto por 6 capas, un tamaño oculto de 256 y un vocabulario de 4.096 tokens. Se entrenó desde cero (from-scratch pre-training), sin transferencia de pesos desde ningún modelo preexistente, sobre un corpus de 3.000 millones de tokens en turco e inglés. El entrenamiento se extendió durante 22.888 pasos y concluyó con una pérdida de aproximadamente 2,78–2,86, un valor coherente con un modelo de muy baja capacidad que ha aprendido estadísticas básicas del lenguaje pero no representaciones ricas.

La model card no detalla la composición exacta del dataset, la proporción entre turco e inglés, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o variantes de atención eficiente. El modelo se presenta explícitamente como un base language model sin instruction tuning ni SFT, orientado a servir de base para futuros trabajos de ajuste fino, cuantización y optimización.

## Capacidades

- Generación de texto por continuación de prompt (text completion) en turco e inglés.
- Modelado de lenguaje causal: cálculo de probabilidades y perplejidad sobre secuencias.
- Entrenamiento y ajuste fino posteriores (fine-tuning) gracias a su reducido tamaño y a su integración con Transformers.
- Ejecución en CPU con velocidades reportadas de 100–153 tokens/s en float32 para prompts cortos.
- Ejecución en GPU con aceleración (el autor indica soporte de CUDA y uso de bfloat16 en GPU).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües limitadas a turco e inglés, sin datos de calidad por idioma.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: sirve para reproducir y estudiar el pipeline completo de preentrenamiento de un transformer causal con recursos mínimos, analizando curvas de pérdida y dinámicas de convergencia.
- Banco de pruebas para cuantización: al ocupar ~20 MB, permite experimentar con cuantización a int8, int4 o formatos GGUF y medir el impacto en perplejidad y velocidad sin necesidad de hardware especializado.
- Generación de texto en dispositivos embebidos o de bajos recursos: su tamaño permite desplegarlo en CPU y en entornos sin GPU para tareas de autocompletado o continuación de texto de baja exigencia.
- Base para ajuste fino con instrucciones: investigadores pueden aplicar SFT sobre este checkpoint para estudiar cómo un modelo de 5 M de parámetros responde a datasets de instrucciones y qué límites aparecen en tareas de seguimiento de instrucciones.
- Experimentos de destilación: puede actuar como alumno en pipelines de destilación desde modelos mayores, evaluando la transferencia de conocimiento hacia arquitecturas mínimas.
- Evaluación de tokenizadores para turco e inglés: con un vocabulario de 4.096 tokens, sirve para analizar la eficiencia de tokenización en turco (lengua aglutinante) frente al inglés y su efecto en la pérdida.
- Pruebas de infraestructura de despliegue: útil para validar pipelines de serving (Transformers, text-generation-inference) con modelos pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida final de entrenamiento (~2,78–2,86) y una velocidad de inferencia en CPU de aproximadamente 100–153 tokens/s en float32 para prompts cortos. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de perplejidad sobre conjuntos de validación externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (el checkpoint pesa ~20,1 MB); en bfloat16 en GPU, el uso de memoria es mínimo (del orden de decenas de MB incluyendo activaciones).
- GPU recomendadas: cualquier GPU moderna es sobradamente suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una GPU de gama baja es suficiente.
- Cabe en cualquier GPU de consumo y también en CPU. El autor reporta inferencia en CPU a 100–153 tokens/s en float32 para prompts cortos.
- Opciones de despliegue: Transformers (PyTorch) es el soporte oficial documentado; la model card menciona compatibilidad con text-generation-inference y endpoints. No se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque el formato safetensors y la arquitectura Llama facilitan su conversión.
- Latencia y throughput: throughput reportado de 100–153 tokens/s en CPU (float32, prompts cortos); no se documentan cifras en GPU ni latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. A continuación se ofrece una comparación estructural basada únicamente en datos verificables de esta ficha; los datos de los modelos alternativos no están disponibles en la información recibida, por lo que se marcan como "no disponible".

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MIL-5M-Base | ~5,03 M | no disponible | Turco, inglés | no disponible | safetensors |
| Alternativa de ~5 M (p. ej. modelos didácticos tipo TinyStories) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa de ~10–50 M (modelos compactos de investigación) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni instruction tuning: no está optimizado como asistente conversacional y puede no seguir instrucciones de forma fiable.
- La coherencia temática en textos largos es limitada, según reconoce el propio autor.
- Rendimiento limitado en razonamiento complejo y en tareas que requieren conocimiento factual; alta probabilidad de alucinación y de texto incoherente.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso en tareas con entradas largas.
- La composición del dataset de entrenamiento no está detallada, por lo que no pueden evaluarse sesgos ni la calidad de la cobertura lingüística en turco e inglés.
- El tamaño del vocabulario (4.096 tokens) es reducido, lo que puede penalizar la eficiencia de tokenización, especialmente en turco.
- La pérdida final (~2,78–2,86) es alta en términos absolutos, indicativa de la baja capacidad del modelo; no debe interpretarse como un modelo listo para producción.
- El identificador del repositorio en la model card (`veyrai/mil-5m-base`) difiere del ID de Hugging Face (`fasdgdsagasdg/mil-5m-base`), lo que puede generar confusión al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/fasdgdsagasdg/mil-5m-base
- Repositorio referenciado en la model card: https://huggingface.co/veyrai/mil-5m-base
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
