# Aadir88/qwen3-4b-web-research-grpo

## Resumen

Qwen3-4B web research (Halo GRPO + rejection-sampling SFT) es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por Aadir88 para la competicion de post-entrenamiento Halo. El modelo esta especializado en una tarea concreta: actuar como agente de investigacion web sobre una instantanea congelada de la web, utilizando las herramientas `web_search` y `read_page` para localizar informacion, abrir paginas y responder con una cita a una pagina que realmente haya consultado. Cuando las paginas no contienen la respuesta, el modelo debe responder "not stated" en lugar de inventar.

El entrenamiento se realizo en dos etapas. La primera consistio en GRPO (Group Relative Policy Optimization) con entorno online durante 150 pasos sobre 2 GPU H100, partiendo del modelo base instruct. La segunda etapa, que corresponde a este checkpoint, aplico rejection-sampling SFT sobre 895 trayectorias dificiles correctas y fundamentadas, muestreadas de la etapa 1, con un LoRA de rango 64 fusionado en los pesos finales.

El resultado es un modelo de 4.022 millones de parametros (aproximadamente 4B), licencia Apache 2.0, que mejora de forma notable la precision fundamentada frente al modelo base: del 29,7% al 59,7% en el conjunto held-out, del 44,3% al 73,0% en el conjunto fresh y del 34,3% al 63,8% en el conjunto generado. Es relevante para quien necesite un agente ligero de investigacion web con comportamiento conservador ante la falta de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4B parametros. Sobre esa base se aplico un post-entrenamiento en dos fases. La etapa 1 consistio en GRPO con entorno online (entorno web congelado) durante 150 pasos de entrenamiento sobre 2 GPU H100, lo que permite al modelo aprender a interactuar con las herramientas `web_search` y `read_page` y a fundamentar sus respuestas en paginas realmente abiertas. La etapa 2, que produce este checkpoint, aplico rejection-sampling SFT sobre 895 trayectorias dificiles correctas y fundamentadas, muestreadas de la etapa 1, con un LoRA de rango 64 que se fusiono en los pesos finales.

La innovacion principal es la combinacion de GRPO con un entorno de investigacion web congelado y una etapa posterior de rejection sampling para consolidar el comportamiento fundamentado. El modelo aprende explicitamente a citar una pagina que ha abierto y a responder "not stated" cuando la evidencia no esta en las paginas consultadas, lo que reduce la alucinacion en tareas de recuperacion. El dataset de entrenamiento es Aadir88/halo-web-research-hard.

## Capacidades

- Generacion de texto conversacional orientada a tareas de investigacion web.
- Uso de herramientas: invoca `web_search` y `read_page` sobre una instantanea web congelada.
- Respuestas fundamentadas con cita a una pagina efectivamente abierta.
- Comportamiento conservador: responde "not stated" cuando las paginas no contienen la respuesta.
- Razonamiento de un solo salto: realiza exactamente dos llamadas a herramientas por pregunta.
- Capacidades generales heredadas del modelo base (generacion, razonamiento, codigo, matematicas) segun la model card, que indica que IFEval, MMLU-Pro, GSM8K y BFCL se mantienen dentro de los intervalos de confianza del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion web automatizada con citas verificables: el modelo busca, abre paginas y responde citando una URL realmente consultada, lo que permite auditar la fuente de cada afirmacion en pipelines de generacion de informes.
- Verificacion de datos en documentacion corporativa: ante una pregunta concreta, el agente consulta la instantanea y responde "not stated" si la evidencia no aparece, lo que reduce respuestas inventadas en entornos donde la precision importa mas que la cobertura.
- Asistentes de atencion al cliente con base documental: integrado sobre un corpus congelado de articulos de ayuda, el modelo localiza el articulo relevante y responde citandolo, manteniendo trazabilidad de la fuente.
- Extraccion de respuestas puntuales en tareas de QA sobre web: util para preguntas de un solo salto donde se necesita localizar un dato concreto y devolver la pagina de origen.
- Generacion de resumenes con fuente: el modelo puede abrir una pagina y responder preguntas factuales sobre su contenido, sirviendo como paso previo a la redaccion de resumenes con referencia.
- Evaluacion y benchmarking de agentes de investigacion: al ser un checkpoint ligero de 4B con receta reproducible (GRPO + rejection sampling), sirve como referencia o linea base en experimentos de post-entrenamiento de agentes web.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 4B con licencia Apache 2.0, puede ejecutarse en infraestructura modesta para prototipos de agentes de busqueda.

## Benchmarks y rendimiento

Precision fundamentada (grounded accuracy), decodificacion greedy, media de 3 semillas:

| Modelo | Held-out (300) | Fresh (300) | Generated (70) |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 29,7% | 44,3% | 34,3% |
| Etapa 1 (GRPO) | 52,3% | 64,6% | 49,5% |
| Etapa 2 (este modelo) | 59,7% | 73,0% | 63,8% |

La model card indica que IFEval, MMLU-Pro, GSM8K y BFCL se mantienen dentro de los intervalos de confianza del modelo base, pero no se proporcionan los valores numericos concretos de esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en fp16 se situa en torno a 8-9 GB de pesos, y en cuantizaciones de 8 o 4 bits aproximadamente 4-5 GB y 2-3 GB respectivamente (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el entrenamiento se realizo sobre 2 GPU H100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado en la informacion, aunque por tamano (4B) es plausible en tarjetas con 8 GB o mas de VRAM en cuantizacion.
- Opciones de despliegue: la model card etiqueta `text-generation-inference` y `endpoints_compatible`; tambien es compatible con `transformers`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision fundamentada (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B web research) | 4,02B | no disponible | 59,7% | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 29,7% | apache-2.0 | Hugging Face |
| Etapa 1 GRPO (checkpoint intermedio) | ~4B | no disponible | 52,3% | apache-2.0 | no disponible como checkpoint publico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Limitacion estructural conocida: el modelo realiza exactamente dos llamadas a herramientas por pregunta, por lo que las preguntas multi-hop (que requieren encadenar varias busquedas y lecturas) quedan cerca de cero en rendimiento.
- Riesgo de alucinacion: aunque el entrenamiento penaliza respuestas sin evidencia y fomenta "not stated", no se garantiza que toda cita corresponda a una pagina realmente abierta en todos los casos.
- Dependencia de la instantanea web congelada: el comportamiento esta entrenado sobre un entorno web especifico; su transferencia a una web en vivo o a otro corpus no esta validada en la informacion disponible.
- Idiomas soportados: no disponibles; no se confirma el comportamiento multilingue.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de paginas largas o conversaciones multi-turno extensas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados reportados.
- Los benchmarks reportados provienen de la propia model card del autor; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aadir88/qwen3-4b-web-research-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/Aadir88/halo-web-research-hard
- Codigo, receta y evaluacion: https://github.com/AAdityaisme/halo/tree/feat/final-submission
- Documento de envio de la competicion: `competition/SUBMISSION.md` dentro del repositorio anterior
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
