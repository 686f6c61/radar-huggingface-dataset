# mradermacher/Boole-4B-GGUF

## Resumen

Boole-4B-GGUF es la version cuantizada en formato GGUF de Boole-4B, un modelo de 4.205.751.296 parametros (~4,2 B) desarrollado originalmente por wshobson y convertido a GGUF por mradermacher. El modelo esta orientado a tareas de clasificacion y toma de decisiones tipadas ("typed-decisions"), con pipeline declarado de zero-shot-classification y etiquetas que lo vinculan a la familia Qwen.

El modelo base usa una arquitectura derivada de Qwen (transformer decoder-only, segun las etiquetas del repo) y esta especializado en producir decisiones estructuradas y clasificaciones, no en generacion de texto abierta. Su relevancia practica radica en que ofrece una alternativa compacta (~4 B parametros) y con licencia Apache 2.0 para tareas de enrutamiento, clasificacion zero-shot y sistemas de decision automatizados que pueden desplegarse en hardware modesto gracias a las cuantizaciones GGUF.

Este repositorio concreto contiene unicamente los pesos cuantizados en GGUF (desde Q2_K hasta f16), pensados para su uso con llama.cpp y derivados como Ollama o LM Studio. El repo ocupa 39,2 GB en total por incluir todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen, segun etiquetas) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a una base Qwen (transformer decoder-only) con 4.205.751.296 parametros. El pipeline declarado es zero-shot-classification y las etiquetas incluyen "decision", "typed-decisions", "classification" y "conversational", lo que sugiere un ajuste especifico para producir salidas de decision estructuradas y tipadas en lugar de texto libre.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El proceso de cuantizacion documentado por mradermacher indica quantize_version 2, output_tensor_quantised 1 y convert_type hf, con cuantizaciones estaticas (no se ofrecen weighted/imatrix quants en el momento de la publicacion).

## Capacidades

- Clasificacion zero-shot: el pipeline declarado es zero-shot-classification, orientado a asignar categorias sin entrenamiento especifico por tarea.
- Toma de decisiones tipadas ("typed-decisions"): produccion de decisiones estructuradas con tipos definidos.
- Clasificacion general: etiqueta explicita "classification".
- Modo conversacional: etiqueta "conversational", aunque el foco principal es la clasificacion.
- Generacion de texto: capacidad base heredada de la arquitectura Qwen, aunque no es el objetivo principal del ajuste.
- Soporte multilingue: limitado a ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de consultas en sistemas RAG: el modelo puede clasificar la intencion de una consulta de usuario y dirigirla al indice o herramienta adecuada, aprovechando su naturaleza de clasificador zero-shot y su tamano compacto para baja latencia.
- Moderacion de contenido: clasificacion de texto en categorias de riesgo o politicas, con la ventaja de que un modelo de ~4 B cuantizado a Q4_K_M (2,8 GB) puede ejecutarse en CPU o GPU consumer.
- Clasificacion de tickets de soporte: asignacion automatica de incidencias a departamentos o prioridades mediante decisiones tipadas, integrándose en pipelines de backend sin necesidad de GPU dedicada.
- Etiquetado de datos a escala: procesamiento por lotes de grandes volumenes de texto para pre-clasificacion antes de revision humana, usando la variante Q8_0 (4,6 GB) para maxima calidad o Q4_K_M para throughput.
- Filtrado de pipeline de datos: descarte o marcado de documentos irrelevantes en un pipeline de ingesta antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Sistemas de decision en edge: despliegue en dispositivos con recursos limitados (por ejemplo, portatiles o servidores sin GPU) usando la variante Q2_K (2,1 GB) o Q3_K_S (2,2 GB), donde un modelo de 4 B es viable en memoria RAM.
- Clasificacion de sentimiento o tematica en analitica: analisis de resenas o feedback con categorias definidas en tiempo de inferencia (zero-shot), sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,1 GB (Q2_K) y ~8,5 GB (f16) solo para pesos; anadir overhead de contexto KV (no disponible el tamano de contexto para calcularlo con precision).
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM para cuantizaciones Q4 (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB); >=8 GB (RTX 3060, RTX 4060) para Q6_K/Q8_0; A100/H100 no son necesarias y estarian sobredimensionadas para un modelo de 4 B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas usando Q4_K_M (2,8 GB) o Q4_K_S (2,7 GB).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF; el repo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boole-4B-GGUF | ~4,2 B | no disponible | Clasificacion / decisiones tipadas | Apache 2.0 | GGUF (este repo) y base en HF |
| Qwen2.5-3B / Qwen3-4B | ~3-4 B | no disponible aqui | Generacion general | Apache 2.0 (segun variante) | HF, GGUF por terceros |
| Llama 3.2 3B | ~3,2 B | no disponible aqui | Generacion general | Llama Community License | HF, GGUF por terceros |

La comparativa se limita a modelos de tamano similar de la familia Qwen y Llama; no se dispone de datos de rendimiento de Boole-4B para establecer comparaciones cuantitativas. La ventaja diferencial de Boole-4B es su especializacion en clasificacion y decisiones tipadas frente a modelos generalistas del mismo tamano, a costa de un soporte multilingue limitado al ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles, cabe esperar sesgos propios del corpus angloparlante.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de clasificacion el riesgo se manifiesta como asignaciones erroneas de categoria.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia y atribucion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; se recomienda Q4_K_M o superior para produccion. No hay quants ponderados/imatrix publicados por el autor en el momento de la publicacion. El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- El modelo esta especializado en clasificacion; no debe esperarse un rendimiento de generacion abierta comparable a modelos generalistas del mismo tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Boole-4B-GGUF
- Modelo base: https://huggingface.co/wshobson/Boole-4B
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#Boole-4B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
