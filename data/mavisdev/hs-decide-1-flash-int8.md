# MavisDev/hs-decide-1-flash-int8

## Resumen

hs-decide-1-flash-int8 es una versión cuantizada a INT8 dinámico del modelo de decisión hindsight-ai/hs-decide-1-flash, publicada por el usuario MavisDev. No se trata de un modelo de lenguaje generativo convencional, sino de un modelo especializado en tareas de decisión y evaluación de memoria (judge de memorias) orientado a inferencia exclusiva en CPU. La cuantización se aplica sobre las capas lineales del modelo original en FP32, reduciendo el peso de aproximadamente 2,87 GB a unos 971,90 MB, lo que supone una reducción del 66,1 por ciento.

El modelo está pensado para entornos con recursos limitados donde no hay GPU disponible. Según la model card, mantiene el 100 por cien de la precisión de decisión del modelo base tras la cuantización, con una mejora de velocidad de aproximadamente 2,4 veces en configuraciones restringidas a dos hilos de CPU. Esto lo hace relevante para pipelines de evaluación de memorias y sistemas de decisión que necesitan ejecutarse en hardware modesto.

La información pública disponible es escasa: el repositorio no incluye pipeline declarado, licencia explícita ni datos sobre arquitectura interna, número de parámetros o longitud de contexto. Todo lo que se detalla a continuación proviene de la model card del autor y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión derivado de un modelo tipo transformer, estructura no especificada) |
| Parametros totales | no disponible (peso FP32 original de ~2,87 GB; INT8 de ~971,90 MB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámico (PyTorch Dynamic Quantization sobre capas Linear) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`quantized_model.pt`); el modelo base se carga vía `transformers` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original hs-decide-1-flash. Se sabe que el modelo base se carga mediante `AutoModelForCausalLM` de la librería `transformers`, lo que sugiere una arquitectura de tipo transformer causal, pero no se especifican número de capas, dimensión oculta, cabezas de atención ni número de parámetros. El proceso de cuantización aplicado es Dynamic Quantization de PyTorch: las capas `torch.nn.Linear` se convierten a INT8 en tiempo de ejecución, mientras que el resto de operaciones permanecen en mayor precisión.

No hay información sobre el dataset de entrenamiento, número de tokens procesados, composición de datos ni si se aplicaron técnicas de RLHF o DPO. La model card menciona evaluaciones de calidad sobre conjuntos como LoCoMo, LongMemEval, Wikipedia revisions y Dialogue NLI, lo que indica que el modelo está orientado a tareas de evaluación de memorias y decisiones sobre textos largos o conversacionales, pero no se aportan detalles sobre el procedimiento de entrenamiento.

## Capacidades

- Toma de decisiones y evaluación (judge) sobre memorias: el modelo está diseñado para puntuar o decidir sobre conjuntos de memorias, como indica el benchmark de "judge 50 memories".
- Procesamiento de textos en inglés exclusivamente.
- Inferencia optimizada para CPU: funciona sin GPU gracias a la cuantización INT8 dinámica.
- Evaluación de calidad en tareas de memoria a largo plazo (referencias a LoCoMo y LongMemEval en la model card).
- No se documentan capacidades de generación de texto abierta, código, matemáticas, visión, tool calling ni razonamiento multi-paso.
- No se documenta soporte de agentes ni modos de pensamiento (thinking mode).

## Casos de uso

- Evaluación de sistemas de memoria a largo plazo: el modelo puede actuar como juez para puntuar la calidad de memorias recuperadas en pipelines de RAG o agentes conversacionales, ejecutándose en CPU sin necesidad de GPU.
- Filtrado de memorias en asistentes conversacionales: dado un conjunto de recuerdos candidatos, el modelo decide cuáles son relevantes o correctos, con un coste de 22,31 segundos para 50 memorias en dos hilos de CPU.
- Despliegue en entornos edge o servidores sin GPU: al ocupar menos de 1 GB en INT8, cabe en máquinas modestas y permite integrar el juicio de decisiones en servicios ligeros.
- Validación automática en pipelines de CI/CD: se puede usar como paso de control de calidad sobre datos de memoria o diálogo antes de desplegar cambios en un sistema de agentes.
- Investigación en evaluación de memorias: útil para reproducir experimentos sobre LoCoMo o LongMemEval en hardware de bajo coste.
- Prototipado rápido de sistemas de decisión: la reducción de tamaño y la aceleración de 2,4 veces facilitan iterar sobre conjuntos de memorias en portátiles o contenedores con CPU limitada.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son benchmarks de CPU con dos hilos (`torch.set_num_threads(2)`):

| Metrica | Base FP32 | Cuantizado INT8 | Mejora |
|---|---|---|---|
| Una decisión (ms) | 1067,16 ms | 446,28 ms | ~2,4x más rápido |
| Throughput | 0,94 ops/sec | 2,24 ops/sec | ~2,4x mayor |
| Juzgar 50 memorias | 53,36 s | 22,31 s | 31 s ahorrados |
| Decision Index | 100,0 | 100,0 | 100% de precisión retenida |

La model card afirma que todas las evaluaciones de calidad (LoCoMo, LongMemEval, Wikipedia revisions, Dialogue NLI) retuvieron el 100 por cien del rendimiento de decisión tras la cuantización, pero no se publican los valores absolutos de esas evaluaciones ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo está optimizado para CPU. El peso INT8 ocupa aproximadamente 971,90 MB en disco y en memoria.
- RAM estimada: al menos 2 GB libres para cargar el modelo y el tokenizador con margen.
- GPU: no necesaria; no se documenta soporte GPU para esta versión cuantizada.
- CPU: cualquier CPU moderna x86-64 con soporte de instrucciones vectoriales; el benchmark se realizó con dos hilos.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y contenedores con CPU limitada.
- Despliegue: PyTorch nativo (carga manual del `state_dict` cuantizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~446 ms por decisión y ~22,31 s para 50 memorias en dos hilos de CPU, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión o jueces de memoria) en la información proporcionada. La única comparación posible es con el modelo base original:

| Modelo | Tamano | Precision | Velocidad (2 hilos) | Licencia |
|---|---|---|---|---|
| hindsight-ai/hs-decide-1-flash (FP32) | ~2,87 GB | FP32 | 1067,16 ms/decisión | no disponible |
| MavisDev/hs-decide-1-flash-int8 | ~971,90 MB | INT8 dinámico | 446,28 ms/decisión | no disponible |

No se conocen alternativas públicas equivalentes con datos verificables.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se especifica la licencia, por lo que el uso comercial es incierto y requiere contactar con el autor o consultar el modelo base.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión, los errores se manifestarían como juicios incorrectos sobre memorias.
- El procedimiento de carga requiere descargar el modelo base desde `hindsight-ai/hs-decide-1-flash` y aplicar la cuantización manualmente, lo que añade complejidad y dependencia de la disponibilidad del modelo original.
- No hay información sobre longitud de contexto máxima, lo que limita la planificación de cargas con memorias largas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se documenta soporte para frameworks de despliegue estándar (vLLM, TGI, llama.cpp), lo que dificulta la integración en producción.
- La afirmación de "100% de precisión retenida" proviene únicamente del autor y no se acompaña de los valores absolutos de las evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MavisDev/hs-decide-1-flash-int8
- Modelo base original: https://huggingface.co/hindsight-ai/hs-decide-1-flash
- Pesos cuantizados: https://huggingface.co/MavisDev/hs-decide-1-flash-int8/resolve/main/quantized_model.pt
