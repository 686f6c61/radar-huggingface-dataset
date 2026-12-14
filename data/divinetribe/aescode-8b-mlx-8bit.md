# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo AesCode-8B de Microsoft, orientada a ejecutar generación de código y visión multimodal de forma nativa en Apple Silicon. El modelo original parte de Qwen3-VL-8B-Instruct y se entrena para producir artefactos visuales ricos en información (presentaciones, pósteres, paneles de control, informes) como HTML/CSS estructurado, editable y verificable. Esta conversión concreta, publicada por el usuario divinetribe, mantiene intacta la torre de visión para que el modelo pueda leer un diseño o una captura de pantalla y devolver el HTML/CSS correspondiente.

La arquitectura es Qwen3VLForConditionalGeneration, con una torre de visión qwen3_vl que alimenta un decodificador qwen3_vl_text, y un total de 8,8 mil millones de parámetros. El entrenamiento combina SFT de arranque en frío con GDPO (un método de optimización por preferencias) sobre siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas.

Su relevancia actual radica en que permite desplegar un modelo de generación de código visual en equipos con 16 GB de memoria unificada, a costa de una ligera pérdida de precisión frente a la versión bf16. El repositorio ocupa 9,9 GB y se distribuye en dos shards con cuantización de grupo de tamaño 64, a 8,993 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8,8 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group size 64); existen variantes bf16 y 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 bits, dos shards) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso de 8,8B parámetros construido sobre Qwen3-VL-8B-Instruct. La torre de visión procesa imágenes y las proyecta al decodificador de texto, que genera la salida en formato HTML/CSS. El checkpoint original de Microsoft se entrenó con SFT de arranque en frío seguido de GDPO sobre siete canales de recompensa, con supervisión estructurada en grafo que separa los requisitos semánticos de las señales visuales y con recompensas multimodales desacopladas. Esta conversión concreta solo aplica la cuantización a 8 bits en MLX, manteniendo la torre de visión sin cuantizar.

La innovación principal del modelo original es su enfoque de generación de código estético: en lugar de producir HTML genérico, aprende a estructurar la información visual (jerarquía, disposición, estilo) de forma verificable mediante reglas programáticas. La cuantización a 8 bits reduce el tamaño aproximadamente a la mitad respecto a bf16, pensada para máquinas de 16 GB, y el autor indica que superó la misma prueba de lectura de visión que la versión bf16 antes de publicarse.

## Capacidades

- Generación de código HTML/CSS a partir de imágenes, capturas de pantalla o diseños.
- Comprensión de imágenes y razonamiento visual (pose, composición, elementos gráficos).
- Generación de texto solo, invocando el modelo con `num_images=0`.
- Creación de artefactos visuales estructurados: presentaciones, pósteres, paneles de control e informes.
- Generación de texto alternativo (alt-text) para imágenes.
- Conversación multi-turno en formato chat.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: el modelo lee una screenshot de una aplicación y devuelve un único archivo HTML con el marcado y los estilos equivalentes, útil para prototipado rápido y migraciones de UI.
- Generación de paneles de control e informes: a partir de una imagen de referencia o de una descripción, produce HTML/CSS estructurado y editable que puede integrarse en herramientas de business intelligence.
- Creación de presentaciones y pósteres: genera diapositivas y carteles con jerarquía visual y contenido verificable, adecuado para equipos de marketing o docencia que necesitan artefactos editables.
- Accesibilidad web: genera alt-text descriptivo para imágenes y produce marcado semántico, lo que facilita cumplir requisitos de accesibilidad en sitios existentes.
- Control de calidad visual en aplicaciones: como demuestra el ejemplo de pose-match del autor, puede verificar si una figura superpuesta corresponde a una pose humana correcta, aplicable a juegos de movimiento o herramientas de entrenamiento.
- Prototipado local en Apple Silicon: al caber en máquinas de 16 GB, permite iterar sobre diseños y código en un portátil Mac sin depender de servicios en la nube, con la privacidad que ello implica.
- Generación de código en pipelines de diseño: integrado vía mlx-vlm, puede alimentar flujos que conviertan mockups en componentes HTML reutilizables dentro de un repositorio.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del paper de AesCode (arXiv:2610.18860): 300 prompts de infografía puntuados en una pista programática `Rule` (Text, Bound, Chart) y una lista `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin selección. Las cifras corresponden al modelo AesCode-8B original; esta cuantización a 8 bits puede desviarse ligeramente.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | +31,1 puntos en Visual sobre su backbone Qwen3-VL-8B con referencia |
| GPT-5.5 (con referencia) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (con referencia) | 80,39 | no disponible | Fila de la misma tabla del paper |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 9,9 GB en 8 bits; en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos más el overhead de mlx-vlm, por lo que el autor lo orienta a máquinas de 16 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no está pensado para GPU NVIDIA por ser formato MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere hardware Apple. Para equipos de 16 GB es la variante recomendada; para máxima calidad existe la bf16.
- Opciones de despliegue: mlx-vlm (librería nativa del repo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit | 8,8B | no disponible | Código visual HTML/CSS, multimodal | Apache-2.0 | Hugging Face (este repo) |
| AesCode-8B-MLX-bf16 | 8,8B | no disponible | Igual, calidad completa | Apache-2.0 | Hugging Face (mismo autor) |
| AesCode-8B-MLX-4bit | 8,8B | no disponible | Igual, menor tamaño | Apache-2.0 | Hugging Face (mismo autor) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | Visión-lenguaje general | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida de precisión respecto a bf16; el autor recomienda bf16 cuando se busca calidad completa.
- El modelo está especializado en generación de HTML/CSS y artefactos visuales; su rendimiento en tareas generales de texto o código no está documentado.
- Riesgo de alucinación en la interpretación de imágenes y en la generación de marcado: el HTML producido debe validarse antes de usarse en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; no se especifican idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL y del checkpoint original de Microsoft.
- Dependencia del ecosistema MLX: no es desplegable directamente en GPU NVIDIA ni en servidores x86 convencionales sin conversión.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base en Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código del modelo original: https://github.com/microsoft/AesCode
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
