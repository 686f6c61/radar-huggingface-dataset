# gatilin/molmoweb2-4b-sft2-vision-encoder

## Resumen

`gatilin/molmoweb2-4b-sft2-vision-encoder` es un componente extraido de forma no oficial del modelo multimodal `allenai/molmoweb2_4B_stage2`, desarrollado por el Allen Institute for AI (AI2). No es un modelo completo: contiene unicamente el codificador visual (vision encoder) y el merger del modelo original, es decir, los 297 tensores correspondientes a `model.visual.*` (patch embedder, bloques transformer y merger visual), con un total de 333.514.240 parametros. El modelo de lenguaje y el pipeline multimodal completo no estan incluidos.

El componente esta pensado para extraccion de caracteristicas de imagen (`image-feature-extraction`) y se carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers a traves de un helper incluido en el repositorio. Su relevancia es practica: permite reutilizar el codificador visual de MolmoWeb 2 4B en pipelines propios sin descargar el checkpoint completo, aunque su utilidad queda limitada a la parte visual.

La extraccion se realizo sobre la revision `da292de0e3f339c5b132630ad3db6689560f8722` del modelo base, con los nombres y valores de los tensores preservados. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual tipo transformer (clase `Qwen3_5VisionModel`) con patch embedder y merger visual |
| Parametros totales | 333.514.240 (solo componente visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible (componente sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual de MolmoWeb 2 4B, un modelo multimodal construido sobre una arquitectura Qwen3.5 de 4B parametros. La parte exportada incluye el patch embedder visual, los bloques transformer del codificador y el merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. El loader reconstruye los buffers RoPE no persistentes y deterministas, que no forman parte del checkpoint.

El autor documenta una comparacion de los pesos visuales entre Qwen3.5-4B y las etapas de entrenamiento de MolmoWeb 2 4B (SFT stage 1, SFT stage 2 y RL). Los cuatro exports tienen 297 tensores visuales con nombres y formas coincidentes. Las comparaciones exactas en el dtype almacenado (BF16) encontraron 24 tensores identicos entre base y SFT1, 37 entre SFT1 y SFT2, y 51 entre SFT2 y RL, con diferencias absolutas medias ponderadas por elemento de aproximadamente 0,00018431, 0,00005905 y 0,00000986 respectivamente. El autor advierte que estas diferencias son descriptivas y no establecen comportamiento de atencion ni rendimiento en tareas.

La validacion realizada consistio en una prueba de humo en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 × 64, usando el patch, la normalizacion y la configuracion de merge del modelo fuente; las salidas fueron finitas. Esta prueba no cubre el presupuesto de pixeles por defecto del procesador de imagenes completo, video, modelo de lenguaje ni calidad end-to-end.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, mediante el codificador y el merger exportados.
- Carga directa en la clase oficial `Qwen3_5VisionModel` de Transformers mediante el helper `load_visual`.
- Compatibilidad con la configuracion visual y el procesador de imagenes del modelo fuente (`source_config.json`, `preprocessor_config.json`).
- No incluye generacion de texto, razonamiento, codigo, matematicas ni capacidades linguisticas: el modelo de lenguaje no esta presente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso por si mismo.
- No soporta vision en sentido completo (preguntas sobre imagenes) ni audio: solo produce representaciones visuales.

## Casos de uso

- Extraccion de embeddings visuales para busqueda y recuperacion multimodal: el componente genera representaciones de imagen que pueden indexarse en bases vectoriales y consultarse con embeddings alineados al espacio del modelo fuente.
- Preprocesado en pipelines de vision para modelos propios: permite reutilizar el codificador de MolmoWeb 2 4B como backbone congelado en tareas de clasificacion o deteccion, anadiendo cabezas propias sobre las caracteristicas extraidas.
- Investigacion sobre representaciones visuales de modelos multimodales: al conservar los nombres y valores originales de los tensores, facilita estudios comparativos entre etapas de entrenamiento (base, SFT1, SFT2, RL) sin cargar el checkpoint completo.
- Construccion de un pipeline multimodal propio: combinando este codificador con un modelo de lenguaje externo y un proyector compatible, puede montarse una arquitectura vision-lenguaje personalizada.
- Analisis de diferencias de pesos entre checkpoints: los ficheros `extraction.json`, `tensor_mapping.json` y las comparativas incluidas permiten auditar cambios en la torre visual entre revisiones.
- Prototipado ligero en CPU o GPU de gama baja: con 333 millones de parametros y 0,7 GB de repo, el componente es manejable para pruebas de extraccion de caracteristicas sin infraestructura de gran escala.
- Verificacion de integridad de checkpoints: el mapeo de tensores y los hashes SHA-256 documentados sirven para validar exportaciones propias del modelo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es una prueba de humo en CPU FP32 con una imagen de COCO128 a 64 × 64, con salidas finitas, que no mide calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,7 GB de pesos (333 millones de parametros); en FP32, en torno a 1,3 GB. Con cuantizacion a 8 bits o 4 bits el consumo seria menor, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el componente aislado; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas.
- Opciones de despliegue: carga mediante Transformers con la clase `Qwen3_5VisionModel` y el helper `load_visual` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generacion de texto.
- Latencia y throughput estimados: no disponibles. La prueba de humo en CPU con una imagen de 64 × 64 se completo con salidas finitas, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/molmoweb2-4b-sft2-vision-encoder | 333,5 M (solo visual) | no aplica | Componente visual extraido | Apache 2.0 | Hugging Face |
| allenai/molmoweb2_4B_stage2 | 4B (modelo completo) | no disponible | Modelo multimodal completo | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (torre visual) | no disponible | no disponible | Modelo multimodal base | no disponible | Hugging Face |

La comparativa se limita al ecosistema del propio modelo fuente, ya que el componente es una exportacion no oficial de MolmoWeb 2 4B y no existen alternativas equivalentes documentadas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo completo: no responde preguntas, no realiza recuperacion multimodal ni reproduce el comportamiento del modelo fuente.
- No incluye el modelo de lenguaje ni el pipeline de inferencia multimodal completo.
- La validacion es minima: una prueba de humo a 64 × 64 en CPU FP32, sin cobertura del procesador de imagenes por defecto, video ni calidad end-to-end.
- La extraccion es independiente y no oficial; no cuenta con el respaldo de los autores originales.
- Los archivos fuente completos no se descargaron ni se hashearon de forma independiente; solo se verificaron metadatos de shards y rangos seleccionados.
- Las comparaciones de pesos entre etapas son descriptivas y no implican efectos causales ni rendimiento de tarea.
- Licencia Apache 2.0 heredada del modelo fuente; conviene revisar la model card y el LICENSE upstream para los terminos completos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el componente no genera texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/molmoweb2-4b-sft2-vision-encoder
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B_stage2
- Comparativa de etapas de pesos: `comparisons/molmoweb_stage_weight_comparison.json` y `comparisons/molmoweb_stage_weight_comparison.png` (incluidos en el repositorio)
- Metadatos de extraccion y validacion: `extraction.json`, `tensor_mapping.json`, `validation.json`, `source_config.json`, `preprocessor_config.json` (incluidos en el repositorio)
