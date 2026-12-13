# mozhu12343/Q-Compass

## Resumen

Q-Compass es un adaptador LoRA de evaluacion de calidad de imagen (IQA) construido sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct. Lo publica el usuario mozhu12343 en Hugging Face y corresponde al trabajo academico "Quality-Anchored Self-Distilled Policy Optimization for Image Quality Assessment", aceptado en AAAI-27 y firmado por Qiang Li, Xinjie Zhang, Zhuo Chen, Axi Niu, Wei Dong, Peng Wu y Qingsen Yan. El adaptador estima la calidad perceptiva de imagenes fotograficas naturales en una escala de 0 a 5 y, ademas de la puntuacion, genera una explicacion textual del resultado.

El modelo resuelve un problema clasico de IQA: predecir una puntuacion de calidad subjetiva alineada con el juicio humano, pero anadiendo justificacion en lenguaje natural gracias a la base multimodal Qwen3-VL. Esta entrenado sobre el conjunto de datos KonIQ, segun indica la model card, y se distribuye como adaptador PEFT de rango 32 y alpha 64, con pesos en safetensors y un paquete Python propio (`q_compass`) que envuelve el pipeline de inferencia.

Su relevancia actual radica en que combina evaluacion de calidad de imagen con razonamiento multimodal explicable y en que emplea una tecnica de optimizacion de politica auto-destilada anclada en la calidad (segun el titulo del paper). Es un adaptador pequeno (repo de 0,3 GB) sobre un modelo base de 8B, lo que facilita su despliegue sobre infraestructura ya preparada para Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer vision-lenguaje Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-8B-Instruct tiene 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rank 32, alpha 64) |

## Arquitectura y entrenamiento

Q-Compass no es un modelo completo, sino un adaptador LoRA de rango 32 y alpha 64 que se acopla al modelo base Qwen3-VL-8B-Instruct. El pipeline, empaquetado en la libreria `q_compass`, usa Transformers y PEFT, alinea las imagenes a una rejilla de 32 pixeles cerca de 1024 x 768 y limita la entrada a 819.200 pixeles. La decodificacion es greedy en primera instancia, con reintentos solo cuando la prediccion de puntuacion resulta invalida (hasta tres intentos).

El entrenamiento se realiza sobre el conjunto KonIQ (el adaptador se guarda en `best_ckt_for_koniq_testset/lora_adapter/`) y el paper propone una optimizacion de politica auto-destilada anclada en la calidad (Quality-Anchored Self-Distilled Policy Optimization). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO mas alla de lo que sugiere el titulo del trabajo.

## Capacidades

- Evaluacion de calidad perceptiva de imagenes fotograficas naturales con puntuacion de 0 a 5 (mayor es mejor).
- Generacion de una explicacion textual que acompana a la puntuacion predicha.
- Procesamiento por lotes de carpetas de imagenes (JPEG, PNG, WebP, BMP, TIFF), en orden de nombre de fichero y sin entrar en subcarpetas.
- Inferencia local con el modelo base y el adaptador cargados en memoria durante el proceso Python.
- Manejo de errores: si una imagen no se puede leer o la puntuacion sigue siendo invalida tras tres reintentos, devuelve `score=None` con un mensaje de error.
- Control de memoria mediante el parametro `batch_size` en la inferencia por carpetas.
- Capacidades multimodales heredadas del modelo base Qwen3-VL-8B-Instruct (vision y lenguaje), aunque el adaptador esta especializado en IQA.
- Soporte de tool calling, agentes o modo thinking: no documentado para este adaptador.

## Casos de uso

- Control de calidad en pipelines de fotografia: procesar lotes de imagenes con `infer("photos/")` y filtrar automaticamente aquellas por debajo de un umbral de puntuacion, usando el adaptador para priorizar la revision manual.
- Curacion de datasets de vision: puntuar y ordenar imagenes de un corpus fotografico para descartar muestras de baja calidad antes de entrenar otros modelos.
- Monitorizacion de camaras o captura en produccion: evaluar la calidad de frames capturados para detectar degradaciones (desenfoque, ruido, artefactos) y disparar alertas cuando la puntuacion cae.
- Auditoria de contenido generado o subido por usuarios: estimar la calidad percibida de imagenes en plataformas y aportar una explicacion textual que acompanie la decision.
- Investigacion en IQA: usar el adaptador como linea base reproducible sobre KonIQ y comparar con otros metodos de evaluacion de calidad de imagen.
- Generacion de informes explicables: aprovechar la respuesta textual del modelo para justificar por que una imagen obtiene una determinada puntuacion en flujos de revision editorial.
- Preprocesado en pipelines de datos multimodales: descartar imagenes de baja calidad antes de pasarlas a modelos de captioning, OCR o generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador requiere cargar el modelo base Qwen3-VL-8B-Instruct, por lo que se recomienda una GPU con memoria suficiente para un modelo de 8B (la model card indica "a GPU with enough memory for the 8B base model").
- GPU recomendadas: no especificadas; por el tamano del modelo base, serian adecuadas GPUs de clase profesional (A100, H100) o consumer de gama alta (RTX 4090), aunque no se confirma en la informacion.
- Cabe en GPU consumer: probablemente en GPUs de 24 GB o mas con el modelo base, pero no confirmado; el adaptador en si ocupa poco (repo de 0,3 GB).
- Opciones de despliegue: paquete Python `q_compass` sobre Transformers y PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de IQA ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado sobre KonIQ y orientado a fotografia natural: la model card advierte que las estimaciones pueden ser menos fiables para imagenes fuera del dominio de la fotografia natural.
- Solo soporta ingles segun los metadatos del modelo.
- La puntuacion es una estimacion de calidad percibida, no una medida objetiva; puede haber sesgos derivados del dataset de entrenamiento.
- Riesgo de predicciones invalidas: el pipeline reintenta hasta tres veces y, si falla, devuelve `score=None` con un error, lo que exige gestionar estos casos en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-VL-8B-Instruct y la del adaptador antes de desplegarlo.
- Dependencia del modelo base: requiere descargar Qwen3-VL-8B-Instruct en la primera llamada, con el coste de almacenamiento y memoria asociado.
- El adaptador tiene muy poca traccion publica (0 descargas, 0 likes en el momento de la consulta), por lo que su validacion externa es limitada.
- No se documentan capacidades de tool calling, agentes ni modo thinking especificas para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mozhu12343/Q-Compass
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2612.14195
- GitHub: https://github.com/mozhu1/Q-Compass
- Codigo de la demo: https://huggingface.co/mozhu12343/Q-Compass/tree/main/demo
