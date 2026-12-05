# eval-apply/silvann_tq_D8E4_deepseek_v4.1_flash_1017

## Resumen

silvann_tq_D8E4_deepseek_v4.1_flash_1017 es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicado por el usuario eval-apply. No se trata de un modelo nuevo ni de un ajuste fino: el autor solo modifica cómo se almacenan los pesos, reempaquetándolos para el motor de inferencia SiLVANN (Eval-Apply GPU Interpreter y su librería de redes neuronales). El modelo base conserva toda su arquitectura y capacidades originales; lo que cambia es el formato de almacenamiento y el runtime que lo ejecuta.

El empaquetado aplica una rotación bloqueada de Hadamard y signos sobre cada matriz de pesos a lo largo de su eje de entrada, seguida de una cuantización con escala por fila (TurboQuant). La parte densa (atención, indexer, expertos compartidos) se guarda a 8 bits y los expertos enrutados a 4 bits, replicando las anchuras que la release original ya empleaba (FP8 y FP4). El resultado ocupa 457,9 GiB frente a los 475,3 GiB del original, con las tablas Engram (189,1 GiB) conservadas byte a byte.

La relevancia de este repositorio es fundamentalmente práctica: permite ejecutar un modelo de gran tamaño en el runtime SiLVANN con verificación numérica frente a la implementación de referencia de DeepSeek, incluyendo visión y contexto largo, sin depender de transformers. Está publicado bajo licencia MIT, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención, indexer, expertos compartidos y expertos enrutados (MoE), torre de visión ViT de 32 bloques y memoria Engram (n-gram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | Parte densa a 8 bits, expertos enrutados a 4 bits, embedding y head a 8 bits, normas/routers/mapas de hiperconexión/attention sinks sin pérdida; formato `silvann-packed-v3` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `silvann-packed-v3` (pack.json, layers/NNN/, global.pkl, engram/, vision.pkl); no compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina atención con un mecanismo de indexer, expertos compartidos y expertos enrutados, además de mapas de hiperconexión, attention sinks y una memoria Engram basada en n-gramas. Incorpora una torre de visión de 32 bloques ViT con aligner, y un procesador de imagen que representa cada imagen como un span de hasta 1.024 tokens, enrutado mediante `bias_vl` y excluido de la memoria n-gram. El contexto nativo alcanza 1.048.576 posiciones; a partir de 16.384 posiciones, la capa 20 selecciona bloques candidatos que determinan dónde miran las capas posteriores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación de este repositorio es el códec de almacenamiento: rotación bloqueada de Hadamard y signos por eje de entrada, cuantización con escala por fila, y una política de anchura por tensor descrita en `pack.json`. Las tablas Engram se leen del disco fila a fila según las solicita la memoria n-gram, sin ocupar RAM, y sus SHA-256 coinciden con los del repositorio original. La verificación frente a `inference/model.py` de DeepSeek reporta KL 0,0005 en el siguiente token sobre el vocabulario, 34 de 35 comprobaciones por capa dentro de los límites (medianas 1,3e-3 a 2,9e-3 frente a fp32), coincidencia de lectura por filas frente a posición a posición (KL 6e-11), y KL 0,0000 en un prompt de 17.283 posiciones.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento de imágenes mediante torre ViT de 32 bloques, con hasta 1.024 tokens por imagen.
- Contexto largo de hasta 1.048.576 posiciones, con selección de bloques candidatos más allá de 16.384 posiciones.
- Memoria Engram basada en n-gramas, leída desde disco sin consumo de RAM.
- Codificación de prompt compatible con DeepSeek: modo thinking, esfuerzo de razonamiento y tool calls, replicando `encoding.py` token a token.
- Soporte de tool calling y function calling a través de la codificación de prompt de DeepSeek.
- Capacidades multilingües: no disponible en la información proporcionada.
- No incluye plantilla de chat Jinja; el chat lo gestiona el runtime SiLVANN.

## Casos de uso

- Inferencia de un modelo de gran tamaño en infraestructura propia: el pack permite ejecutar DeepSeek-V4.1-Flash-1017 en el runtime SiLVANN sin convertir pesos a transformers, con los expertos enrutados mapeados desde disco cuando la RAM no los retiene todos.
- Procesamiento de documentos e imágenes combinados: la torre de visión y el span de hasta 1.024 tokens por imagen permiten tareas de comprensión multimodal dentro de un mismo prompt.
- Análisis de repositorios o corpus extensos: el contexto de 1.048.576 posiciones y la selección de bloques candidatos permiten trabajar con entradas que superan ampliamente las ventanas habituales.
- Asistentes con razonamiento explícito: el modo thinking y el control de esfuerzo de razonamiento de la codificación de DeepSeek permiten ajustar la profundidad de razonamiento por consulta.
- Pipelines de agentes con tool calling: la codificación de llamadas a herramientas compatible con la release original facilita integrar el modelo en flujos multi-paso.
- Recuperación aumentada con memoria n-gram: las tablas Engram servidas desde NVMe permiten mantener memoria de n-gramas sin cargarla en RAM, útil en despliegues con memoria limitada.
- Validación de implementaciones propias: los informes de verificación frente a la referencia de DeepSeek permiten usar el pack como patrón de comparación numérica en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye verificaciones de equivalencia numérica frente a la implementación de referencia, no puntuaciones de benchmarks estándar:

| Comprobacion | Resultado |
|---|---|
| Siguiente token global frente a referencia | KL 0,0005 |
| Capas frente a fp32 (1.300 posiciones) | medianas 1,3e-3 a 2,9e-3; 34 de 35 comprobaciones superadas |
| Lectura por filas frente a posición a posición | KL 6e-11 |
| Torre de visión frente a float32 | 3,1e-3 (bfloat16 de la release: 2,6e-2) |
| Prompt con imagen, siguiente token | KL 0,006, top cinco dentro de 0,03 |
| Prompt de 17.283 posiciones | KL 0,0000 |

## Requisitos de hardware

- Almacenamiento: el repo ocupa 778,4 GB; las capas suman 267 GiB, de los cuales 253 GiB son expertos enrutados (6,3 GiB por capa); las tablas Engram ocupan 189,1 GiB y permanecen en disco.
- RAM: las capas se ejecutan más rápido desde RAM; si la RAM no las retiene todas, SiLVANN mapea el resto desde el propio pack y el sistema las lee según se seleccionan.
- Disco: se recomienda NVMe para servir las tablas Engram.
- VRAM: la torre de visión ocupa aproximadamente 0,6 GB de la tarjeta; no se especifica la VRAM total necesaria para el resto del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: exclusivamente mediante el runtime SiLVANN v0.18.1 o posterior (v0.17.0 o posterior para imágenes y contexto más allá de 16.384 posiciones); no compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; las tasas medidas se remiten a la documentación de SiLVANN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| silvann_tq_D8E4_deepseek_v4.1_flash_1017 | no disponible | 1.048.576 | silvann-packed-v3 (8/4 bits) | MIT | SiLVANN |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | 1.048.576 | FP8/FP4 original (475,3 GiB) | MIT | inference/model.py de DeepSeek |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El pack solo se lee con el runtime SiLVANN; no funciona con transformers ni con motores de inferencia habituales.
- No incluye plantilla de chat Jinja; el formato de prompt lo genera el runtime SiLVANN.
- El repositorio no aporta datos sobre sesgos, alucinación ni cobertura idiomática del modelo base; deben consultarse en la documentación de DeepSeek.
- El tamaño total (778,4 GB) y las tablas Engram en disco imponen requisitos de almacenamiento y de ancho de banda de NVMe considerables.
- Las verificaciones reportadas son de equivalencia numérica, no de calidad de tareas; una comprobación por capa no supera el límite por un empate cercano en un router (dos puntuaciones separadas por 8,3e-5).
- El autor declara que todo el crédito del modelo corresponde a DeepSeek y que el repositorio solo cambia el almacenamiento de los pesos; la licencia MIT original se incluye y aplica.
- No se dispone de información sobre el rendimiento en producción, latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8E4_deepseek_v4.1_flash_1017
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Documentación de SiLVANN: no disponible
- Paper, blog o demo: no disponible
