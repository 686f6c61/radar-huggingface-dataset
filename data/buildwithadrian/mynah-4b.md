# BuildWithAdrian/Mynah-4B

## Resumen

Mynah 4B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, desarrollado por BuildWithAdrian, especializado en la generación de publicaciones, respuestas y citas para la red social X (antes Twitter). El modelo parte de una arquitectura transformer de 4.660 millones de parámetros y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su propuesta de valor es concreta: escribir texto con un registro humano y conciso, alejado del tono explicativo y "útil" que caracteriza a los asistentes generalistas.

El ajuste se realizó sobre 36.000 publicaciones y respuestas reales de X, lo que le confiere un estilo breve y directo. Según la model card, en una prueba comparativa de 142 peticiones idénticas, un juez automático identificó como reales las publicaciones de Mynah en el 56 % de los casos, frente al 36 % de Claude Opus 5.5 y el 23 % de ChatGPT. Estos datos proceden del propio autor y deben interpretarse con cautela, ya que el margen de error ronda los seis puntos porcentuales.

El modelo está pensado para ejecutarse en local: las versiones cuantizadas en GGUF y MLX ocupan entre 2,4 y 4,6 GB, por lo que cabe en portátiles con 8 GB de memoria. Es relevante ahora porque demuestra que un ajuste fino pequeño y muy específico puede superar a modelos frontera en una tarea de nicho, a un coste de inferencia mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 8-bit, MLX 4-bit |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-4B, un transformer denso de 4.660 millones de parámetros. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO, ni el número total de tokens de entrenamiento. El corpus declarado son 36.000 publicaciones y respuestas de X, lo que sugiere un ajuste de instrucciones orientado a estilo y formato más que a conocimiento factual.

La innovación principal no es arquitectónica sino de datos y de comportamiento: el modelo aprende a "decir la cosa y parar", evitando los cierres explicativos y las lecciones que los asistentes generalistas añaden por defecto. La model card recomienda explícitamente temperatura 1.0 y top-p 0.95 con el resto de parámetros desactivados, y advierte de que configuraciones más conservadoras hacen que el modelo suene como cualquier otro.

## Capacidades

- Generación de publicaciones nuevas para X a partir de una petición breve del usuario.
- Redacción de respuestas (replies) cuando se le proporciona la publicación original.
- Redacción de citas (quote posts).
- Imitación de estilo personal: acepta publicaciones de ejemplo del usuario para ajustar el registro.
- Salida concisa y de longitud corta, adecuada para el formato de la plataforma.
- Generación estocástica: produce variantes distintas en cada ejecución, pensada para elegir la mejor.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Gestión de cuentas corporativas en X: el modelo redacta publicaciones de anuncio, lanzamiento o hito a partir de notas internas, manteniendo un tono breve y sin relleno corporativo.
- Redacción de respuestas a menciones: dado el texto de la publicación original, genera una réplica directa, útil para equipos de social media que gestionan volumen alto.
- Creación de contenido para fundadores y perfiles personales: imita el estilo del usuario a partir de unas pocas publicaciones de ejemplo, lo que reduce el tiempo de edición.
- Generación de variantes para pruebas A/B: al ser estocástico, permite producir varias versiones de una misma publicación y seleccionar la de mayor engagement.
- Herramientas de escritura integradas en clientes de X: su tamaño (2,8 GB en Q4_K_M) permite empaquetarlo en aplicaciones de escritorio o extensiones que funcionan sin conexión.
- Prototipado de asistentes de copywriting social: sirve como base para ajustes posteriores en otros idiomas o marcas, gracias a su licencia Apache 2.0 y a su reducido coste de inferencia.
- Demostraciones de generación de texto en local: útil para docencia o investigación sobre detección de texto generado, ya que la propia model card plantea la prueba del juez.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la prueba de "fooled the judge" descrita en la model card, con 142 peticiones idénticas por modelo:

| Modelo | Porcentaje de publicaciones tomadas por reales |
|---|---|
| Mynah 4B | 56 % |
| Claude Opus 5.5 | 36 % |
| ChatGPT (gpt-chat-latest) | 23 % |

El 50 % equivale a adivinar; el margen de error es de aproximadamente seis puntos porcentuales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 9,3 GB en bf16; aproximadamente 4,6 GB en GGUF Q8_0; unos 2,8 GB en GGUF Q4_K_M; 4,5 GB en MLX 8-bit; 2,4 GB en MLX 4-bit.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para bf16 (RTX 3080/4080/4090, A10, L4, A100, H100). Para cuantizaciones pequeñas basta una GPU de 4-8 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB en bf16 y en portátiles de 8 GB con Q4_K_M o MLX 4-bit.
- Opciones de despliegue: transformers, Ollama (con el repo GGUF), llama.cpp, LM Studio, MLX y vLLM, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mynah 4B | 4,66 B | no disponible | Apache 2.0 | Publicaciones para X |
| Qwen3.5-4B (base) | 4 B aprox. | no disponible | no disponible | Propósito general |
| Claude Opus 5.5 | no disponible | no disponible | propietaria | Propósito general |
| ChatGPT (gpt-chat-latest) | no disponible | no disponible | propietaria | Propósito general |

La comparación relevante es con su modelo base: Mynah sacrifica amplitud de conocimiento y multilingüismo a cambio de un estilo muy específico. Frente a los modelos propietarios, la ventaja es el coste cero de inferencia y la ejecución local; la desventaja, la ausencia de capacidades generales.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano.
- Entrenado con 36.000 publicaciones de X, por lo que puede reproducir sesgos, jerga y tics de esa plataforma, incluidos los de la muestra concreta elegida por el autor.
- Riesgo de alucinación en datos factuales: es un modelo de estilo, no una fuente de información verificada.
- La evaluación la firma el propio autor y se basa en un juez automático con 142 peticiones; no es una validación independiente.
- Longitud de contexto no documentada; no se recomienda para entradas largas.
- Requiere configuración de muestreo específica (temperatura 1.0, top-p 0.95); con otros valores pierde el estilo que lo caracteriza.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3.5-4B.
- El servicio en mynah-ai.dev está anunciado pero no disponible en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildWithAdrian/Mynah-4B
- Versión GGUF: https://huggingface.co/BuildWithAdrian/Mynah-4B-GGUF
- Versión MLX 8-bit: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-4bit
- Ejemplos de peticiones: https://huggingface.co/BuildWithAdrian/Mynah-4B/blob/main/docs/EXAMPLES.md
- Guía de uso: https://huggingface.co/BuildWithAdrian/Mynah-4B/blob/main/docs/USAGE.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Servicio anunciado: https://mynah-ai.dev/
- Ollama: https://ollama.com
