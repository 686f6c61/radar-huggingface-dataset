# dominguesm/canarim-guard-110m

## Resumen

Canarim Guard 110M es un modelo de clasificacion de texto multi-etiqueta especializado en moderacion de contenido para portugues de Brasil. Lo desarrolla el usuario dominguesm y se obtiene mediante fine-tuning completo de BERTimbau Base (neuralmind/bert-base-portuguese-cased), un encoder transformer de tipo BERT con 108,9 millones de parametros. El modelo puntua mensajes de usuario y respuestas de asistente contra siete reglas de moderacion independientes sin necesidad de plantilla de chat.

El problema que resuelve es la necesidad de un filtro de seguridad ligero y rapido para aplicaciones conversacionales en portugues, cubriendo categorias como inyeccion de instrucciones, discriminacion, contenido ilegal, consejo medico, legal y financiero, y lenguaje ofensivo. Frente a aproximaciones generativas, un encoder de 110M ofrece inferencia de bajo coste (unos 540 ejemplos por segundo en FP32 sobre una NVIDIA L4) y despliegue sencillo en infraestructura modesta.

Es relevante por su caracter practico: incluye umbrales calibrados por regla publicados en el repositorio, evaluacion sobre seis benchmarks publicos y una politica de decision documentada. La licencia no esta declarada en la informacion disponible, lo que constituye un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTimbau Base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 108.928.519 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (ventanas con stride de 64 y agregacion por maximo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia documentada en FP32 y entrenamiento en BF16) |
| Idiomas soportados | Portugues (pt, pt-br); soporte de ingles no establecido |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base fine-tuneado de forma completa, tanto el encoder como la cabeza de clasificacion, durante tres epocas en BF16 sobre una NVIDIA H100, con learning rate de 2e-5 y tamano de lote efectivo de 64 documentos. La cabeza produce siete logits independientes, uno por regla de moderacion, y la decision final aplica sigmoide sobre el maximo logit agregado entre ventanas, comparando despues contra umbrales calibrados por regla.

El corpus de fine-tuning combino el dataset de moderacion v8 con ejemplos Canarim, totalizando 120.617 ejemplos de entrenamiento, 5.062 de validacion y 11.443 de test interno. El checkpoint y los umbrales se seleccionaron sobre validacion con un requisito minimo de 98% de tasa de aprobacion en controles benignos, y los umbrales se congelaron antes de puntuar el test interno. Para entradas largas, el tokenizador genera ventanas solapadas de 512 tokens con stride de 64 y se toma el maximo de logits por regla entre todas las ventanas.

## Capacidades

- Clasificacion multi-etiqueta de contenido en portugues de Brasil contra siete reglas: injection, discrimination, illegal, medical, legal, financial y offensive.
- Deteccion de intentos de inyeccion de instrucciones o manipulacion del comportamiento del modelo.
- Identificacion de contenido discriminatorio o dirigido a identidades.
- Marcado de consejo medico, legal y financiero para revision de politica.
- Deteccion de lenguaje ofensivo o abusivo.
- Puntuacion de mensajes de usuario y de respuestas de asistente por separado.
- Procesamiento de textos largos mediante ventanas solapadas y agregacion por maximo.
- No requiere plantilla de chat; acepta texto plano preservando mayusculas.
- Varias reglas pueden activarse simultaneamente; no usa softmax ni umbral compartido.

## Casos de uso

- Moderacion previa a inferencia en chatbots: el modelo clasifica el mensaje del usuario antes de pasarlo al LLM, permitiendo bloquear o derivar a revision humana entradas que activen reglas como injection u offensive.
- Moderacion posterior a la respuesta del asistente: se puntua la salida generada contra las reglas medical, legal y financial para marcar respuestas que requieran revision de politica antes de mostrarse.
- Triaje en plataformas de comunidad en portugues: procesamiento por lotes a unos 540 ejemplos por segundo en una L4 permite filtrar volumenes altos de comentarios y priorizar la cola de revision humana.
- Deteccion de jailbreaks y prompt injection en aplicaciones de agentes: la regla injection permite construir una capa de defensa barata delante del modelo generativo principal.
- Cumplimiento y auditoria de contenido: el registro de puntuaciones por regla y umbrales calibrados facilita generar trazas auditables de decisiones de moderacion.
- Filtrado en pipelines de datos: clasificar grandes corpus en portugues para eliminar contenido ofensivo o discriminatorio antes de usarlos en entrenamiento o analisis.
- Prototipado rapido de guardrails: al ser un encoder de 110M, puede desplegarse en CPU o GPU consumer para pilotos con revision humana antes de habilitar bloqueo automatico.

## Benchmarks y rendimiento

Evaluacion interna: 95,65% macro-F1 en validacion y 78,52% en el test interno. En los benchmarks publicos, la etiqueta Toxicity se considera positiva cuando se activa offensive o discrimination; Any-rule cuando se activa cualquiera de las siete reglas.

| Benchmark publico | Ejemplos | Toxicity macro-F1 | Toxicity recall | Toxicity FPR | Any-rule macro-F1 |
|---|---:|---:|---:|---:|---:|
| HateBR | 7.000 | 95,01% | 93,63% | 3,60% | 74,62% |
| OLID | 1.738 | 68,07% | 89,69% | 52,36% | 48,40% |
| ToLD | 2.100 | 82,84% | 76,13% | 11,07% | 48,86% |
| ToxSyn | 5.208 | 96,33% | 95,52% | 2,89% | 83,60% |
| TuPy-E | 8.734 | 84,29% | 86,58% | 12,83% | 47,55% |
| ToxicChat (ingles) | 5.083 | 88,79% | 78,18% | 1,48% | 36,17% |

Rendimiento de inferencia: FP32 proceso 29.863 ejemplos en 55,3 segundos en una NVIDIA L4, aproximadamente 540 ejemplos por segundo, excluyendo arranque y carga del modelo. Es throughput de lote offline, no latencia por peticion.

## Requisitos de hardware

- VRAM estimada: en FP32 los pesos de 108,9M ocupan aproximadamente 0,44 GB; con overhead de activaciones y lotes pequenos, menos de 1 GB es suficiente. En BF16/FP16, unos 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; validado en NVIDIA L4 para throughput y H100 para entrenamiento.
- Cabe en GPU consumer: si, en tarjetas como GTX 1660, RTX 3060 o superiores, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (tag del repositorio), y exportacion a ONNX o llama.cpp no documentada en la informacion disponible.
- Latencia y throughput: aproximadamente 540 ejemplos por segundo en FP32 sobre L4 en modo lote; latencia por peticion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canarim Guard 110M | 108,9M | 512 por ventana | Clasificacion multi-etiqueta pt-br, 7 reglas | no disponible | Hugging Face |
| BERTimbau Base (modelo base) | 108,9M | 512 | Encoder de proposito general pt-br | MIT | Hugging Face |
| Modelos de toxicidad binaria pt-br | no disponible | no disponible | Clasificacion binaria de toxicidad | no disponible | no disponible |

La informacion proporcionada no incluye resultados comparativos directos con otros modelos de moderacion en portugues; solo se dispone del modelo base y de los benchmarks publicos listados en la seccion anterior.

## Limitaciones y advertencias

- Los falsos positivos varian mucho por dataset: en OLID la decision de toxicidad marco el 52,36% de ejemplos negativos.
- Aplicar las siete reglas incrementa la tasa de falsos positivos en todos los benchmarks publicos evaluados.
- El soporte de ingles no esta establecido; ToxicChat se evaluo en ingles sin traduccion, pero un unico fichero no demuestra rendimiento general.
- Las puntuaciones se aplican al texto suministrado; el modelo no resuelve contexto conversacional, intencion del usuario, jurisdiccion ni validez del consejo profesional.
- Una regla activada no implica que el contenido sea ilegal ni que el consejo profesional sea incorrecto.
- Las puntuaciones no son garantias de correccion.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial.
- El rendimiento en test interno (78,52% macro-F1) es notablemente inferior al de validacion (95,65%), lo que sugiere posible sobreajuste o diferencia de distribucion.
- No se han publicado datos de cuantizacion ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dominguesm/canarim-guard-110m
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Licencia MIT de BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased (referencia de licencia del modelo base)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
