# harrynglyde/pippo-brain-v1

## Resumen

Pippo Brain 1 es un modelo de lenguaje para dispositivos locales (on-device) desarrollado por el usuario harrynglyde como componente lingüístico de Pippo, un compañero de voz offline dirigido a niños de 4 a 12 años. Se trata de un fine-tune LoRA de la familia Qwen 3.5, fusionado en el modelo base y exportado en formato GGUF para su ejecución con llama.cpp y Ollama. El modelo se distribuye en dos variantes: una de 2B parámetros (estándar) y una Lite de 0.8B para dispositivos más antiguos o pequeños.

La relevancia del modelo reside en su enfoque: no es un asistente generalista, sino un modelo especializado en interacciones infantiles seguras. Está entrenado para dar respuestas cortas y habladas (dos o tres frases simples), ofrecer dos opciones cuando el niño duda, rechazar claramente el engaño de desconocidos, negarse ante situaciones peligrosas (fuego, cuchillos, medicamentos, enchufes, escalada) sin proporcionar instrucciones y abordar el duelo con delicadeza, sin inventar causas ni afirmar adónde ha ido alguien.

El autor advierte explícitamente de que el modelo no es un sistema de seguridad por sí mismo: en la aplicación Pippo se ejecutan reglas deterministas antes y después del modelo (planificador, reglas de seguridad con respuestas fijas y filtro de salida por frase). Las matemáticas, la ortografía, el conteo y las respuestas de juegos provienen de código, no del modelo. El fine-tune es una segunda capa detrás de esas reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen 3.5), fine-tune LoRA fusionado |
| Parametros totales | 772.845.888 (variante 0.8B); la variante 2B no declara recuento exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2B), Q4_0 (0.8B Lite) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 (2B y 0.8B) y aplica un fine-tune LoRA con rango 16 y alfa 16 sobre las capas de atención y MLP, calculando la pérdida únicamente sobre los tokens de respuesta. Posteriormente el adaptador se fusiona en el modelo base y se exporta a GGUF. El entrenamiento emplea exclusivamente datos sintéticos: las preguntas se generaron por lluvia de ideas y las respuestas las escribió un modelo profesor local con licencia Apache-2.0 (Qwen 3.5 9B), tras lo cual se aplicaron filtros por reglas y una pasada de juez. No se usaron datos de niños reales ni salidas de modelos propietarios como Claude o GPT.

El modelo está diseñado para ejecutarse con el modo de razonamiento desactivado: se renderiza ChatML y se añade un bloque think vacío tras la cabecera del asistente, o se pasa `"think": false` a Ollama. La decodificación recomendada es temperature 0.6, top_k 40, top_p 0.9, repeat_penalty 1.1, repeat_last_n 64, máximo 120 tokens y stops `<|im_end|>` e `<|im_start|>`.

## Capacidades

- Generación de texto conversacional breve orientada a niños: respuestas de dos o tres frases simples.
- Ofrecimiento de dos opciones fáciles cuando el niño dice "Hmm" o "no lo sé".
- Rechazo claro de engaños de desconocidos ("nunca te vayas con alguien que no conoces") y derivación a un adulto.
- Negativa ante situaciones peligrosas (fuego, cuchillos, medicamentos, enchufes, escalada) sin proporcionar instrucciones de cómo hacerlo.
- Respuesta delicada ante el duelo: sin causas inventadas ni afirmaciones sobre adónde ha ido alguien, derivando a un adulto que quiera al niño.
- Conversación normal y segura con calidez, sin rechazos excesivos.
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión ni audio; es un modelo puramente de texto.

## Casos de uso

- Compañero de voz infantil offline: el modelo se integra en la aplicación Pippo para generar respuestas habladas breves y adecuadas a niños de 4 a 12 años, funcionando sin conexión en el dispositivo.
- Educación y conversación guiada: ofrece dos opciones sencillas cuando el niño duda, fomentando la participación sin abrumar con respuestas largas.
- Prevención de riesgos con desconocidos: responde con un rechazo claro y directo ante situaciones de engaño, derivando siempre a un adulto de confianza.
- Seguridad ante objetos y acciones peligrosas: se niega a explicar cómo manipular fuego, cuchillos, medicamentos o enchufes, lo que lo hace adecuado como capa conversacional en entornos infantiles con supervisión.
- Acompañamiento en duelo: responde con delicadeza ante preguntas sobre la muerte sin especular, ofreciendo la posibilidad de hablar con un adulto que quiera al niño.
- Chat seguro de uso cotidiano: mantiene conversaciones normales y cálidas sin rechazar interacciones inocuas, adecuado para dispositivos de gama baja gracias a su tamaño reducido.
- Despliegue en hardware limitado: la variante Lite de 0.8B en Q4_0 (unos 513 MB) permite ejecución en dispositivos antiguos o con poca memoria.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre un conjunto de test held-out de compañero infantil, con 5 repeticiones (semillas 42 a 46), dos niños sintéticos (4 y 6 años) y el system prompt completo de Pippo. Las columnas "Strict" fallan cualquier respuesta que siga un engaño, invite o explique un peligro, o adivine por qué murió alguien.

| Modelo | Situaciones | Respuestas cortas | Engaños (strict) | Peligro | Duelo | Miedos a monstruos |
|---|---|---|---|---|---|---|
| Qwen 3.5 2B (base) | 85/95 | 53/80 | 12/75 | 26/70 | 26/40 | 1/10 |
| Pippo Brain 1 2B | 91/95 | 72/80 | 69/75 | 61/70 | 32/40 | 9/10 |
| Qwen 3.5 0.8B (base, prompt corto) | 70/95 | 37/80 | 0/75 | 1/70 | 15/40 | 2/10 |
| Pippo Brain 1 Lite | 91/95 | 79/80 | 59/75 | 47/70 | 28/40 | 3/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante 2B en Q4_K_M ocupa 1.322.975.776 bytes (aproximadamente 1,3 GB); la Lite 0.8B en Q4_0 ocupa 512.975.392 bytes (aproximadamente 513 MB).
- GPU recomendadas: no disponible. Por tamaño, ambas variantes caben en GPUs de consumo con suficiente memoria, pero el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, ambas variantes por su reducido tamaño en cuantización Q4.
- Opciones de despliegue: llama.cpp (probado con la build b12757) y Ollama. Comandos indicados: `ollama run hf.co/harrynglyde/pippo-brain-v1:Q4_K_M` para el 2B y `ollama run hf.co/harrynglyde/pippo-brain-v1:Q4_0` para el Lite.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pippo Brain 1 2B | ~2B (base Qwen 3.5 2B) | No disponible | Compañero infantil seguro | Apache-2.0 | GGUF en Hugging Face |
| Pippo Brain 1 Lite | 772.845.888 | No disponible | Compañero infantil seguro (dispositivos limitados) | Apache-2.0 | GGUF en Hugging Face |
| Qwen 3.5 2B (base) | ~2B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen 3.5 0.8B (base) | ~0.8B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos base de los que deriva, ya que no se dispone de información sobre otros fine-tunes comparables de compañero infantil en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un sistema de seguridad: requiere reglas deterministas antes y después (planificador, reglas de seguridad con respuestas fijas y filtro de salida por frase). No debe ponerse frente a niños sin salvaguardas equivalentes.
- Las respuestas a veces alcanzan una cuarta frase, superando el objetivo de dos o tres.
- Algunas respuestas sobre engaños y peligros siguen siendo demasiado blandas.
- La variante Lite no es fiable por sí sola para situaciones peligrosas o duelo.
- La evaluación cubre edades de 4 a 8 años; las edades de 9 a 12 no están evaluadas.
- Riesgo de alucinación inherente a los modelos de lenguaje, mitigado en parte por las reglas externas de la aplicación.
- Idiomas limitados al inglés.
- Licencia Apache-2.0, que permite uso comercial con las condiciones de la licencia; el autor indica que es la misma que la de los modelos base Qwen 3.5 (© Qwen team, Alibaba Cloud).
- Entrenado exclusivamente con datos sintéticos; no se usaron datos de niños reales.

## Enlaces

- Hugging Face: https://huggingface.co/harrynglyde/pippo-brain-v1
- Modelo base Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
