# mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality

## Resumen

Qwen3.6-27B es un modelo multimodal (texto e imagen) de tipo transformer denso con 27 mil millones de parámetros, desarrollado por el equipo Qwen (Alibaba). El repositorio que nos ocupa, publicado por el usuario mazrba, no es el modelo original, sino una conversión cuantizada al formato GGUF pensada para que el modelo pueda ejecutarse en GPU de consumo con 12 GB de VRAM, empleando cuantizaciones de 3, 4 y 5 bits. El autor la presenta como una versión de "alta fidelidad", orientada a preservar al máximo la capacidad de razonamiento y el matiz lingüístico del modelo base.

La relevancia de esta ficha está en el objetivo de despliegue: llevar un modelo multimodal de 27B a tarjetas como la RTX 3060 de 12 GB o la RTX 4070, mediante llama.cpp, Ollama o LM Studio, sin depender de A100 o H100. El modelo base destaca por su cobertura multilingüe, con soporte declarado para once idiomas, entre ellos el español, el árabe, el persa, el urdu, el bengalí y el tamil, además del inglés, portugués, turco, indonesio y turcomano.

Conviene señalar que la información disponible procede casi exclusivamente de la model card del autor y de páginas de terceros sobre requisitos de hardware; no se han publicado en esta información resultados de benchmarks ni detalles del entrenamiento del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) |
| Parametros totales | 27 mil millones (modelo denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa `--ctx-size 6048`) |
| Tipos de cuantizacion | GGUF K-Quants; variantes de 3 bits (IQ3_XXS), 4 bits y 5 bits |
| Idiomas soportados | en, es, ar, tr, pt, tk, fa, bn, ta, id, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye presumiblemente en safetensors; no confirmado en la información) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27B parámetros con capacidad multimodal: acepta texto e imagen como entrada y genera texto como salida. La model card del autor lo describe como "Transformer-based Multimodal" y lo etiqueta como `image-text-to-text`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La contribución técnica de este repositorio es la cuantización GGUF. El autor indica que emplea K-Quants y que ha ajustado el proceso para "preservar la máxima capacidad de razonamiento y el matiz lingüístico", ofreciendo variantes de 3, 4 y 5 bits. El ejemplo de ejecución incluido en la model card emplea un fichero `IQ3_XXS` (3 bits) con `--gpu-layers all`, `--flash-attn on` y `--kv-offload`, lo que sugiere que el autor ha validado el funcionamiento con offload de la caché KV a GPU. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imágenes y razonamiento sobre texto (visión-lenguaje).
- Generación de texto y razonamiento multi-turno.
- Capacidades multilingües en once idiomas: inglés, español, árabe, turco, portugués, turcomano, persa, bengalí, tamil, indonesio y urdu.
- Ejecución local en GPU de consumo mediante llama.cpp, Ollama y LM Studio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Otras modalidades (audio, vídeo): no disponibles.

## Casos de uso

- Análisis de documentos escaneados en español: el modelo puede recibir una imagen de una factura o un formulario y extraer los campos relevantes en texto, aprovechando su capacidad de image-text-to-text y su soporte del español.
- Atención al cliente multilingüe en local: con once idiomas declarados, se puede desplegar un asistente que atienda consultas en árabe, urdu o bengalí sin enviar datos a la nube, usando llama.cpp sobre una RTX 3060 de 12 GB.
- Descripción y etiquetado de imágenes en catálogos de producto: generación automática de descripciones y metadatos a partir de fotografías, con la ventaja de que el proceso corre íntegramente en hardware propio.
- Asistencia a la accesibilidad: conversión de capturas de pantalla o imágenes en explicaciones textuales para usuarios con discapacidad visual, en un despliegue de escritorio con Ollama o LM Studio.
- Procesamiento de documentación técnica con imágenes: interpretación de diagramas, esquemas y capturas dentro de manuales, combinando la entrada visual con el razonamiento textual del modelo.
- Prototipado e investigación en entornos con VRAM limitada: evaluación de un modelo de 27B multimodal en una única GPU de 12 GB, útil para experimentar con cuantizaciones de 3, 4 y 5 bits y medir el compromiso entre calidad y memoria.
- Traducción asistida entre los idiomas cubiertos: por ejemplo, español a árabe o inglés a tamil, con el modelo ejecutándose localmente y sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las páginas de terceros consultadas mencionan cifras de rendimiento aproximadas para el modelo base (por ejemplo, unos 42 tok/s en una RTX 4090 a Q4_K_M y un requisito de unos 22,1 GB a Q4_K_M), pero no son datos oficiales ni verificables y no se refieren a esta cuantización concreta, por lo que no se recogen como resultados de benchmark.

## Requisitos de hardware

- VRAM objetivo declarada por el autor: aproximadamente 10-12 GB, según la longitud de contexto.
- VRAM mínima recomendada: 12 GB (RTX 3060 12 GB, RTX 4070, RTX 3080 12 GB).
- RAM recomendada: 16 GB o más si se descargan capas a CPU.
- Almacenamiento: entre 15 y 20 GB libres para los pesos.
- Tamaño del repositorio: 12,0 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con las cuantizaciones de 3 y 4 bits; las de 5 bits pueden requerir más margen.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio.
- Ejemplo de ejecución del autor: `llama-server` con `--gpu-layers all`, `--flash-attn on`, `--kv-offload`, `--ctx-size 6048`, `--temp 0.4`, `--top-k 1`, `--top-p 0.8` y `--repeat-penalty 1.05`.
- Latencia y throughput: no disponibles para esta cuantización concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B (base) | 27B denso | no disponible | Sí | Apache 2.0 | Hugging Face (Qwen/Qwen3.6-27B) |
| Esta cuantización GGUF (mazrba) | 27B denso | no disponible | Sí | Apache 2.0 | Hugging Face, 432 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre otros modelos comparables de 27B multimodales, por lo que la comparativa se limita al modelo base y a esta conversión.

## Limitaciones y advertencias

- La cuantización a 3 y 4 bits introduce pérdida de calidad respecto al modelo base; el propio autor la presenta como un compromiso entre inteligencia, velocidad y memoria.
- No hay benchmarks publicados que permitan cuantificar la degradación real de esta cuantización frente al modelo original.
- El modelo base puede alucinar, especialmente en tareas de razonamiento prolongado o con imágenes ambiguas; no se documentan medidas de mitigación.
- No se detallan sesgos conocidos del modelo base ni del proceso de cuantización.
- El contexto efectivo en el ejemplo de ejecución se limita a 6048 tokens, muy por debajo de lo que suele ofrecer un modelo de esta categoría; la longitud máxima real no está confirmada.
- El soporte multilingüe se declara, pero no se aportan métricas por idioma; el rendimiento en tamil, bengalí o urdu puede ser inferior al del inglés.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-27B antes de desplegarlo en producción.
- El repositorio tiene 0 likes y 432 descargas, lo que indica poca validación por parte de la comunidad; no hay garantías de mantenimiento.
- El autor no documenta el proceso exacto de cuantización ni los ficheros incluidos, más allá del ejemplo con `IQ3_XXS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- README en español: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_ES.md
- README en árabe: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_AR.md
- README en indonesio: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_ID.md
- README en urdu: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_UR.md
- README en portugués: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_PT.md
- README en persa: https://huggingface.co/mazrba/qwen3.6-27b-12GB-VRAM-gguf-multilan-save-quality/blob/main/README_FA.md
- Requisitos de hardware (terceros): https://localmodel.run/model/qwen3.6-27b
- Requisitos de VRAM (terceros): https://vramglass.com/model/qwen/qwen3-6-27b
- Análisis de GPU (terceros): https://hardwarepedia.com/ai/qwen3-6-27b
- Referencia de VRAM (terceros): https://willitrunai.com/blog/qwen-3-6-27b-vram-requirements
- Ficha de VRAM y rendimiento (terceros): https://willitrunai.com/models/qwen-3.6-27b
