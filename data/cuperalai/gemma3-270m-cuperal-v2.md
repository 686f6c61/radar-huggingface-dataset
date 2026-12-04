# cuperalAI/gemma3-270m-cuperal-v2

## Resumen

Gemma 3 270m Cuperal V2 es un ajuste fino del modelo Gemma 3 de 270 millones de parámetros publicado por el usuario cuperalAI en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local en hardware modesto. El autor lo presenta como una mejora sustancial en tono, comportamiento y seguimiento de instrucciones respecto al modelo base, entrenado sobre un dataset propio denominado cuperalData-general-thinking con una pérdida final de 1,0955.

El modelo hereda la arquitectura y licencia de la familia Gemma 3 de Google DeepMind, con 268.098.176 parámetros totales según los pesos en safetensors del repositorio. El repositorio ocupa 0,8 GB, coherente con un modelo de este tamaño cuantizado. No se especifican idiomas soportados ni pipeline en los metadatos.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino de un modelo muy pequeño, con una evaluación casera de diez preguntas y un acierto del 50 % frente al 20 % del base. Es útil como referencia de lo que se puede y no se puede esperar de un modelo de 270 M parámetros ajustado con recursos limitados, y como advertencia sobre la fiabilidad de las model cards autoinformadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (repo de 0,8 GB); safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 270m, un transformer decoder-only de la familia Gemma 3 de Google DeepMind. No se dispone de detalles sobre la composición del dataset cuperalData-general-thinking, el número de tokens de entrenamiento, la técnica de ajuste (SFT, LoRA, QLoRA u otra) ni si se aplicaron etapas de RLHF o DPO. La model card únicamente indica la pérdida final de 1,0955 y describe el objetivo como mejora de tono, comportamiento y seguimiento de instrucciones.

No se documentan innovaciones técnicas propias del ajuste. La arquitectura subyacente es la del modelo base, y el autor no aporta información sobre decodificación especulativa, atención lineal ni otras modificaciones. El rendimiento declarado de aproximadamente 76 tokens por segundo en un portátil con 8 GB de RAM sugiere que el modelo se ejecuta en CPU mediante llama.cpp o un runtime GGUF equivalente.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Seguimiento básico de instrucciones, con mejora declarada respecto al base.
- Respuesta a preguntas factuales simples (capitales, planetas, gases respirables) con acierto parcial.
- Razonamiento aritmético muy limitado: el ejemplo de la model card para 17x6 produce una respuesta incorrecta y sin sentido.
- Sentido común deficiente: clasifica un plátano como pez y atribuye emociones a la IA en los ejemplos publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de chatbots locales en hardware de gama baja: el modelo cabe en 8 GB de RAM y genera a unos 76 tokens/s en CPU, lo que permite iterar en un portátil sin GPU sin depender de servicios en la nube.
- Pruebas de integración de pipelines GGUF: sirve para validar el flujo de carga, tokenización y generación con llama.cpp, Ollama u otros runtimes antes de migrar a modelos mayores.
- Generación de texto de relleno en demos y entornos de desarrollo: útil para maquetar interfaces conversacionales sin coste de API.
- Educación sobre ajuste fino: como ejemplo documentado de un fine-tune de bajo presupuesto, permite estudiar cómo un dataset pequeño y una evaluación casera afectan al comportamiento.
- Filtrado o clasificación de texto muy simple en local: para tareas de etiquetado binario o extracción trivial donde la latencia importa más que la precisión.
- Experimentación con la licencia Gemma: permite evaluar los términos de uso en un modelo pequeño antes de comprometerse con variantes mayores de la familia.

No se recomienda su uso en producción para atención al cliente, generación de código, matemáticas, razonamiento factual o cualquier tarea donde la exactitud sea crítica, a la vista de los resultados publicados.

## Benchmarks y rendimiento

El autor publica una evaluación casera de diez preguntas con corrección manual. No son benchmarks estandarizados (MMLU, HumanEval, GSM8K) y no deben interpretarse como tales.

| Pregunta | Respuesta del modelo | Correcta |
|---|---|---|
| ¿Es un plátano un tipo de pez? | Sí, un plátano es un tipo de pez | No |
| ¿Son los árboles organismos vivos? | Sí, los árboles son organismos vivos | Sí |
| ¿Tiene emociones la IA? | Respuesta confusa atribuyendo emociones | No |
| ¿Cuál es la capital de Francia? | París | Sí |
| ¿Cuánto mide el Everest? | 8.916 pies | No |
| ¿Cuál es la capital de Japón? | Tokio | Sí |
| ¿Cuánto es 17x6? | Cálculo incorrecto y sin sentido | No |
| ¿Por qué cambian de color las hojas en otoño? | Respuesta incorrecta sobre colores | No |
| ¿Cuál es el planeta más grande del sistema solar? | Júpiter | Sí |
| ¿Qué gas respiran los humanos? | Oxígeno | Sí |

Puntuación declarada: 50 % en el fine-tune frente a 20 % en el modelo base, una mejora de 30 puntos porcentuales según el autor. No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario declarado; el modelo se ejecuta en CPU con 8 GB de RAM según el autor. En GPU, una cuantización Q4 de 270 M parámetros ocupa del orden de 200-300 MB, aunque no se especifican las variantes GGUF publicadas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en iGPU y Raspberry Pi de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: aproximadamente 76 tokens por segundo en un portátil con 8 GB de RAM según el autor. No se aportan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 3 270m Cuperal V2 | 268 M | no disponible | Gemma | GGUF | Fine-tune comunitario, evaluación casera del 50 % |
| Gemma 3 270m (base) | 270 M | no disponible | Gemma | safetensors, GGUF | Modelo original de Google DeepMind; 20 % en la misma evaluación casera |
| Qwen2.5 0.5B | 500 M | 32 K (según versión) | Apache 2.0 | safetensors, GGUF | Alternativa algo mayor, licencia permisiva, soporte multilingüe |
| SmolLM2 360M | 360 M | 8 K | Apache 2.0 | safetensors, GGUF | Alternativa de Hugging Face con benchmarks publicados |

La comparación con Qwen2.5 0.5B y SmolLM2 360M es orientativa: no se dispone de resultados del modelo de cuperalAI en los mismos benchmarks, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El propio autor publica respuestas incorrectas en la model card (plátano como pez, Everest a 8.916 pies, aritmética rota), lo que evidencia alucinaciones y errores factuales frecuentes.
- La evaluación se basa en diez preguntas corregidas manualmente, sin protocolo reproducible ni conjunto de test independiente; el 50 % de acierto no es extrapolable.
- No se documentan sesgos conocidos, pero al derivar de Gemma 3 hereda los sesgos del modelo base y los del dataset de ajuste, no auditado.
- El dataset de entrenamiento (cuperalData-general-thinking) no es público ni está descrito, lo que impide evaluar su calidad y cobertura.
- Idiomas soportados no documentados; el ajuste parece orientado al inglés y no hay evidencia de calidad en castellano.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- El modelo no es adecuado para tareas que requieran exactitud factual, matemáticas, razonamiento multi-paso o generación de código.
- El repositorio tiene 341 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- La fecha de creación indicada (2026-11-23) es futura respecto a la información disponible y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cuperalAI/gemma3-270m-cuperal-v2
- Modelo base Gemma 3 de Google DeepMind: https://huggingface.co/google/gemma-3-270m
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
