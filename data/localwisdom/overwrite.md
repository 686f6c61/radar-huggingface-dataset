# LocalWisdom/Overwrite

## Resumen

Overwrite es un proyecto de LocalWisdom que entrena un adaptador LoRA personal de estilo sobre el modelo base XHToken/Spark-X2.6-1.7B. El objetivo es capturar la voz de escritura de un usuario concreto: el usuario reescribe pasajes con su propio estilo y el pipeline contrasta esas reescritas con paráfrasis generadas por un LLM para aislar las características estilísticas distintivas y entrenar el adaptador hacia ellas. El repositorio publicado en Hugging Face tiene un tamaño de 0.0 GB y no contiene pesos listos para usar; es un proyecto de código y utilidades que genera el adaptador localmente mediante comandos Click.

La relevancia actual del proyecto está en su enfoque de "neutralización inversa" del estilo: en lugar de usar el LLM como fuente de datos de estilo, se usa como negación de ese estilo (paráfrasis en voces contrastivas) para que el entrenamiento SFT empuje al modelo a abandonar sus hábitos típicos y acercarse a la voz humana del usuario. Adicionalmente, el proyecto incluye un corpus propio de 24 pasajes generados íntegramente por un LLM para Overwrite, sin fuentes externas, y un flujo de trabajo reproducible con artefactos en carpetas numeradas.

El proyecto no publica pesos ni métricas de rendimiento; es una herramienta de entrenamiento y generación de datos de estilo con licencia Apache 2.0, orientada a desarrolladores con GPU que quieran producir y desplegar adaptadores de estilo personalizados sobre Spark-X2.6-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el adaptador. Modelo base: XHToken/Spark-X2.6-1.7B (código de modelo personalizado, requiere `transformers==4.57.1`) |
| Parametros totales | Adaptador LoRA sobre modelo base de 1.7B (parámetros del adaptador no especificados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit (`bitsandbytes`) para entrenamiento; el modelo card menciona un parche de runtime para evitar que el decoder de Spark casteé activaciones a `uint8` con pesos 4-bit |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo no contiene pesos; el adaptador se genera localmente) |

## Arquitectura y entrenamiento

Overwrite no es un modelo base sino un adaptador LoRA entrenado mediante SFT (la model card indica que DPO ha sido eliminado). El entrenamiento se realiza sobre XHToken/Spark-X2.6-1.7B en QLoRA 4-bit y se alimenta de un corpus generado por el propio pipeline. El proceso consta de tres comandos: `prepare` (recogida de reescritas humanas mediante una web app local en `http://127.0.0.1:8765` con paneles de artículo original, versión del usuario y lista ordenada de features requeridas), `synthesize` (síntesis contrastiva de voz en 3 pasos: generación de varias paráfrasis LLM en voces contrastivas `variants` de 1 a 8, extracción de reglas de estilo `do_rules`/`avoid_rules`/`summary` en una sesión fresca, y reescritura de artículo original en la voz del usuario), y `train` (entrenamiento del adaptador).

La innovación metodológica destacable es el esquema de neutralización inversa: por defecto, cada objetivo supervisado es la paráfrasis humana real $A_h$ emparejada con sus paráfrasis LLM $A_l$ que comparten contenido, de modo que el modelo aprende a transformar su salida típica en la del usuario sin entrenar sobre la paráfrasis sintética $A_s$. La división train/validación se hace por artículo (por `article ID`) antes de expandir pares, evitando que paráfrasis de un mismo artículo crucen la frontera. El corpus incluido consta de 24 pasajes (6 por track, configurable de 5 a 10) repartidos en `easy_short`, `easy_long`, `hard_short` y `hard_long`, todos generados por un LLM para Overwrite y sin fuentes externas, con listas precomputadas de `features`.

## Capacidades

- Generación de texto y reescritura estilística: transforma pasajes manteniendo contenido y features requeridos.
- Captura y transferencia de voz personal: aprende un estilo de escritura a partir de reescritas humanas.
- Síntesis contrastiva de datos: genera paráfrasis en voces contrastivas (pulida, académica, marketing, enciclopedia, entre otras).
- Extracción estructurada de reglas de estilo en JSON (`do_rules`, `avoid_rules`, `summary`).
- Soporte de endpoints OpenAI-compatibles mediante el SDK de Python de OpenAI (compatible con Ollama, vLLM y otros servidores con API OpenAI).
- Manejo automático de modelos de razonamiento: detecta presupuestos de tokens agotados por `reasoning_content` y duplica el límite de `max_tokens` para reintentar (recomendado 4096 o más).
- Reanudación del pipeline: caché por contenido de prompt y ID de modelo (formato `contrastive-voice-v1`), checkpoints en `02_synthetic-model-negation/`.
- Tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking": no aplicable; el proyecto menciona modelos de razonamiento externos en su flujo.

## Casos de uso

- Personalización de estilo para redacción técnica: entrenar el adaptador con pasajes del usuario y desplegarlo sobre Spark-X2.6-1.7B para que reescriba documentación con la voz del autor manteniendo las features semánticas del original.
- Generación de datos de estilo de forma local: usar `overwrite synthesize` contra un endpoint local (Ollama con llama3.1, por ejemplo) para construir pares de datos sin depender de APIs externas ni enviar contenido sensible fuera de la máquina.
- Creación de asistentes de edición con reglas explícitas: el JSON de `distinctions` (`do_rules` con frases exactas del usuario y `avoid_rules` con hábitos del LLM) puede reutilizarse como guía de estilo para revisión editorial automatizada.
- Investigación sobre neutralización de sesgos estilísticos de LLM: el esquema de emparejar `A_h` con `A_l` permite estudiar cómo se comporta el ajuste fino cuando el objetivo supervisado es humano y el modelo ve sus propias salidas como negación.
- Evaluación de modelos de razonamiento en pipelines con presupuesto de tokens: el mecanismo de duplicación de `max_tokens` ante `reasoning_content` vacío permite integrar modelos como `deepseek-v4.1-flash` en flujos de síntesis sin fallos por truncado.
- Reproducción controlada de experimentos de estilo: el pipeline guarda manifiestos (`synthesis_manifest.json`, `checkpoint.json`) y separa datasets por artículo, lo que facilita la reproducibilidad y la validación cruzada por artículo.
- Prototipado de adaptadores LoRA de bajo coste: al ser QLoRA 4-bit sobre un modelo de 1.7B, es viable entrenar en una sola GPU consumer y desplegar el adaptador resultante en entornos de producción ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo base: 1.7B de parámetros; en bf16 ocupa aproximadamente 3.4 GB de pesos y en QLoRA 4-bit alrededor de 0.9-1 GB para pesos, más activaciones y overhead de entrenamiento.
- Entrenamiento: QLoRA 4-bit con `bitsandbytes`, viable en GPU consumer con 8-12 GB de VRAM (por ejemplo RTX 3080/4080); GPU de datacenter (A100 40/80 GB, H100) sobredimensionadas pero compatibles.
- Inferencia: el adaptador entrenado se aplica sobre Spark-X2.6-1.7B; el modelo base cabe en GPU consumer de 8 GB en 4-bit y en 16 GB en bf16.
- Despliegue y servicios: el pipeline `synthesize` soporta cualquier endpoint OpenAI-compatible (vLLM, Ollama, TGI, LM Studio, entre otros). El entrenamiento usa `uv` con extras `train` y `dev`.
- Versiones fijadas: `transformers==4.57.1` por el código de modelo personalizado de Spark.
- Latencia y throughput: no disponibles; dependen del endpoint y del modelo base usado.

## Comparativa con modelos similares

No disponible. El repositorio publicado no contiene pesos y no se dispone de información comparativa con otros adaptadores de estilo o modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene tamaño 0.0 GB: no contiene pesos del adaptador ni del modelo base; solo la model card y, presumiblemente, el código del proyecto.
- Requiere el modelo base XHToken/Spark-X2.6-1.7B y un parche de runtime para QLoRA 4-bit; incompatible con versiones de `transformers` distintas de la fijada (`4.57.1`) sin ajustes.
- El estilo aprendido depende íntegramente de la cantidad y calidad de las reescritas humanas aportadas; corpus pequeños (mínimo configurable de 5 pasajes por track) pueden sobreajustar.
- La reescritura guiada por reglas `do_rules`/`avoid_rules` puede alucinar contenido o alterar hechos si el modelo no respeta la lista de `features` requeridas; el proceso incluye la lista como salvaguarda, pero no garantiza fidelidad factual.
- No hay datos publicados de idiomas soportados ni de evaluación multilingüe; la model card usa ejemplos en inglés.
- La licencia Apache 2.0 se declara en el repo, pero el modelo base XHToken/Spark-X2.6-1.7B y los datos del corpus generado tienen sus propias condiciones que deben verificarse antes de uso comercial.
- Riesgo de filtración de datos sensibles: la herramienta realiza peticiones a endpoints OpenAI-compatibles; las claves se guardan en `.overwrite_secrets.json` con `chmod 600`, pero el contenido puede salir de la máquina si el endpoint es remoto.
- Algunos modelos de razonamiento pueden devolver respuestas vacías si agotan el presupuesto de tokens; mitigado con duplicación automática de `max_tokens`, pero con posible aumento de latencia y coste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LocalWisdom/Overwrite
- Modelo base: XHToken/Spark-X2.6-1.7B (referencia citada en la model card; no se dispone de URL directa)
- Documentación del flujo: los comandos `uv run overwrite prepare`, `uv run overwrite synthesize` y `uv run overwrite train`, descritos en la model card.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
