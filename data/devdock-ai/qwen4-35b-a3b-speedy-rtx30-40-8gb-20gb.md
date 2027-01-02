# DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB

## Resumen

Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB es una cuantización de 4 bits de los expertos del modelo Qwen/Qwen4-35B-A3B, publicada por DevDock-AI dentro de su colección "Speedy models". Su objetivo es permitir la ejecución de un modelo MoE de gran tamaño en tarjetas GeForce RTX de las series 30 y 40 con entre 8 y 20 GB de VRAM, mediante un formato propio (`model-4bit.speedy`) que solo puede leer la herramienta Speedy de DevDock-AI a partir de su versión 0.8.2, aún no publicada en el momento de la ficha.

El modelo conserva la arquitectura MoE del modelo base (etiquetado como qwen4 y moe), con atención a imagen y texto (`image-text-to-text`) y capacidades de codificación y conversación. El repositorio ocupa 33,1 GB e incluye únicamente los expertos cuantizados a 4 bits (16,6 GB) más un directorio `shared/` de 16,5 GB con las partes compartidas, que según la model card son parcialmente comunes con otros modelos de la colección.

Es relevante porque propone un enfoque distinto al habitual (GGUF o cuantizaciones estándar) para ajustar un MoE de 35B a GPU de consumo: combina cuantización de expertos a 4 bits con decodificación especulativa y una colocación selectsiva de pesos entre VRAM y RAM según la memoria de la tarjeta. El autor reporta 245 tokens/s en una RTX 3080 de 10 GB y 353 tokens/s en una RTX 3080 de 20 GB en una tarea de escritura de un solo chat, entre un 15 y un 28 % más rápido que la versión GGUF equivalente con la configuración de setup para cada fichero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen/Qwen4-35B-A3B; el detalle interno de la arquitectura del modelo base no está disponible en la información proporcionada |
| Parámetros totales | 24.164.435.840 según los metadatos del Hub; el nombre del modelo indica 35B y 3B activos, discrepancia no aclarada por el autor |
| Parámetros activos | No disponible (el nombre sugiere 3B activos, sin confirmar en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en los expertos (formato propietario Speedy `model-4bit.speedy`); el modelo base está disponible en GGUF en el repositorio de unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` dentro del formato propietario Speedy (carpeta `model-4bit.speedy/` con `experts-00` a `experts-39.safetensors`, `manifest.json` y `SHA256SUMS`) más carpeta `shared/`; el tag del Hub incluye también `gguf`, que corresponde a la referencia al formato alternativo en la colección |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. La model card indica explícitamente que se ha aplicado cuantización de 4 bits a los expertos "so that more of them fit on the card", es decir, para reducir la huella de memoria de los bloques MoE y permitir cargar más expertos en VRAM. Los expertos se distribuyen en 40 ficheros safetensors, uno por capa, con un total de 16,6 GB. La carpeta `shared/` (16,5 GB) contiene las partes compartidas del modelo; su composición exacta no se detalla en la información disponible.

El procedimiento de cuantización emplea imatrix, según los tags del Hub (`imatrix`), un método habitual en cuantizaciones de llama.cpp que calibra los factores de cuantización con estadísticas de activaciones. La model card no documenta el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se usó RLHF o DPO. Tampoco detalla innovaciones de atención del modelo base. La innovación principal del repositorio es el formato Speedy, que solo lee la herramienta homónima de DevDock-AI en versión 0.8.2 o superior, y que incluye decodificación especulativa (tag `speculative-decoding`) con un método de colocación de pesos en memoria dependiente de la VRAM de la GPU.

## Capacidades

- Generación de texto conversacional y escritura de documentos, según los ejemplos de la model card (tarea de escritura en un chat).
- Codificación: el repositorio incluye el tag `coding` y está orientado a tareas de programación.
- Capacidad multimodal de entrada: el pipeline del Hub es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Decodificación especulativa: el formato incluye soporte para esta técnica, que acelera la generación y contribuye a las cifras de tokens por segundo reportadas.
- Ejecución en múltiples GPU: la model card indica que "with several cards the smallest one decides" para la colocación de pesos, por lo que soporta despliegue multi-GPU.
- Idioma y otras capacidades específicas (tool calling, agentes, razonamiento multi-paso): no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a la programación en un PC de desarrollo con una RTX 3070 o 4060 Ti de 8 GB: el modelo encaja en la franja de 8 a 20 GB que cubre este repositorio y está etiquetado para codificación, con hasta 245 tokens/s reportados en una RTX 3080 de 10 GB, suficiente para autocompletado y generación interactiva de código.
- Chat de larga duración en una RTX 3080 de 10 GB: la decodificación especulativa y la colocación selectiva de pesos en RAM (unos 15 GB en RAM para tarjetas de 10 GB) permiten mantener una conversación con un MoE de decenas de miles de millones de parámetros en una GPU de gama media.
- Estación de trabajo con RTX 4080 o 4070 Ti SUPER de 16 GB: el caso de uso natural es un asistente multiusuario local con entrada de imagen, ya que el pipeline es image-text-to-text y la memoria se reparte entre 10 GB de VRAM aproximadamente y el resto en RAM.
- Prototipado de agentes con varias GPU: la opción multi-GPU del setup permite repartir un MoE grande en dos tarjetas de 10-12 GB cada una, útil para laboratorios con estaciones de trabajo ya existentes.
- Evaluación comparativa de métodos de cuantización: el repositorio permite comparar directamente el formato Speedy 4-bit con el GGUF de unsloth en las mismas tarjetas; el autor reporta entre un 15 y un 28 % de mejora.
- Servidores de imágenes en GPUs RTX 3090 o 4090 de 24 GB: aunque en 24 GB la recomendación del autor es el GGUF, el modo `--files 4bit` deja solo unos 2 GB de pesos en RAM frente a los aproximadamente 7 GB del GGUF.

## Benchmarks y rendimiento

La única información de rendimiento publicada en la model card son cifras de velocidad de generación, no benchmarks de calidad:

| Métrica | RTX 3080 10 GB | RTX 3080 20 GB | Mejora frente a GGUF |
|---|---|---|---|
| Velocidad (escritura, un chat) | 245 tokens/s | 353 tokens/s | +15 a 28 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM y colocación: el autor indica que setup decide la colocación según la memoria de la tarjeta, no según el nombre del modelo. Los pesos en RAM estimados son: 2 GB en tarjetas de 24 GB (con `--files 4bit`), 6 GB en 20 GB, 10 GB en 16 GB, 13 GB en 12 GB, 15 GB en 10 GB y 17 GB en 8 GB.
- GPU soportadas por el autor: GeForce RTX serie 30 y 40. Tabla de referencia de la model card: RTX 3050, 3060, 3060 Ti, 3070, 3070 Ti, 4060 y 4060 Ti (8 GB); RTX 3080 y 3050 (10 GB); RTX 3060, 3080, 3080 Ti, 4070, 4070 SUPER y 4070 Ti (12 GB); RTX 4060 Ti, 4070 Ti SUPER, 4080 y 4080 SUPER (16 GB); RTX 3080 especial (20 GB); RTX 3090, 3090 Ti y 4090 (24 GB). En portátiles: RTX 4060 y 4070 (8 GB), RTX 4080 (12 GB), RTX 4090 (16 GB).
- Fuera de alcance: RTX 20, RTX 50 y Mac no deben usar estos ficheros; el autor recomienda el GGUF de unsloth. En RTX 50 con 24 GB o más existe una variante Speedy específica.
- Estado de pruebas: solo se han probado tarjetas de 10 y 20 GB. Windows, RTX 40 y tarjetas de 8, 12, 16 y 24 GB no se han probado con estos ficheros.
- Despliegue: requiere Speedy 0.8.2 o superior (no publicada en el momento de escribir la ficha) y se instala con `./setup.sh --family qwen4`. La model card no menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos ficheros; para esos entornos existe la versión GGUF de unsloth.
- Throughput: 245 tokens/s en RTX 3080 de 10 GB y 353 tokens/s en RTX 3080 de 20 GB, ambos en una tarea de escritura de un solo chat. No se proporcionan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | VRAM objetivo | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB (este) | Speedy 4-bit | 33,1 GB de repo (modelo 16,6 GB + shared 16,5 GB) | RTX 30/40 de 8-20 GB | 245-353 tokens/s en RTX 3080 | Apache 2.0 | Solo con Speedy ≥0.8.2 |
| unsloth/Qwen4-35B-A3B-GGUF | GGUF | No disponible | RTX 20/50, Mac, 24 GB en RTX 30/40 | Base de la comparación; entre un 15 y un 28 % más lento que Speedy | No disponible en la información proporcionada | Disponible en el Hub |
| Qwen4-35B-A3B-Speedy-RTX50 24 GB o más | Speedy | No disponible | RTX 50 con 24 GB o más | No disponible | Apache 2.0 (heredada del modelo base según la tarjeta) | Disponible en el Hub |
| Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB | Speedy | No disponible | RTX 30/40 de 12 GB | No disponible | No disponible | Disponible en el Hub, misma familia Speedy |

## Limitaciones y advertencias

- Dependencia de software no publicado: los ficheros solo los lee Speedy 0.8.2 o superior, versión que la propia model card indica que aún no está publicada; las versiones anteriores no pueden leerlos. No hay soporte documentado para llama.cpp, vLLM, Ollama u otros motores.
- Estado de validación muy limitado: solo se ha probado en tarjetas de 10 y 20 GB (RTX 3080). Windows, las RTX 40 y las capacidades de 8, 12, 16 y 24 GB no se han probado, y la ejecución en esas configuraciones no está garantizada.
- Requiere mucha RAM del sistema: entre 2 y 17 GB adicionales según la VRAM de la tarjeta, lo que puede descartar equipos con poca memoria del host.
- Restricción de hardware: no está destinado a RTX 20, RTX 50 ni Mac, donde el autor recomienda expresamente el GGUF.
- Ambigüedad en el tamaño: el nombre indica 35B y 3B activos, pero los metadatos del Hub registran 24.164.435.840 parámetros; no se aclara en la documentación si los 35B corresponden a un modelo con cabezas o embeddings adicionales o si hay un error de nomenclatura.
- Sin datos de calidad: no se han publicado benchmarks de precisión (MMLU, HumanEval, GSM8K), por lo que el impacto de la cuantización a 4 bits de los expertos sobre la calidad no está cuantificado.
- Idiomas y sesgos: no se ha indicado la cobertura de idiomas ni se documentan sesgos del modelo base.
- Riesgo de alucinación: no documentado para este modelo concreto; al ser una cuantización de un modelo de lenguaje grande, aplican las precauciones habituales en producción.
- Licencia Apache 2.0, permisiva para uso comercial, pero la herramienta Speedy que da soporte es un componente independiente del repositorio de código abierto del autor y su licencia no se detalla en la información disponible.
- Uso de la memoria del sistema y de la GPU: el ajuste automático por tamaño de VRAM puede dejar pesos en RAM, lo cual reduce la velocidad de forma no lineal en tarjetas pequeñas; el número de tokens/s solo se ha medido en dos configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB
- Colección Speedy models: https://huggingface.co/collections/DevDock-AI/speedy-models-6b33d93d2f203ecc63c45ae1
- Listado de cuantizaciones Qwen4-35B-A3B de DevDock-AI: https://huggingface.co/DevDock-AI/models?search=Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante para RTX 50: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX50
- Repositorio de Speedy: https://github.com/DevDock-AI/Speedy
- Modelo Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB: https://huggingface.co/DevDock-AI/Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB
- Alternativa INT4 de Muse-Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Comparativa de tarjetas GeForce de escritorio: https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
- Comparativa de tarjetas GeForce para portátil: https://www.nvidia.com/en-us/geforce/laptops/compare/
