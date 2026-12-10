# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el Allen Institute for AI (allenai), publicado originalmente bajo el identificador `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`. Esta ficha describe concretamente la conversión a formato MLX en cuantización de 6 bits realizada por el usuario `divinetribe`, pensada para ejecutarse en Macs con Apple Silicon. El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration` (familia Qwen3.5) con aproximadamente 9.700 millones de parámetros, de los cuales 9.409.813.744 son parámetros reales según los pesos safetensors del repositorio.

La relevancia de esta versión concreta es práctica: mantiene intacta la torre de visión del modelo original y aplica una cuantización de 6 bits con tamaño de grupo 64, lo que reduce el peso a 8,2 GB repartidos en dos shards, permitiendo su ejecución en equipos con 16 GB o más de memoria unificada. El autor reporta 75,2 tokens/s en generación de texto y 75,1 tokens/s con imagen, con un pico de memoria de 9,1 GB en un MacBook Pro M5 de 128 GB.

Se trata de un modelo conversacional orientado a tareas de agente y razonamiento multimodal, con soporte de entrada de imágenes y texto. La licencia es `other`, heredada del modelo base de allenai, lo que obliga a revisar los términos originales antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, familia Qwen3.5) |
| Parametros totales | 9.409.813.744 (9,7B según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (esta version); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 8,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 que combina un decodificador de lenguaje con una torre de visión para el procesamiento conjunto de imagen y texto. Esta conversión MLX conserva la torre de visión intacta y cuantiza el resto de pesos a 6 bits con tamaño de grupo 64, lo que según el autor ofrece una calidad cercana a 8 bits con un cuarto menos de tamaño.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por fases de RLHF o DPO. El modelo base es un SFT (supervised fine-tuning) según su nombre, pero los detalles del proceso de ajuste no están documentados en la información disponible. La conversión se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes: descripción de escenas, formas, colores y texto presente en la imagen (verificado con una imagen de prueba).
- Razonamiento aritmético básico (verificado: 17 × 23 = 391).
- Entrada multimodal imagen-texto-a-texto mediante la pipeline `image-text-to-text`.
- Funcionamiento en modo solo texto con `num_images=0` y sin argumento de imagen.
- Soporte de plantilla de chat mediante `apply_chat_template` de mlx-vlm.
- Orientación a tareas de agente (el nombre "LitAgent" y la variante "Single-SFT" sugieren ajuste para escenarios de agente, aunque no se detallan capacidades específicas de tool calling en la información disponible).

## Casos de uso

- Asistente local en Mac: ejecutar el modelo en un MacBook con 16 GB o más de memoria unificada para tareas de conversación y análisis de imágenes sin conexión a la nube, aprovechando el motor MLX y sus 75 tokens/s.
- Descripción y análisis de imágenes en escritorio: procesar capturas, fotos o diagramas y obtener descripciones textuales, útil para accesibilidad o documentación automática.
- Prototipado de agentes multimodales: usar el modelo como base para experimentar con flujos de agente que combinen lectura de imágenes y razonamiento textual, dado su origen "LitAgent" y su tamaño manejable.
- Extracción de información de imágenes con texto: leer y transcribir texto presente en capturas o documentos escaneados (verificado con la cadena "MLX 42").
- Educación y tutoría: resolver operaciones aritméticas y explicar contenido visual en entornos sin GPU dedicada, gracias a su bajo consumo de memoria (9,1 GB de pico).
- Desarrollo y pruebas en local: validar pipelines de mlx-vlm o integrar el modelo en LM Studio (motor MLX) para pruebas de concepto antes de desplegar en infraestructura mayor.
- Automatización de tareas de escritorio en macOS: combinar el modelo con scripts locales para clasificar o resumir contenido visual dentro de flujos de trabajo personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta pruebas cualitativas y métricas de velocidad:

| Prueba | Resultado |
|---|---|
| Texto: "17 × 23" | 391 (correcto) |
| Visión: descripción de formas y texto | Correcta (identifica círculo rojo, cuadrado azul y texto) |
| Velocidad texto | 75,2 tokens/s |
| Velocidad con imagen | 75,1 tokens/s |
| Memoria pico | 9,1 GB |
| Hardware de prueba | MacBook Pro M5, 128 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,1 GB de pico reportados; se recomienda un mínimo de 16 GB de memoria unificada.
- Hardware recomendado: Apple Silicon M1 o superior. El autor probó en un MacBook Pro M5 con 128 GB.
- GPU consumer: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de Apple Silicon. Para Windows, Linux, Nvidia o AMD el autor ofrece una build GGUF alternativa.
- Opciones de despliegue: `mlx-vlm` (Python) o LM Studio con motor MLX en Mac. Para otras plataformas, la build GGUF del mismo autor.
- Latencia y throughput: 75,2 tokens/s en texto y 75,1 tokens/s con imagen en el hardware de prueba indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B (MLX 6-bit) | 9,4B | no disponible | other | Hugging Face (MLX y GGUF) | Esta ficha; optimizado para Apple Silicon |
| Modelo base allenai original | 9,7B | no disponible | other | Hugging Face | Pesos sin cuantizar, mayor tamaño |
| Alternativas de la familia Qwen3.5 de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La licencia `other` obliga a revisar los términos del modelo base de allenai antes de cualquier uso comercial; no se especifican restricciones concretas en la información disponible.
- No se documentan los sesgos del modelo base ni del proceso de ajuste.
- Riesgo de alucinación inherente a los modelos generativos; las pruebas realizadas son cualitativas y muy limitadas (una operación aritmética y una imagen).
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de cargas con documentos largos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- La cuantización a 6 bits introduce una pérdida de precisión frente a los pesos originales, aunque el autor la describe como cercana a 8 bits.
- El modelo está empaquetado específicamente para MLX y Apple Silicon; en otras plataformas requiere la build GGUF.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es prácticamente inexistente.
- Las fechas del identificador del modelo (12-04-2026) y de creación del repositorio (2026-12-09) requieren verificación, ya que no se corresponden con el calendario habitual de publicación.

## Enlaces

- Repositorio Hugging Face (esta versión MLX 6-bit): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base en Hugging Face: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp/claude-code-local
