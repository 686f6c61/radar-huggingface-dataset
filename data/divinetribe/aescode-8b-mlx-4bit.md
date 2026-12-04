# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/AesCode-8B, un modelo multimodal vision-lenguaje especializado en generar artefactos visuales ricos en información (presentaciones, pósters, paneles de control, informes) como HTML/CSS estructurado, editable y verificable. Lo desarrolla Microsoft, partiendo de Qwen3-VL-8B-Instruct como base y aplicando SFT con arranque en frío seguido de GDPO (optimización de política con descomposición de recompensas) sobre siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas.

Esta variante concreta la publica el usuario divinetribe en Hugging Face y mantiene intacta la torre de visión, de modo que el modelo puede leer un diseño o una captura de pantalla y devolver el HTML/CSS correspondiente en Apple Silicon. La cuantización es mixta (5,256 bits por peso de media, con capas sensibles conservadas a mayor precisión), ocupa 5,4 GB en dos shards con tamaño de grupo 64 y está pensada para máquinas de 8 GB de memoria unificada. La arquitectura es Qwen3VLForConditionalGeneration, con torre de visión qwen3_vl alimentando un decodificador qwen3_vl_text, y 8.767.123.696 parámetros totales.

Su relevancia actual radica en que cubre un nicho poco atendido: la generación de código estético guiada por imagen, evaluada con métricas programáticas y visuales, y con licencia Apache-2.0 que permite uso comercial. El modelo base declara un resultado global de 82,94 en la evaluación propia del paper, por encima de referencias como GPT-5.5 y Claude Opus 4.8 en la misma tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con precisión mixta (5,256 bits por peso de media), tamaño de grupo 64; existen variantes bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 5,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-lenguaje. La torre de visión qwen3_vl procesa la imagen y alimenta el decodificador de texto qwen3_vl_text, siguiendo el esquema de Qwen3-VL-8B-Instruct, del que hereda la arquitectura. El entrenamiento del modelo original parte de ese checkpoint y aplica un arranque en frío con SFT, seguido de GDPO sobre siete canales de recompensa. La innovación central es la separación entre requisitos semánticos y señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas, lo que permite optimizar de forma independiente la corrección del contenido y la calidad estética del artefacto generado.

La conversión a MLX mantiene la torre de visión completa y aplica cuantización mixta de 4 bits: las capas sensibles se conservan a mayor precisión, con una media de 5,256 bits por peso y tamaño de grupo 64. El autor indica que esta variante pasó la misma prueba de lectura de pose que las versiones bf16 y 8 bits antes de publicarse.

## Capacidades

- Generación de código HTML/CSS a partir de una imagen: reconstruye diseños, capturas de pantalla o referencias visuales como un único archivo HTML editable.
- Generación de artefactos visuales ricos en información: presentaciones, pósters, paneles de control e informes con estructura verificable.
- Comprensión de imágenes: lectura de figuras, poses, superposiciones translúcidas y escenas, con respuesta a preguntas de control de calidad visual.
- Generación de texto sin imagen: funciona en modo solo texto con `num_images=0`.
- Descripción de imágenes y generación de texto alternativo (alt-text).
- Razonamiento visual multimodal combinado con generación de código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: un equipo de desarrollo puede alimentar una captura de pantalla de un diseño y obtener un archivo HTML/CSS único que reproduce la estructura y el estilo, acelerando el paso de diseño a implementación.
- Generación automática de paneles de control: el modelo produce HTML/CSS estructurado para paneles con gráficos y métricas, adecuado para prototipado rápido de herramientas internas de visualización de datos.
- Creación de presentaciones y pósters: a partir de una referencia visual o una descripción, genera artefactos editables y verificables, útil en equipos de marketing o comunicación que necesitan iterar rápido sobre materiales gráficos.
- Accesibilidad y alt-text: dado que lee imágenes con precisión, puede generar descripciones textuales de figuras y capturas para cumplir requisitos de accesibilidad en sitios web y aplicaciones.
- Control de calidad visual en aplicaciones de visión por computador: el ejemplo de la model card muestra su uso para verificar si una figura dibujada corresponde a una pose humana correcta, sin miembros extra ni articulaciones invertidas, aplicable a videojuegos de movimiento o sistemas de entrenamiento.
- Prototipado local en Apple Silicon: con 5,4 GB y soporte de mlx-vlm, encaja en flujos de trabajo de desarrolladores que trabajan en portátiles Mac de 8 GB y necesitan un modelo multimodal de código sin depender de la nube.
- Generación de informes HTML: convierte datos e indicaciones en informes estructurados con maquetación cuidada, útil para automatizar la publicación de resultados periódicos.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación propia del paper de AesCode sobre el modelo base, no a esta cuantización de 4 bits. La evaluación emplea 300 prompts de infografía, con una pista programática `Rule` (Text, Bound, Chart) y una lista de verificación `Visual` (Content, Layout, Style), promediando tres generaciones sin selección.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual en 31,1 puntos sobre Qwen3-VL-8B de referencia |
| GPT-5.5 (con referencia) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (con referencia) | 80,39 | no disponible | Fila de la misma tabla del paper |

El autor advierte que la cuantización de 4 bits intercambia precisión por tamaño, por lo que los resultados exactos de esta variante pueden diferir de los del modelo base. No se han publicado resultados específicos de esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,4 GB de pesos en dos shards; pensado para máquinas con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (requisito de MLX); no aplicable a GPU NVIDIA en este formato.
- Cabe en consumer GPU: no en el sentido habitual de GPU dedicada; está orientado a Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: mlx-vlm (librería declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Variantes de calidad: bf16 (calidad completa) y 8 bits (intermedia), publicadas por el mismo autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit | 8,77B | no disponible | Visión + generación de código HTML/CSS | Apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-8B | 8,8B | no disponible | Visión + generación de código HTML/CSS (original) | Apache-2.0 | Hugging Face (Microsoft) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face (Qwen) |

La comparación relevante es con el checkpoint original de Microsoft, que ofrece la misma arquitectura y capacidades sin la pérdida de precisión de la cuantización, y con Qwen3-VL-8B-Instruct, del que AesCode hereda la arquitectura pero al que supera en la tarea específica de generación de artefactos visuales según el paper.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce pérdida de precisión respecto al bf16; el autor recomienda esta variante solo cuando el tamaño es la restricción principal.
- El modelo tiende a colocar los brazos bajos en lugar de en guardia alta al leer poses, un rasgo del modelo base que persiste en todas las cuantizaciones.
- Riesgo de alucinación en la generación de código HTML/CSS: los artefactos pueden ser visualmente plausibles pero contener errores estructurales o de contenido; se recomienda verificación programática.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que la cobertura multilingüe no está garantizada.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas largas.
- Formato MLX exclusivo: no es directamente utilizable en ecosistemas CUDA o en herramientas estándar de servidor de inferencia.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct del que deriva.
- El repositorio tiene pocas descargas (462) y ningún like, lo que limita la validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base original: https://huggingface.co/microsoft/AesCode-8B
- Base arquitectónica: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código: https://github.com/microsoft/AesCode
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
