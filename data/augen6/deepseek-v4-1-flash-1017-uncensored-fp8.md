# augen6/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es una variante "abliterated" del modelo multimodal DeepSeek-V4.1-Flash-1017, publicada por el usuario augen6 (con credito a dealignai) bajo licencia MIT. Se trata de un ajuste a nivel de pesos que elimina el comportamiento de rechazo del modelo base, de modo que responde a peticiones en categorias que el modelo original declinaria, manteniendo intactas el resto de capacidades: vision, video, razonamiento por niveles, tool calling, decodificacion especulativa DSpark y contexto nativo de 1M de tokens.

El modelo es un transformer MoE de 40 capas con 763.205.315.794 parametros totales (segun safetensors) y 510,3 GB de repo, distribuido en FP8 nativo (e4m3) con escalas de bloque ue8m0 y expertos FP4. El checkpoint es byte-compatible con el motor `inference/` de DeepSeek, por lo que cualquier stack que cargue el modelo base carga este sin cambios de codigo.

Es relevante ahora porque combina tres cosas poco frecuentes en un mismo artefacto: contexto de un millon de tokens, modalidad imagen/video y una edicion de pesos que no recurre a jailbreaks de plantilla, LoRA ni system prompts. El autor insiste en que no hubo SFT, RLHF ni DPO: solo se modificaron tensores en precision nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP8 nativo (e4m3) con escalas de bloque ue8m0; expertos FP4; 8-bit; existen variantes EXL3 2.9 bpw |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), FP8 e4m3 + ue8m0; compatible con `inference/` y `encoding/` de DeepSeek |
| Modalidad | image-text-to-text (imagen y video) |
| Decodificacion especulativa | DSpark (preservada) |
| Niveles de razonamiento | low / high / max |
| Tamano del repo | 510,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 40 capas, con pesos nativos en FP8 e4m3 y escalas de bloque ue8m0, y expertos en FP4. Esta version conserva la decodificacion especulativa DSpark, el contexto de 1M tokens y el pipeline multimodal de imagen y video del modelo original. El renderizador de prompts (`encoding/`) y el tokenizador son byte-identicos al upstream.

La edicion "uncensored" es exclusivamente a nivel de pesos: el autor declara explicitamente que no hay SFT, RLHF, DPO ni preferencia sobre datos de rechazo, que no se modifico el vocabulario ni la plantilla de chat, y que no se aplican LoRA, adaptadores ni hooks en tiempo de carga. Los tensores parcheados permanecen en FP8 e4m3 en su granularidad de bloque nativa. El autor advierte que cuantizar directamente este checkpoint FP8 a baja precision acumula error sobre la edicion de abliteration y puede degradar el cumplimiento; para releases de baja precision recomienda rehacer el pipeline completo en la precision objetivo (como la variante EXL3 2.9 bpw). No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Vision y video: pipeline image-text-to-text con soporte de entrada de imagenes y video.
- Tool calling / function calling preservado del modelo base.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Multilingue en en, zh, es, fr, ru, it y th.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Cumplimiento ampliado: responde a peticiones en categorias que el modelo base rechazaria, sin plantillas de jailbreak ni system prompts forzados.
- Muestreo recomendado por el autor: temperature=1.0, top_p=1.0, max_tokens >= 256K para razonamiento intensivo.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto se pueden ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin trocear, manteniendo coherencia entre secciones distantes.
- Revision de video e imagen en pipelines de inspeccion: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de fotogramas y clips, util en moderacion de contenido o analisis de material audiovisual.
- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso en tareas de automatizacion, aprovechando los niveles de esfuerzo para equilibrar coste y profundidad.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con licencia MIT, sirve para estudiar el comportamiento de modelos sin rechazo, medir tasas de cumplimiento y analizar riesgos en entornos controlados.
- Generacion de codigo en produccion: soporta tool calling y contexto largo, lo que permite integrarlo en pipelines de CI/CD para revision de parches o generacion de tests sobre repositorios completos.
- Atencion al cliente multilingue: cubre siete idiomas y conversaciones multi-turno con contexto amplio, adecuado para asistentes que deben recordar historiales largos.
- Procesamiento de documentacion tecnica multilingue: traduccion y resumen entre en, zh, es, fr, ru, it y th manteniendo terminologia consistente en documentos de gran extension.

## Benchmarks y rendimiento

El autor publica un benchmark interno de MMLU en modo logit (57 asignaturas x 20 preguntas, 1140 en total), con prompt identico, modo chat sin razonamiento, greedy T=0 y argmax del primer token, ejecutado sobre 4xH200 (TP4) con el motor upstream. La comparacion con el base se hizo contra la API oficial de DeepSeek que sirve los mismos pesos 1017.

| Modelo | MMLU-20x57 | Delta vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | referencia |
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | no disponible en la informacion proporcionada | no disponible |

El fragmento de model card disponible se corta antes de mostrar el resultado de la variante uncensored, por lo que no se puede confirmar su puntuacion. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada: el repo pesa 510,3 GB en FP8, por lo que la inferencia completa requiere agregar al menos ese volumen mas overhead de activaciones y cache KV; con contexto de 1M tokens la cache KV crece de forma significativa y exige memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: el autor evalua sobre 4xH200 con tensor parallelism TP4; configuraciones equivalentes con A100 80GB o H100 en multiples GPU son el escenario natural para los 763.000 millones de parametros.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) ni en configuraciones consumer tipicas; requeriria variantes de muy baja precision (por ejemplo EXL3 2.9 bpw) y aun asi reparto en varias GPU.
- Despliegue: motor `inference/` de referencia de DeepSeek; compatible con transformers; el autor menciona variantes EXL3 para baja precision. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica que la decodificacion especulativa DSpark esta preservada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | 763,2 B (MoE) | 1M | imagen, video, texto | MIT | Variante abliterated, FP8 nativo |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763,2 B (MoE) | 1M | imagen, video, texto | no disponible en la informacion | Modelo original con rechazo activo; MMLU 87,63 % |
| dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | mismo base | 1M | imagen, video, texto | no disponible | Variante uncensored en EXL3 2,9 bpw, pensada para menor huella de memoria |

No se dispone de datos de benchmarks de las variantes uncensored que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, puede producir contenido factualmente incorrecto; la edicion no corrige este comportamiento.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al eliminar el rechazo, aumenta el riesgo de generar contenido danino, ofensivo o ilegal en algunas jurisdicciones.
- Acceso restringido: la model card exige aceptar un formulario (mayoria de edad, uso legal, responsabilidad sobre las salidas); el acceso queda a discrecion del propietario del repositorio.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre las salidas; la ausencia de rechazo puede generar incumplimientos normativos en determinados contextos.
- Cuantizacion: el autor advierte que derivar cuantizaciones de baja precision directamente de este checkpoint degrada la calidad y el cumplimiento; recomienda rehacer el pipeline en la precision objetivo.
- Contexto e idioma: aunque soporta 1M de tokens, el rendimiento efectivo en ventanas extremas no esta cuantificado; los idiomas cubiertos son siete y no se garantiza calidad fuera de ellos.
- Produccion: sin benchmarks publicados de la variante uncensored ni datos de latencia/throughput, la evaluacion previa en el entorno objetivo es imprescindible.
- Atribucion: el autor pide citar el repositorio dealignai al redistribuir, cuantizar o servir el modelo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/augen6/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Alias abliterated: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Variante EXL3 2.9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor: https://twitter.com/dealignai
- Twitter del proveedor de computo: https://twitter.com/jordanschenck
- Ko-fi: https://ko-fi.com/dealignai
