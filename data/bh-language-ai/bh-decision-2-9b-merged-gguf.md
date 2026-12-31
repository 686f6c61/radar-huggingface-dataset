# BH-Language-AI/bh-decision-2-9b-merged-GGUF

## Resumen

bh-decision-2-9b-merged-GGUF es la distribucion en formato GGUF del modelo BH-Language-AI/bh-decision-2-9b-merged, un modelo de 9B parametros orientado a la toma de decisiones estructuradas con salida en JSON. Lo desarrolla BH-Language-AI y esta especializado en idioma bosnio (bs) e ingles, con una ventana de contexto enfocada a prompts conversacionales cortos y ranking de opciones.

El modelo resuelve el problema de obtener decisiones maquinizables (ranking de alternativas, puntuaciones, nivel de riesgo y confianza) en un formato JSON consumible por motores de politicas. La distribucion GGUF proporciona dos cuantizaciones listas para CPU y GPU de consumo, lo que permite ejecutarlo con llama.cpp, llama-server o Ollama sin depender de infraestructura de inferencia dedicada.

Su relevancia actual radica en que, aunque la model card del modelo base reporta 18/19 en el protocolo de readout (un forward pass con puntuacion directa de opciones), la propia model card advierte que la distribucion GGUF ejecuta el camino generativo y obtiene 4/19 strict en las mediciones del autor. Por tanto, el GGUF debe emplearse como asistente de formateo JSON, no como sustituto del scorer de readout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (merge de modelo base; arquitectura exacta no disponible) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8,9 GB), Q4_K_M (5,3 GB); la conversion produce 379 tensores en f16 de 17,9 GB |
| Idiomas soportados | Bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama), conversiones desde el modelo base en safetensors |
| Tamano del repositorio | 15,2 GB |
| Pipeline | text-generation |
| Base modelo | BH-Language-AI/bh-decision-2-9b-merged |

## Arquitectura y entrenamiento

El modelo es un transformer generativo de 8,95 mil millones de parametros (8.953.803.264 pesos reportados por metadatos del Hub) obtenido mediante merge del modelo base BH-Language-AI/bh-decision-2-9b-merged. La conversion a GGUF mediante convert_hf_to_gguf.py produce 379 tensores en f16 con un tamano total de 17,9 GB, lo que es coherente con la cuenta de parametros indicada.

No se dispone en la informacion proporcionada de datos detallados sobre composicion del dataset de entrenamiento, numero de tokens, procesos de RLHF/DPO o innovaciones tecnicas especificas del pretraining. El proceso de cuantizacion documentado por el autor muestra que Q8_0 se obtuvo en 27 segundos (8,9 GB) y Q4_K_M en 125 segundos (5,3 GB). La model card distingue explicitamente dos rutas de inferencia: el protocolo de readout del modelo base (un unico forward pass con puntuacion de opciones ofrecidas) y el camino generativo que utiliza el GGUF; esta distincion es arquitectonicamente relevante porque el rendimiento no se traslada de forma equivalente entre ambas.

## Capacidades

- Generacion de texto conversacional en bosnio e ingles.
- Produccion de salidas en JSON estructurado para decisiones, con campos como decision, options_ranked, scores, risk y confidence.
- Ranking de alternativas ofrecidas en el prompt (ejemplo documentado: ordenar opciones A, B, C con puntuaciones por opcion).
- Estimacion de riesgo con nivel y factores asociados (ejemplo: nivel medium y factor capacidad).
- Salida de nivel de confianza numerico junto a la decision.
- Compatible con el endpoint conversacional y la infraestructura de llama.cpp/llama-server.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Clasificacion de opciones de compra o suministro: el modelo recibe varias alternativas con atributos (por ejemplo, camion de 3,5 t, furgoneta de 1,2 t, servicio de reparto) y devuelve un ranking con puntuaciones y un nivel de riesgo, integrable en un flujo de aprobacion automatizada.
- Asistente de formateo JSON en pipelines: como el GGUF ejecuta el camino generativo con 4/19 strict, es util para transformar decisiones ya tomadas en JSON valido para el AgentMujo Policy Engine, evitando que el downstream tenga que parsear texto libre.
- Clasificacion de riesgo operativo: la salida con risk.level y risk.factors permite enrutar solicitudes hacia revision humana cuando el nivel devuelto es alto o medio, usando confianza como umbral.
- Atencion al usuario en bosnio: generacion de respuestas y evaluaciones conversacionales en bosnio, idioma poco cubierto por modelos grandes, con despliegue local en CPU.
- Soporte a decisiones de triaje en entornos con recursos limitados: la cuantizacion Q4_K_M (5,3 GB) permite ejecucion en portatiles con 8 GB de RAM segun la propia model card, util para entornos de campo sin GPU.
- Integracion en herramientas internas con llama-server: exposicion del modelo como servicio HTTP conversacional y consumo desde backends que exigen respuestas estructuradas.
- Evaluacion comparativa de opciones en procesos de seleccion de proveedores: el modelo puede ordenar candidatos y asignar puntuaciones normalizadas para pre-filtrar antes de un analisis humano mas profundo.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Readout strict (modelo base, bf16 merged) | 18/19 | Protocolo de readout: un forward pass con puntuacion directa de opciones, segun la model card del modelo base |
| Generativo strict (GGUF, Q4_K_M) | 4/19 | Camino generativo medido por el autor sobre la distribucion GGUF |

No constan resultados adicionales de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: en torno a 9 GB de memoria mas overhead de contexto; el archivo pesa 8,9 GB.
- VRAM estimada para Q4_K_M: en torno a 5,5-6 GB de memoria; el archivo pesa 5,3 GB.
- El autor indica que Q4_K_M cabe en un portatil con 8 GB de RAM mediante ejecucion en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU con 10-12 GB o mas (RTX 3060 12 GB, RTX 3080, RTX 4070 en adelante) para Q8_0; RTX 3060 6-8 GB o equivalente para Q4_K_M.
- Capas descargadas a CPU permiten ejecutar Q8_0 en equipos con GPU de 6-8 GB sacrificando throughput.
- Opciones de despliegue: llama-cli, llama-server, Ollama (tags reportados: gguf, llama.cpp, ollama) y cualquier frontend compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| bh-decision-2-9b-merged-GGUF | 8,95B | no disponible | GGUF | Apache 2.0 | 4/19 strict (generativo), 18/19 readout solo en el base bf16 |
| bh-decision-2-9b-merged (base) | no disponible | no disponible | safetensors (bf16) | Apache 2.0 | 18/19 readout strict |
| Alternativas generalistas de 7-9B | no disponible | no disponible | GGUF/safetensors | variable | no comparable en la tarea de decision JSON |

No se dispone de comparativas con modelos equivalentes especializados en decision JSON estructurada en bosnio; la unica comparativa disponible es la del propio modelo base frente a su version GGUF.

## Limitaciones y advertencias

- La model card advierte explicitamente de una degradacion severa del rendimiento al pasar al GGUF en modo generativo: 4/19 strict frente a 18/19 en readout. El GGUF no sustituye al scorer de readout.
- Si se necesitan decisiones con puntuacion numerica, el autor recomienda usar el modelo bf16 merged junto con el scorer de readout del repositorio principal.
- El modelo solo genera JSON; no ejecuta acciones. Cualquier accion debe pasar por el AgentMujo Policy Engine u otro componente externo.
- Cobertura de idiomas limitada a bosnio e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- La ventana de contexto no esta documentada, por lo que no hay garantia de manejo de prompts largos.
- Riesgo de alucinacion inherente a los modelos generativos: existen campos escalares como scores, confidence y risk.level que pueden ser incoherentes con las opciones dadas y deben validarse en el consumidor.
- Licencia Apache 2.0 permite uso comercial siempre que se mantengan las atribuciones y el texto de licencia; el autor no impone restricciones adicionales documentadas.
- No hay datos de evaluacion de sesgo publicado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- Repositorio principal y scorer de readout: referenciado en la model card del modelo base (ruta no disponible en la informacion proporcionada)
