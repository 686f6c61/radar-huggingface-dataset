# divinetribe/AesCode-8B-MLX-bf16

## Resumen
AesCode-8B es un modelo vision-lenguaje especializado en generación de código estético: lee un diseño, captura de pantalla o boceto y devuelve HTML/CSS estructurado, editable y verificable (presentaciones, pósters, dashboards, informes). Lo desarrolla Microsoft a partir de Qwen3-VL-8B-Instruct, y esta ficha concreta es una conversión a MLX en bf16 realizada por el usuario divinetribe para ejecutarlo de forma nativa en Apple Silicon con la librería mlx-vlm.

El repositorio contiene los pesos completos en bf16 (sin cuantizar), con la torre de visión intacta: 750 tensores, 17,5 GB repartidos en cuatro shards y 8.767.123.696 parámetros. Es la variante de máxima calidad de una familia que incluye builds de 8 bits (para máquinas de 16 GB) y 4 bits (para máquinas de 8 GB).

Su relevancia actual radica en el nicho que cubre: no es un modelo de código generalista, sino uno entrenado con SFT de arranque en frío seguido de GDPO sobre siete canales de recompensa para separar requisitos semánticos de señales visuales. La licencia Apache-2.0 y el hecho de que quepa en un portátil Apple lo hacen utilizable en flujos locales de diseño a código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión `qwen3_vl` + decodificador `qwen3_vl_text`) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repo; existen builds oficiales del mismo autor en 8-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16), 750 tensores, 17,5 GB, 4 shards |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura multimodal de Qwen3-VL: una torre de visión que proyecta las imágenes a tokens y un decodificador de texto autorregresivo que las consume junto con el prompt. El checkpoint original de Microsoft parte de Qwen3-VL-8B-Instruct y se entrena en dos fases: un SFT de arranque en frío y después GDPO (una variante de optimización por preferencias) sobre siete canales de recompensa, con supervisión estructurada en grafo y recompensas desacopladas entre modalidades. El objetivo declarado es separar los requisitos semánticos del prompt de las señales puramente visuales del diseño de referencia.

La conversión de este repositorio no altera pesos ni añade entrenamiento: solo repaqueta el checkpoint `microsoft/AesCode-8B` en formato MLX bf16, conservando la torre de visión para que mlx-vlm pueda procesar imágenes. El número de tokens de entrenamiento, la composición del dataset y los detalles de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades
- Generación de HTML/CSS a partir de una imagen: reconstruye capturas de pantalla o diseños como un único archivo HTML editable.
- Generación de artefactos visuales estructurados: slides, pósters, dashboards e informes con contenido rico en información.
- Comprensión de imágenes: descripción de escenas, lectura de superposiciones y evaluación de poses (el ejemplo de control de calidad de pose viene documentado en la model card).
- Generación de alt-text a partir de capturas o diseños.
- Generación de texto sin imagen (modo solo texto con `num_images=0`).
- Razonamiento visual y verificación: la salida es HTML/CSS estructurado, lo que permite comprobaciones programáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Diseño a código en local: introducir una captura de un mockup y obtener un HTML/CSS único que se pueda abrir en el navegador, sin enviar el diseño a un servicio en la nube. Adecuado por la torre de visión intacta y por ejecutarse en Apple Silicon.
- Prototipado rápido de dashboards: a partir de una imagen de referencia de un panel de datos, generar la maqueta HTML con estructura y estilos, para iterar sobre ella antes de integrarla en el frontend real.
- Generación de presentaciones y pósters: producir artefactos visuales autocontenidos en HTML que se pueden imprimir o exportar, aprovechando el entrenamiento específico en infografías.
- Accesibilidad y documentación: generar alt-text y descripciones de capturas de producto o de interfaces para catálogos y documentación técnica.
- Control de calidad visual automatizado: evaluar si una imagen cumple criterios concretos (por ejemplo, si una pose dibujada es anatómicamente plausible) con una respuesta en lenguaje natural fundamentada en los píxeles.
- Reconstrucción de informes a partir de capturas: tomar una captura de un informe o tabla y devolver una versión HTML estructurada y verificable, útil para migraciones de contenido legacy.
- Asistente de diseño offline en portátil: flujos de trabajo en los que la confidencialidad del diseño impide usar APIs externas; el modelo corre en local con MLX.

## Benchmarks y rendimiento
Los datos provienen de la evaluación propia del paper de AesCode (arXiv:2610.18860): 300 prompts de infografía puntuados en una pista programática `Rule` (Text, Bound, Chart) y una lista de verificación `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin selección.

| Metrica | AesCode-8B | Qwen3-VL-8B (referencia) | GPT-5.5 (referencia) | Claude Opus 4.8 (referencia) |
|---|---|---|---|---|
| Overall | 82,94 | no disponible (mejora Visual de +31,1 puntos) | 81,28 | 80,39 |
| Rule | 90,07 | no disponible | no disponible | no disponible |
| Visual | no disponible (mejora de +31,1 sobre la base) | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware
- VRAM/unified memory para bf16: aproximadamente 17,5 GB solo de pesos, más overhead de activaciones y del procesador de visión; en la práctica se recomienda un Mac con 24 GB o más de memoria unificada.
- Variante 8-bit: pensada para máquinas de 16 GB según la model card.
- Variante 4-bit: pensada para máquinas de 8 GB según la model card.
- GPU: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4); no es un build para CUDA. Para A100/H100 habría que usar el checkpoint original de Microsoft en otro runtime.
- Consumer GPU: sí, en Apple Silicon; en GPU NVIDIA consumer no aplica este repositorio concreto.
- Despliegue: `mlx-vlm` (librería declarada). vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B (este repo, MLX bf16) | 8,8B | no disponible | Visión + generación de HTML/CSS estético | Apache-2.0 | Hugging Face, mlx-vlm |
| microsoft/AesCode-8B | 8,8B | no disponible | Checkpoint original | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Visión-lenguaje generalista | no disponible | Hugging Face |
| divinetribe/AesCode-8B-MLX-8bit | 8,8B | no disponible | Misma tarea, cuantizado 8 bits | Apache-2.0 | Hugging Face |
| divinetribe/AesCode-8B-MLX-4bit | 8,8B | no disponible | Misma tarea, cuantizado 4 bits | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Es una conversión de formato, no un modelo nuevo: la calidad es la del checkpoint de Microsoft y los fallos del original se heredan.
- El benchmark reportado es la evaluación propia del paper (300 prompts de infografía); no hay resultados en benchmarks estándar de código o razonamiento, por lo que la comparación con modelos generalistas es limitada.
- El ejemplo de control de calidad de pose de la model card muestra un fallo real (coloca las manos en la cintura en lugar de en guardia), lo que indica que la lectura visual no es perfecta.
- Riesgo de alucinación en la reconstrucción de contenido: al generar HTML a partir de una imagen, el modelo puede inventar texto o elementos no presentes.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no documentada, lo que complica planificar entradas con muchas imágenes o prompts largos.
- El formato MLX limita el despliegue a Apple Silicon; para producción en servidores con GPU NVIDIA hay que usar el checkpoint original.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-VL y del checkpoint de Microsoft antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Checkpoint original: https://huggingface.co/microsoft/AesCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código: https://github.com/microsoft/AesCode
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
