# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversión a MLX cuantizada a 6 bits del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, un modelo multimodal de tipo imagen-texto-a-texto basado en la arquitectura Qwen3_5ForConditionalGeneration con 9.7 mil millones de parámetros. La conversión la firma el usuario divinetribe (Matt Macosko) y está pensada para ejecutarse en ordenadores Apple Silicon con Apple MLX, conservando intacta la torre de visión del modelo original.

El problema que resuelve es doble: por un lado, ofrece el modelo LitAgent de allenai en un formato ejecutable en Macs con chip M1 o superior y al menos 16 GB de memoria unificada; por otro, aplica una cuantización de 6 bits con tamaño de grupo 64 que reduce aproximadamente un cuarto el espacio respecto a 8 bits manteniendo, según el autor, una calidad cercana. El repositorio ocupa 8.2 GB repartidos en dos fragmentos y 1260 tensores.

Es relevante ahora porque permite ejecutar un modelo agente multimodal de 9.7B de forma local en hardware de consumo Apple, con soporte de texto e imagen a través de la librería mlx-vlm, y con velocidades medidas de unos 75 tokens/s en un MacBook Pro de 128 GB con chip M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal imagen-texto-a-texto con torre de visión |
| Parametros totales | 9.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors en formato MLX, 1260 tensores en 2 fragmentos (8.2 GB) |
| Libreria | mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Qwen3_5ForConditionalGeneration con 9.7B parámetros, orientada a generación condicional multimodal de imagen y texto a texto. Esta conversión mantiene la torre de visión intacta y cuantiza a 6 bits (grupo de 64) los pesos del modelo base. No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El nombre del repositorio incluye "Single-SFT", lo que sugiere un ajuste supervisado (SFT) en su origen, pero no hay detalles publicados al respecto.

La conversión se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0. No se detalla ninguna innovación técnica adicional como decodificación especulativa o atención lineal; las capacidades derivadas de la cuantización se limitan al formato MLX ejecutable en Apple Silicon.

## Capacidades

- Generación de texto: verificado en pruebas del autor (por ejemplo, multiplicación aritmética simple).
- Comprensión de imagen: describe formas, colores y texto presente en una imagen; la torre de visión se mantiene íntegra.
- Conversación multimodal imagen-texto-a-texto a través de mlx-vlm (aplicación de plantilla de chat con `num_images`).
- Funcionamiento en modo solo texto cuando se indica `num_images=0` y no se pasa imagen.
- Etiquetas think: la model card no menciona etiquetas de razonamiento explícitas, por lo que no se confirma su disponibilidad.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (audio, visión adicional): no disponible.

## Casos de uso

- Descripción automática de imágenes en local en un Mac: usar mlx-vlm con la plantilla de chat y un máximo de tokens configurable para generar descripciones de fotografías o capturas sin salir del equipo, aprovechando la torre de visión conservada.
- Asistencia en aplicaciones de escritorio con LM Studio en Mac: el modelo se ofrece como opción de motor MLX en LM Studio, permitiendo prototipar interfaces conversacionales con imagen en entornos de desarrollo locales sin dependencias en la nube.
- Extracción de texto de imágenes (OCR de facto): el modelo demostró leer el texto "MLX 42" en una imagen de prueba; puede integrarse en scripts para transcribir etiquetas, carteles o capturas simples.
- Prototipado de agentes multimodales en entornos de investigación con Apple Silicon: cargar el modelo vía Python (`mlx_vlm.load`) y encadenar llamadas con imágenes y texto, usando 16 GB o más de memoria unificada para validar pipelines agente antes de escalar a producción.
- Evaluación comparativa de cuantización: usar este repo de 6 bits junto con el modelo base allenai y eventuales versiones de 8 bits para medir la pérdida de calidad en tareas de visión y razonamiento en un MacBook Pro, con fines de investigación sobre cuantización.
- Generación de texto aislada en entornos sin red: por su licencia "other" y ejecución local, puede emplearse en flujos de trabajo internos para resolver operaciones aritméticas simples o preprocesar texto en lotes, con velocidades observadas de ~75 tokens/s en texto.
- Integración en aplicaciones de terceros mediante la librería mlx-vlm: los desarrolladores pueden invocar el modelo desde Python con `apply_chat_template`, usando la API de generación con parámetros como `max_tokens` y `image` para construir asistentes que combinen una imagen y una pregunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas cualitativas del autor:

| Prueba | Resultado |
|---|---|
| Texto: 17 × 23 | 391 (correcto) |
| Visión: descripción de imagen con círculo rojo, cuadrado azul y texto "MLX 42" | Describe correctamente formas y colores; transcribe el texto como "MX42" (pequeña omisión del carácter L) |
| Velocidad texto (MacBook Pro M5, 128 GB, greedy) | 75.2 tokens/s |
| Velocidad con imagen (mismas condiciones) | 75.1 tokens/s |
| Memoria pico | 9.1 GB |

## Requisitos de hardware

- Computadora requerida: Mac con Apple Silicon (M1 o superior) y al menos 16 GB de memoria unificada, según el autor.
- Memoria pico observada: 9.1 GB en un MacBook Pro con chip M5 y 128 GB de memoria unificada.
- VRAM/GPU: no disponible; no se han publicado requisitos para GPUs NVIDIA o AMD en esta versión. El autor remite a la variante GGUF (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF) para Windows, Linux, Nvidia o AMD.
- Compatibilidad con GPU de consumo: sí, en Macs Apple Silicon con 16 GB o más.
- Opciones de despliegue: mlx-vlm (Python, mostrado en la model card) y LM Studio con motor MLX en Mac.
- Latencia y throughput: 75.2 tokens/s en texto y 75.1 tokens/s con imagen, en un MacBook Pro con chip M5 y 128 GB de memoria, con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-MLX-6bit (este) | 9.7B | no disponible | other | MLX, safetensors, 8.2 GB | Hugging Face, 354 descargas |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9.7B | no disponible | other | formatos originales de allenai | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B-GGUF | no disponible | no disponible | other | GGUF | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": se hereda del modelo base allenai; es necesario revisar las condiciones exactas antes de usar comercialmente.
- La cuantización a 6 bits puede introducir degradaciones en tareas sensibles; solo se ha verificado con pruebas cualitativas, no con benchmarks estandarizados.
- En la prueba de visión el modelo transcribió "MLX 42" como "MX42", lo que indica posibles errores de reconocimiento de texto en imágenes.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.
- Longitud de contexto no disponible; no se recomienda el uso en conversaciones muy largas sin verificación previa.
- El repositorio está destinado exclusivamente a Apple Silicon con Apple MLX; para otras plataformas hay que usar la variante GGUF.
- No hay datos sobre tool calling, razonamiento multi-paso ni capacidades de agente más allá del nombre "LitAgent" del modelo base.
- Riesgo de dependencia de versiones: la conversión se realizó con versiones concretas de mlx, mlx-vlm, mlx-lm y transformers; incompatibilidades de versión pueden afectar la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm

(Nota: los resultados de búsqueda web recibidos corresponden a cuestionarios sobre Machu Picchu y no contienen información relevante sobre el modelo, por lo que no se incluyen.)
