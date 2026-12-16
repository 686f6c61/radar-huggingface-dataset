# immanuelpeter/Qwen4-35B-A3B-Vision

## Resumen

Qwen4-35B-A3B-Vision es un repositorio derivado del modelo multimodal Qwen4-35B-A3B de Qwen, publicado por el usuario immanuelpeter. No se trata de un modelo generativo completo, sino de un extractor de caracteristicas visuales: empaqueta unicamente el Tower de vision y el merger aprendido del modelo padre, con el objetivo de reutilizar el codificador visual de forma aislada en tareas de extraccion de embeddings de imagen.

El repositorio contiene 333 tensores extraidos de los shards 11, 31, 32 y 33 del checkpoint original, con un total de 446.571.248 parametros y un tamano de repositorio de 0,9 GB. La arquitectura del Tower consta de 27 capas, 1152 dimensiones ocultas, 16 cabezas de atencion, 4304 de dimension intermedia y patch size de 16, con compresion espacial 2x2 y un merger aprendido que proyecta de 4608 a 2048 dimensiones.

Su relevancia es practica: permite extraer caracteristicas visuales alineadas con el espacio latente del modelo de lenguaje de Qwen4-35B-A3B sin cargar los pesos completos del modelo multimodal, lo que reduce drasticamente los requisitos de memoria en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Tower de 27 capas) con merger aprendido; clase `Qwen3_5VisionModel` |
| Parametros totales | 446.571.248 |
| Parametros activos | no disponible (no es un MoE completo; es un subconjunto de un modelo MoE) |
| Longitud de contexto | no disponible (procesa imagenes; a 448 px produce 784 tokens del Tower y 196 tokens fusionados) |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 333 tensores) |

## Arquitectura y entrenamiento

El componente principal es un Tower de vision de 27 capas con 1152 dimensiones ocultas, 16 cabezas de atencion, dimension intermedia de 4304 y patch size de 16. Sobre la salida del Tower se aplica una compresion espacial 2x2 que agrupa tokens y un merger aprendido compuesto por `LayerNorm(1152)`, `Linear(4608, 4608)`, activacion GELU y `Linear(4608, 2048)`. La salida `last_hidden_state` contiene los tokens crudos del Tower y `pooler_output` contiene las caracteristicas fusionadas a la anchura del modelo de lenguaje.

El repositorio no entrena ningun componente nuevo: extrae los tensores `model.visual.*` de los shards 11, 31, 32 y 33 del checkpoint `Qwen/Qwen4-35B-A3B`, elimina el prefijo y los reempaqueta en un unico `model.safetensors`. El script de exportacion fija la revision del modelo padre. No se documentan datos de entrenamiento, tokens vistos ni tecnicas de alineacion como RLHF o DPO, ya que el modelo hereda integramente el entrenamiento del modelo base. La validacion de paridad compara los 333 tensores con el checkpoint padre mediante `torch.equal` y verifica coincidencia bit a bit de las salidas del Tower, merger y proyeccion en FP32 sobre CPU.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, con salida de tokens crudos del Tower (`last_hidden_state`) y de caracteristicas fusionadas (`pooler_output`).
- Generacion de embeddings de imagen a 2048 dimensiones, alineados con la anchura del modelo de lenguaje de Qwen4-35B-A3B.
- Compresion espacial 2x2 que reduce el numero de tokens visuales (de 784 a 196 tokens a 448 px).
- Preprocesado de imagenes incluido mediante `preprocessor_config.json` de Qwen.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades de agente.
- No dispone de capacidades multilingues propias, al no procesar texto.

## Casos de uso

- Recuperacion de imagenes por similitud: usar los embeddings de 2048 dimensiones de `pooler_output` para indexar un corpus de imagenes y realizar busqueda semantica o visual con un indice vectorial tipo FAISS o Milvus.
- Clasificacion de imagenes con cabezas ligeras: congelar el Tower y entrenar un clasificador lineal o MLP sobre las caracteristicas fusionadas para tareas de dominio especifico con pocos datos etiquetados.
- Deteccion y segmentacion con adaptadores: conectar las caracteristicas del Tower a decodificadores ligeros (por ejemplo, cabezas tipo DETR o SAM) para tareas de vision densa sin cargar el modelo multimodal completo.
- Alineacion multimodal en investigacion: reutilizar el espacio visual del modelo padre para experimentos de vision-lenguaje sin necesidad de desplegar los 35B parametros del modelo MoE.
- Filtrado y deduplicacion de datasets de imagenes: calcular embeddings a gran escala para detectar imagenes duplicadas o casi duplicadas en pipelines de curacion de datos.
- Sistemas de recomendacion visual: generar representaciones de producto a partir de imagenes de catalogo y combinarlas con embeddings de texto para recomendacion multimodal.
- Analisis de contenido y moderacion: extraer caracteristicas visuales que alimenten clasificadores de contenido sensible en pipelines de moderacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la comprobacion de paridad numerica con el checkpoint padre (coincidencia bit a bit en FP32 sobre CPU), que acredita fidelidad de la extraccion pero no rendimiento en tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2 GB en BF16 para los 446,6 millones de parametros, mas el overhead de activaciones segun la resolucion de imagen (a 448 px, las activaciones son moderadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. El modelo es pequeno y no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria nativa documentada), exportacion a ONNX o TensorRT para produccion; no se documenta soporte de vLLM, llama.cpp ni Ollama, ya que no es un modelo de generacion de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Vision | 446,6 M (solo Tower y merger) | 196 tokens fusionados a 448 px, 2048 dim | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (modelo padre) | 35B totales (MoE, A3B activos) | Contexto completo del modelo multimodal | Apache 2.0 | Hugging Face |
| SigLIP (ViT) | ~400 M (variante base) | Embeddings de imagen, 768-1152 dim | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | ~300 M (torre visual) | Embeddings de imagen, 768 dim | MIT (segun variante) | Hugging Face |

La comparativa es aproximada: Qwen4-35B-A3B-Vision no es un codificador contrastivo entrenado con pares imagen-texto como CLIP o SigLIP, sino un Tower extraido de un modelo multimodal generativo. Su ventaja es la compatibilidad exacta con el espacio latente de Qwen4-35B-A3B; su desventaja es que no ofrece embeddings alineados con texto por si mismo.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, generar texto ni ejecutar tareas de agente.
- Los embeddings de `pooler_output` no estan alineados con texto de forma contrastiva; para busqueda texto-imagen se requiere el modelo padre o un adaptador adicional.
- No se documentan sesgos del Tower; al heredarse del modelo padre, es razonable esperar los sesgos del dataset original de Qwen, pero no hay analisis publicado en esta ficha.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero las caracteristicas extraidas pueden amplificar sesgos presentes en los datos de entrenamiento del modelo padre.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo padre Qwen4-35B-A3B, ya que el repositorio declara heredar la misma licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento continuado.
- La validacion se limita a paridad numerica con el padre; no hay evaluaciones downstream publicadas.
- El modelo depende de la implementacion `Qwen3_5VisionModel` de Transformers; cambios en la libreria podrian afectar la carga estricta de tensores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/Qwen4-35B-A3B-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/qwen3_5.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/qwen3_5.py
- Ejemplo de inferencia: https://huggingface.co/immanuelpeter/Qwen4-35B-A3B-Vision/blob/main/examples/inference.py
- Licencia: https://huggingface.co/immanuelpeter/Qwen4-35B-A3B-Vision/blob/main/LICENSE
