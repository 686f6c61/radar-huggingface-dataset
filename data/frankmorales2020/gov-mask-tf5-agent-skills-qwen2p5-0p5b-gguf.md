# frankmorales2020/gov-mask-tf5-agent-skills-qwen2p5-0p5b-gguf

## Resumen

`gov-mask-tf5-agent-skills-qwen2p5-0p5b-gguf` es un experimento de aprendizaje continuo publicado por frankmorales2020 sobre el backbone congelado Qwen2.5-0.5B. El repositorio contiene un agente que adquiere cinco habilidades de clasificacion de forma secuencial (intencion bancaria, emocion, sentimiento, categoria de noticia y filtrado de spam) sin sufrir olvido catastrofico, gracias a un esquema denominado gov_mask en el que cada habilidad posee y congela sus propios tensores, verificados con hashes SHA-256.

El modelo anade un enrutador (gov_mask_tf5, en su variante tf5-lite de una unica regla) que decide a que habilidad corresponde un mensaje sin etiqueta de habilidad y rechaza entradas que no encajan con ninguna. El resultado principal reportado: 95,56 % de precision en la ultima habilidad con un olvido (FGT) de 3,50 puntos en la variante sin etiqueta de habilidad, frente a 17,61 de FGT en un baseline de adaptador compartido.

Es relevante como demostracion reproducible de mitigacion de olvido catastrofico en modelos pequenos desplegables en GGUF, no como un modelo conversacional generalista. El repositorio incluye el backbone en F16 junto con los tensores de habilidades y enrutador en un unico archivo por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer) con backbone congelado y adaptadores de habilidad con GELU intermedia (no son LoRA) |
| Parametros totales | No disponible (el backbone es Qwen2.5-0.5B; el recuento de parametros del agregado no esta publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las features del modelo se truncan a 64 tokens en el uso descrito) |
| Tipos de cuantizacion | Backbone en F16; tensores de habilidad en F32; estadisticas del enrutador en F64; no se documentan otras cuantizaciones (Q4, Q8, etc.) |
| Idiomas soportados | No disponibles (los datasets de entrenamiento son en ingles: banking77, emotion, SST-2, AG News, Enron spam, SMS spam) |
| Licencia | No disponible |
| Formato de pesos | GGUF (un archivo por semilla: `agent_seed{123,124,125}_qwen2.5-0.5b.gguf`; tambien `base/qwen2.5-0.5b-f16.gguf` sin tensores extra) |

## Arquitectura y entrenamiento

Sobre el backbone Qwen2.5-0.5B congelado, convertido a F16 con `convert_hf_to_gguf.py` de llama.cpp sin modificar sus tensores, se anaden por habilidad cuatro tensores: `govmask.skill.k.down.weight/bias`, `up.weight` y `head.weight/bias` en F32, con una activacion GELU entre `down` y `up`. Cada habilidad se entrena de forma secuencial y, al congelarse, se registra su hash SHA-256 en los metadatos `govmask.skill_hashes`. El enrutador `govmask_tf5` almacena estadisticas por habilidad (`.mus`, `.P`, `.mean_sd`) en F64 y un umbral de rechazo `govmasktf5.reject_threshold`.

El entrenamiento utiliza cinco tareas de clasificacion de texto: PolyAI/banking77 (intencion bancaria), dair-ai/emotion (emocion), SetFit/sst2 (sentimiento), fancyzhx/ag_news (categoria de noticia) y una combinacion de SetFit/enron_spam y ucirvine/sms_spam para filtrado de spam. No se documenta el numero de tokens, la composicion exacta ni el uso de RLHF o DPO; el proceso descrito es de aprendizaje continuo supervisado habilidad a habilidad. La evaluacion se realizo desde los propios archivos GGUF con gguf-xla en float32 sobre GPU, obteniendo resultados equivalentes al entrenamiento y similitud coseno >= 0,99999 entre las features del backbone GGUF y las de Hugging Face.

## Capacidades

- Clasificacion de intencion bancaria (`bank_intent`, dataset banking77).
- Etiquetado de emocion (`tag_emotion`, dataset emotion).
- Analisis de sentimiento (`tag_sentiment`, dataset SST-2).
- Enrutamiento de noticias por categoria (`route_news`, dataset AG News).
- Filtrado de spam (`filter_mail`, datasets Enron spam y SMS spam).
- Enrutamiento automatico a la habilidad adecuada sin etiqueta explicita (gov_mask_tf5, tf5-lite) y rechazo de entradas que no encajan con ninguna habilidad.
- Aprendizaje continuo sin olvido catastrofico verificado en 15 de 15 habilidades (3 semillas x 5 habilidades) con hashes SHA-256 identicos tras recargar los GGUF.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas ni vision.

## Casos de uso

- Clasificacion de tickets de atencion al cliente: el modelo puede etiquetar consultas bancarias por intencion usando `bank_intent`, integrandose como paso previo a un sistema de enrutamiento.
- Analisis de opinion en redes sociales: `tag_emotion` y `tag_sentiment` permiten procesar mensajes cortos y generar metricas agregadas de tono por lote.
- Agregador de noticias: `route_news` clasifica titulares o cuerpo en categorias de AG News para alimentar un indice tematico.
- Filtro antispam en gateway de correo o mensajeria: `filter_mail`, entrenado con Enron spam y SMS spam, puede descartar mensajes sospechosos antes de que lleguen al usuario.
- Enrutador multi-proposito en una pipeline de agentes: gov_mask_tf5 decide a que modelo o herramienta derivar cada mensaje sin necesidad de etiqueta explicita y rechaza entradas fuera de dominio.
- Investigacion sobre olvido catastrofico: reproducir el protocolo con las tres semillas publicadas y comparar frente al baseline de adaptador compartido.
- Despliegue como endpoint ligero: los archivos GGUF se cargan en gguf-xla o en runtimes compatibles con Qwen2 para tareas de clasificacion acotadas.

## Benchmarks y rendimiento

| Configuracion | ACC ultima habilidad | FGT | Certificado |
|---|---|---|---|
| gov_mask, habilidad conocida | 95,56 +- 0,19 | 0,00 +- 0,00 | 3 de 3 |
| gov_mask_tf5 (tf5-lite), sin etiqueta de habilidad | 95,56 +- 0,19 | 3,50 +- 0,08 | 3 de 3 |
| Baseline, un adaptador compartido afinado en secuencia | 96,00 +- 0,33 | 17,61 +- 0,92 | 0 de 3 |

Metricas reportadas por el autor sobre textos de test y promediadas en 3 semillas. "Certificado" significa ultima habilidad >= 85, FGT <= 10 y hashes de habilidad intactos. La comparativa con modelos externos no esta publicada; el baseline se evaluo solo durante el entrenamiento y no se incluye en los archivos distribuidos.

## Requisitos de hardware

- Tamaño del repositorio: 4,2 GB, mayoritariamente por las copias F16 del backbone en los archivos por semilla y la version base.
- VRAM estimada: no disponible en la documentacion; el backbone Qwen2.5-0.5B en F16 ocupa aproximadamente 1 GB de pesos, pero no se prescribe GPU ni se indican requisitos minimos.
- La evaluacion del autor se ejecuto con float32 sobre GPU mediante gguf-xla, sin especificar modelo de GPU.
- Compatibilidad con GPU consumer: no verificada; al tratarse de un backbone de ~0,5B los pesos caben en cualquier GPU consumer actual, aunque esto no esta documentado oficialmente.
- Opciones de despliegue: la unica confirmada es gguf-xla (`GGUFModel.from_file`). llama.cpp puede cargar el backbone (`base/qwen2.5-0.5b-f16.gguf`) pero no ejecuta las habilidades; no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Despliegue |
|---|---|---|---|---|---|
| gov-mask-tf5-agent-skills-qwen2p5-0p5b | Backbone 0,5B + adaptadores por habilidad | No disponible (truncado a 64 tokens en features) | 95,56 ACC ultima habilidad, FGT 3,50 (tf5-lite) | No disponible | GGUF en gguf-xla |
| Qwen2.5-0.5B (base) | 0,5B | 32 768 tokens (segun ficha oficial del autor del modelo; no verificado en esta ficha) | No aplica: no tiene habilidades de clasificacion entrenadas | Apache 2.0 segun el modelo base; no confirmado en este repo | llamacpp, transformers, vLLM |
| Baseline adaptador compartido (en la model card) | Backbone 0,5B + un adaptador | No disponible | 96,00 ACC ultima habilidad, FGT 17,61 | No disponible | Solo en la ejecucion de entrenamiento |
| Metodos tipo LoRA multi-tarea | Backbone 0,5B + LoRA | No disponible | No disponible en la informacion | No disponible | Segun framework |

## Limitaciones y advertencias

- El modelo esta especializado en cinco tareas de clasificacion en ingles; no es un asistente conversacional ni un generador general.
- El enrutador gov_mask_tf5 incluido es la variante tf5-lite (una sola regla), no el metodo completo de 16 reglas de la version original.
- Al truncar las features a 64 tokens se pierde informacion en entradas largas; el comportamiento en documentos extensos no esta medido.
- Las habilidades estan entrenadas solo con datos en ingles (banking77, emotion, SST-2, AG News, Enron spam, SMS spam); no hay evidencia de soporte multilingue.
- Los adaptadores contienen una GELU entre `down` y `up`, por lo que no son LoRA y no funcionan con llama.cpp estandar.
- El repositorio tiene 0 descargas y 0 likes y fue publicado el mismo dia de esta ficha; no hay validacion comunitaria independiente.
- No se publica licencia; el uso comercial debe tratarse como no autorizado hasta que el autor aclare los terminos, y tampoco se confirma en este repo la licencia del modelo base Qwen2.5-0.5B.
- El baseline de adaptador compartido no esta incluido en los archivos, por lo que no es reproducible directamente.
- No se documentan requisitos de GPU ni cifras de latencia, por lo que el despliegue en produccion requiere medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-tf5-agent-skills-qwen2p5-0p5b-gguf
- Repositorio gguf-xla: https://github.com/frank-morales2020/gguf-xla
- Notebook de referencia (GOV-AGENTIC): https://github.com/frank-morales2020/AST/blob/main/GOV-AGENTIC.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets citados: PolyAI/banking77, dair-ai/emotion, SetFit/sst2, fancyzhx/ag_news, SetFit/enron_spam, ucirvine/sms_spam (todos en Hugging Face)
