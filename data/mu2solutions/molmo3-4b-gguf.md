# mu2solutions/Molmo3-4B-GGUF

## Resumen

Molmo3-4B-GGUF es la conversión a formato GGUF para llama.cpp del modelo multimodal Molmo3-4B desarrollado por el Allen Institute for AI (Ai2). Se trata de una cuantización de la familia Molmo3 orientada a tareas de grounding visual: pointing (señalar objetos con coordenadas), segmentación mediante máscaras, y reconstrucción 3D a partir de una imagen (profundidad, cajas 3D, campo de visión de cámara y normales de superficie), además de descripción de imágenes, multi-imagen, multi-turno y vídeo experimental.

El modelo base tiene 4.438.372.272 parámetros (~4,4 B) en el checkpoint original, con un proyector visual (mmproj) separado de 0,89 GB en f16. El pipeline es `image-text-to-text` y la conversión está publicada bajo licencia Apache-2.0 por el usuario `mu2solutions`. El repositorio ocupa 38,1 GB en total e incluye pesos GGUF en varias cuantizaciones, el proyector multimodal y un parche (`molmo3-port.patch`) necesario para compilar el soporte de Molmo3 en llama.cpp.

La relevancia actual radica en que permite ejecutar un modelo multimodal de grounding en hardware modesto (CPU o GPU consumer) con llama.cpp, algo inusual para modelos capaces de devolver coordenadas, máscaras de segmentación y outputs 3D. Sin embargo, requiere aplicar un parche a llama.cpp (commit `4fc4ec554`) hasta que el soporte se integre upstream, y el offload del codificador visual a GPU no está incluido en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); codificador visual + proyector mmproj + LLM; detalles internos no disponibles |
| Parametros totales | 4.438.372.272 (~4,4 B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de la model card usan `-c 4096` |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q4_K_M (el proyector mmproj se distribuye en f16; los tensores de grounding permanecen en f16 en todas las cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `molmo3-port.patch` (MIT, licencia de llama.cpp) |

Ficheros distribuidos:

| Fichero | Tamano | sha256 |
|---|---|---|
| molmo3-4b-text-f16-v3.gguf | 8,88 GB | 6d6b9033f122dfdeac62e9d2b7e0ccd603dacf32a380b066e03d4841079c53ca |
| molmo3-4b-text-Q8_0.gguf | 4,75 GB | babafa5b8a4f92e520a2c41480a207030277ebe61358aeffca6d2985795adbb7 |
| molmo3-4b-text-Q6_K.gguf | 3,68 GB | 694472a232bd569ae797f66343f664908ab2f65940e23cc00c5015abeb1c8b5b |
| molmo3-4b-text-Q4_K_M.gguf | 2,77 GB | 1f14095976f49c90474eda0fd2e9bbb9f6cfd85f71112ed0d2a195a0be74b49f |
| molmo3-4b-mmproj-f16.gguf | 0,89 GB | c378091b989ab450a9b1c9c82497871acc4e557f8143194fb6734306b936ec23 |
| molmo3-port.patch | 237 KB | d95a89dfa49afaab112acd7f2d0ccbeda3c453de01ec479c93662788fc9ddcd8 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: describe la conversión a GGUF para llama.cpp, no el entrenamiento de Molmo3-4B. Por los ficheros distribuidos se deduce una arquitectura multimodal compuesta por un LLM de ~4,4 B parámetros (pesos en `molmo3-4b-text-*.gguf`) y un proyector visual separado (`molmo3-4b-mmproj-f16.gguf`, 0,89 GB), ejecutada mediante `llama-mtmd-cli` (el runner multimodal de llama.cpp). El pipeline declarado es `image-text-to-text`.

El modelo emplea "point tokens" como mecanismo de grounding: la salida incluye etiquetas `<points coords="...">label</points>` cuyas coordenadas son tokens del propio modelo y que la CLI resuelve a tuplas `(patch, subpatch, loc)` sobre los tokens visuales nativos. La conversión se realizó con `conversion/molmo3.py` (incluido en el parche) a partir de los pesos originales de `allenai/Molmo3-4B`. Los tensores de grounding se mantienen en f16 en todas las cuantizaciones (`--tensor-type grounding=f16`) para preservar la precisión en pointing y segmentación. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras innovaciones del entrenamiento.

## Capacidades

- Descripción y comprensión de imágenes (VQA imagen-texto a texto).
- Grounding visual mediante pointing: devuelve coordenadas de objetos señalados con etiquetas `<points coords="...">label</points>`.
- Segmentación: genera máscaras PGM a la resolución de la imagen de entrada (`MTMD_MASK_OUT=mask.pgm`).
- Reconstrucción 3D: profundidad/distancia, cajas 3D, campo de visión de cámara y normales de superficie.
- Puntos de entrada proporcionados por el usuario (input points) para guiar el grounding.
- Multi-imagen y multi-turno conversacional.
- Vídeo experimental: fotogramas proporcionados como imágenes con etiquetas de tiempo (`<frame_start>`, `<__media__>`, `<frame_end>`), incluyendo prompts de pointing y conteo en marcas temporales.
- Salida conversacional con frases cortas y etiquetas de grounding.
- No se mencionan capacidades de tool calling, function calling ni de agentes en la model card.

## Casos de uso

- Automatización de anotación de datasets visuales: el modelo puede recibir una imagen y un prompt tipo "Point to the cars" o "Segment the red circle" y devolver coordenadas o máscaras PGM que se integran en pipelines de etiquetado automático. La salida es directamente utilizable por ser tokens de grounding nativos.
- Robótica o visión industrial con localización de objetos: grounding con coordenadas `(patch, subpatch, loc)` permite traducir una instrucción en lenguaje natural a una región de la imagen para control de manipulación, evitando entrenar detectores específicos.
- Inspección 3D asistida: pedir profundidad, cajas 3D o normales de superficie sobre una imagen permite estimar geometría aproximada en tareas de reconstrucción, robótica o AR, con la salvedad de que las cuantizaciones bajas pueden afectar a la precisión en casos cercanos al empate.
- Análisis de vídeo con marcas temporales: la modalidad experimental de vídeo permite señalar objetos en instantes concretos ("Point to the red circle at 0.6 seconds") y contar apariciones, útil para vigilancia o análisis de clips con anotación temporal.
- Búsqueda o QA visual conversacional en entornos con CPU: al ejecutarse con llama.cpp y `-ngl 0`, puede desplegarse en servidores sin GPU para preguntas sobre imágenes en una ventana de 4096 tokens, con coste hardware muy bajo.
- Prototipado multimodal en local: para desarrolladores que quieren evaluar grounding visual sin depender de APIs externas, la versión Q6_K (3,68 GB) es una alternativa recomendada por la propia model card, con un rendimiento cercano a f16 en la submuestra de pointing (8/10 frente a 9/10).
- Procesamiento documental con regiones: señalar campos o áreas en documentos/imágenes densas de texto, aunque la model card advierte de sobre-pointing en imágenes anchas con mucho texto.

## Benchmarks y rendimiento

Datos publicados por la model card del autor de la conversión (medidos en CPU con `-ngl 0` frente al checkpoint original bajo `transformers`):

| Tier | Pointing (subconjunto de 10 casos) | Veredicto |
|---|---|---|
| f16 | 9/10 tokens, 9/10 picks | referencia |
| Q8_0 | 8/10, 8/10 | recomendado |
| Q6_K | 8/10, 8/10 | recomendado |
| Q4_K_M | 9/10 tokens, 4/10 picks | solo texto; pointing no fiable |

Paridad con la referencia (f16, CPU):

| Capacidad | Resultado |
|---|---|
| Barrido de 40 casos | 39/40 tokens y picks exactos |
| 3D (4 prompts) | 4/4 tokens y picks |
| Input points | exacto |
| Multi-turno | ambos turnos exactos |
| Máscara de segmentación | byte a byte idéntica a la referencia (IoU 1,0, 31.488 px) |
| Vídeo (clip de 4 fotogramas) | prompts de pointing y conteo exactos; la descripción diverge en un empate |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño de memoria para inferencia según cuantización:
  - f16: 8,88 GB (texto) + 0,89 GB (mmproj) ≈ 9,8 GB.
  - Q8_0: 4,75 GB + 0,89 GB ≈ 5,6 GB.
  - Q6_K: 3,68 GB + 0,89 GB ≈ 4,6 GB.
  - Q4_K_M: 2,77 GB + 0,89 GB ≈ 3,7 GB.
- Cabe en GPU consumer: en principio sí (por ejemplo, RTX 3060 12 GB para f16, RTX 4060 8 GB o superior para Q6_K/Q8_0, RTX 3050 6-8 GB para Q4_K_M), aunque la model card no publica verificación en GPU; todas las mediciones reportadas se hicieron en CPU con `-ngl 0`.
- GPU recomendadas: no disponible específicamente; cualquier GPU con suficiente VRAM para los pesos anteriores. La model card restringe explícitamente el offload del codificador visual a GPU en esta release (usar `--no-mmproj-offload`).
- Opciones de despliegue: `llama-mtmd-cli` de llama.cpp (requiere `molmo3-port.patch` aplicado sobre el commit `4fc4ec554`). Otros runners (Ollama, vLLM, TGI) no están mencionados en la información disponible.
- Latencia y throughput: no disponibles. Los comandos de ejemplo usan `-t 4`, `-c 4096`, `-n 32`, `--temp 0` en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding/3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B (referencia Ai2) | ~4,4 B | no disponible | Sí (pointing, máscara, 3D) | Apache-2.0 | Pesos en `allenai/Molmo3-4B` |
| Molmo3-4B-GGUF (esta ficha) | ~4,4 B | no disponible | Sí (paridad casi exacta con f16) | Apache-2.0 | GGUF en este repo; requiere parche llama.cpp |
| Otros modelos de grounding de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas numéricas frente a otros modelos de visión-grounding en la información proporcionada.

## Limitaciones y advertencias

- Requiere un parche de llama.cpp (`molmo3-port.patch`) aplicado sobre el commit `4fc4ec554`; hasta que se integre upstream, no es un modelo "listo para usar" con el llama.cpp estándar.
- El offload del codificador visual a GPU no está soportado en esta release: hay que usar `--no-mmproj-offload` y ejecutar el proyector en CPU.
- Q4_K_M no es fiable para pointing (4/10 picks en la submuestra); usarlo solo para tareas de texto.
- Las cuantizaciones Q8_0 y Q6_K también muestran 8/10 en pointing frente a 9/10 de f16: la pérdida se debe a sensibilidad en empates cercanos, no a un cambio de capacidad, pero conviene tenerlo en cuenta en producción.
- Riesgo de sobre-pointing en imágenes anchas con mucho texto (la referencia también sufre este problema en menor medida).
- En multi-imagen, la respuesta puede empezar con un token distinto al de la referencia y divergir a partir de ahí.
- La descripción de vídeo puede invertir un token respecto a la referencia.
- Riesgo de alucinación y sesgos: no hay información específica en la model card.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; el parche sigue MIT.
- La precisión de los outputs de grounding depende de mantener los tensores de grounding en f16, lo que ya hacen todas las cuantizaciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo3-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- llama.cpp (repositorio upstream; el parche aplica sobre el commit `4fc4ec554`): https://github.com/ggml-org/llama.cpp
