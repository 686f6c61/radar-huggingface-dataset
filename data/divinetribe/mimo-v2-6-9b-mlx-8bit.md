# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original es un modelo agéntico de 9.4B parámetros desarrollado por el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programación, tareas agénticas generales, programación visual y ciberseguridad.

Esta conversión mantiene intacta la torre de visión y cuantiza únicamente el decodificador de texto a 8 bits (8.864 bits por peso, grupo de 64, 9.7 GB en dos shards), de modo que el modelo sigue siendo multimodal (image-text-to-text) y puede ejecutarse en equipos Apple Silicon con 16 GB de memoria unificada mediante la librería mlx-vlm. La relevancia principal radica en ofrecer una versión reducida a la mitad del tamaño del checkpoint bf16 para inferencia local en Mac, manteniendo —según el autor— lecturas de visión idénticas en la comprobación realizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9.4B (modelo original); cuantización 8-bit MLX |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (8.864 bits/peso, group size 64); existe versión bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, dos shards, 9.7 GB) |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B se construye por ajuste supervisado de Qwen3.5-9B (Alibaba Qwen) sobre datos generados por MiMo que abarcan programación, tareas agénticas generales, programación visual y ciberseguridad. La arquitectura es Qwen3_5ForConditionalGeneration: una torre de visión qwen3_5_vision conectada a un decodificador de texto qwen3_5_text, con 9.4B parámetros totales.

La contribución de este repositorio es exclusivamente la cuantización a 8 bits en MLX con group size 64, conservando la torre de visión sin cuantizar. El autor indica que la versión bf16 es la de calidad completa y que esta versión 8-bit está pensada para máquinas de 16 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (pipeline image-text-to-text).
- Comprensión de imágenes: lectura de capturas de pantalla, imágenes de producto, imágenes de interfaz de usuario y fotogramas de vídeo.
- Generación de código a partir de imágenes (la model card menciona leer capturas de pantalla y devolver código).
- Generación de texto alternativo (alt-text) para imágenes de producto y de interfaz.
- Capacidades agénticas y de razonamiento multi-paso (etiquetado como agentic).
- Programación y tareas de ciberseguridad (según los datos de entrenamiento del modelo original).
- Modo solo texto disponible configurando num_images=0 sin argumento image.

## Casos de uso

- Control de calidad de pose en aplicaciones de movimiento: el modelo recibe un fotograma con un avatar superpuesto y verifica si la figura humana tiene extremidades correctas, sin artefactos de cuatro piernas o rodillas cruzadas. La model card documenta este caso con una respuesta concreta y grounded en los píxeles.
- Generación de alt-text accesible: para catálogos de producto o capturas de interfaz, el modelo describe la imagen en texto utilizable como atributo alt, aprovechando la torre de visión intacta.
- Conversión de capturas de pantalla a código: a partir de una imagen de interfaz el modelo puede reconstruir el código correspondiente, útil en prototipado rápido y migraciones de UI.
- Agente de programación local en Apple Silicon: integrado en el proyecto Claude Code Local, el modelo actúa como agente que ejecuta tareas de código en local sin salida a la nube, con la ventaja de privacidad y coste cero de API.
- Asistente de desarrollo en Mac de 16 GB: al ocupar 9.7 GB en 8-bit, cabe en equipos con memoria unificada de 16 GB y permite ejecutar un modelo multimodal agéntico sin GPU dedicada.
- Análisis de imágenes técnicas con razonamiento posterior: el modelo puede leer una imagen y encadenar varios pasos de razonamiento (por ejemplo, diagnosticar un fallo en una captura de error y proponer una corrección de código).
- Evaluación de tareas agénticas locales: el autor lo incluye en el leaderboard Agent-12 para comparar modelos locales en tareas agénticas reales, lo que permite usarlo como referencia en experimentos de selección de modelo.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61.1 | 60.0 |

Los datos provienen del informe técnico de MiMo-V2.6 y de la model card del repositorio. El autor advierte de que otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos de los autores y no leaderboards externos. No se han publicado resultados específicos de esta cuantización 8-bit; el autor señala que se espera un efecto pequeño de la cuantización sobre las puntuaciones exactas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9.7 GB de pesos en 8-bit MLX (dos shards); con overhead de inferencia, encaja en equipos de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) con al menos 16 GB de memoria unificada; no está pensado para GPU NVIDIA (formato MLX).
- Cabe en GPU de consumo: sí, en Mac con chip Apple Silicon de 16 GB o superior; no aplica a RTX 4090 ni similares por el formato MLX.
- Opciones de despliegue: mlx-vlm (librería indicada), servidor MLX nativo de Anthropic API del proyecto Claude Code Local; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (este) | 9.4B (cuantizado 8-bit) | no disponible | 61.1 (heredado del original) | MIT | MLX safetensors |
| MiMo-V2.6-9B-MLX-bf16 | 9.4B (bf16) | no disponible | 61.1 (heredado del original) | MIT | MLX safetensors |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9.4B | no disponible | 61.1 | MIT | safetensors |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60.0 | no disponible en la información | safetensors |

La comparativa se limita a las variantes del mismo modelo y a su base Qwen3.5-9B, que son las únicas referencias presentes en la información disponible. No se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 8 bits puede introducir pequeñas diferencias en puntuaciones exactas frente al bf16; el autor recomienda bf16 para calidad completa.
- El modelo está empaquetado en formato MLX, por lo que no es directamente ejecutable en GPU NVIDIA ni en entornos CUDA sin reconversión.
- Los datos de benchmarks provienen del modelo original, no de esta cuantización; no hay evaluación independiente de la versión 8-bit.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto; conviene verificarlos antes de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo multimodal, puede producir descripciones de imagen incorrectas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El repositorio tiene pocas descargas (780) y ningún like, lo que limita la validación comunitaria de esta conversión concreta.
- El alcance del recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Modelo original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
