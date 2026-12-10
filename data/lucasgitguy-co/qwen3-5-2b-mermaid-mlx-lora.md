# Lucasgitguy-co/Qwen3.5-2B-Mermaid-MLX-LoRA

## Resumen

Qwen3.5-2B-Mermaid-MLX-LoRA es un adaptador LoRA experimental publicado por el usuario Lucasgitguy-co sobre el modelo base Qwen/Qwen3.5-2B, orientado a la generacion de diagramas Mermaid a partir de texto e imagenes. No se trata de un modelo autonomo ni de un adaptador PEFT convencional: es un adaptador especifico del ecosistema MLX (Apple) que debe cargarse obligatoriamente sobre la revision exacta del checkpoint cuantizado `mlx-community/Qwen3.5-2B-4bit` (revision `674aaa7240b91e8012fcad5d791b7dfe5ba90207`). El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer multimodal (pipeline image-text-to-text) y aproximadamente 2.000 millones de parametros.

El adaptador se entrena sobre el dataset propio `Lucasgitguy-co/mermaid-diagram-text-images`, con particiones de entrenamiento y validacion originales y ejemplos sobredimensionados descartados en lugar de truncados. La relevancia de esta publicacion es acotada: se trata de un experimento de investigacion con 13 descargas y 0 likes en el momento de la consulta, cuyo propio autor advierte que la perdida de validacion no demuestra mejor validez sintactica ni correccion semantica de los diagramas generados.

La ficha debe interpretarse con cautela: la mayor parte de los datos tecnicos del modelo base (contexto, composicion del dataset de preentrenamiento, benchmarks estandar) no estan disponibles en la informacion proporcionada, y el autor no reclama mejoras de calidad sin una evaluacion separada de diagramas renderizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen3.5-2B; adaptador LoRA para MLX |
| Parametros totales | Aproximadamente 2.000 millones (modelo base Qwen3.5-2B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base requerida en 4 bits (MLX); adaptador en safetensors; version GGUF disponible en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribucion original de Qwen) |
| Formato de pesos | `adapters.safetensors` + `adapter_config.json` (MLX); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer multimodal de aproximadamente 2.000 millones de parametros que procesa entradas de texto e imagen (pipeline image-text-to-text). El adaptador es de tipo LoRA y esta implementado para MLX-VLM, la libreria de Apple para inferencia y ajuste fino en silicio Apple. No es un adaptador PEFT estandar y no incluye los pesos del modelo base: unicamente contiene los tensores delta del ajuste.

El entrenamiento utilizo el dataset `Lucasgitguy-co/mermaid-diagram-text-images` en su revision `21bd67796259d0f5c8bf67d00f45f3d59ba8f73a`, respetando las fronteras originales de entrenamiento y validacion, sin reincorporar la coleccion de texto original solapada. Los ejemplos que excedian la longitud maxima se descartaron en lugar de truncarse, para no corromper los diagramas objetivo. Se ejecutaron 450 pasos fijos, sin seleccion de checkpoint sobre el split de validacion. La etapa registrada es de texto; aunque la arquitectura de vision del modelo base se preserva, el autor indica explicitamente que no se entreno el comportamiento imagen-a-Mermaid. Los ejemplos de imagen del dataset son renders sinteticos, no bocetos humanos.

## Capacidades

- Generacion de diagramas Mermaid a partir de descripciones textuales, tras el ajuste LoRA.
- Procesamiento de entradas texto e imagen a nivel de arquitectura (pipeline image-text-to-text), aunque el entrenamiento del adaptador es de etapa texto.
- Generacion de texto general heredada del modelo base Qwen3.5-2B.
- Capacidades multimodales del modelo base preservadas a nivel estructural, no entrenadas especificamente en esta etapa.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Generacion de diagramas de flujo a partir de especificaciones en lenguaje natural: el adaptador permite convertir descripciones textuales de procesos en sintaxis Mermaid, util para documentacion tecnica generada automaticamente en pipelines de CI.
- Documentacion de arquitectura de software: a partir de una descripcion de componentes y relaciones, el modelo puede producir diagramas Mermaid insertables en READMEs y wikis, reduciendo el trabajo manual de mantenimiento de diagramas.
- Prototipado rapido de diagramas de secuencia y de clases: en entornos de desarrollo en macOS con Apple Silicon, el adaptador se ejecuta sobre MLX con el checkpoint 4-bit, lo que permite iterar localmente sin GPU dedicada.
- Generacion de diagramas en herramientas de documentacion: integrable en flujos que consumen bloques Mermaid (GitHub, GitLab, Obsidian, Notion), siempre que se valide el renderizado antes de publicar.
- Experimentacion academica en ajuste fino multimodal: sirve como caso de estudio reproducible de LoRA sobre MLX-VLM con un dataset pequeno y boundaries fijos, util para investigadores que comparan estrategias de adaptacion.
- Evaluacion de tecnicas de calibracion y validacion: el repositorio incluye `provenance.json`, `environment.json` y `evaluation.json`, lo que facilita reproducir el run y auditar la metodologia en trabajos de investigacion sobre generacion estructurada.
- Generacion de diagramas asistida en entornos sin conexion: al ejecutarse localmente con MLX, es adecuado para escenarios con requisitos de privacidad donde no se puede enviar el texto a una API externa.

## Benchmarks y rendimiento

Resultados publicados en `evaluation.json` del repositorio, sobre el split de validacion de 119 ejemplos del dataset `mermaid-diagram-text-images` (revision `21bd677`), tarea imagen-a-Mermaid, puntuados sobre el texto Mermaid de referencia:

| Modelo | Loss | Perplexity | Precision de token |
|---|---:|---:|---:|
| Qwen3.5-2B 4-bit (MLX) | 0.530 | 1.700 | 86,2% |
| + este adaptador | 0.486 | 1.627 | 87,3% |

El propio autor advierte que esta metrica mide la prediccion del texto de referencia, no si los diagramas parsean correctamente ni si preservan el significado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base en 4 bits ocupa aproximadamente 1-2 GB en memoria unificada, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: el adaptador esta disenado para MLX, por lo que el hardware objetivo son chips Apple Silicon (serie M). No se documenta soporte para GPU NVIDIA en esta version MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el checkpoint 4-bit; no aplica a GPU NVIDIA para esta variante.
- Opciones de despliegue: MLX-VLM (libreria `mlx_vlm`), con carga via `snapshot_download` y `prepare_model_for_training`; existe una variante GGUF para llama.cpp en repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Mermaid-MLX-LoRA (este) | ~2B (base) | No disponible | LoRA Mermaid para MLX | Apache 2.0 | Hugging Face, 13 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Modelo multimodal general | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Mermaid-LoRA-GGUF (mismo autor) | ~2B (base) | No disponible | LoRA Mermaid para llama.cpp | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores Mermaid en la informacion proporcionada. La comparacion con el modelo base es la unica disponible: el adaptador mejora la loss de 0,530 a 0,486 y la precision de token de 86,2% a 87,3% en el split de validacion propio.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo ni un adaptador PEFT: requiere el checkpoint exacto `mlx-community/Qwen3.5-2B-4bit` en la revision `674aaa7240b91e8012fcad5d791b7dfe5ba90207`, y el archivo `adapter_config.json` junto a los tensores.
- La mejora en loss de validacion no implica mejor validez sintactica de Mermaid ni correccion semantica; el autor no reclama tal mejora sin una evaluacion de diagramas renderizados.
- La etapa de entrenamiento es de texto: no se entreno el comportamiento imagen-a-Mermaid, aunque la arquitectura de vision se preserva.
- El dataset de imagenes usa renders sinteticos, no bocetos humanos, lo que limita la generalizacion a entradas visuales reales.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.5-2B.
- Riesgo de alucinacion: no evaluado especificamente para este adaptador; la generacion de sintaxis Mermaid invalida es un riesgo plausible no cuantificado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; se mantiene la atribucion original de Qwen.
- Para produccion: la falta de evaluacion de validez de diagramas y el bajo numero de descargas (13) desaconsejan su uso sin validacion previa en el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Mermaid-MLX-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint base 4-bit requerido: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Mermaid-LoRA-GGUF
- Coleccion Mermaid models: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico (paper): docs/paper.md y docs/paper.pdf dentro del repositorio
- Instrucciones de uso: docs/USAGE.md dentro del repositorio
