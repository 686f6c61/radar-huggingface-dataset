# internlm/InternLumina-U2

## Resumen

Intern Lumina U2 es un modelo multimodal unificado desarrollado por el equipo Intern Lumina U2 del Shanghai AI Laboratory (organización InternLM). Su objetivo es cubrir en un único modelo tareas de comprensión y generación que habitualmente requieren sistemas separados: respuesta a preguntas sobre texto, generación de imágenes a partir de texto, comprensión de imágenes, edición de imágenes, comprensión de vídeo y comprensión de 3D. Se presenta como un modelo "any-to-any" que integra lenguaje, imagen, vídeo y 3D en un mismo marco.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) de 16.000 millones de parámetros totales con 1.000 millones de parámetros activos (16B-A1B), lo que busca un coste de inferencia bajo manteniendo capacidad. La parte visual no se basa en un VAE continuo, sino en una representación visual totalmente discreta de 8 codebooks construida sobre AToken, y el modelo emplea difusión sobre esos tokens discretos en lugar de decodificación autorregresiva clásica para generar imágenes.

El repositorio aloja dos conjuntos de checkpoints de la misma arquitectura entrenados en pilas de hardware distintas: `ascend/` (NPUs Huawei Ascend) y `nvidia/` (GPUs NVIDIA). La licencia es Apache 2.0 y el repo ocupa aproximadamente 101,4 GB. Es relevante ahora porque propone un enfoque de difusión discreta multi-codebook para unificar generación y comprensión visual en un solo modelo disperso, aunque sus resultados publicados son todavía preliminares y parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusión sobre tokens visuales discretos (8 codebooks, basado en AToken) |
| Parametros totales | 16B |
| Parametros activos | 1B (16B-A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Checkpoints | `ascend/` (NPUs Huawei Ascend) y `nvidia/` (GPUs NVIDIA) |
| Tamaño del repositorio | ~101,4 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

Intern Lumina U2 combina un backbone transformer disperso de tipo MoE (16B totales, 1B activos) con una representación visual totalmente discreta de 8 codebooks derivada de AToken. La generación y edición de imágenes se formula como un proceso de difusión sobre esos tokens visuales discretos, en lugar de usar un decodificador de imágenes continuo tipo VAE o un modelo de difusión latente convencional. El mismo espacio de representación se reutiliza para comprensión de imagen, vídeo y 3D, lo que permite un único modelo para entrada y salida en varias modalidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF o DPO. La model card indica que el informe técnico está pendiente de publicación. Sí se documenta que existen dos checkpoints con la misma arquitectura entrenados sobre hardware distinto (Ascend y NVIDIA), lo que sugiere un esfuerzo deliberado de portabilidad entre pilas de aceleración.

## Capacidades

- Generación de texto y respuesta a preguntas sobre texto.
- Generación de imágenes a partir de texto (text-to-image).
- Comprensión de imágenes (image understanding).
- Edición de imágenes (image editing).
- Comprensión de vídeo.
- Comprensión de 3D.
- Modelo unificado "any-to-any" con una única representación visual discreta para todas las tareas visuales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés (`en`).
- Modo thinking, visión, audio: la visión está cubierta; audio y modo thinking no disponibles en la información proporcionada.

## Casos de uso

- Edición de imágenes asistida por lenguaje natural: el modelo puede recibir una imagen y una instrucción textual y producir una versión editada, gracias a que comparte el mismo espacio de tokens visuales discretos para comprensión y generación.
- Generación de imágenes en pipelines de contenido: al ser un MoE de 1B parámetros activos, permite servir text-to-image con un coste de cómputo por token bajo en comparación con modelos densos del mismo tamaño total.
- Búsqueda y catalogación de vídeo: la capacidad de comprensión de vídeo permite generar descripciones, etiquetas o respuestas sobre clips sin cambiar de modelo respecto al resto del sistema.
- Análisis de escenas y activos 3D: la comprensión de 3D integrada permite responder preguntas sobre geometría o contenido de mallas y escenas dentro del mismo marco multimodal.
- Asistentes visuales conversacionales: combinación de comprensión de imagen y generación de texto para responder preguntas sobre capturas, diagramas o fotografías.
- Investigación en representaciones visuales discretas: el uso de 8 codebooks sobre AToken y difusión discreta lo convierte en una base para experimentar con tokenizadores visuales alternativos a los VAE continuos.
- Evaluación de portabilidad de hardware: los checkpoints `ascend/` y `nvidia/` permiten comparar el mismo modelo en pilas de aceleración distintas para estudios de rendimiento y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados son preliminares y parciales, y que las tablas completas de comparación aparecerán en el informe técnico pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa ~101,4 GB en safetensors, lo que corresponde a los pesos en precisión de entrenamiento (aproximadamente BF16/FP16 para 16B parámetros) y probablemente a ambos checkpoints; la VRAM real dependerá de la cuantización, que no está documentada.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, un modelo de 16B en BF16 requiere del orden de 32 GB solo para pesos, por lo que encaja en A100 40/80 GB, H100 o GPUs con 48 GB o más.
- ¿Cabe en GPU de consumo? En BF16 no en tarjetas de 24 GB; requeriría cuantización, cuyos formatos no están documentados. No hay confirmación de soporte en RTX 4090.
- Opciones de despliegue: la model card remite al repositorio de GitHub para el código de inferencia y el script `infer_1024_sft.sh`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones suficientes de modelos comparables en la información proporcionada para establecer una comparación rigurosa. Como referencia cualitativa, los modelos unificados de comprensión y generación de la misma familia de tamaño (por ejemplo, propuestas unificadas multimodal de 7B-20B) suelen emplear decodificadores visuales continuos, mientras que Intern Lumina U2 apuesta por difusión discreta multi-codebook con un backbone MoE de 1B activos. La comparación numérica de parámetros, contexto, rendimiento y licencia queda como no disponible.

## Limitaciones y advertencias

- Resultados de benchmarks preliminares y parciales; no hay tablas completas publicadas.
- Idioma declarado únicamente inglés (`en`); el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo multimodal generativo, existe riesgo de alucinación tanto en texto como en imágenes.
- No se documentan los tipos de cuantización soportados, lo que complica planificar despliegues con restricciones de VRAM.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes de terceros citados (AToken) antes de producción.
- El pipeline `any-to-any` y el soporte en `transformers` no implican necesariamente integración lista para producción; el código de inferencia vive en el repositorio de GitHub.
- El tamaño del repositorio (~101,4 GB) y la existencia de dos checkpoints pueden complicar la descarga y el almacenamiento en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/InternLumina-U2
- Paper: https://huggingface.co/papers/2610.20818
- Página del proyecto: https://internlm.github.io/InternLumina-U2/
- Código: https://github.com/InternLM/InternLumina-U2
- Benchmarks (repo): https://github.com/InternLM/InternLumina-U2#-benchmarks
- AToken (Apple): https://github.com/apple/ml-atoken
