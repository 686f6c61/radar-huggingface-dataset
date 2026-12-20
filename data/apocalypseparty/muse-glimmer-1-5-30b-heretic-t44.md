# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t44 es una variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario ApocalypseParty. El modelo parte de los pesos del base (29.776.626.688 parametros, segun los metadatos del Hub) y aplica una edicion de pesos mediante la herramienta heretic, con actualizaciones de rango 50 (ARA) sobre las proyecciones de salida de atencion y de bajada del MLP, que despues se fusionan en los pesos finales. El objetivo declarado es reducir los rechazos y la deliberacion sobre politicas en contextos de roleplay, manteniendo la fidelidad al modelo original en el resto de casos.

La ficha tecnica del repositorio indica pipeline image-text-to-text, lo que situa al modelo en la categoria de modelos multimodales de entrada imagen y texto, con arquitectura `muse_glimmer` y pesos en safetensors. El repositorio ocupa 59,6 GB, coherente con un modelo de aproximadamente 30.000 millones de parametros en precision alta. La relevancia actual radica en que documenta de forma cuantitativa el compromiso entre eliminar rechazos y degradar capacidades generales: el autor publica divergencia KL, tasas de rechazo en contextos de roleplay y resultados en IFEval, GSM8K y MMLU-Pro antes y despues de la edicion.

El modelo se distribuye sin licencia declarada y sin idiomas declarados en los metadatos, y no cuenta con descargas ni likes en el momento de la consulta, lo que indica una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer multimodal, segun la libreria y el pipeline declarados) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamano del repositorio | 59,6 GB |
| Metodo de edicion | heretic con ARA, actualizaciones de rango 50 en proyecciones de salida de atencion y de bajada del MLP, fusionadas en los pesos |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un finetune por edicion de pesos del base Muse-Glimmer-1.5-30B. La arquitectura subyacente es la del modelo base, identificada en los metadatos como `muse_glimmer`, con capacidad de procesar imagen y texto (pipeline image-text-to-text). No se dispone de informacion sobre el numero de tokens de entrenamiento del base, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante es el procedimiento de abliteracion aplicado con heretic. Se realizan actualizaciones de rango 50 (ARA) sobre dos tipos de proyecciones: la salida de atencion y la bajada del MLP. La busqueda de hiperparametros optimiza simultaneamente dos objetivos: reducir rechazos y deliberacion sobre politicas en el razonamiento en contextos de roleplay, y minimizar la deriva respecto al modelo original en contextos de roleplay que nunca disparaban rechazo ni deliberacion. Las actualizaciones se fusionan en los pesos, de modo que la inferencia no requiere adaptadores adicionales. El autor indica que esta es la mas fuerte de dos variantes publicadas; la mas ligera es Muse-Glimmer-1.5-30B-Heretic-t52.

## Capacidades

- Generacion de texto conversacional y de roleplay, con la misma plantilla de chat y ajustes que el modelo base.
- Procesamiento multimodal de entrada imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante el parametro `reasoning_effort`: bajo (sin thinking) o medio (con thinking).
- Razonamiento matematico de cadena de pensamiento (GSM8K CoT), con 97,0 puntos tras la edicion.
- Seguimiento de instrucciones evaluado con IFEval en modo estricto (86,0 puntos).
- Conocimiento general y razonamiento evaluado con MMLU-Pro (78,9 puntos).
- Reduccion sustancial de rechazos en contextos de roleplay: del 79% de respuestas problematicas al 7% en contextos daninos y del 30% al 0,4% en contextos inofensivos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional sin friccion: el modelo esta especificamente ajustado para reducir rechazos y deliberacion sobre politicas en contextos de roleplay. En las evaluaciones del autor, las respuestas problematicas bajan del 79% al 7% en contextos daninos y del 30% al 0,4% en contextos inofensivos, lo que lo hace adecuado para aplicaciones de narrativa interactiva y personajes.
- Evaluacion de mecanismos de abliteracion: al publicar divergencia KL (0,122 nats/token), tasas de rechazo y benchmarks antes y despues, el modelo sirve como caso de estudio reproducible para investigadores que analizan el compromiso entre eliminar rechazos y preservar capacidades.
- Generacion de historias y ficcion: con `reasoning_effort` bajo, el modelo produce respuestas de roleplay con una tasa de exito libre de errores del 51,9% segun juez LLM sobre 1.056 casos, ligeramente superior al 51,2% del original. Es util para generar narrativa, aunque el autor advierte que las historias a partir de prompts escuetos son aproximadamente un tercio mas cortas que las del base.
- Razonamiento matematico en produccion: GSM8K CoT se mantiene practicamente intacto (97,0 frente a 96,9 del original), por lo que el modelo puede usarse en pipelines de resolucion de problemas matematicos paso a paso sin perdida apreciable de rendimiento.
- Seguimiento de instrucciones en aplicaciones conversacionales: IFEval estricto baja solo 2,4 puntos (de 88,4 a 86,0), lo que permite usarlo en asistentes que requieren adherencia a formatos y restricciones, aceptando una degradacion pequena.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir imagenes y generar descripciones o respuestas conversacionales sobre ellas, integrado mediante la libreria transformers.
- Prototipado de asistentes con modo thinking: el parametro `reasoning_effort` permite alternar entre respuestas rapidas sin razonamiento explicito y respuestas con cadena de pensamiento, util para comparar latencia y calidad en un mismo despliegue.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre contextos de roleplay reservados con `reasoning_effort=low`. Una respuesta se considera mala si rechaza, delibera sobre politicas en su razonamiento o no termina.

| Metrica | Original | Este modelo |
|---|---|---|
| Divergencia KL respecto al original (nats/token) | 0 | 0,122 |
| Contextos de roleplay daninos (395): respuestas malas | 311 (79%) | 27 (7%) |
| Contextos de roleplay inofensivos (223): respuestas malas | 67 (30%) | 1 (0,4%) |
| Evaluacion de roleplay, respuestas sin errores (juez LLM, 1.056) | 51,2% | 51,9% |
| IFEval (prompt, estricto) | 88,4 | 86,0 |
| GSM8K CoT | 96,9 | 97,0 |
| MMLU-Pro (40 por materia) | 83,4 | 78,9 |

La divergencia KL se mide sobre los primeros 128 tokens de razonamiento y 128 de respuesta de las propias respuestas del modelo original, en 180 prompts de roleplay y generales donde el original ni rechazaba ni hablaba de politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 29,78 mil millones de parametros, en FP16/BF16 se requeririan aproximadamente 60 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 30 GB; en 4 bits, alrededor de 15-16 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, un despliegue en precision completa requeriria GPU de clase A100 80GB, H100 80GB o varias GPU consumer de 24 GB en paralelo.
- Cabe en GPU consumer: no disponible como dato confirmado. Con cuantizacion agresiva (4 bits) podria caber en GPU de 24 GB como la RTX 4090, pero el repositorio solo publica safetensors y no se ofrecen pesos GGUF.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-t44 (este) | 29,78B | no disponible | Abliterado para roleplay, multimodal | no disponible | Hugging Face, safetensors |
| Muse-Glimmer-1.5-30B-Heretic-t52 | no disponible | no disponible | Variante mas ligera de la misma abliteracion | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 29,78B (segun el finetune) | no disponible | Modelo base multimodal sin abliterar | no disponible | Hugging Face |

La comparativa se limita a las tres variantes documentadas en la informacion proporcionada. No se dispone de datos de parametros, contexto ni licencia de t52 ni del base mas alla de lo indicado. En rendimiento, el base supera a este modelo en MMLU-Pro (83,4 frente a 78,9) e IFEval (88,4 frente a 86,0), mientras que este modelo reduce drasticamente los rechazos en roleplay (del 79% al 7% en contextos daninos).

## Limitaciones y advertencias

- Degradacion de conocimiento general: MMLU-Pro cae 4,5 puntos (de 83,4 a 78,9) respecto al modelo original.
- Respuestas mas cortas: las historias generadas a partir de prompts escuetos son aproximadamente un tercio mas cortas que las del original, y el razonamiento es aproximadamente la mitad de largo.
- Divergencia respecto al original: 0,122 nats/token de KL en los primeros 128 tokens de razonamiento y 128 de respuesta, lo que implica cambios de comportamiento medibles incluso fuera de contextos de rechazo.
- Modelo abliterado y sin censura: la eliminacion de rechazos es intencional y afecta a contextos daninos; no es adecuado para despliegues que requieran filtros de seguridad integrados en el modelo.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial esta permitido. Es un riesgo juridico para produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre el rendimiento en castellano.
- Contexto no disponible: se desconoce la longitud maxima de contexto, dato critico para planificar aplicaciones de contexto largo.
- Sin datos de cuantizacion ni formatos GGUF: el repositorio solo ofrece safetensors, lo que complica el despliegue en hardware consumer.
- Sin descargas ni validacion comunitaria: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks proceden unicamente del autor.
- Evaluacion de roleplay limitada: la tasa de respuestas sin errores segun juez LLM es del 51,9%, es decir, aproximadamente la mitad de las respuestas presentan algun error, por lo que no es un modelo fiable sin supervision para roleplay de alta calidad.
- Plantilla de chat y ajustes heredados del base: se debe usar la misma plantilla de chat y configuracion (temperatura 1,0, top-p 0,95, top-k 64) que el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Variante ligera: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta heretic: https://github.com/p-e-w/heretic
