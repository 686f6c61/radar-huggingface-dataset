# gatilin/qwen3.5-4b-vision-encoder

## Resumen

`gatilin/qwen3.5-4b-vision-encoder` es un componente extraido de forma no oficial del modelo multimodal Qwen/Qwen3.5-4B. Concretamente, contiene el codificador visual (vision encoder) y el modulo merger, es decir, los 297 tensores correspondientes a `model.visual.*` del modelo original: el patch embedder visual, los bloques transformer del encoder y el merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. El modelo de lenguaje y el pipeline multimodal completo no estan incluidos.

El componente lo publica el usuario `gatilin` bajo licencia Apache 2.0, con 333.514.240 parametros almacenados en safetensors y un tamano de repositorio de 0,7 GB. Su proposito es permitir la extraccion de caracteristicas de imagen (image feature extraction) usando la clase oficial `Qwen3_5VisionModel` de Transformers, lo que resulta util para investigadores que quieran reutilizar el encoder visual de Qwen3.5-4B en pipelines propios sin cargar el modelo completo.

Es relevante ahora porque facilita el estudio y la reutilizacion aislada de la parte visual de un modelo multimodal reciente, y porque el autor documenta una comparativa de pesos entre distintas etapas de entrenamiento (MolmoWeb 2: base, SFT stage 1, SFT stage 2 y RL), lo que aporta trazabilidad sobre como evolucionan los pesos visuales durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder transformer con patch embedder y merger (componente `model.visual.*` de Qwen3.5-4B) |
| Parametros totales | 333.514.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente reproduce la parte visual del modelo Qwen3.5-4B: un patch embedder que convierte la imagen en tokens, una pila de bloques transformer visuales y un merger que reduce/proyecta las caracteristicas hacia el espacio de embeddings del modelo de lenguaje. Los nombres de tensores y los valores almacenados se conservan tal cual respecto al checkpoint original (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), con 297 tensores en total.

El autor reconstruye en el loader los buffers RoPE no persistentes, que no forman parte del checkpoint. La validacion realizada es un smoke test en CPU en FP32 con una imagen de COCO128 redimensionada a 64 x 64 usando el patch, la normalizacion y la configuracion de merge del modelo fuente; las salidas fueron finitas. Esta prueba no cubre el presupuesto de pixeles por defecto del image processor completo, ni video, ni el modelo de lenguaje, ni la calidad end-to-end en tareas. Ademas, el autor compara los pesos visuales entre Qwen3.5-4B y las etapas MolmoWeb 2 4B (SFT stage 1, SFT stage 2 y RL): los cuatro exports tienen 297 tensores con nombres y formas coincidentes, y las diferencias absolutas medias ponderadas por elemento entre etapas son aproximadamente 0,00018431 (base a SFT1), 0,00005905 (SFT1 a SFT2) y 0,00000986 (SFT2 a RL).

## Capacidades

- Extraccion de caracteristicas visuales (image feature extraction) a partir de imagenes.
- Codificacion de imagenes en tokens visuales mediante patch embedder y bloques transformer.
- Proyeccion de caracteristicas visuales al espacio de embeddings mediante el merger.
- Compatibilidad con la clase oficial `Qwen3_5VisionModel` de Transformers y con el image processor y la configuracion visual del modelo fuente.
- No incluye generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: esas funciones residen en el modelo de lenguaje, que no forma parte de este componente.
- No soporta video ni inferencia multimodal completa por si solo.

## Casos de uso

- Investigacion de representaciones visuales: cargar el encoder aislado para extraer embeddings de imagenes y analizar la calidad de las caracteristicas del encoder visual de Qwen3.5-4B sin cargar el modelo de lenguaje.
- Reutilizacion en pipelines multimodales propios: integrar el encoder y el merger en una arquitectura personalizada que conecte las caracteristicas visuales con otro modelo de lenguaje o cabezal de tarea.
- Analisis de diferencias entre checkpoints: reproducir la comparativa de pesos entre etapas de entrenamiento (base, SFT y RL) para estudiar como evoluciona la parte visual durante el ajuste.
- Extraccion de features para recuperacion de imagenes: generar embeddings visuales y usarlos en sistemas de busqueda o clustering de imagenes.
- Validacion y auditoria de componentes: verificar la correspondencia de tensores y valores frente al checkpoint oficial mediante `extraction.json` y `tensor_mapping.json`.
- Prototipado de tareas de vision con bajo coste de memoria: al contener solo 333,5 millones de parametros, permite experimentar en CPU o GPU modestas antes de escalar al modelo completo.
- Base para fine-tuning del encoder visual: usar los pesos extraidos como inicializacion de un encoder visual ajustado a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es un smoke test en CPU en FP32 con una imagen de COCO128 redimensionada a 64 x 64, en el que las salidas fueron finitas; no se reportan metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en BF16 para los 333,5 millones de parametros, mas el overhead de activaciones segun la resolucion de imagen; en FP32 seria aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el componente cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, incluidas GPUs de gama media y baja, y tambien puede ejecutarse en CPU (el autor realizo el smoke test en CPU en FP32).
- Opciones de despliegue: el autor proporciona un helper `load_visual('.')` que carga el modelo con la clase oficial `Qwen3_5VisionModel` de Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/qwen3.5-4b-vision-encoder | 333.514.240 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo completo) | no disponible en la informacion | no disponible | no disponible | apache-2.0 (segun componente) | Hugging Face |
| MolmoWeb 2 4B (etapas SFT1, SFT2, RL) | no disponible | no disponible | no disponible | no disponible | checkpoints comparados por el autor |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias

- El componente no incluye el modelo de lenguaje ni el pipeline multimodal completo; no puede responder preguntas ni reproducir el comportamiento del modelo original.
- La validacion se limita a un smoke test a 64 x 64 en CPU; no cubre el presupuesto de pixeles por defecto del image processor, video ni calidad end-to-end.
- Los buffers RoPE no persistentes se reconstruyen en el loader, por lo que es necesario usar el helper proporcionado o replicar esa reconstruccion.
- Es un export independiente y no oficial; no esta respaldado por los autores originales de Qwen.
- Las diferencias de pesos entre etapas de entrenamiento son descriptivas y dependen de la precision almacenada (BF16); no establecen comportamiento de atencion, efectos causales ni rendimiento en tareas.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al ser un encoder visual, no genera texto, pero las representaciones pueden heredar sesgos de los datos de entrenamiento del modelo fuente.
- Restricciones de licencia: Apache 2.0, con atribucion al modelo fuente; consultar la model card y la licencia del modelo original para los terminos completos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen3.5-4b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Comparativa de pesos entre etapas: `comparisons/molmoweb_stage_weight_comparison.json` y `comparisons/molmoweb_stage_weight_comparison.png` (en el repositorio del componente)
- Metadatos de extraccion: `extraction.json`, `tensor_mapping.json` y `validation.json` (en el repositorio del componente)
- Configuracion: `source_config.json` y `preprocessor_config.json` (en el repositorio del componente)
