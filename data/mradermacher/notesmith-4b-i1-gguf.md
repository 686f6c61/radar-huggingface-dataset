# mradermacher/Notesmith-4B-i1-GGUF

## Resumen
Notesmith-4B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Notesmith-4B, publicadas por mradermacher a partir del modelo base JayKayDude/Notesmith-4B. El modelo esta orientado a la generacion y resumen de notas, actas de reunion y transcripciones, con un enfoque explicito en ejecucion local (on-device). Se distribuye bajo licencia Apache 2.0 y declara soporte para ingles y espanol.

El modelo base cuenta con aproximadamente 4,2 mil millones de parametros (4.205.751.296 segun los metadatos del Hub) y la etiqueta qwen3_5 sugiere una arquitectura derivada de la familia Qwen3.5. Esta version concreta ofrece cuantizaciones estaticas (Q2_K, Q4_K_M, etc.) y cuantizaciones con matriz de importancia (imatrix, prefijo i1-) en rangos que van desde 1,6 GB hasta 3,6 GB por archivo, lo que permite desplegarlo en hardware de consumo.

La relevancia actual reside en que permite ejecutar un modelo especializado en resumen de reuniones y transcripciones completamente en local, sin depender de APIs externas, con una huella de memoria pequena y una licencia permisiva para uso comercial. El repositorio tiene 1.910 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun etiqueta qwen3_5) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con prefijo i1- y fichero imatrix) |
| Idiomas soportados | ingles y espanol (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base en la informacion proporcionada: no constan el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta qwen3_5 indica que la arquitectura deriva de la familia Qwen3.5, un transformer decoder-only, pero no se detallan innovaciones tecnicas especificas del modelo base.

La aportacion de esta version es exclusivamente la cuantizacion. mradermacher ha generado cuantizaciones GGUF tanto estaticas como con matriz de importancia (imatrix), estas ultimas orientadas a reducir el error de perplexidad en niveles de cuantizacion bajos. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que terceros puedan crear sus propias cuantizaciones. La cuantizacion i1 con imatrix permite, segun la model card, obtener resultados cercanos a la cuantizacion estatica equivalente usando tecnicas de importancia ponderada.

## Capacidades
- Generacion de texto y resumen generativo (pipeline declarado: summarization).
- Resumen de actas de reunion, notas y transcripciones (tags: notes, summarization, meeting-notes, transcripts).
- Conversacion (tag: conversational).
- Ejecucion en local (on-device), gracias a la compresion GGUF.
- Multilingue parcial: ingles y espanol.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso
- Resumen automatico de actas de reunion: el modelo esta especializado en notas de reunion y transcripciones; se alimenta la transcripcion y devuelve un resumen estructurado con acuerdos y acciones, ejecutandose en local en un portatil con 8 GB de RAM.
- Archivado local de transcripciones sensibles: al correr on-device, el contenido de reuniones confidenciales no sale del equipo, lo que facilita cumplimiento con politicas de privacidad.
- Integracion en herramientas de productividad tipo Obsidian o Notion: un plugin local invocaria el modelo GGUF para convertir notas en bruto en resumenes limpios sin coste por token.
- Post-procesado de transcripciones de videollamadas: tras pasar audio por un ASR local, Notesmith resumiria y extraeria puntos clave, recombinando en un pipeline completamente offline en ingles y espanol.
- Generacion de minutas para educacion y formacion: resumir clases grabadas o apuntes largos en puntos clave y lista de tareas, con desplegable en CPU.
- Creacion de asistentes de notas personales en portatiles modestos: con cuantizaciones Q4_K_M de ~2,8 GB cabe en GPU consumer e incluso en CPU con RAM suficiente, sirviendo de base para un asistente de notas sin conexion.
- Pipelines de documentacion tecnica: resumen de reuniones de equipo de desarrollo y extraccion de decisiones tecnicas para alimentar changelogs internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia, solo pesos): ~1,6 GB en IQ1_M / IQ1_S; ~2,1-2,3 GB en IQ3; ~2,7-2,8 GB en Q4_K_S / Q4_K_M; ~3,2 GB en Q5_K_M; ~3,6 GB en Q6_K. Anadir aproximadamente 0,5-1 GB para contexto y capas KV segun longitud.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) para cuantizaciones Q4; modelos de datacenter como A100/H100 no son necesarios dado el tamano.
- Cabe en consumer GPU de gama baja y media con cuantizaciones Q4_K_M o inferiores; en RTX 3060/4060 8 GB y superiores se puede usar Q6_K sin problemas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; tambien compatible con endpoints HTTP de servidores locales (tag endpoints_compatible). No se indica soporte directo para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible (no se han publicado datos).

## Comparativa con modelos similares
No se dispone de alternativas concretas con datos verificables en la informacion proporcionada. Como referencia generica, otras familias de transformers ~4B (Llama 3.2 3B, Qwen3 4B) permiten la misma inferencia en hardware equivalente, pero no se aportan metricas para comparar de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Notesmith-4B-i1-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Se trata de una cuantizacion, no del modelo original: las versiones de baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan perceptiblemente la salida, como advierte la propia model card.
- Riesgo de alucinacion en resumenes: al ser un modelo de resumen, puede introducir contenido no presente en la transcripcion original; conviene verificar actas y decisiones criticas.
- idiomas soportados limitados a ingles y espanol segun la model card; no consta cobertura de otros idiomas.
- Longitud de contexto no documentada: no es seguro asumir ventanas muy largas para transcripciones extensas sin pruebas empiricas.
- El modelo no declara capacidades de agentes, tool calling ni vision; no conviene usarlo para esos fines.
- Licencia Apache 2.0 permisiva, pero al ser una cuantizacion derivada hereda las condiciones del modelo base; conviene revisar la model card original de JayKayDude/Notesmith-4B.
- Compatibilidad asegurada con llama.cpp y compatibles; no consta soporte directo en vLLM/TGI para GGUF.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Notesmith-4B-i1-GGUF
- Modelo base: https://huggingface.co/JayKayDude/Notesmith-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Notesmith-4B-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Notesmith-4B-i1-GGUF
- Guia de uso GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
