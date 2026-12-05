# muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M

## Resumen

Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M es una cuantizacion GGUF en formato Q5_K_M del checkpoint experimental muzerai/Qwen3.5-9B-MD-Merge, un merge de modelos construido sobre Qwen3.5-9B. Lo publica el usuario muzerai (autor del merge, con asistencia de IA segun la model card) y no se trata de un modelo entrenado desde cero, sino de una fusion de pesos de dos expertos derivados de Qwen3.5-9B: Qwopus3.5-9B-v3.5 y Qwen3.5-9B-GLM5.1-Distill-v1. El checkpoint base declara soporte multimodal de texto e imagen sin cambios de arquitectura respecto al original.

El modelo tiene 9.197.093.888 parametros y se distribuye como GGUF para llama.cpp, acompanado de un proyector de vision en F16 (mmproj-F16.gguf) para la entrada de imagenes. La cuantizacion Q5_K_M emplea tipos de tensor mixtos, por lo que no es uniformemente de 5 bits. El repositorio ocupa 7,6 GB y la licencia es Apache 2.0.

Su relevancia es acotada y experimental: el autor no reclama mejoras generales, novedad algoritmica ni ausencia de alucinaciones, y la evaluacion publicada se limita a 12 casos estructurados en coreano y a una prueba de imagen sintetica de 2 preguntas. Es util como artefacto de investigacion sobre tecnicas de merge y para probar el pipeline de llama.cpp con vision, no como sustituto de un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B, con bloques Gated DeltaNet (segun la metodologia del merge); sin cambios de arquitectura respecto al base |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de carga usa -c 8192) |
| Tipos de cuantizacion | GGUF Q5_K_M (tipos de tensor mixtos); proyector de vision en F16; el maestro esta en BF16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo no se entrena: es un merge de pesos. La receta MD-Merge v0 combina, para cada grupo de parametros g, los deltas de dos fuentes respecto al modelo base en FP32 y restaura el dtype original, con coeficientes lambda seleccionados por grupo a partir de una rejilla fija usando estadisticas locales de salida y del operador de memoria sobre tres prompts de calibracion. Los embeddings, los tensores de vision, la LM head, las normalizaciones y el MTP permanecen congelados respecto al base. La actualizacion Gated DeltaNet se describe en la model card con su formulacion matricial.

Las fuentes del merge son Qwen/Qwen3.5-9B (base), Jackrong/Qwopus3.5-9B-v3.5 (experto A) y Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 (experto B). El ablation solo-salida selecciono coeficientes identicos en los 24 bloques DeltaNet, por lo que el autor concluye que estos experimentos no demuestran beneficio anadido del termino de memoria. No se documentan tokens de entrenamiento, composicion de dataset ni fases de RLHF o DPO, porque no hubo entrenamiento. La model card reconoce limitaciones matematicas explicitas: la direccion de actualizacion de memoria no queda garantizada, el suelo de 1e-7 en el logaritmo introduce desviacion donde aplica el clipping, los objetivos proxy son heuristicos y la seleccion local de coeficientes no garantiza un optimo global.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Entrada multimodal de imagen mediante el proyector F16, con pruebas sinteticas de color izquierda/derecha superadas (2/2).
- Razonamiento multi-turno basico en formato chat (etiquetas jinja soportadas con --jinja).
- Copia y seguimiento de instrucciones estructuradas (verificado en las pruebas de texto).
- Aritmetica basica y recuperacion de codigo en las comprobaciones de ejecucion (3/3).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking; las pruebas se realizan con thinking desactivado.
- No se declara capacidad de audio ni de OCR fiable.

## Casos de uso

- Evaluacion de tecnicas de merge: usar el checkpoint para reproducir la receta MD-Merge v0 y comparar coeficientes por grupo de parametros frente al base, ya que el autor publica merge_recipe.json y las ecuaciones completas.
- Pruebas de pipeline multimodal en llama.cpp: validar la carga conjunta de un GGUF Q5_K_M con mmproj-F16 y comprobar el flujo de imagenes en un servidor local antes de adoptar una version estable.
- Prototipado de asistentes en coreano: desplegar conversaciones multi-turno en un entorno controlado para evaluar la calidad del merge en ese idioma, con la cautela de que la evaluacion publicada son solo 12 casos.
- Investigacion sobre cuantizacion: comparar el rendimiento del Q5_K_M frente al maestro BF16 en la misma tarea, dado que el autor reporta 22,61 tokens/s frente a 21,49 del BF16 en Apple M1 Max.
- Banco de pruebas de infraestructura: medir latencia y throughput de llama-server con -ngl 99 en hardware consumer antes de dimensionar un despliegue mayor.
- Docencia y experimentacion: ilustrar como se compone un modelo a partir de deltas de pesos y como se valida con pruebas de ejecucion reproducibles incluidas en el repositorio.

## Benchmarks y rendimiento

| Modelo | Aciertos / total | Precision | Tokens/s observados |
|---|---|---|---|
| Base Qwen3.5-9B | 11/12 | 91,7% | 19,38 |
| BF16 MD-Merge | 11/12 | 91,7% | 21,49 |
| Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M | 11/12 | 91,7% | 22,61 |

Medido en Apple M1 Max (64 GiB) con decodificacion greedy, limite de 128 tokens y thinking desactivado sobre 12 casos estructurados en coreano. No es un benchmark amplio de lenguaje: las respuestas de cadena usan coincidencia exacta, las JSON igualdad de objeto parseado y las truncadas fallan. El autor indica que MLX 5-bit obtiene 12/12 en este conjunto pequeno, sin que ello establezca superioridad general. Las tasas de generacion excluyen el procesamiento del prompt y no son una comparacion controlada entre backends. La prueba de imagen supera 2/2 preguntas sinteticas de color, lo que no demuestra comprension visual amplia ni calidad de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7,6 GB; con Q5_K_M y proyector F16 conviene reservar entre 8 y 10 GB para contexto moderado.
- GPU recomendadas: cualquier GPU con 12 GB o mas para uso comodo; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en Apple Silicon con memoria unificada; el autor lo prueba en M1 Max de 64 GiB.
- Opciones de despliegue: llama.cpp con llama-server (revision probada ec002f71ea36cde46c33e6da55aa0ccf325e6936), con -c 8192 -ngl 99 --jinja; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: 22,61 tokens/s de generacion en M1 Max segun el autor, excluyendo el procesamiento del prompt; no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M | 9,2 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Merge experimental con vision; 11/12 en prueba coreana |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | no disponible en la informacion | safetensors/BF16 | Referencia del merge; 11/12 en la misma prueba |
| Jackrong/Qwopus3.5-9B-v3.5 (experto A) | 9,2 B (derivado) | no disponible | no disponible en la informacion | no disponible | Fuente del merge |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 (experto B) | 9,2 B (derivado) | no disponible | no disponible en la informacion | no disponible | Fuente del merge |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor no reclama mejora general, novedad algoritmica ni comportamiento libre de alucinaciones.
- Evaluacion muy limitada: 12 casos estructurados en coreano y 2 preguntas de imagen sintetica; no constituye evidencia de calidad general.
- Idiomas declarados solo coreano e ingles; el rendimiento en castellano no esta evaluado.
- El ablation solo-salida selecciono coeficientes identicos en los 24 bloques DeltaNet, por lo que no se demuestra beneficio del termino de memoria.
- Limitaciones matematicas reconocidas: direccion de memoria no garantizada, clipping del logaritmo con suelo 1e-7, objetivos proxy heuristicos y seleccion local sin optimo global.
- La vision se conserva del base pero no se usa para seleccionar coeficientes; las pruebas visuales son smoke tests posteriores al merge.
- Riesgo de alucinacion no cuantificado; sin datos de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion solida desaconseja produccion sin validacion propia.
- Cero descargas y cero likes en el momento de la consulta; sin comunidad que valide el artefacto.
- El contexto maximo no se documenta; el ejemplo de carga usa 8192 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M
- Modelo base del merge: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Experto A: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Experto B: https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Ecuaciones y limitaciones (METHOD.md): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/METHOD.md
- Receta del merge (merge_recipe.json): https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/merge_recipe.json
- Resultados estructurados: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/eval-gguf-q5-heldout.json
- Resultados del base: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/eval-base-heldout.json
- Resultados de imagen: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/multimodal-test-results.json
- Salidas sin puntuar: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/public-gguf-q5.json
- Procedencia: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-GGUF-Q5_K_M/blob/main/provenance.json
