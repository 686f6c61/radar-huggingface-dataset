# alexLam03/EmbeddingGemma2-8bit-mlx

## Resumen

EmbeddingGemma2-8bit-mlx es una redistribucion del checkpoint cuantizado a 8 bits en formato MLX del modelo de embeddings EmbeddingGemma 2 de Google, publicado por el usuario alexLam03. No se trata de un modelo nuevo ni de un reentrenamiento: el autor divide el unico fichero `model.safetensors` de 1,23 GB del repositorio original `mlx-community/embeddinggemma-2-8bit` en tres ficheros independientes (texto, audio y vision), copiando cada tensor byte a byte sin modificar ningun peso.

La motivacion es puramente practica: el codificador de texto, que es todo lo que se necesita para generar embeddings de texto, ocupa solo 288,1 MB de los 1,23 GB totales. Al separarlo, la descarga en modo solo texto baja de 1,27 GB a 320,3 MB, lo que facilita el despliegue en dispositivos con poco almacenamiento o ancho de banda, como aplicaciones Swift en macOS/iOS mediante `mlx-swift-lm`.

El modelo es relevante para desarrolladores que quieren ejecutar un encoder de embeddings multilingue con torres multimodales opcionales (audio y vision) en el ecosistema MLX de Apple, con cuantizacion affine de 8 bits y grupo de 64, manteniendo identidad numerica con el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings multimodal con codificador de texto y torres de audio y vision (detalles internos de la arquitectura no disponibles) |
| Parametros totales | No disponible (el recuento del repo es sin verificar y no se infiere el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (codificador de texto y proyeccion de audio); torres de audio y vision en BF16 |
| Idiomas soportados | Multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 1,3 GB con `model.safetensors`, `model-audio.safetensors` y `model-vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es EmbeddingGemma 2 de Google, un encoder de embeddings orientado a similitud semantica (`feature-extraction` / `sentence-similarity`) que produce vectores de 768 dimensiones. El checkpoint redistribuido mantiene la configuracion de cuantizacion del original: `quantization: {group_size: 64, bits: 8, mode: affine}`. El codificador de texto (`language_model.*`, 851 tensores, 288,1 MB) y la proyeccion de audio estan cuantizados a 8 bits, mientras que las torres de audio (`audio_tower.*`, `embed_audio.*`, 754 tensores, 610,6 MB) y vision (`vision_tower.*`, `embed_vision.*`, 211 tensores, 335,5 MB) permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la separacion del checkpoint en ficheros por modalidad, verificada numericamente: con `mlx-vlm` 0.8.5 y MLX 0.33.0, el repositorio dividido produce embeddings de texto identicos al snapshot original (diferencia maxima 0.0) en tres entradas de prueba en ruso e ingles; con `mlx-swift-lm` (commit `dd8fa1f`), la carpeta solo texto con `excludedComponents = [.vision, .audio]` da el mismo vector que cargar los tres ficheros, y coincide con la referencia de `mlx-vlm` con coseno 0.99993.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para similitud semantica y recuperacion.
- Soporte multimodal opcional: torres de audio y vision incluidas en ficheros separados para generar embeddings de esas modalidades.
- Multilingue, con pruebas documentadas en ruso e ingles.
- Compatible con `mlx-vlm` (Python) y `mlx-swift-lm` (Swift) para despliegue en el ecosistema Apple.
- Carga selectiva de componentes: se pueden excluir las torres de vision y audio para uso solo texto.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones macOS/iOS: usar solo `model.safetensors` (320,3 MB con tokenizer y JSON) para indexar y consultar documentos en local con `mlx-swift-lm`, sin descargar las torres multimodales.
- Clasificacion y agrupacion de textos multilingues: calcular embeddings de 768 dimensiones y aplicar clustering o kNN sobre ellos en pipelines de analisis de reseñas o tickets en varios idiomas.
- Sistemas RAG en dispositivos con almacenamiento limitado: la reduccion de 1,27 GB a 320,3 MB permite empaquetar el encoder de texto en apps de escritorio o moviles sin comprometer la fidelidad numerica respecto al checkpoint original.
- Recuperacion multimodal de audio: descargar `model-audio.safetensors` (610,6 MB) junto al fichero de texto para generar embeddings de audio y cruzarlos con embeddings de texto en busquedas por similitud.
- Recuperacion multimodal de imagen: descargar `model-vision.safetensors` (335,5 MB) para obtener embeddings de imagen y combinarlos con los de texto en tareas de recuperacion texto-imagen.
- Deduplicacion de contenidos: generar embeddings de texto y detectar duplicados o near-duplicates por similitud coseno en corpus multilingues antes de entrenar o indexar.
- Evaluacion de modelos de embeddings en Python: cargar el repositorio dividido con `mlx-vlm` (`load_embedding_model`) para reproducir exactamente los embeddings del checkpoint `mlx-community/embeddinggemma-2-8bit` en experimentos de comparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia solo texto: el fichero de pesos ocupa 288,1 MB (320,3 MB con tokenizer y JSON); el consumo real de memoria no esta documentado.
- VRAM estimada con todas las modalidades: el repositorio completo ocupa 1,3 GB en disco; el consumo en memoria no esta documentado.
- GPU recomendadas: no disponible. El formato MLX esta orientado a silicio Apple (M1, M2, M3, M4 y posteriores); no se documenta soporte en GPU NVIDIA.
- Cabe en hardware consumer: si, en equipos Apple con memoria unificada, dado el tamano reducido de los ficheros; no se especifican modelos concretos.
- Opciones de despliegue: `mlx-vlm` (Python, version 0.8.5 verificada) y `mlx-swift-lm` (Swift, commit `dd8fa1f` verificado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma2-8bit-mlx (este repo) | No disponible | No disponible | Texto, audio, vision (ficheros separados) | Apache-2.0 | Hugging Face, formato MLX |
| mlx-community/embeddinggemma-2-8bit | No disponible | No disponible | Texto, audio, vision (un solo fichero de 1,23 GB) | Apache-2.0 | Hugging Face, formato MLX |
| google/embeddinggemma-2 | No disponible | No disponible | Texto, audio, vision | Apache-2.0 | Hugging Face |

La diferencia principal frente a los dos modelos comparables es el empaquetado: este repositorio permite descargar solo la parte de texto (320,3 MB frente a 1,27 GB) sin alterar ningun tensor, con identidad numerica verificada frente al checkpoint de `mlx-community`.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no sirve para generacion de texto, codigo, razonamiento ni tool calling.
- La inferencia de audio y vision no fue ejecutada por el autor; la verificacion numerica solo cubre embeddings de texto.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real del modelo.
- Con `mlx-vlm`, para uso solo texto hay que eliminar `audio_config` y `vision_config` de `config.json`; de lo contrario, el cargador estricto de Python espera los pesos de las torres ausentes.
- Con `mlx-swift-lm`, el cargador selecciona todos los ficheros cuyo nombre empieza por `model`, por lo que las torres opcionales se cargan si estan presentes; hay que usar `excludedComponents` para omitirlas.
- Las pruebas de equivalencia se limitaron a tres entradas en ruso e ingles; no hay cobertura documentada de otros idiomas.
- No se documentan sesgos, tasas de alucinacion (no aplica a un encoder) ni limites de longitud de contexto.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Dependencia del ecosistema MLX: no hay pesos en formato GGUF ni safetensors estandar para otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexLam03/EmbeddingGemma2-8bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/embeddinggemma-2-8bit
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2
