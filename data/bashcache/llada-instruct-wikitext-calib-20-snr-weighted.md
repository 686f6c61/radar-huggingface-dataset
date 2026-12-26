# BashCache/llada-instruct-wikitext-calib-20-snr-weighted

## Resumen

`BashCache/llada-instruct-wikitext-calib-20-snr-weighted` es una variante podada (pruned) estructuralmente del modelo `GSAI-ML/LLaDA-8B-Instruct`, un modelo de difusion para generacion de lenguaje desarrollado por el grupo GSAI. El autor, BashCache, aplica una poda del 23% de la densidad original con puntuaciones K-FAC ponderadas por SNR, calibrada sobre WikiText-2, y posteriormente ajusta un adaptador LoRA sobre WikiText-2, C4 y Alpaca.

El modelo conserva la arquitectura de difusion de LLaDA del modelo base, pero con un subconjunto de pesos eliminado estructuralmente (no es una cuantizacion, sino una eliminacion de parametros real). El repositorio ocupa 13,5 GB y los metadatos del Hub indican 6.745.653.248 parametros de pesos completos.

Su relevancia es academica y experimental: se trata de una derivacion de bajo perfil (0 descargas, 0 likes, creada el 26 de diciembre de 2026) orientada a evaluar tecnicas de poda con criterios de segundo orden (K-FAC con ponderacion SNR) sobre modelos de difusion, no una release lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de lenguaje LLaDA (transformer de difusion de evidencia enmascarada, base GSAI-ML/LLaDA-8B-Instruct) |
| Parametros totales | 6.745.653.248 (pesos del modelo podado en el Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; no se publican variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo base `GSAI-ML/LLaDA-8B-Instruct` es un modelo de lenguaje de difusion de 8.000 millones de parametros que genera texto mediante un proceso de denoising con mascaras sobre tokens (enfoque tipico de LLaDA: prediccion de tokens enmascarados de forma iterativa, en lugar de la generacion autorregresiva clasica). El repositorio declara `custom_code`, por lo que la carga requiere confiar en el codigo remoto del modelo base.

Sobre ese modelo, BashCache aplica una poda estructural guiada por puntuaciones K-FAC ponderadas por SNR (signal-to-noise ratio) con calibracion en WikiText-2, objetivo de densidad reducido al 23%. Despues realiza un ajuste fino mediante un adaptador LoRA (publicado por separado como `BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters`) entrenado sobre WikiText-2, C4 y Alpaca. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto mediante difusion (denoising iterativo con mascaras), heredada del modelo base LLaDA.
- Instruccion y seguimiento de instrucciones (modelo base `Instruct`), reforzado tras el ajuste LoRA sobre Alpaca.
- Modelado de lenguaje en dominio general (WikiText-2, C4), objetivo declarado del ajuste LoRA.
- Capacidad de razonamiento y matematicas: no verificada en este modelo por falta de benchmarks publicados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados en los metadatos).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre poda estructural: el modelo sirve como punto experimental para evaluar si K-FAC con ponderacion SNR es un criterio fiable en arquitecturas de difusion, comparando su calidad frente al `LLaDA-8B-Instruct` sin podar. Adecuado por ser un check-point aislado con receta documentada.
- Experimentos de ajuste con LoRA sobre modelos de difusion: dado que el adaptador se publica por separado, permite estudiar la recuperacion tras poda en tareas de modelado de lenguaje (WikiText-2) y generacion de instrucciones (Alpaca).
- Pruebas academicas de generacion en paralelo: la naturaleza de difusion permite reprogramar el numero de pasos de denoising, lo que lo hace util para estudiar el compromiso calidad/latencia en un modelo reducido a ~6.745 M de parametros.
- Reproduccion de resultados de poda: la calibracion declarada en WikiText-2 permitiria replicar el protocolo de poda y medir degradacion de perplejidad.
- Base para fine-tuning ligero en dominios de texto: aunque el modelo es experimental, su tamano reducido frente al 8B original permite servirlo en una unica GPU para prototipos de investigacion.
- Evaluacion de seguridad y sesgos tras la poda: util para comparar como afecta la eliminacion de pesos a comportamientos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de safetensors pesa 13,5 GB, por lo que a 16 bits se necesitan ~13,5 GB de VRAM para los pesos, mas overhead de memoria para la decodificacion iterativa de difusion y la cache del codigo personalizado.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) permitiria cargar el modelo en precision nativa con margen; GPUs de 16 GB no alcanzan en 16 bits.
- GPU consumer: cabe en RTX 4090 (24 GB) y similares; no cabe en GPUs de 16 GB o menos en precision 16 bits, y no hay variantes cuantizadas publicadas (GGUF, AWQ) en la informacion disponible.
- Opciones de despliegue: al usar `custom_code`, el despliegue mediante vLLM, TGI o llama.cpp no esta confirmado y depende del modelo base LLaDA; se requiere `trust_remote_code=True` y el entorno de `GSAI-ML/LLaDA-8B-Instruct`.
- Latencia y throughput estimados: no disponibles; la generacion de difusion es por natureza sensitiva al numero de pasos de denoising y a la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `BashCache/llada-instruct-wikitext-calib-20-snr-weighted` | ~6.745 M (pesos Hub) | no disponible | no disponible | Hugging Face (0 descargas) | Podado al 23% de densidad, calibrado en WikiText-2 |
| `GSAI-ML/LLaDA-8B-Instruct` | ~8.000 M | no disponible | no disponible | Hugging Face (base original) | Referencia sin podar, con codigo personalizado |
| `BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters` | adaptador LoRA | no disponible | no disponible | Hugging Face | Adaptador pareado, no un modelo independiente |

No se dispone de otros modelos comparables con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara una poda del 23% de densidad, lo que previsiblemente degrada la calidad respecto al modelo base; no hay benchmarks que cuantifiquen el deterioro.
- Licencia no especificada: no es posible afirmar derechos de uso comercial sin consultar la licencia del modelo base `GSAI-ML/LLaDA-8B-Instruct` y la del autor.
- Idiomas no declarados: no hay garantia de soporte multilingue, que en el modelo base podria existir pero no esta documentado aqui.
- No se documentan contextos de herramienta ni function calling; el modelo no deberia emplearse en pipelines agenticos sin evaluacion previa.
- Repositorio con 0 descargas y 0 likes: es un artefacto experimental sin auditoria de la comunidad.
- Requiere `custom_code` (`trust_remote_code=True`), con el riesgo de seguridad que implica cargar codigo remoto.
- La arquitectura de difusion no tiene soporte estandar en vLLM/TGI/llama.cpp; puede haber imposibilidad de usar motores de inferencia habituales.
- Riesgo de alucinacion inherente a modelos de lenguaje; no cuantificado en este caso.
- No se publican datos de entrenamiento del adaptador (tamano, epochs, hiperparametros), lo que dificulta reproducir el ajuste.

## Enlaces

- Repositorio del modelo: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-20-snr-weighted
- Adaptador LoRA asociado: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
