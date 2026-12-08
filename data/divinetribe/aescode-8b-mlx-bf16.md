# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B es un modelo vision-lenguaje de 8.767 millones de parámetros desarrollado originalmente por Microsoft (equipo de Xin Gao, Yifan Yang y colaboradores) y publicado bajo licencia Apache-2.0. Su propósito es generar artefactos visuales ricos en información —presentaciones, pósters, dashboards e informes— como HTML/CSS estructurado, editable y verificable, partiendo de una captura de pantalla, un diseño o una instrucción textual. La versión que nos ocupa, `divinetribe/AesCode-8B-MLX-bf16`, es una conversión a formato MLX en precisión completa bf16 realizada por el usuario divinetribe, que preserva el torre de visión intacto para su ejecución nativa en Apple Silicon mediante la librería `mlx-vlm`.

El modelo parte de Qwen3-VL-8B-Instruct (arquitectura `Qwen3VLForConditionalGeneration`, con torre de visión `qwen3_vl` y decodificador de texto `qwen3_vl_text`) y se entrena con SFT de arranque en frío seguido de GDPO sobre siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas. Es relevante porque aborda una tarea concreta —la generación de código estético a partir de estímulos visuales— con un pipeline de RL específicamente diseñado para ello, y porque esta conversión concreta permite ejecutarlo localmente en Macs sin cuantización.

Esta build ocupa 17,5 GB repartidos en cuatro shards con 750 tensores, y el autor ofrece alternativas de 8 bits (para equipos de 16 GB) y 4 bits (para equipos de 8 GB) que superaron la misma comprobación de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión `qwen3_vl` + decodificador de texto `qwen3_vl_text`) |
| Parámetros totales | 8.767.123.696 (8,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | bf16 (esta build); variantes 8-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16, 750 tensores, 4 shards, 17,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal denso de tipo vision-lenguaje: una torre de visión Qwen3-VL procesa las imágenes y alimenta un decodificador de texto Qwen3-VL. El modelo base es Qwen3-VL-8B-Instruct, sobre el que Microsoft aplicó un entrenamiento de dos fases: primero SFT de arranque en frío y después GDPO (una variante de optimización de política con recompensas) sobre siete canales de recompensa distintos. La innovación técnica central es la separación de requisitos semánticos y señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas, lo que permite optimizar por separado la corrección del contenido (texto, límites, gráficos) y la calidad visual (contenido, disposición, estilo) del HTML/CSS generado.

La conversión a MLX bf16 no introduce cambios de calidad: es un repackaging de los pesos originales en precisión completa, con el torre de visión preservado. El autor indica explícitamente que el único trabajo realizado en este repositorio es la conversión a MLX bf16.

## Capacidades

- Generación de código HTML/CSS a partir de capturas de pantalla, diseños o instrucciones textuales, orientada a artefactos visuales (slides, pósters, dashboards, informes).
- Comprensión de imágenes: lectura de capturas, overlays translúcidos, figuras humanas, disposiciones y estilos visuales.
- Generación de alt-text a partir de imágenes.
- Razonamiento visual con verificación de plausibilidad (el ejemplo de control de calidad de pose muestra evaluación de articulaciones, miembros y postura).
- Generación de texto puro (funciona con `num_images=0` y sin argumento `image=`).
- Capacidades de código y diseño derivadas del entrenamiento específico en generación estética de código.
- Soporte de conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: dado un screenshot de una web o app, el modelo genera un único archivo HTML que reproduce la disposición y el estilo, útil para prototipado rápido y migraciones de diseño.
- Generación de dashboards e informes: a partir de una imagen de referencia o una descripción, produce HTML/CSS estructurado y editable con tablas, gráficos y bloques de contenido, adecuado para equipos que necesitan artefactos verificables y no imágenes planas.
- Creación de pósters y material de marketing: el modelo convierte un brief visual en HTML/CSS con jerarquía tipográfica y disposición, lo que permite iterar sobre el diseño editando el código resultante.
- Accesibilidad y documentación: genera alt-text descriptivo de imágenes y capturas, integrable en pipelines de publicación que requieren texto alternativo de calidad.
- Control de calidad visual automatizado: el ejemplo de pose-match QC muestra su uso para validar si una figura dibujada sobre una escena de cámara corresponde a una postura humana plausible, sin miembros extra ni articulaciones invertidas; aplicable a verificación de overlays en juegos, RA o herramientas de edición.
- Prototipado local en Apple Silicon: al ejecutarse con `mlx-vlm` en bf16, permite a desarrolladores en Macs probar y ajustar prompts de generación de UI sin depender de APIs externas ni de GPUs dedicadas.
- Generación de slides a partir de contenido textual: con `num_images=0` puede producir presentaciones HTML a partir de un guion o conjunto de datos, útil para generación automática de reportes periódicos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia del paper de AesCode (300 prompts de infografía, puntuados en una pista programática `Rule` —Text, Bound, Chart— y una checklist `Visual` —Content, Layout, Style—, con `Overall` como media de ambas, promediado sobre tres generaciones sin selección).

| Benchmark | AesCode-8B | GPT-5.5 (referencia) | Claude Opus 4.8 (referencia) |
|---|---|---|---|
| Overall | 82,94 | 81,28 | 80,39 |
| Rule | 90,07 | no disponible | no disponible |
| Visual (mejora vs. Qwen3-VL-8B backbone) | +31,1 puntos | no disponible | no disponible |

El paper reporta que este resultado de 8B supera las filas de GPT-5.5 y Claude Opus 4.8 en la misma tabla. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM/unified memory para bf16: aproximadamente 17,5 GB de pesos más overhead de activaciones y KV cache; en la práctica requiere un Mac con 24 GB o más de memoria unificada para funcionar con holgura.
- Variante 8-bit: pensada para equipos de 16 GB según el autor.
- Variante 4-bit: pensada para equipos de 8 GB según el autor.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU consumer: sí, en Macs con memoria unificada adecuada; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (librería oficial de esta build); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (esta build MLX bf16) | 8,8B | no disponible | Generación de HTML/CSS estético desde visión | Apache-2.0 | Hugging Face, formato MLX |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| GPT-5.5 (referencia en paper) | no disponible | no disponible | Propietario, uso general | propietaria | API |
| Claude Opus 4.8 (referencia en paper) | no disponible | no disponible | Propietario, uso general | propietaria | API |

La comparación relevante es con su backbone Qwen3-VL-8B-Instruct, sobre el que AesCode mejora 31,1 puntos en la pista Visual según el paper, y con los modelos propietarios de referencia, a los que supera en la evaluación Overall del paper. No se dispone de comparativas con otros modelos open source especializados en generación de código estético en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a GPUs NVIDIA sin reconversión.
- El tamaño bf16 (17,5 GB) exige equipos con memoria unificada generosa; las variantes 8-bit y 4-bit son las opciones para equipos más modestos.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto y conviene validarlo antes de usarlo en producción en castellano.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar su uso en documentos o conversaciones largas.
- Riesgo de alucinación inherente a los modelos generativos: el HTML/CSS producido puede contener elementos plausibles pero incorrectos respecto a la imagen de entrada; el propio ejemplo de QC del autor muestra una lectura imperfecta (manos a la altura de la cintura en lugar de en guardia).
- El modelo está especializado en generación estética de código; su rendimiento en tareas generales de texto o código no está documentado y probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3-VL y del checkpoint original de Microsoft antes de un uso comercial.
- No se documenta soporte de tool calling ni de modo thinking, por lo que no es adecuado para pipelines agénticos que dependan de esas capacidades.
- Las cifras de benchmarks provienen de la evaluación propia del paper, no de terceros independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo original de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código: https://github.com/microsoft/AesCode
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
