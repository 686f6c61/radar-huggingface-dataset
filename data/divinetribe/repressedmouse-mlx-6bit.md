# divinetribe/RepressedMouse-MLX-6bit

## Resumen

RepressedMouse-MLX-6bit es una conversión cuantizada a 6 bits del modelo multimodal `Eas00000n/RepressedMouse`, publicada por el usuario `divinetribe` (Matt Macosko) para su ejecución en Apple Silicon mediante la librería MLX y el framework `mlx-vlm`. El modelo original emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), con 12.0B parámetros, y admite entradas de imagen y texto (pipeline `image-text-to-text`). Esta variante conserva la torre de visión sin cuantizar y aplica cuantización de 6 bits con tamaño de grupo 64 al resto de pesos, lo que reduce el repositorio a 9.8 GB repartidos en dos shards y 1335 tensores.

El modelo resuelve la necesidad de ejecutar un modelo multimodal de ~12B parámetros en portátiles y equipos de sobremesa de Apple con memoria unificada (24 GB o más), evitando la dependencia de GPUs Nvidia. Su relevancia reciente radica en que permite flujos de trabajo de visión y texto completamente locales en Mac, con una degradación de calidad cercana a 8 bits según afirma el autor, y con compatibilidad con `mlx-vlm` en Python y con LM Studio (motor MLX) en macOS.

La ficha se publicó el 26 de diciembre de 2026, cuenta con licencia Apache 2.0 heredada del modelo base y, en el momento de la consulta, registra 0 descargas y 0 likes. La información disponible sobre entrenamiento, idiomas y benchmarks es muy limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), multimodal texto-imagen |
| Parametros totales | 12.0B (según la model card; recuento no verificado por la plataforma) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (torre de visión sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 2 shards, 1335 tensores, 9.8 GB |

## Arquitectura y entrenamiento

El modelo es una instancia de `Gemma4UnifiedForConditionalGeneration`, una arquitectura multimodal de tipo texto-imagen de la familia Gemma 4 unificada, según la etiqueta `gemma4_unified` de la model card. El repositorio contiene 1335 tensores organizados en dos shards safetensors con un total de 9.8 GB, correspondientes a una cuantización de 6 bits con group size 64; la torre de visión se ha mantenido intacta para preservar las capacidades de percepción visual. La conversión se realizó con las versiones `mlx 0.33.0`, `mlx-vlm 0.8.6`, `mlx-lm 0.32.3.dev26+g3c5fda5c2`, `transformers 5.24.1` y `huggingface_hub 1.33.0`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó técnicas de alineación como RLHF, DPO o decodificación especulativa. Esta variante es únicamente una cuantización; el proceso de entrenamiento corresponde al modelo base `Eas00000n/RepressedMouse`, cuyos detalles no se incluyen en la información proporcionada.

## Capacidades

- Generación de texto a partir de prompts textuales (el propio autor demuestra aritmética básica: 17 x 23 = 391).
- Comprensión de imagen y respuesta textual integrada (descripción de formas, colores y texto presente en una imagen).
- Entrada multimodal imagen-texto mediante el pipeline `image-text-to-text`.
- Conversación multi-turno (etiqueta `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-vlm` y LM Studio.
- Uso en modo solo texto configurando `num_images=0` y sin argumento `image=`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento en múltiples pasos: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento (`think`) o audio: no disponible.

## Casos de uso

- Asistente local de visión en macOS: describir capturas de pantalla, documentos escaneados o fotografías sin enviar datos a la nube, aprovechando la ejecución nativa con MLX y la memoria unificada del chip Apple.
- Procesamiento de documentos en portátiles Apple: extraer texto e interpretar tablas o figuras en imágenes de documentos mediante la torre de visión intacta, útil en flujos de digitalización confidenciales.
- Atención al cliente con base visual: responder preguntas sobre imágenes enviadas por el usuario (capturas de error, fotos de producto) desde LM Studio o un script de `mlx-vlm`, sin depender de servicios externos.
- Automatización de accesibilidad: generar descripciones de imágenes y alt-text en lotes sobre un Mac con 24 GB o más de memoria unificada, aprovechando el rendimiento medido de 24.5 tokens/s con imagen.
- Asistente de programación y consultas técnicas: uso en modo solo texto para preguntas de código, cálculo o resúmenes con 31.8 tokens/s, integrable en editores o scripts locales.
- Análisis de contenido multimedia en investigación: clasificar y describir colecciones de imágenes en un entorno offline, con una ventana de memoria reducida gracias a los 6 bits de cuantización.
- Prototipado de aplicaciones multimodales en Mac: validar prompts y flujos de visión antes de desplegar en infraestructura mayor, usando `mlx-vlm` en Python con API similar a `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

El autor sí reporta pruebas cualitativas realizadas en un MacBook Pro M5 con 128 GB de memoria:

| Prueba | Resultado | Estado |
|---|---|---|
| Texto: 17 x 23, solo respuesta numérica | 391 | Correcto (pass) |
| Visión: describir círculo rosa, cuadrado azul y texto "MLX 42" | Descripción generada (la respuesta menciona "rosa" en lugar de "rojo") | Confirmado como pass por el autor |
| Velocidad solo texto | 31.8 tokens/s | Medido |
| Velocidad con imagen | 24.5 tokens/s | Medido |
| Memoria máxima | 10.6 GB | Medido |

Estas pruebas se realizaron con decodificación greedy y sin editar las respuestas. No son benchmarks estandarizados y no permiten comparación numérica con otros modelos.

## Requisitos de hardware

- Memoria: Apple Silicon Mac (M1 o posterior) con 24 GB o más de memoria unificada, según indica el autor.
- VRAM/RAM estimada: el repo pesa 9.8 GB en pesos; el pico medido durante la inferencia con imagen es de 10.6 GB.
- GPU recomendadas: GPUs integradas de Apple Silicon (M1/M2/M3/M4/M5). No está pensado para GPUs Nvidia o AMD; para esas plataformas el autor remite al build GGUF (`divinetribe/RepressedMouse-GGUF`).
- Cabe en equipos consumer: sí, en Macs con al menos 24 GB de memoria unificada, incluidos MacBook Pro y Mac Studio de gama media.
- Opciones de despliegue: `mlx-vlm` (Python), LM Studio (motor MLX en Mac). La librería `mlx-lm` aparece en el stack de conversión, aunque no se detalla su uso de inferencia.
- Latencia y throughput: 31.8 tokens/s en texto y 24.5 tokens/s con imagen, medidos en un MacBook Pro M5 de 128 GB. En equipos con menos memoria o chips inferiores no hay datos.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer comparativas cuantitativas homologadas con otros modelos de la misma familia o tamaño. Se indican los datos conocidos de la propia ficha y las alternativas mencionadas en la información proporcionada:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Benchmarks |
|---|---|---|---|---|---|---|
| divinetribe/RepressedMouse-MLX-6bit (este) | 12.0B | no disponible | 6 bits, group size 64 | Apache 2.0 | Apple Silicon (MLX) | no disponibles |
| Eas00000n/RepressedMouse (base) | 12.0B (según model card) | no disponible | full precision / no indicada | Apache 2.0 | multiplataforma (según librería) | no disponibles |
| divinetribe/RepressedMouse-GGUF | no disponible | no disponible | GGUF (bits no indicados) | Apache 2.0 (heredada) | Windows, Linux, Nvidia, AMD | no disponibles |

No se dispone de información sobre otros modelos comparables (por ejemplo, alternativas de 12B multimodales con soporte de visión) en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros de 12.0B procede de la model card y no está verificado por la plataforma, que advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir de ese dato.
- La cuantización a 6 bits con group size 64 puede introducir degradación en tareas de precisión frente al modelo base en 16/32 bits; el autor afirma que la calidad está cerca de 8 bits, pero no aporta mediciones objetivas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo; al ser una conversión del base, hereda los sesgos y limitaciones de este.
- La longitud de contexto no está indicada, por lo que no puede garantizarse el manejo de conversaciones largas.
- Restricción de plataforma: la variante MLX solo funciona en Apple Silicon; para Windows, Linux, Nvidia o AMD debe utilizarse el build GGUF.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y avisos; conviene revisar la licencia y las condiciones del modelo base `Eas00000n/RepressedMouse` antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las pruebas reportadas son cualitativas y de un único hardware (MacBook Pro M5 de 128 GB); no hay evidencia de validación a escala.
- En la prueba de visión reportada, la descripción menciona un círculo "rosa" cuando la imagen de prueba contenía un círculo rojo; puede indicar imprecisiones en la percepción de colores.
- No hay datos sobre tool calling, agentes, modo de razonamiento ni latencia en equipos con 24 GB de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/RepressedMouse-MLX-6bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local del autor: https://github.com/nicedreamzapp/claude-code-local
