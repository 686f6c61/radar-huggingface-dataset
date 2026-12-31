# hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario hletrd el 20 de diciembre de 2026. El modelo original es multimodal con pipeline image-text-to-text, pensado para tareas conversacionales y de generacion de texto a partir de imagenes y texto. La variante distribuida por hletrd aplica un proceso de "abliteration" orientado a eliminar los rechazos del modelo (uncensored).

El modelo pertenece a la familia Muse-Glimmer, de la que la model card referencia dos articulos en arXiv (2504.13181 y 2609.19969), y conserva la licencia Apache 2.0 del modelo base. La cuantizacion a 8 bits en MLX reduce el peso del repositorio a 33,5 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada suficiente, un nicho donde las alternativas consolidadas en formato GGUF no operan de forma nativa.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes: un modelo multimodal de 30 mil millones de parametros, una version sin filtros de contenido y un formato optimizado para el framework MLX de Apple. Es una opcion acotada para entornos de investigacion o despliegue local en hardware Apple, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica la familia muse_glimmer, sin detalle de arquitectura) |
| Parametros totales | 30B segun el identificador del modelo (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX quantized) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 8 bits) |

Tamano del repositorio: 33,5 GB. Acceso restringido (gated). Modelo base: meta-models/Muse-Glimmer-1.5-30B. Descargas acumuladas: 1290. Likes: 1.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta de familia muse_glimmer y su condicion de modelo multimodal image-text-to-text. No se especifican numero de capas, tipo de atencion, mecanismo de fusion multimodal ni datos sobre el corpus de entrenamiento (tokens, composicion, uso de RLHF o DPO).

La model card del repositorio derivado indica que se trata de una variante "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a suprimir el comportamiento de rechazo ante peticiones sensibles. El mecanismo exacto de esa modificacion no se documenta en la informacion disponible. Las referencias a arXiv 2504.13181 y 2609.19969 apuntan a posibles articulos tecnicos del modelo base, pero no se aporta su contenido.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y generacion de texto a partir de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal: entrada combinada de imagen y texto.
- Ejecucion nativa en el framework MLX de Apple (requiere libreria mlx).
- Variante sin filtros de rechazo (uncensored/abliterated), orientada a respuestas sin negativas por politica de contenido.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis local de imagenes en equipos Apple Silicon: el modelo recibe imagenes junto con texto y genera descripciones o respuestas; al estar cuantizado a 8 bits en MLX, se ejecuta en Mac con memoria unificada sin depender de CUDA ni de servicios en la nube.
- Asistente conversacional privado en macOS: despliegue con la libreria MLX para conversaciones multi-turno donde la inferencia no sale del dispositivo, adecuado para investigacion sobre privacidad.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar como se comporta un modelo sin mecanismos de rechazo y comparar sus respuestas con el modelo base original.
- Generacion de descripciones y etiquetado automatico de imagenes: aprovechamiento del pipeline image-text-to-text para catalogar conjuntos de imagenes en un flujo local.
- Prototipado de aplicaciones multimodales en Mac: entornos de desarrollo que necesitan un modelo de 30B cuantizado en MLX para pruebas de conceptos sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: uso del repositorio como referencia para medir perdida de calidad entre el modelo base en precision completa y su version 8-bit en MLX.
- Escenarios de generacion de texto sin restricciones tematicas: aplicaciones de escritura creativa o simulacion donde el desarrollador quiere un modelo que no aplique rechazos por politica, asumiendo la responsabilidad de los filtros externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 33,5 GB, por lo que la memoria disponible debe cubrir el peso de los pesos mas el overhead de ejecucion en MLX (cache KV y buffers intermedios).
- No se dispone de estimacion oficial de VRAM ni de memoria unificada minima; el tamano del repo (33,5 GB) es el unico dato objetivo.
- Hardware objetivo: equipos Apple Silicon (MLX no esta pensado para GPUs NVIDIA). No se documentan GPU concretas recomendadas.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato MLX esta orientado al ecosistema de Apple, no a CUDA.
- Opciones de despliegue: libreria mlx; no se menciona vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | 30B (sin verificar) | no disponible | MLX safetensors 8-bit | apache-2.0 | Gated en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible en esta informacion | Referenciado como base_model |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la informacion proporcionada; la comparativa propuesta es un contraste directo entre la variante cuantizada y su base, sin terceros confirmados.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta en modo gated y exige aceptar condiciones en Hugging Face antes de descargar.
- Origen comunitario: el autor hletrd no es la entidad que desarrollo el modelo; no hay garantia de integridad de la cuantizacion ni validacion por parte del proveedor original.
- La cuantizacion a 8 bits introduce una perdida de calidad frente al modelo en precision completa que no esta cuantificada en la informacion disponible.
- Variante uncensored/abliterated: el modelo puede producir contenido sensible o inapropiado; el desarrollador debe implementar filtros externos si el despliegue es publico.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a modelos de linguaje de gran tamano.
- Contexto e idiomas: no se documentan ni la ventana de contexto ni los idiomas soportados; solo se indica que el campo de idiomas esta vacio en la metadata, lo que impide planificar aplicaciones multilingues.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero la responsabilidad legal sobre el comportamiento del modelo abliterated recae en quien lo despliega.
- Recuento de parametros sin verificar: el identificador indica 30B, pero la propia fuente advierte de que el recuento no esta verificado.
- Compatibilidad limitada al ecosistema Apple Silicon; no hay documentacion sobre despliegue en CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
