# gatilin/molmoweb2-4b-rl-vision-encoder

## Resumen

`gatilin/molmoweb2-4b-rl-vision-encoder` es un componente visual extraido de forma no oficial del modelo multimodal `allenai/molmoweb2_4B` (revision `9730f89863586b65a102ff180eb04b34bdbe2110`). Contiene exclusivamente los 297 tensores `model.visual.*` del checkpoint original: el embedder de parches visuales, los bloques transformer de la torre de vision y el merger visual. No incluye el modelo de lenguaje ni el pipeline completo de inferencia multimodal.

El componente ocupa 0,7 GB en el repositorio y suma 333.514.240 parametros en los pesos almacenados. Su proposito es permitir la extraccion de caracteristicas de imagen (`image-feature-extraction`) usando la clase oficial `Qwen3_5VisionModel` de Transformers, cargada mediante el helper `component.load_visual`. Es relevante para quien necesite reutilizar la torre visual de MolmoWeb 2 de forma aislada en pipelines de vision, investigacion de representaciones o analisis de diferencias entre etapas de entrenamiento, sin cargar el modelo completo de 4B.

La licencia declarada es Apache 2.0, heredada del modelo fuente. El autor indica explicitamente que se trata de una exportacion independiente y no de un lanzamiento oficial de AllenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision transformer con patch embedder y merger visual (clase `Qwen3_5VisionModel` de Transformers) |
| Parametros totales | 333.514.240 (solo componente visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (componente sin modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos almacenados en BF16 |
| Idiomas soportados | No disponible (componente visual, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual del modelo `allenai/molmoweb2_4B`, que sigue la arquitectura `Qwen3_5VisionModel` de Transformers. Incluye 297 tensores: el patch embedder visual, los bloques transformer de la torre y el merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. Los nombres de tensor y los valores almacenados se preservan sin modificaciones respecto al checkpoint fuente. Los buffers RoPE no persistentes y deterministas se reconstruyen en el loader, ya que no forman parte del checkpoint.

La model card documenta una comparativa de pesos visuales entre la base Qwen3.5-4B y las etapas SFT 1, SFT 2 y RL de MolmoWeb 2 4B. Los cuatro exports tienen los mismos 297 nombres y formas de tensor. Las comparaciones en dtype almacenado (BF16) encontraron 24 tensores identicos en base→SFT1, 37 en SFT1→SFT2 y 51 en SFT2→RL, con diferencias absolutas medias ponderadas por elemento de aproximadamente 0,00018431, 0,00005905 y 0,00000986 respectivamente. El autor advierte que estas diferencias descriptivas dependen de la precision almacenada y no establecen comportamiento de atencion ni rendimiento de tarea.

## Capacidades

- Extraccion de caracteristicas de imagen (`image-feature-extraction`) mediante la clase `Qwen3_5VisionModel`.
- Procesamiento de imagenes con el image processor y la configuracion visual del modelo fuente (`preprocessor_config.json`, `source_config.json`).
- Reconstruccion de buffers RoPE no persistentes por parte del loader.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni respuesta a preguntas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No incluye modo thinking, audio ni pipeline multimodal completo.

## Casos de uso

- Extraccion de embeddings visuales para recuperacion de imagenes: el encoder produce caracteristicas de imagen que pueden indexarse en un sistema de busqueda o recomendacion visual, usando el merger para proyectar al espacio esperado por el modelo fuente.
- Investigacion de representaciones visuales: permite analizar la evolucion de la torre visual entre etapas de entrenamiento (base, SFT1, SFT2, RL) sin cargar el modelo completo de 4B, gracias a los datos de comparativa incluidos en la model card.
- Reutilizacion en pipelines propios de vision-lenguaje: quien ya disponga de un modelo de lenguaje compatible con el espacio de proyeccion del merger puede sustituir o integrar esta torre visual en su propia arquitectura.
- Analisis de diferencias de pesos entre checkpoints: los archivos `extraction.json`, `tensor_mapping.json` y `validation.json` permiten auditar la procedencia y mapeo de cada tensor respecto al checkpoint fuente.
- Prototipado en CPU con presupuesto reducido: el smoke test documentado procesa una imagen COCO128 redimensionada a 64 × 64 en CPU FP32 con salidas finitas, lo que sirve como verificacion de integracion basica.
- Validacion de carga de componentes extraidos: util para desarrolladores que necesiten comprobar que un subconjunto de tensores de un checkpoint multimodal carga estrictamente en la clase oficial de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de validacion es un smoke test en CPU FP32 con una imagen COCO128 redimensionada a 64 × 64, con salidas finitas; el autor indica que esta prueba de resolucion reducida no cubre el presupuesto de pixeles por defecto del image processor completo, ni video, ni el modelo de lenguaje, ni la calidad end-to-end de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 333,5 millones de parametros en BF16, los pesos ocupan aproximadamente 0,67 GB, a lo que hay que sumar activaciones y buffers segun la resolucion de imagen.
- GPU recomendadas: no disponible; el autor solo documenta un smoke test en CPU FP32.
- Cabe en GPU de consumo: si, por el tamano del componente (0,7 GB de repositorio), aunque no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: carga via `component.load_visual` con la clase `Qwen3_5VisionModel` de Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/molmoweb2-4b-rl-vision-encoder | 333.514.240 (solo vision) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| allenai/molmoweb2_4B | 4B (modelo completo) | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo fuente) |
| Qwen3.5-4B (torre visual) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Referenciado en la comparativa de etapas |

## Limitaciones y advertencias

- No es un modelo autonomo: no responde preguntas, no realiza recuperacion multimodal ni reproduce el comportamiento completo del modelo fuente.
- No incluye el modelo de lenguaje ni el pipeline completo de inferencia multimodal.
- El smoke test documentado es de resolucion reducida (64 × 64) y no cubre el presupuesto de pixeles por defecto del image processor, video, modelo de lenguaje ni calidad end-to-end de tarea.
- La procedencia se verifico mediante metadatos de un espejo de ModelScope y rangos seleccionados con readback; los archivos fuente completos no se descargaron ni hashearon de forma independiente.
- Las diferencias de pesos entre etapas son descriptivas, dependen de la precision almacenada (BF16) y no establecen comportamiento de atencion, efectos causales de pasos de entrenamiento concretos ni rendimiento de tarea.
- Es una exportacion independiente, no un lanzamiento oficial de AllenAI; para terminos completos debe consultarse la model card y la licencia del modelo fuente.
- No hay datos de sesgos, alucinacion, idiomas ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 declarada.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/molmoweb2-4b-rl-vision-encoder
- Modelo fuente: https://huggingface.co/allenai/molmoweb2_4B
- Comparativa de etapas (JSON): comparisons/molmoweb_stage_weight_comparison.json
- Comparativa de etapas (figura): comparisons/molmoweb_stage_weight_comparison.png
- Archivos de procedencia y validacion en el repo: `extraction.json`, `tensor_mapping.json`, `validation.json`, `source_config.json`, `preprocessor_config.json`
