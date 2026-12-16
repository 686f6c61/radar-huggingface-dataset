# atakans/Bilge-9B-Agent-v1-GGUF

## Resumen

Bilge-9B-Agent-v1-GGUF es la distribucion en formato GGUF del modelo atakans/Bilge-9B-Agent-v1, un modelo de lenguaje de 9.031 millones de parametros especializado en tool calling y razonamiento agentico en turco e ingles. Lo desarrolla el usuario atakans sobre la base BILGEM-AI/Bilge-9B-base, un modelo de arquitectura tipo Qwen3 segun las etiquetas del repositorio, y se ha afinado en dos etapas: SFT seguido de GRPO (Group Relative Policy Optimization) para reforzar la precision en llamadas a herramientas.

El modelo resuelve un problema concreto: la mayoria de los modelos open source con buen soporte de function calling estan dominados por el ingles, mientras que el turco queda relegado a un rendimiento pobre en tareas de agentes. Bilge-9B-Agent-v1 cubre ese hueco con un entrenamiento especifico sobre un dataset propio de 4.800 filas de tool calling agentico en turco, combinado con datos de function calling en ingles (NousResearch/hermes-function-calling-v1) y datos de instrucciones en turco (TFLai/Turkish-Alpaca).

Esta variante GGUF es relevante porque permite ejecutar el modelo en hardware de consumo: la cuantizacion Q4_K_M ocupa 5,2 GB y alcanza 139,4 tok/s en una RTX 4090 con 6,6 GiB de VRAM a 16K de contexto, lo que lo hace desplegable en estaciones de trabajo convencionales mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del repo; detalles no disponibles) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en los benchmarks del autor; maximo nativo no disponible) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia custom, enlace en bilge.gov.tr/license) |
| Formato de pesos | GGUF (derivado del modelo BF16 fusionado atakans/Bilge-9B-Agent-v1) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros con arquitectura de tipo Qwen3 segun las etiquetas del repositorio. El autor no publica en la model card detalles sobre el numero de capas, dimensiones de atencion ni la composicion exacta del dataset de preentrenamiento de la base, por lo que esa informacion queda como no disponible.

El afinamiento se realizo en dos etapas: una primera fase de SFT (supervised fine-tuning) y una segunda fase de GRPO, una variante de aprendizaje por refuerzo con recompensas relativas de grupo, orientada a mejorar la precision en la generacion de llamadas a herramientas. Los datos de entrenamiento combinan tres fuentes: atakans/tr-agentic-tool-calling-v1 (dataset propio de 4.800 filas de tool calling agentico en turco), NousResearch/hermes-function-calling-v1 (function calling en ingles) y TFLai/Turkish-Alpaca (instrucciones en turco). La model card indica que el GGUF lleva preajustado el parametro repeat-penalty a 1.0 en sus metadatos, algo que el autor recomienda mantener para tool calling.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling y function calling con salida JSON estructurada (99,4% de JSON valido en los benchmarks del autor).
- Razonamiento agentico multi-paso, entrenado explicitamente con GRPO sobre tareas de agente.
- Capacidad de abstencion: el modelo puede decidir no invocar herramientas cuando no corresponde (56,0% de acierto en abstencion segun el autor).
- Generalizacion zero-shot a herramientas no vistas durante el entrenamiento (66,0% de exito en un conjunto de 100 preguntas con 10 herramientas nuevas).
- Soporte de etiquetas think (modo de razonamiento) heredado de la familia Qwen3 segun las etiquetas del repo.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con 16K tokens de contexto y puede invocar funciones de consulta de pedidos, devoluciones o estado de cuenta, manteniendo el JSON valido en el 99,4% de los casos segun los datos del autor.
- Agentes de automatizacion de back-office: integracion en pipelines que requieren decidir entre llamar a una API o responder directamente, aprovechando la capacidad de abstencion (56,0%) para evitar invocaciones innecesarias.
- Asistentes de desarrollo para equipos turcohablantes: generacion y ejecucion de llamadas a herramientas en entornos donde el idioma de trabajo es el turco, un nicho poco cubierto por modelos open source.
- Sistemas RAG con function calling: el modelo puede decidir cuando consultar un indice vectorial o una base de datos como herramienta y devolver la respuesta en el idioma del usuario.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la version Q4_K_M (5,2 GB, 6,6 GiB VRAM, 139,4 tok/s en RTX 4090) permite ejecutar el agente en local con llama.cpp u Ollama.
- Evaluacion de agentes en turco: util como modelo de referencia para benchmarks de tool calling en turco, dado que el autor publica resultados detallados de SFT frente a GRPO.
- Prototipado de agentes con herramientas nuevas: la generalizacion zero-shot a herramientas no vistas (66,0%) permite probar esquemas de herramientas nuevos sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 preguntas held-out:

| Benchmark | Base (Bilge-9B-base) | Stage 1 (SFT) | Stage 2 (SFT + GRPO) |
|---|---:|---:|---:|
| In-Domain Strict Pass (200: 150 TR + 50 EN) | 0,0% | 87,5% | 89,0% (TR 86,7%, EN 96,0%) |
| Tool JSON Valid | 0,0% | 98,3% | 99,4% |
| Abstention (No-Tool) | — | 48,0% | 56,0% |
| Zero-Shot Unseen Tools (100, 10 herramientas nuevas) | 0,0% | 64,0% | 66,0% (Schema 77,1%) |

Rendimiento de inferencia en RTX 4090 con 16K de contexto:

| Cuantizacion | Tamano | Velocidad | VRAM |
|---|---:|---:|---:|
| Q8_0 | 9,0 GB | 89,7 tok/s | 10,2 GiB |
| Q4_K_M | 5,2 GB | 139,4 tok/s | 6,6 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,6 GiB con Q4_K_M y 10,2 GiB con Q8_0 a 16K de contexto (datos del autor en RTX 4090).
- GPU recomendadas: RTX 4090 para los datos medidos; cualquier GPU con al menos 8 GB de VRAM puede ejecutar Q4_K_M a contextos menores. Para Q8_0 se recomienda un minimo de 12 GB de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 8-12 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF. El autor proporciona un comando concreto para llama-server con `-c 16384 -ngl 99 --jinja --chat-template-file chat_template.jinja --repeat-penalty 1.0`.
- Latencia y throughput: 139,4 tok/s con Q4_K_M y 89,7 tok/s con Q8_0 en RTX 4090 a 16K de contexto. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Agent-v1-GGUF | 9,03B | 16K (usado) | Si, con GRPO | bilge-community-1.0 | GGUF en Hugging Face |
| Qwen3-8B | 8B aprox. | No disponible en esta ficha | Si | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | Si | Llama 3.1 Community License | Hugging Face |

La comparativa se limita a los datos disponibles en esta ficha; no se han publicado cifras comparativas directas con Qwen3-8B o Llama 3.1 8B en la informacion proporcionada. La principal diferencia de Bilge-9B-Agent-v1 es su especializacion en turco y su licencia comunitaria propia, que no es Apache 2.0 ni una licencia estandar permisiva.

## Limitaciones y advertencias

- La licencia bilge-community-1.0 es una licencia custom: es imprescindible revisar los terminos en https://bilge.gov.tr/license antes de cualquier uso comercial o redistribucion.
- El modelo solo soporta turco e ingles; no hay datos de rendimiento en otros idiomas.
- La abstencion (decidir no llamar a una herramienta) solo acierta en el 56,0% de los casos segun el autor, lo que implica un riesgo relevante de invocaciones espurias en produccion.
- La generalizacion a herramientas no vistas es del 66,0%, con un 77,1% de esquema valido: en dominios con esquemas muy distintos a los de entrenamiento puede fallar.
- El contexto maximo nativo no esta documentado; los 16K son el valor usado en los benchmarks, no necesariamente el limite del modelo.
- Riesgo de alucinacion en respuestas conversacionales: no se han publicado evaluaciones especificas de factualidad.
- El parametro repeat-penalty debe mantenerse en 1.0 para tool calling; valores distintos pueden degradar la validez del JSON.
- No hay informacion sobre sesgos del modelo ni sobre la composicion completa del dataset de preentrenamiento de la base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/atakans/Bilge-9B-Agent-v1-GGUF
- Modelo base BF16: https://huggingface.co/atakans/Bilge-9B-Agent-v1
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de tool calling agentico en turco: https://huggingface.co/datasets/atakans/tr-agentic-tool-calling-v1
- Dataset de function calling en ingles: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset de instrucciones en turco: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Licencia: https://bilge.gov.tr/license
