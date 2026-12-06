# iFaz/eqm-pusht-seed3-half

## Resumen

eqm-pusht-seed3-half es una política de imitación robótica entrenada con LeRobot sobre el dataset lerobot/pusht, un benchmark de manipulación 2D en MuJoCo (tarea PushT-v0) en el que un efector debe empujar un objeto en forma de T hasta una pose objetivo. El modelo lo publica el usuario iFaz en Hugging Face y emplea la política de tipo "eqm" (EQM Policy) integrada en el ecosistema LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de control que mapea observaciones (imágenes y estado) a acciones, con 18.688.308 parámetros y pesos en safetensors.

La relevancia de esta ficha es sobre todo metodológica: se trata de un artefacto de investigación con un entrenamiento extremadamente corto (10 pasos, batch de 8) y un resultado de evaluación de 0,0 % de éxito en 100 episodios, lo que lo convierte en un ejemplo útil de cómo NO debe publicarse un checkpoint y de la importancia de validar la configuración de entrenamiento antes de compartir pesos. El repositorio ocupa 59,5 GB, un tamaño desproporcionado para 18,7 M de parámetros, lo que sugiere que contiene múltiples checkpoints intermedios y artefactos de entrenamiento además de los pesos finales.

A diferencia de los modelos generativos, aquí no hay ventana de contexto, tokenizador ni capacidades multilingües: la "entrada" es una observación del entorno PushT y la "salida" es una acción continua de dos dimensiones. Cualquier evaluación de este modelo debe hacerse contra el entorno y la métrica de éxito de PushT, no con benchmarks de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación EQM (EQM Policy) sobre LeRobot; detalles internos de capas no disponibles en la model card |
| Parametros totales | 18.688.308 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control robótico, no de lenguaje); horizonte de acción no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No aplica; la model card declara `language: en` por convención de metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `pytorch_model_hub_mixin`, cargable vía LeRobot) |
| Dataset de entrenamiento | lerobot/pusht |
| Entorno de evaluación | PushT-v0 (MuJoCo) |
| Tamaño del repositorio | 59,5 GB |
| Descargas / likes | 67 / 1 |

## Arquitectura y entrenamiento

La model card indica que la política es de tipo `eqm` y que se usaron "todos los valores por defecto, sin overrides" en la arquitectura de la política; no se detalla el número de capas, dimensión de embeddings, tipo de encoder visual ni mecanismo de difusión o flow matching subyacente. El entrenamiento se ejecutó en CUDA con LeRobot y una configuración mínima: 10 pasos totales, batch size de 8, 4 workers de carga de datos, semilla 3, `eval_freq` desactivado durante el entrenamiento y guardado cada 5 pasos. No se documenta número de tokens, composición del dataset, ni fases de RLHF/DPO (no aplicables en este dominio).

La evaluación se realizó a posteriori con 100 episodios, batch size 4, entornos síncronos y `ood_logging_enabled` activado, sobre la ruta `checkpoints/last/pretrained_model`. El resultado es un éxito del 0,0 %, con recompensa media acumulada de 2,41 y recompensa máxima media de 0,15. Con solo 10 pasos de optimización (80 muestras efectivas), el modelo está efectivamente sin entrenar; la innovación técnica, si la hay, reside en el pipeline LeRobot/EQM, no en este checkpoint concreto.

## Capacidades

- Control robótico por imitación: mapea observaciones del entorno PushT a acciones continuas de empuje.
- Integración con LeRobot: cargable mediante `pytorch_model_hub_mixin` y la API de políticas de LeRobot.
- Evaluación reproducible en MuJoCo: el script de evaluación con `env.type=pusht` y `PushT-v0` está documentado en la model card.
- Registro de out-of-distribution: la configuración de evaluación habilita `ood_logging_enabled`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- No es un modelo de propósito general: su única tarea es PushT-v0.

## Casos de uso

- Reproducción de pipelines de LeRobot: sirve como ejemplo mínimo de cómo se estructura un repositorio de política (config de entrenamiento, config de evaluación, pesos safetensors) para quien quiera montar su propio flujo con `lerobot`.
- Prueba de humo de infraestructura: útil para validar que un entorno con CUDA, MuJoCo y LeRobot carga un checkpoint y ejecuta 100 episodios en unos 711 s, antes de lanzar entrenamientos largos.
- Docencia sobre pitfalls de entrenamiento: con 10 pasos y 0 % de éxito, es un caso claro para ilustrar por qué hay que revisar `steps`, `batch_size` y `eval_freq` antes de publicar un modelo.
- Referencia de configuración de evaluación: la sección de eval (100 episodios, batch 4, entornos síncronos) es reutilizable como plantilla para evaluar otras políticas PushT.
- Baseline negativo: en comparación de métodos de imitación, este checkpoint puede usarse como cota inferior (éxito 0 %) frente a políticas entrenadas correctamente.
- Auditoría de tamaño de repositorio: con 59,5 GB para 18,7 M de parámetros, es un caso práctico para estudiar la gestión de checkpoints intermedios y el uso de Git LFS en Hugging Face.
- No es adecuado para despliegue en producción robótica real: el éxito nulo en simulación lo descarta para cualquier tarea física.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación propia, 100 episodios, PushT-v0):

| Metrica | Valor |
|---|---|
| Episodios evaluados | 100 |
| Tasa de exito | 0,0 % |
| Recompensa acumulada media | 2,41 |
| Recompensa maxima media | 0,15 |
| Tiempo de evaluacion | 711,5 s |
| Pasos de entrenamiento | 10 |
| Batch size de entrenamiento | 8 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tendrían sentido para este tipo de modelo. Tampoco se ofrecen métricas de éxito de políticas de referencia sobre PushT en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 18,7 M de parámetros en FP32 los pesos ocupan aproximadamente 75 MB, y el cuello de botella es el renderizado de MuJoCo, no el modelo.
- GPU recomendadas: cualquier GPU con CUDA capaz de ejecutar MuJoCo, desde una GTX 1650 hasta A100/H100; el entrenamiento documentado se hizo en CUDA sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también podría ejecutarse en CPU para inferencia, aunque la simulación será más lenta.
- Opciones de despliegue: LeRobot (vía `pytorch_model_hub_mixin`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la evaluación de 100 episodios tardó 711,5 s (aproximadamente 7,1 s por episodio, incluyendo simulación).
- Almacenamiento: el repositorio requiere 59,5 GB, muy por encima de lo que sugieren los pesos, por lo que conviene descargar solo los ficheros necesarios.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otras políticas PushT (por ejemplo, ACT, Diffusion Policy o variantes EQM de LeRobot) con métricas publicadas comparables. La comparación cualitativa posible es limitada:

| Modelo | Parametros | Tarea | Exito documentado | Licencia |
|---|---|---|---|---|
| iFaz/eqm-pusht-seed3-half | 18,7 M | PushT-v0 | 0,0 % (100 episodios) | Apache 2.0 |
| Otras políticas PushT en LeRobot | no disponible | PushT-v0 | no disponible | no disponible |

No disponible para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- El checkpoint tiene una tasa de éxito del 0,0 % en 100 episodios de PushT-v0: no es funcional para la tarea para la que fue entrenado.
- Entrenamiento insuficiente: 10 pasos con batch 8 equivalen a 80 muestras procesadas, muy por debajo de lo necesario para una política de imitación.
- La model card no documenta la arquitectura interna de la política EQM (capas, encoders, mecanismo de generación de acciones), lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste nulo pero de infraajuste extremo; cualquier métrica de éxito debe interpretarse como ruido.
- El repositorio de 59,5 GB puede contener checkpoints intermedios no depurados; conviene auditar los ficheros antes de descargarlo completo.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo hace inviable cualquier aplicación en producción.
- Sin capacidades de lenguaje, visión general ni multilingües; no debe evaluarse con benchmarks de NLP.
- No se documentan sesgos, pero al ser un modelo entrenado sobre un único dataset sintético de MuJoCo, no generaliza fuera de PushT.
- Fecha de creación declarada en 2026-06-18 y actualización en 2026-10-09: verificar la coherencia temporal si se cita en publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iFaz/eqm-pusht-seed3-half
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset lerobot/pusht: https://huggingface.co/datasets/lerobot/pusht
- Paper de LeRobot (citado en la model card): Cadene, Remi; Alibert, Simon; et al. "LeRobot", 2024, https://github.com/huggingface/lerobot
