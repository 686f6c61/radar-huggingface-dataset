# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, realizada por el usuario divinetribe para su ejecución en Macs con Apple Silicon. El modelo subyacente pertenece a la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con 9.7B de parámetros y capacidades de visión, procesando entradas de imagen y texto para generar respuestas conversacionales.

La relevancia de esta versión radica en que reduce el peso en disco a 10.4 GB (en dos shards) manteniendo intacta la torre de visión, lo que permite ejecutar un modelo multimodal de casi 10B en equipos con 24 GB o más de memoria unificada. La cuantización usa grupo de tamaño 64 y, según el autor, es prácticamente sin pérdida respecto a bf16. El repo acumula 391 descargas y está pensado para usarse con `mlx-vlm` o LM Studio (motor MLX).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, familia Qwen3.5) |
| Parametros totales | 9.7B |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai, sin detalle adicional) |
| Formato de pesos | safetensors MLX (1260 tensores, 2 shards, 10.4 GB) |

## Arquitectura y entrenamiento

El modelo es un `Qwen3_5ForConditionalGeneration` de 9.7B de parámetros, es decir, un transformer multimodal con torre de visión que acepta imagen y texto como entrada y genera texto como salida. El autor de la conversión mantiene la torre de visión intacta durante la cuantización, de modo que las capacidades de imagen no se degradan por el proceso de conversión.

La model card no proporciona detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste como RLHF o DPO. El sufijo del nombre (`Single-SFT`) sugiere un entrenamiento mediante supervisión fina (SFT), pero no hay más información en la información disponible. La cuantización se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26 y transformers 5.24.1.

## Capacidades

- Generación de texto conversacional.
- Comprensión de imágenes y respuesta sobre ellas (image-text-to-text), con descripción de objetos, colores y texto presente en la imagen.
- Razonamiento y cálculo aritmético básico (el autor documenta acierto en "17 × 23" → 391).
- Modo solo texto: la generación funciona sin imágenes pasando `num_images=0`.
- Soporte de plantilla de chat mediante `apply_chat_template` de mlx-vlm.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Descripción de imágenes en local: el modelo puede recibir una foto y generar descripciones cortas de objetos, colores y texto visible, útil en aplicaciones de accesibilidad o catalogación rápida en Mac sin conexión.
- Asistente conversacional en escritorio: integrado vía `mlx-vlm` o LM Studio, sirve para chat multi-turno en local con privacidad total, sin enviar prompts a la nube.
- OCR ligero y lectura de carteles: el autor demuestra que el modelo lee texto en imágenes (en su prueba reconoció "MLX 42", aunque con un error menor de transcripción).
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieren validar un pipeline de visión-lenguaje sin GPU Nvidia pueden usar este repo como base en un Mac de 24 GB.
- Evaluación comparativa de cuantizaciones: al ser un 8-bit MLX de un modelo publicado también en bf16 y en GGUF, sirve para medir la pérdida de calidad entre formatos.
- Automatización de clasificación de imágenes moderada: en entornos editoriales o de archivo se puede pedir al modelo descripciones estandarizadas de cada imagen nueva.
- Integración en local coding assistants: el repo de GitHub del autor (`claude-code-local`) sugiere su uso como backend de asistentes de código en local, aunque las capacidades de código específicas no están documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor documenta únicamente dos pruebas cualitativas (texto y visión, ambas aprobadas) y datos de velocidad medidos en un MacBook Pro M5 de 128 GB con `mlx-vlm` y decodificación greedy:

| Metrica | Valor medido |
|---|---|
| Velocidad texto | 58.5 tokens/s |
| Velocidad con imagen | 58.3 tokens/s |
| Memoria pico | 11.4 GB |

## Requisitos de hardware

- Memoria unificada mínima: 24 GB (Apple Silicon M1 o superior).
- Memoria pico observada durante la inferencia: 11.4 GB.
- Tamaño en disco: 10.4 GB (2 shards).
- Equipo de prueba del autor: MacBook Pro M5 con 128 GB de memoria unificada.
- No cabe en GPU de consumo x86 en este formato: en Windows, Linux, Nvidia o AMD hay que usar la build GGUF del mismo autor.
- Plataformas de despliegue: `mlx-vlm` (Python) y LM Studio con motor MLX.
- Latencia/throughput: 58.5 tokens/s en texto y 58.3 tokens/s con imagen en M5.
- No se reportan estimaciones para M1, M2, M3 o M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma | Rendimiento documentado |
|---|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B MLX 8bit (este repo) | 9.7B | no disponible | MLX safetensors 8-bit | other | Apple Silicon | 58.5 tok/s, 11.4 GB pico (M5) |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9.7B | no disponible | safetensors bf16 | other | multiplataforma | no disponible |
| divinetribe/LitAgent-Single-SFT-9B-...-GGUF | 9.7B | no disponible | GGUF | other | Windows/Linux/Nvidia/AMD | no disponible |
| Otros modelos Qwen3.5 multimodales de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Exclusivo para Apple Silicon: en Nvidia, AMD, Windows o Linux debe usarse la build GGUF.
- Requiere al menos 24 GB de memoria unificada; no cabe en Macs de 8 o 16 GB.
- La cuantización a 8 bits puede introducir pérdidas menores, aunque el autor la describe como casi sin pérdida.
- En la prueba de visión del autor el modelo transcribió "MLX 42" como "MX42": hay riesgo de errores en OCR fino, especialmente en texto breve.
- Licencia `other` heredada de allenai sin detalle en esta ficha: antes de uso comercial hay que consultar los términos de la licencia del modelo base.
- No hay información sobre idiomas soportados; el único idioma documentado en pruebas es el inglés.
- No se indica la longitud de contexto máxima; no asumir ventanas largas sin verificarlo.
- Riesgo de alucinación no evaluado con benchmarks formales: las pruebas del autor son dos preguntas únicas.
- No hay datos sobre sesgos conocidos, filtrado de seguridad ni comportamiento en tool calling/agentes.
- El recuento de descargas y likes del repo es bajo (391 descargas, 0 likes): modelo poco validado por la comunidad.

## Enlaces

- Repo Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repo claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
