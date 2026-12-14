# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B es un modelo multimodal de tipo imagen-texto-a-texto especializado en la generación de artefactos visuales (presentaciones, carteles, paneles de control, informes) como HTML/CSS estructurado, editable y verificable. Lo desarrolla Microsoft, partiendo de Qwen3-VL-8B-Instruct, y se distribuye bajo licencia Apache-2.0. La versión aquí descrita es una conversión a formato MLX en bf16 realizada por el usuario divinetribe, que preserva el torre de visión intacta para su ejecución nativa en Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve el problema de generar código estético a partir de referencias visuales: lee un diseño o una captura de pantalla y escribe de vuelta el HTML/CSS correspondiente. Su entrenamiento combina SFT de arranque en frío con GDPO (un método de optimización por preferencias) sobre siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas desacopladas entre modalidades.

La relevancia actual radica en que su evaluación propia (300 prompts de infografía) reporta un Overall de 82,94 y un Rule de 90,07, superando según el paper a GPT-5.5 y Claude Opus 4.8 en la misma tabla. Esta conversión concreta tiene 8.767.123.696 parámetros, 750 tensores, 17,5 GB repartidos en cuatro shards y 637 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta versión); existen variantes 8-bit y 4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16, 750 tensores, 4 shards, 17,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con arquitectura Qwen3-VL: una torre de visión `qwen3_vl` que alimenta un decodificador de texto `qwen3_vl_text` bajo la clase `Qwen3VLForConditionalGeneration`. Parte de Qwen3-VL-8B-Instruct del equipo Qwen (Alibaba) y el checkpoint fuente es microsoft/AesCode-8B. Esta conversión concreta no aplica cuantización: todos los pesos son bf16 originales, con la torre de visión conservada íntegra.

El entrenamiento de AesCode combina SFT de arranque en frío seguido de GDPO sobre siete canales de recompensa. La innovación destacable es la separación de requisitos semánticos y señales visuales mediante supervisión estructurada en grafo y recompensas desacopladas entre modalidades, lo que permite optimizar por separado la corrección del contenido y la calidad estética del resultado. No se dispone del número de tokens de entrenamiento ni de la composición del dataset en la información proporcionada.

## Capacidades

- Generación de código HTML/CSS a partir de una imagen, captura de pantalla o diseño de referencia.
- Generación de artefactos visuales estructurados: presentaciones, carteles, paneles de control e informes.
- Comprensión de imágenes con descripción detallada: el ejemplo de control de calidad de pose demuestra lectura de transparencias, postura, articulaciones y orientación de la figura.
- Generación de texto a partir de imágenes, incluida la redacción de texto alternativo (alt-text).
- Modo solo texto disponible invocando `num_images=0` y sin argumento `image`.
- Conversación multiturno (etiqueta `conversational` en los tags del Hub).
- Capacidades de razonamiento visual y control de calidad sobre contenido gráfico.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de diseños en HTML/CSS: se introduce una captura de pantalla o un mockup y el modelo devuelve un único archivo HTML con los estilos correspondientes, lo que acelera el paso de diseño a implementación en equipos de front-end.
- Generación de infografías y paneles de control: a partir de una descripción o referencia visual, produce HTML/CSS editable y verificable, adecuado para informes internos y paneles de datos que deben poder modificarse después.
- Creación de presentaciones y carteles: genera artefactos visuales ricos en información como HTML estructurado, lo que permite exportarlos, versionarlos y renderizarlos en cualquier navegador.
- Texto alternativo automático: dado que lee el contenido real de la imagen, puede generar descripciones alt-text para accesibilidad en catálogos, sitios web y aplicaciones.
- Control de calidad visual: el ejemplo de pose-match QC muestra su uso para verificar si una figura dibujada sobre una escena de cámara corresponde a una pose humana plausible, detectando extremidades extra o articulaciones invertidas; aplicable a videojuegos de movimiento o herramientas de fitness.
- Prototipado rápido en Apple Silicon: al estar en formato MLX bf16, permite iterar localmente en un Mac con memoria suficiente sin depender de servicios en la nube, útil para diseñadores y desarrolladores que trabajan con datos sensibles.
- Evaluación de interfaces existentes: puede analizar una captura de una interfaz y devolver el HTML/CSS subyacente, lo que sirve para auditorías de accesibilidad, migraciones de maquetación o documentación técnica.

## Benchmarks y rendimiento

Los datos proceden de la evaluación propia del paper de AesCode (300 prompts de infografía, pistas `Rule` con Text, Bound y Chart, y `Visual` con Content, Layout y Style; `Overall` es la media de ambas, promediada sobre tres generaciones sin selección).

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual +31,1 puntos sobre su backbone Qwen3-VL-8B |
| GPT-5.5 (referencia condicionada) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (referencia condicionada) | 80,39 | no disponible | Fila de la misma tabla del paper |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia en bf16: aproximadamente 17,5 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB de memoria unificada.
- Variante 8-bit: aproximadamente la mitad del tamaño, pensada para máquinas de 16 GB.
- Variante 4-bit: la más pequeña, pensada para máquinas de 8 GB.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 con memoria unificada suficiente); para GPU NVIDIA no se proporciona una build específica en esta información.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada adecuada; en GPUs NVIDIA de consumo no se confirma compatibilidad con esta build MLX.
- Opciones de despliegue: mlx-vlm (librería oficial de esta conversión); vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (esta conversión MLX bf16) | 8,8B | no disponible | Generación de HTML/CSS desde imagen | Apache-2.0 | Hugging Face, formato MLX |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face |
| GPT-5.5 | no disponible | no disponible | Propietario, referencia condicionada en la tabla del paper | Propietaria | API |
| Claude Opus 4.8 | no disponible | no disponible | Propietario, referencia condicionada en la tabla del paper | Propietaria | API |

La comparación de rendimiento en la tarea de infografías sitúa a AesCode-8B por delante de GPT-5.5 y Claude Opus 4.8 según los datos del paper. No se dispone de comparaciones en benchmarks estándar ni de datos de contexto para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El ejemplo de control de calidad de pose muestra un error real: situó las manos en la cintura en lugar de en guardia completa, por lo que la lectura visual es imperfecta y debe validarse en producción.
- Riesgo de alucinación en la interpretación de imágenes y en la generación de HTML/CSS: el código producido puede ser sintácticamente válido pero no corresponder exactamente al diseño de referencia.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y del checkpoint fuente microsoft/AesCode-8B.
- Esta build está atada al ecosistema MLX y Apple Silicon; no es directamente portable a otros runtimes sin conversión.
- El repositorio tiene 0 likes y 637 descargas, lo que indica una validación comunitaria todavía limitada.
- Los benchmarks proceden de la evaluación propia del paper y del autor; no hay validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Checkpoint fuente: https://huggingface.co/microsoft/AesCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código: https://github.com/microsoft/AesCode
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
