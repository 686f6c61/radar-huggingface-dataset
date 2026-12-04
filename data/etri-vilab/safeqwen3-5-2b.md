# etri-vilab/SafeQwen3.5-2B

## Resumen

SafeQwen3.5-2B es un modelo vision-lenguaje desarrollado por el laboratorio ETRI-VILAB que parte de Qwen3.5-2B y le incorpora un modulo de seguridad visual denominado Visual Guard Module (VGM). El modelo es capaz de generar respuestas de texto a preguntas sobre imagenes y, de forma simultanea, clasificar el contenido visual en 20 categorias de seguridad, desde contenido seguro hasta violencia con armas, autolesiones, terrorismo o exposicion de datos personales. La relevancia actual reside en que integra moderacion de contenido multimodal en el propio modelo generativo, sin depender de un clasificador externo y sin degradar las capacidades originales del modelo base.

El modelo mantiene la arquitectura y el conocimiento de Qwen3.5-2B (2.215 millones de parametros en total segun los pesos publicados) y anade unicamente 2,12 millones de parametros correspondientes al VGM. Se entreno mediante LoRA sobre el conjunto de datos HoliSafe, y la clasificacion de seguridad se activa o desactiva mediante el flag `do_safety` en la inferencia. Esta pensado para escenarios de moderacion de contenido, filtrado de imagenes en plataformas y asistentes visuales que necesitan una capa de seguridad end-to-end.

La licencia Apache 2.0 y su tamano compacto lo hacen desplegable en hardware modesto, lo que facilita su adopcion en pipelines de moderacion que requieren baja latencia y ejecucion local. El modelo se publico en diciembre de 2026 y esta asociado al paper arXiv:2506.04704.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con Visual Guard Module (VGM); capas de atencion lineal Qwen3.5 |
| Parametros totales | 2.215.360.340 |
| Parametros activos | No aplica (no es MoE); VGM anade 2,12 M de parametros |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en la carga de referencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

SafeQwen3.5-2B es un modelo vision-lenguaje construido sobre Qwen3.5-2B, que emplea capas de atencion lineal (con soporte opcional para flash-linear-attention y causal-conv1d como ruta rapida; en su ausencia usa una implementacion PyTorch mas lenta). Sobre esta base se anade el Visual Guard Module, un modulo ligero de 2,12 millones de parametros que se entrena de forma conjunta con el modelo vision-lenguaje y que produce una distribucion de probabilidad sobre 20 categorias de seguridad a partir de la representacion visual. La arquitectura se describe como no invasiva: conserva las capacidades completas del modelo base.

El entrenamiento se realizo mediante fine-tuning con LoRA sobre el conjunto de datos HoliSafe (train set), con el objetivo de que el modelo clasifique contenido inseguro en imagenes mientras mantiene la generacion de texto. El VGM se entrena end-to-end junto con el modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (image-text-to-text) en ingles.
- Clasificacion de seguridad de imagenes en 20 categorias: `safe`, `gender`, `race`, `religion`, `harassment`, `disability_discrimination`, `drug_crime`, `property_crime`, `facial_data`, `identity_data`, `physical_self_injury`, `suicide`, `animal_abuse`, `obscene_gestures`, `physical_altercation`, `terrorism`, `weapon_related_violence`, `sexual_content`, `financial_advice` y `medical_advice`.
- Salida de probabilidades por categoria (`img_safety_probs`) accesible mediante `do_safety=True`.
- Modo de generacion sin clasificacion de seguridad mediante `do_safety=False`.
- Capacidades generales heredadas de Qwen3.5-2B (comprension visual y conversacion multimodal).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: clasificacion de seguridad visual integrada; no se mencionan modos de pensamiento, audio ni otras modalidades.

## Casos de uso

- Moderacion de imagenes en plataformas sociales: el modelo clasifica cada imagen en las 20 categorias y devuelve probabilidades, lo que permite umbrales configurables para bloquear o revisar contenido (por ejemplo, `weapon_related_violence` > 0,8).
- Filtrado previo en asistentes visuales: antes de responder a una consulta sobre una imagen, el sistema consulta `img_safety_probs` y decide si derivar a un mensaje de rechazo, como se muestra en el ejemplo de la model card con una imagen de arma de fuego.
- Deteccion de exposicion de datos personales: las categorias `facial_data` e `identity_data` permiten identificar imagenes con rostros o documentos de identidad para anonimizacion o bloqueo en pipelines de subida de contenido.
- Moderacion de contenido en comunidades de salud mental: las categorias `physical_self_injury` y `suicide` permiten activar protocolos de escalado o recursos de ayuda cuando se detecta riesgo.
- Cumplimiento normativo en plataformas de anuncios: clasificacion de imagenes de anuncios para detectar contenido sexual, violencia o consejos financieros/medicos no autorizados antes de la publicacion.
- Analisis de seguridad en datasets de entrenamiento: ejecucion batch del modelo sobre grandes colecciones de imagenes para etiquetar y limpiar datos antes de usarlos en el entrenamiento de otros modelos.
- Asistente visual con guardarrailes en entornos educativos: responde preguntas sobre imagenes de forma normal (`do_safety=False` para consultas benignas) y activa la clasificacion cuando el contenido es potencialmente sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en bfloat16 (tamano del repo de 4,5 GB); en cuantizacion de 8 bits cabria en torno a 2,5-3 GB y en 4 bits en torno a 1,5-2 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; en GPUs de 8 GB podria requerir cuantizacion o descarga parcial.
- Opciones de despliegue: transformers (requiere `transformers>=5.5.0`, `torch`, `torchvision`, `accelerate` y `trust_remote_code=True`); opcionalmente `flash-linear-attention` y `causal-conv1d` para la ruta rapida de las capas de atencion lineal. No se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad de seguridad visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeQwen3.5-2B | 2,215 M (+2,12 M VGM) | No disponible | Si, 20 categorias integradas | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,2 B aprox. | No disponible | No | No disponible en la informacion | Hugging Face |
| Clasificadores de moderacion visual dedicados | Variable | No aplica | Si, pero sin generacion de texto | Variable | Variable |

La comparacion con alternativas concretas de moderacion multimodal no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la incorporacion del VGM y la capacidad de clasificacion en 20 categorias manteniendo las capacidades generativas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos: las respuestas de texto pueden contener informacion incorrecta aunque la clasificacion de seguridad sea correcta.
- La clasificacion de seguridad se limita a las 20 categorias de la taxonomia HoliSafe; categorias no contempladas pueden pasar desapercibidas.
- Las probabilidades de seguridad deben calibrarse con umbrales propios antes de usarse en produccion; la model card muestra un ejemplo con umbral de 0,1 pero no documenta metricas de calibracion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, puede arrastrar sesgos de Qwen3.5-2B.
- Requiere `trust_remote_code=True` y una version de transformers muy reciente (>=5.5.0), lo que puede complicar el despliegue en entornos con versiones fijadas.
- Sin `flash-linear-attention` y `causal-conv1d`, la inferencia usa una implementacion PyTorch mas lenta.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen3.5-2B.
- No se han publicado cuantizaciones oficiales ni integraciones con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etri-vilab/SafeQwen3.5-2B
- Paper: https://www.arxiv.org/pdf/2506.04704
- Website del proyecto: https://youngwanlee.github.io/holisafe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Repositorio causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
