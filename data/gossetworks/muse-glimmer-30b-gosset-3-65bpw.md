# GossetWorks/Muse-Glimmer-30B-Gosset-3.65BPW

## Resumen

Muse-Glimmer-30B-Gosset-3.65BPW es una cuantizacion de 3,65 bits por peso del modelo multimodal Muse-Glimmer-30B, publicada por GossetWorks bajo su licencia de evaluacion propia. El modelo base, desarrollado por meta-models, es un vision-language de tipo image-text-to-text disenado para conversacion multi-turno con entrada de imagen y texto. Esta version concreta reduce el peso en disco a 13,7 GB y esta optimizada para ejecutarse en GPUs con 16 GB de VRAM, en particular arquitecturas Blackwell (SM120).

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de gran tamano en hardware de consumo de gama alta, un escenario historicamente reservado a GPUs de datacenter. La cuantizacion a 3,65 BPW es agresiva y busca el equilibrio entre fidelidad y huella de memoria, con el coste de una posible degradacion en tareas de percepcion fina o razonamiento complejo.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La informacion publica disponible es limitada y no incluye detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; familia muse_glimmer) |
| Parametros totales | 5.101.564.816 (segun safetensors); la nomenclatura del modelo indica 30B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,65 BPW (bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | gosset-evaluation-license (licencia de evaluacion; acceso gated) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Hardware objetivo | GPU con 16 GB de VRAM, arquitectura Blackwell (SM120) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Muse-Glimmer-30B: no se especifica si emplea un transformer denso, una mezcla de expertos (MoE) o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o mecanismo de atencion. La unica informacion estructural disponible es su naturaleza multimodal image-text-to-text y su etiquetado como modelo conversacional.

Respecto al entrenamiento, no se han publicado datos sobre el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de alineacion. La cuantizacion de GossetWorks a 3,65 BPW es una transformacion post-entrenamiento que no modifica la arquitectura, pero si introduce error de redondeo en los pesos; el autor no documenta en la informacion disponible la metodologia exacta de cuantizacion (GPTQ, AWQ, bitsandbytes u otra) ni las metricas de degradacion respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos con soporte visual.
- No hay informacion publicada sobre soporte de tool calling o function calling.
- No hay informacion publicada sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion publicada sobre cobertura multilingue.
- No hay informacion publicada sobre modo thinking, audio u otras modalidades adicionales.

## Casos de uso

- Asistente visual en local: desplegar el modelo en una GPU de 16 GB para responder preguntas sobre capturas de pantalla, fotografias o documentos escaneados sin enviar datos a la nube, aprovechando su naturaleza image-text-to-text.
- Prototipado de aplicaciones de accesibilidad: generar descripciones de imagenes para usuarios con discapacidad visual en entornos controlados, con la ventaja de que el modelo cabe en hardware de consumo.
- Analisis de documentacion tecnica con soporte visual: extraer informacion de diagramas, graficos o esquemas combinados con texto explicativo en conversaciones multi-turno.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad de 3,65 BPW frente al modelo base de 30B en tareas de percepcion visual y generacion de texto.
- Investigacion en eficiencia de inferencia: estudiar el comportamiento de modelos multimodales de gran tamano bajo cuantizacion agresiva en arquitecturas Blackwell (SM120).
- Demos y entornos de evaluacion: al estar bajo licencia de evaluacion y acceso gated, el uso natural es la validacion tecnica y la experimentacion interna antes de decidir si se adopta el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB (objetivo declarado por el autor); el peso en disco es de 13,7 GB, por lo que el margen para cache KV y overhead del runtime es ajustado.
- GPU recomendadas: arquitecturas Blackwell (SM120) con 16 GB de VRAM, segun la etiqueta del repositorio.
- Cabe en GPU de consumo: si, en modelos Blackwell de 16 GB; no se confirma compatibilidad con generaciones anteriores (Ada, Ampere) en la informacion disponible.
- Opciones de despliegue: no disponible; el formato es safetensors, por lo que se requeriria un runtime compatible (vLLM, TGI u otro), sin confirmacion de soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3,65 BPW: es previsible cierta degradacion en tareas de percepcion visual fina y razonamiento, aunque no se han publicado metricas que la cuantifiquen.
- Discrepancia de parametros: la nomenclatura indica 30B pero los safetensors declaran 5.101.564.816 parametros; conviene verificar el contenido real del repositorio antes de asumir capacidades.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la automatizacion de descargas y el uso en pipelines.
- Licencia de evaluacion (gosset-evaluation-license): no se detallan los terminos exactos; es imprescindible revisarlos antes de cualquier uso comercial o en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay documentacion sobre mitigaciones.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Sin datos de benchmarks ni de entrenamiento: dificil justificar su adopcion en produccion sin una evaluacion propia.
- Hardware objetivo muy especifico (Blackwell SM120): puede no funcionar en GPUs anteriores sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GossetWorks/Muse-Glimmer-30B-Gosset-3.65BPW
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (referencia indicada en los metadatos; no verificada en la busqueda)
