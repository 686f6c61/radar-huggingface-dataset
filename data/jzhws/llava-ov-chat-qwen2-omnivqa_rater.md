# JZHWS/llava-ov-chat-qwen2-omnivqa_rater

## Resumen

Omni-VQA Rater 7B es un checkpoint completo de un modelo multimodal para evaluacion perceptual de calidad de video (VQA, video quality assessment) desarrollado por JZHWS y publicado bajo el identificador `JZHWS/llava-ov-chat-qwen2-omnivqa_rater` en Hugging Face. Forma parte del trabajo "Scaling-up Perceptual Video Quality Assessment" (arXiv:2505.22543) y estima la calidad de un video en una escala normalizada de 0 a 1 mediante cinco niveles de calidad.

El modelo combina fotogramas clave codificados con SigLIP, caracteristicas de movimiento extraidas con SlowFast y un modelo de lenguaje Qwen2 como cabecera de razonamiento, integrados en la arquitectura LLaVA-OV (`llava_qwen`). Los metadatos del Hub indican un total de 8.075.346.680 parametros (unos 8,1 B) y un repositorio de 16,2 GB distribuido en cuatro shards de safetensors.

Su relevancia radica en que aplica el paradigma de los grandes modelos multimodales a una tarea tradicionalmente resuelta con metricas de regresion especificas (como VMAF o SSIM): la evaluacion de calidad de video con modelos de lenguaje, lo que permite salidas explicables y una integracion directa en pipelines de generacion. El checkpoint se publica como material de investigacion, con carga mediante un loader propio en el repositorio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-OV multimodal (`llava_qwen`): encoder visual SigLIP para fotogramas clave, rama SlowFast para movimiento y LLM Qwen2 con proyecciones |
| Parametros totales | 8.075.346.680 (~8,1 B) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; la inferencia documentada usa BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (cuatro shards) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-OV con variante `llava_qwen`: las senales visuales se obtienen de fotogramas clave mediante SigLIP, la informacion temporal de movimiento se extrae con SlowFast y ambas representaciones se inyectan en un Qwen2 que actua como cabeza de razonamiento y generacion. La tarea concreta es la evaluacion de calidad perceptual de video: el modelo produce una puntuacion normalizada en el rango 0-1 clasificada en cinco niveles de calidad, en lugar de un unico escalar de regresion.

El checkpoint es un modelo completo publicado junto al articulo arXiv:2505.22543, "Scaling-up Perceptual Video Quality Assessment", con implementacion de referencia en el repositorio GitHub `jzhws/Omni-VQA`. El autor indica que la integracion completa (carga de las cuatro shards, pipeline de inferencia, evaluacion y ajuste fino) se realiza mediante el loader personalizado del repositorio, no con un pipeline estandar de `transformers`. No se dispone de informacion sobre el numero de tokens vistos, la composicion del conjunto de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Estimacion de calidad perceptual de video en escala normalizada 0-1 con cinco niveles de calidad.
- Procesamiento conjunto de apariencia espacial (fotogramas clave con SigLIP) y dinamica temporal (caracteristicas de movimiento con SlowFast).
- Generacion de texto asociada a la valoracion, dentro del flujo `llava_ov_chat` (nomenclatura del identificador del modelo).
- Ejecucion de inferencia con la bandera `--score` del script `llava.eval.infer`, que devuelve la puntuacion de calidad.
- Soporte de ajuste fino documentado en el README del proyecto.
- Capacidades multilingues: solo ingles.
- Tool calling, function calling, modo thinking, vision general fuera de la tarea VQA, audio: no disponibles o no documentados.

## Casos de uso

- Control de calidad en pipelines de transcodificacion: puntuar lote a lote los videos generados con distintos bitrates o codecs y comparar la calidad perceptual estimada antes de publicar para detectar configuraciones degradadas.
- Monitorizacion de calidad en plataformas de streaming: introducir clips muestreados de la emision real en el modelo para obtener puntuaciones 0-1 y alertar cuando la calidad cae por debajo de umbrales definidos por nivel.
- Evaluacion de salidas de modelos generativos de video: usar el rater como juez automatizado de calidad sobre videos sinteticos, reduciendo la necesidad de evaluacion humana en iteraciones de investigacion.
- Investigacion en metrica perceptual: replicar la linea de trabajo del articulo arXiv:2505.22543 y comparar el rater con metricas clasicas (PSNR, SSIM, VMAF) sobre conjuntos propios.
- Filtrado de datos de entrenamiento multimodales: puntuar grandes colecciones de video en bruto y descartar los fragmentos de menor calidad antes de incluirarlos en datasets de preentrenamiento o fine-tuning.
- Ajuste fino para dominios especificos: el README documenta instrucciones de fine-tuning, lo que permite adaptar el rater a contenido concreto (video movil, capturacion de pantalla, deporte) partiendo del checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye tablas de comparacion, y la referencia al articulo arXiv:2505.22543 es la unica pista sobre evaluacion experimental, sin cifras accesibles en los metadatos disponibles.

## Requisitos de hardware

- VRAM estimada: el README exige una GPU CUDA con soporte BF16 y referencia al menos 16 GiB de disco por checkpoint; para inferencia en BF16 con unos 8,1 B de parametros se requieren del orden de 16-20 GiB de VRAM considerando pesos y activaciones, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponibles de forma explicita; por memoria, tarjetas tipo A100/H100 o RTX 4090 (24 GB) encajan en BF16.
- GPU de consumo: probablemente viable en RTX 4090 por capacidad de memoria, pendiente de validacion, y no se documenta soporte de cuantizacion para GPUs con menos memoria.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la unica via soportada es el loader propio del repositorio `jzhws/Omni-VQA` con Python 3.10 y `llava.eval.infer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-VQA Rater 7B | ~8,1 B | no disponible | VQA perceptual (video) | no disponible | Hugging Face + GitHub |
| Metricas clasicas (VMAF, SSIM, PSNR) | no aplica | no aplica | VQA por regresion | diversa | ampliamente disponibles |
| Otros rater LLaVA-OV de la misma familia | no disponible | no disponible | VQA perceptual | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para establecer una comparativa cuantitativa frente a alternativas del mismo tamano o tarea.

## Limitaciones y advertencias

- Modelo de investigacion: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- Licencia no especificada: no se declara licencia en el repositorio, por lo que no hay autorizacion explicita para uso comercial y hay que contactar con el autor o consultar el proyecto antes de cualquier despliegue.
- Solo ingles: no se documenta soporte de otros idiomas, incluido el castellano.
- Dependencia de codigo externo: la carga requiere el repositorio `jzhws/Omni-VQA` y un loader personalizado; no funciona con un pipeline estandar de `transformers`, lo que incrementa el riesgo de roturas por cambios en el codigo.
- Requisitos de entorno estrictos: Python 3.10, GPU CUDA con BF16 y al menos 16 GiB de disco por checkpoint; no hay cuantizaciones publicadas para entornos mas modestos.
- Riesgo de alucinacion: al tratarse de un LLM generativo (Qwen2), las explicaciones textuales que acompanen a la puntuacion pueden no estar respaldadas por el contenido del video; la puntuacion debe tratarse como estimacion.
- Contexto y limites temporales no documentados: se desconoce cuantos fotogramas clave admite el modelo y como se seleccionan, lo que afecta a la reproducibilidad en videos largos.
- Sesgos: no hay informacion sobre la composicion del dataset de entrenamiento, por lo que el comportamiento frente a determinados generos, resoluciones o condiciones de iluminacion no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/JZHWS/llava-ov-chat-qwen2-omnivqa_rater
- Articulo: https://arxiv.org/abs/2505.22543
- Repositorio GitHub: https://github.com/jzhws/Omni-VQA
- Instrucciones de entrenamiento: https://github.com/jzhws/Omni-VQA#training
