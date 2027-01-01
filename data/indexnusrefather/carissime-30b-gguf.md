# Indexnusrefather/Carissime-30B-GGUF

## Resumen

Carissime-30B-GGUF es una version cuantizada en formato GGUF de un ajuste fino (finetune) sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, orientado a generacion de texto conversacional y creativo, con enfasis en roleplay (RP) y razonamiento en cadena. El modelo lo publica el usuario Indexnusrefather y declara un pipeline image-text-to-text, lo que lo situa dentro de la familia multimodal muse_glimmer, aunque el ajuste fino y el dataset asociado (Indexnusrefather/DSV-4.1-1017-RP-COT) se centran en conversacion y roleplay en ingles.

El ajuste se ha realizado, segun la model card, sobre 170 millones de tokens de datos de alta calidad, e incorpora capacidades de razonamiento configurable (reasoning_effort con niveles low, medium, high y xhigh), soporte de tool calling mediante un formato propio de invocacion de funciones y compatibilidad con plantillas de chat personalizadas para distintos frontends. Los metadatos del Hub indican 27.854.794.240 parametros de pesos completos, lo que confirma un modelo denso de aproximadamente 30B (el nombre comercial) distribuido en cuantizaciones GGUF individuales dentro de un repositorio de 102,2 GB.

Es relevante ahora porque aparece como un ejemplo reciente (creado el 31 de diciembre de 2026) de modelo sin censura orientado a roleplay y creatividad, publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue local mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI. No obstante, su ecosistema (descargas, adopcion) es todavia muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia muse_glimmer, multimodal image-text-to-text; se infiere transformer denso, sin confirmar en la informacion) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye cuantizaciones; la lista exacta de niveles no disponible). Se menciona el uso de imatrix en los tags |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio etiquetado como gguf; libreria transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Uncensored. Por los tags y el pipeline declarado (muse_glimmer, image-text-to-text) se trata de un modelo multimodal de la familia Muse Glimmer, con procesamiento de imagenes y video mediante marcadores especiales (patch, video) que la plantilla de chat reescribe posicionalmente. El numero de parametros completos (27.854.794.240) corresponde a un modelo denso de aproximadamente 30B, y no se indica que emplee mezcla de expertos.

El ajuste fino se ha realizado sobre 170 millones de tokens de datos de alta calidad, segun la model card, con el dataset Indexnusrefather/DSV-4.1-1017-RP-COT y orientado a roleplay y cadenas de razonamiento. La plantilla de chat incorpora un parametro reasoning_effort con cuatro niveles (low: 8, medium: 32, high: 256, xhigh: 512), lo que sugiere un entrenamiento especifico para emitir bloques de razonamiento interno delimitados por etiquetas think. Tambien incluye soporte de tool calling con un formato de invocacion propio (atem:function_calls / atem:invoke), carga diferida de esquemas de herramientas mediante tool_search y neutralizacion de secuencias de control en el texto del usuario. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional y creativo en ingles, especializada en roleplay (RP) y narrativa.
- Modo de razonamiento configurable con cuatro niveles de esfuerzo (low, medium, high, xhigh) delimitado por etiquetas think.
- Soporte de tool calling / function calling con un formato estructurado propio y carga diferida de herramientas (tool_search).
- Entrada multimodal: procesamiento de imagenes y video segun el pipeline image-text-to-text y los marcadores de la plantilla de chat.
- Compatibilidad con frontends y plantillas de chat personalizadas, con parametros como cutoff_date, current_date y deferred_render_mode.
- Capacidad multilingue: limitada al ingles segun los metadatos del modelo.
- Endpoints compatibles (etiqueta endpoints_compatible) y soporte en text-generation-inference.

## Casos de uso

- Roleplay y personajes de ficcion interactiva: el modelo esta ajustado especificamente en 170 millones de tokens de datos de RP, por lo que puede mantener conversaciones en personaje con coherencia narrativa y coherencia de estilo en chats multi-turno.
- Frontends de chat y aplicaciones de storytelling: las plantillas personalizadas y los niveles de reasoning_effort permiten adaptar la profundidad de razonamiento (de 8 a 512 pasos internos) segun el presupuesto de latencia del frontend.
- Asistentes creativos con moderacion laxa: el modelo base esta etiquetado como Uncensored, lo que lo hace apto para proyectos de escritura creativa sin filtros restrictivos, siempre que el operador asuma la responsabilidad de moderacion.
- Agentes conversacionales con herramientas: el soporte de atem:function_calls y de carga diferida de esquemas via tool_search permite integrar llamadas a funciones en flujos conversacionales gestionados por el desarrollador.
- Despliegue local en equipos de desarrolladores: al estar distribuido en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin acceso a la nube para pruebas de RP y experimentacion.
- Investigacion sobre razonamiento en modelos sin censura: el modo de razonamiento configurable y su dataset RP-COT permiten estudiar la calidad de cadenas de razonamiento en tareas creativas y de conversacion.
- Evaluacion de plantillas de chat y formatos multimodales: la plantilla incluye manejo explicito de marcadores de imagen y video, util para validar pipelines de procesamiento multimodal con modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia basada en los 27.854.794.240 parametros, en FP16/BF16 rondaria 56 GB; en cuantizacion de 8 bits unos 28 GB; en 4 bits (Q4_K_M) aproximadamente 15-17 GB. Los archivos GGUF individuales no se enumeran.
- GPU recomendadas: no especificadas por el autor. Por tamano, un modelo de ~30B denso en 4-8 bits encajaria tipicamente en A100 80GB, H100 80GB, L40S 48GB, RTX 6000 Ada 48GB, y en cuantizacion 4 bits en RTX 4090 24GB o RTX 5090 32GB (estimacion, no confirmada).
- GPU de consumo: probablemente cabe en consumer GPU en cuantizaciones de 4 bits, aunque no hay datos oficiales; el repo ocupa 102,2 GB en total por incluir varias cuantizaciones.
- Opciones de despliegue: llama.cpp, Ollama y servidores GGUF compatibles con la API de OpenAI (endpoints_compatible); tambien text-generation-inference y transformers para las variantes integras en BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Carissime-30B-GGUF | 27,85B (metadatos) | No disponible | Apache 2.0 | Finetune RP sobre Muse-Glimmer-1.5-30B-Uncensored, GGUF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | No disponible | Modelo base declarado; misma familia |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

No hay informacion en los datos proporcionados sobre benchmarks ni sobre modelos directamente comparables con metricas objetivas.

## Limitaciones y advertencias

- Sesgos: al ser un modelo "uncensored" ajustado en datos de roleplay, puede reproducir estereotipos y contenido sensible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas factuales fuera de RP el riesgo es desconocido.
- Idiomas: solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el operador es responsable del contenido generado y del cumplimiento normativo.
- Produccion: descargas muy bajas (0) y fecha de creacion reciente (31 de diciembre de 2026), por lo que el soporte de la comunidad y la validacion externa son minimos; el repositorio de 102,2 GB incluye varias cuantizaciones y no especifica cuales.
- Multimodalidad: aunque el pipeline es image-text-to-text, no se documentan evaluaciones de imagen o video; la plantilla menciona la neutralizacion de marcadores de imagen y video, pero no hay datos de calidad.
- Uso de la plantilla: algunos frontends requieren copiar la plantilla de chat indicada por el autor para evitar problemas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-30B-GGUF
- Modelo base: OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (referido en los metadatos; URL directa no disponible en la informacion proporcionada)
- Dataset de entrenamiento: Indexnusrefather/DSV-4.1-1017-RP-COT (referido en los metadatos; URL directa no disponible en la informacion proporcionada)
