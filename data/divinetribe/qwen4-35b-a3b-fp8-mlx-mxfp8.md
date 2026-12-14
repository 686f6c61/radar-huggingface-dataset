# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversión a formato MLX del modelo Qwen4-35B-A3B publicado por el equipo Qwen, preparada por el usuario divinetribe (Matt Macosko, Nice Dreamz) para su ejecución local en Apple Silicon. Se trata de una cuantización en 8 bits con microscaling (mxfp8) realizada directamente sobre los pesos oficiales en FP8 de Qwen, en lugar de partir de los pesos bf16, con el objetivo de mantenerse lo más cerca posible de la distribución numérica original. El repositorio incluye también las capacidades de visión del modelo base, ya que el pipeline declarado es image-text-to-text.

El modelo base es un MoE de 35B parámetros totales con 3B activos (según el sufijo A3B de su nombre), lo que lo sitúa en la categoría de modelos grandes con activación dispersa, pensados para obtener un rendimiento cercano a modelos densos de mayor tamaño con un coste de cómputo por token mucho menor. La conversión está pensada específicamente para Macs con memoria unificada abundante (el autor indica unos 64 GB o más) y se ejecuta con la librería mlx-vlm.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones que parten del FP8 oficial en lugar del bf16, lo que según el autor mejora la fidelidad respecto al modelo original; por otro, incluye una comparativa empírica de 36 tareas locales ejecutadas en un Mac de 128 GB, con métricas de calidad, tiempo y memoria pico. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4, implementación qwen4_moe en mlx-vlm |
| Parámetros totales | 35B (según el identificador del modelo; recuento no verificado por el autor de la ficha) |
| Parámetros activos | 3B (según el sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mxfp8 (8 bits con microscaling), derivada de los pesos oficiales FP8 de Qwen |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño del repositorio | 58,2 GB |
| Pipeline | image-text-to-text (visión + texto) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Librería de ejecución | mlx-vlm 0.8.2 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE): 35B parámetros totales de los que se activan aproximadamente 3B por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. La conversión aquí documentada no modifica la arquitectura ni reentrena el modelo: parte de los pesos oficiales en FP8 publicados por Qwen y los transforma a mxfp8 para el runtime MLX, manteniendo el esquema de cuantización de 8 bits con microscaling. El pipeline image-text-to-text indica que el modelo incorpora un codificador visual y es capaz de procesar imágenes además de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de esta ficha es el punto de partida: la mayoría de las conversiones comunitarias para Mac parten de los pesos bf16, mientras que esta parte del FP8 oficial, lo que según el autor preserva mejor el comportamiento numérico del modelo original. El autor menciona también una variante del modelo base con MTP (multi-token prediction), aunque esta conversión no la emplea.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), incluyendo descripción y respuesta a preguntas sobre imágenes.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm, sin dependencia de servicios en la nube.
- Soporte de tareas de código: la comparativa del autor incluye comprobaciones de código con una tasa de acierto del 99,22 % en su suite de 16 tareas.
- Soporte de tareas de escritura evaluadas por jueces, con una puntuación media de 7,5 sobre 10 en la suite del autor.
- Ejecución en modo agente local: el autor lo emplea como modelo diario en su propio Mac y lo integra en su proyecto claude-code-local.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en flujos tipo agente (el autor lo usa con claude-code-local) para generar, revisar y corregir código sin enviar datos a la nube, aprovechando su tasa de acierto del 99,22 % en comprobaciones de código de la suite del autor.
- Atención al cliente automatizada en local: genera respuestas multi-turno en inglés para consultas como el estado de un pedido; el ejemplo de la model card muestra precisamente una respuesta a un cliente preguntando cuándo se envía su pedido.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y resumir información de capturas, formularios escaneados o diagramas en un flujo local.
- Evaluación y redacción de textos de negocio: la suite del autor incluye tareas de escritura juzgada, donde el modelo obtiene 7,5/10, adecuado para borradores de correos, informes y respuestas comerciales.
- Prototipado de agentes autónomos en estación de trabajo: con ~43,7 tokens/s de decodificación y ~2.050 tokens/s de procesamiento de prompt en un M5 de 128 GB, es viable para bucles de agente con varias llamadas por minuto.
- Investigación sobre cuantización: sirve como referencia para estudiar el impacto de partir de FP8 frente a bf16 en conversiones MLX, gracias a la comparativa pública del autor con otras cinco variantes de Qwen4.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, los datos no salen del equipo, lo que encaja en contextos con restricciones de confidencialidad.

## Benchmarks y rendimiento

La model card incluye una comparativa propia del autor (16 tareas de negocio, mismas prompts y ajustes, un Mac M5 de 128 GB). No son benchmarks académicos estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la información disponible.

| Puesto | Modelo | Final | Código | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Esta conversión (Qwen4 FP8 oficial → MLX mxfp8) | 94,30 % | 99,22 % | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41 % | 97,35 % | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36 % | 97,20 % | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47 % | 96,72 % | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66 % | 97,16 % | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66 % | 92,66 % | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78 % | 95,94 % | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72 % | 88,62 % | 6,1 | 63,0 min | 35,6 GB |

Métricas de velocidad declaradas por el autor en el mismo equipo: ~43,7 tokens/s en decodificación y ~2.050 tokens/s en procesamiento de prompt. 15 de las 16 tareas se superaron sin errores.

## Requisitos de hardware

- Memoria unificada: el autor indica que se necesita un Mac con unos 64 GB o más; la memoria pico medida en su suite fue de 61,0 GB.
- GPU: Apple Silicon con memoria unificada; el autor probó en un M5 de 128 GB. No aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere un Mac con memoria unificada alta (64 GB o más). No es ejecutable en tarjetas gráficas discretas de consumo mediante MLX.
- Despliegue: mlx-vlm 0.8.2 o superior, con soporte para qwen4_moe. Ejemplo de la model card: `python -m mlx_vlm.generate --model divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8 --trust-remote-code --max-tokens 512 --prompt "..."`.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el repositorio está empaquetado para MLX.
- Latencia y throughput: ~43,7 tokens/s de decodificación y ~2.050 tokens/s de procesamiento de prompt en un M5 de 128 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta conversión (Qwen4-35B-A3B FP8 → MLX mxfp8) | 35B totales / 3B activos | no disponible | 94,30 % final; 99,22 % código | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4 8-bit (group size 32) | 35B totales / 3B activos | no disponible | 91,41 % final; 97,35 % código | Apache 2.0 (heredada) | Conversión comunitaria MLX |
| Qwen4 6-bit | 35B totales / 3B activos | no disponible | 89,47 % final; 96,72 % código | Apache 2.0 (heredada) | Conversión comunitaria MLX |
| Inkling 2 Mini | no disponible | no disponible | 84,78 % final; 95,94 % código | no disponible | Conversión comunitaria MLX |
| DaisyRose-27B bf16 | 27B (según nombre) | no disponible | 86,66 % final; 97,16 % código | no disponible | Conversión comunitaria MLX |

La comparativa se limita a las variantes incluidas en la suite del autor; no se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros ecosistemas (por ejemplo, alternativas para GPU NVIDIA) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documentan evaluaciones específicas de veracidad; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de escritura juzgada donde la puntuación media fue de 7,5/10.
- Sesgos: no se dispone de información sobre evaluaciones de sesgo del modelo base ni de esta conversión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen4-35B-A3B; conviene verificar los términos del modelo original y las obligaciones de atribución.
- Dependencia de hardware: requiere Apple Silicon con memoria unificada de 64 GB o más; no es portable a GPU NVIDIA/AMD sin reconversión.
- Dependencia de software: necesita mlx-vlm 0.8.2 o superior con soporte qwen4_moe; versiones anteriores no cargarán el modelo.
- Confianza en el código remoto: el ejemplo de la model card usa --trust-remote-code, lo que implica ejecutar código del repositorio; conviene revisarlo antes de usarlo en producción.
- Datos de rendimiento proceden de una suite propia del autor (16 tareas) y no de benchmarks académicos; deben tomarse como indicativos y no como una evaluación independiente.
- Recuento de parámetros no verificado por el autor de la ficha; el tamaño real de pesos y la VRAM deben inferirse de la documentación del modelo base, no del recuento del repositorio.
- Contexto máximo no documentado en la información disponible; planificar las aplicaciones sin asumir una ventana concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Código de la suite de pruebas: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Vídeo de la comparativa: https://youtu.be/1SsXcPZ0HgQ
- Artículo con la comparativa completa: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
