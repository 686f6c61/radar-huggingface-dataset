# midium-ai/Qwen3.5-0.8B-AWQ-4bit

## Resumen

midium-ai/Qwen3.5-0.8B-AWQ-4bit es una cuantizacion mixta de 4/5 bits en formato MLX del modelo Qwen/Qwen3.5-0.8B, un modelo vision-lenguaje de la familia Qwen3.5 de Alibaba. Ha sido empaquetado por Midium (midium.ai) con el objetivo de obtener inferencia rapida y de bajo consumo de memoria en dispositivos Apple Silicon, orientada a la descripcion de imagenes y documentos en local.

La cuantizacion aplica una receta no uniforme: la torre de vision se mantiene en BF16 sin cuantizar para preservar el detalle visual, las proyecciones sensibles del lenguaje (embeddings, atencion y ciertas proyecciones de atencion lineal) se cuantizan a 5 bits y el resto (MLP y proyecciones de atencion lineal restantes) a 4 bits, con calibracion AWQ multimodal sobre entradas reales de vision y texto. El resultado son 6,258 bits por peso efectivos y 662 MB en disco para un repositorio de 0,7 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal de ~0,8B de parametros en portatiles y equipos de sobremesa con memoria unificada, con licencia Apache 2.0 heredada del modelo base, sin necesidad de GPUs dedicadas de gran VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje con atencion lineal (familias de proyecciones linear_attn segun la receta de cuantizacion); detalles completos de capas no disponibles |
| Parametros totales | no disponible (etiqueta del nombre: 0.8B; el recuento del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4/5 bits mixta en MLX con cuantizacion afin (group_size=64), calibracion AWQ multimodal; torre de vision en BF16; 6,258 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamano en disco 662 MB, repositorio de 0,7 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, un modelo multimodal de ~0,8B de parametros que procesa entradas de imagen y texto (pipeline image-text-to-text). La receta de cuantizacion de Midium revela la presencia de una torre de vision (`vision_tower`), embeddings de tokens (`embed_tokens`), proyecciones de auto-atencion (`self_attn.*`) y proyecciones de atencion lineal (`linear_attn.in_proj_a`, `linear_attn.in_proj_b`, `linear_attn.out_proj`), lo que indica un diseño hibrido con capas de atencion lineal. No se dispone de informacion publicada sobre el numero de capas, dimensiones de la torre de vision ni longitud de contexto.

En cuanto al proceso de cuantizacion: la torre de vision queda en BF16 para no degradar la representacion visual; las proyecciones sensibles se cuantizan a 5 bits con group_size=64; el MLP y el resto de proyecciones de atencion lineal se cuantizan a 4 bits con group_size=64. La calibracion AWQ se realiza sobre entradas reales multimodales (vision y texto), lo que ajusta los factores de escala a la distribucion de activaciones propia de tareas de imagen-documento. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y descripcion de imagenes (pipeline image-text-to-text).
- Comprension de documentos escaneados y fotografias de documentos para describirlos o extraer su contenido.
- Conversacion multi-turno (tag "conversational").
- Entrada multimodal combinada de imagen y texto.
- Ejecucion local en Apple Silicon mediante MLX y la libreria mlx-vlm.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en la informacion disponible para esta ficha.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo recibe una imagen y genera texto descriptivo; la torre de vision en BF16 preserva detalle fino que suele degradarse en cuantizaciones agresivas, y el tamano de 662 MB permite ejecutarlo en portatiles Apple Silicon sin GPU dedicada.
- Digitalizacion asistida de documentos: para cada pagina escaneada, el modelo produce una descripcion textual o un resumen del contenido, util en archivos y gestorias que necesitan procesar lotes de documentos sin enviar datos a la nube.
- Asistencia de accesibilidad: generacion de descripciones alternativas para imagenes en aplicaciones y catalogos, con ejecucion on-device que evita enviar imagenes de usuarios a servidores externos.
- Clasificacion y etiquetado asistido de imagenes: a partir de la descripcion generada, un pipeline posterior aplica reglas o un clasificador para etiquetar productos, tickets o fotografias en una base de datos, manteniendo el coste por imagen bajo y sin coste de API.
- Integracion en flujos de trabajo de escritorio: mediante mlx-vlm, se puede invocar desde scripts en macOS para procesar imagenes de una carpeta y generar metadatos en batch, aprovechando la memoria unificada del chip.
- Prototipado de aplicaciones multimodal conversacionales: el tag conversational habilita dialogos sobre imagenes; al ser un modelo de 0,8B en 4/5 bits, sirve para validar UX y prompts con baja latencia antes de escalar a un modelo mayor.
- Filtrado previo en pipelines de moderacion de contenido: ante una imagen sospechosa, una pasada de bajo coste con este modelo genera una descripcion textual que decide si una segunda etapa (modelo mayor o revision humana) merece la pena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 662 MB (repositorio de 0,7 GB) en cuantizacion 4/5 bits MLX; el modelo base en BF16 completo requeriria aproximadamente 1,6 GB solo de pesos (estimacion a partir de 0,8B parametros, no verificada con pesos descargados).
- Memoria para inferencia: no disponible de forma precisa; con 662 MB de pesos mas el overhead de activaciones y de la torre de vision en BF16, el consumo real dependera de la resolucion de imagen y de la longitud de contexto, y deberia quedar en el rango de 1 a 2 GB de memoria unificada (estimacion no publicada).
- GPU recomendadas: no aplica en el sentido habitual; el formato MLX esta disenado para Apple Silicon (series M1/M2/M3/M4 y superiores), donde el modelo cabe comodamente en cualquier configuracion base de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 8 GB o mas; en GPUs NVIDIA/AMD no es el formato nativo y requeriria conversion.
- Opciones de despliegue: libreria mlx-vlm (formato y libreria declarados en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan soportados de forma nativa para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| midium-ai/Qwen3.5-0.8B-AWQ-4bit (esta ficha) | 0,8B (etiqueta de nombre) | no disponible | MLX 4/5 bits, mlx-vlm | Apache 2.0 | 662 MB en disco, vision tower en BF16 |
| Qwen/Qwen3.5-0.8B | 0,8B (etiqueta de nombre) | no disponible | Safetensors nativo, BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Otros modelos vision-lenguaje pequenos (alternativas) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos especificos en la informacion proporcionada |

No se dispone en la informacion proporcionada de modelos comparables concretos con datos verificables de parametros, contexto y rendimiento para una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo tiene ~0,8B de parametros, por lo que su capacidad de razonamiento y conocimiento general es reducida en comparacion con modelos de varios miles de millones; no es adecuado para tareas que exijan precision matematica o codigo complejo.
- Riesgo de alucinacion en descripciones de imagenes con texto pequeno o detalles borrosos: la cuantizacion a 4/5 bits puede agravar la perdida de precision en elementos finos, aunque la torre de vision en BF16 mitiga parte del efecto.
- La cuantizacion AWQ se calibro con entradas multimodales, pero no se documentan evaluaciones cuantitativas del impacto de la cuantizacion frente al modelo base.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente utilizable en servidores con GPUs NVIDIA ni en entornos Linux con CUDA.
- No consta la longitud de contexto soportada ni la lista de idiomas; no se puede asumir buen rendimiento multilingue ni ventanas de contexto largas.
- Licencia Apache 2.0: permite uso comercial, pero al estar heredada de Qwen/Qwen3.5-0.8B se deben conservar los avisos de licencia y atribucion correspondientes.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-31; no existe evidencia publica de uso, mantenimiento ni evaluacion por terceros.
- El recuento de parametros del Hub no esta verificado; las cifras de tamano y VRAM derivadas de la etiqueta "0.8B" son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/midium-ai/Qwen3.5-0.8B-AWQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio del autor de la cuantizacion: https://midium.ai
