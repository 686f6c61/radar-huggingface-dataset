# FlagRelease/Xing4.1-Preview-BF16-hygon-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales (286.548.019.456 segun los pesos en safetensors) y activa aproximadamente 17.000 millones por token, lo que lo situa en la categoria de modelos de gran escala con coste de inferencia contenido.

La arquitectura combina atencion MLA (Multi-head Latent Attention) para la representacion comprimida de KV y atencion dispersa DSA (DeepSeek Sparse Attention), sobre un backbone Transformer de 45 capas, 42 de las cuales son capas MoE. Cada token selecciona 8 expertos de los 256 enrutados, junto con 1 experto compartido. Soporta de forma nativa una ventana de contexto de 1M de tokens, conmutacion de modo de razonamiento (thinking mode), tool calling y salida estructurada.

Este repositorio concreto es una adaptacion de FlagRelease para el stack FlagOS sobre hardware Hygon DCU (aceleradores domesticos chinos), con pesos en BF16. La relevancia radica en que el modelo original fue entrenado integramente en plataformas de computo domesticas, y esta adaptacion amplia las opciones de despliegue en inferencia fuera del ecosistema NVIDIA, manteniendo resultados de benchmark practicamente identicos al stack nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y atencion dispersa DSA (45 capas, 42 MoE) |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1M tokens (nativo); el ejemplo de despliegue usa max-model-len 65536 |
| Tipos de cuantizacion | BF16 (pesos de este repo); no se detallan otras variantes |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |
| Tamano del repositorio | 573,2 GB |
| Hardware de referencia | Hygon DCU BW1000 x16 |
| Stack de inferencia | vLLM 0.24.0 sobre FlagOS / DTK 25.04.4 |

## Arquitectura y entrenamiento

El modelo emplea un backbone Transformer de 45 capas, de las cuales 42 son capas MoE. La atencion utiliza MLA (Multi-head Latent Attention) para comprimir la representacion de clave-valor, reduciendo el coste de memoria de la cache KV, junto con DSA (DeepSeek Sparse Attention) que introduce dispersion en el calculo de atencion. El enrutamiento MoE selecciona 8 expertos de 256 por token mas un experto compartido, lo que da lugar a los ~17B parametros activos sobre un total de ~285B. El campo `model_type` del despliegue se mapea a `deepseek_v32`, lo que indica compatibilidad estructural con esa familia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que la serie Xing 4 se entreno en plataformas de computo integramente domesticas. La innovacion destacable de esta publicacion es la adaptacion del modelo al stack FlagOS con soporte para vLLM sobre hardware Hygon DCU, incluyendo plugins especificos (`VLLM_PLUGINS=xing4_0,fl`) y parsers de razonamiento y tool calling (`reasoning-parser xing4_0`, `tool-call-parser xing4_0`).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de razonamiento conmutable (thinking mode).
- Programacion de agentes y ejecucion de tareas complejas de horizonte largo.
- Tool calling / function calling nativo, con parser dedicado en el servidor de inferencia.
- Salida estructurada (structured output).
- Generacion de codigo.
- Flujos de trabajo de oficina multi-paso y escenarios empresariales intensivos en documentos.
- Investigacion en profundidad (deep research) sobre contextos extensos gracias a la ventana de 1M tokens.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Agentes autonomos de multiples pasos: el modelo puede planificar y ejecutar cadenas largas de acciones con tool calling nativo, adecuado para automatizacion de flujos donde se requiere razonamiento sostenido y llamadas a herramientas externas.
- Investigacion documental a gran escala: con 1M de tokens de contexto, permite ingerir corpus extensos (informes, expedientes, bases documentales) y razonar sobre ellos sin fragmentacion agresiva.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, lo que facilita su integracion en pipelines de CI/CD y asistentes de codigo con acceso a herramientas.
- Automatizacion de flujos de oficina: tareas multi-paso sobre documentos, extraccion de datos y generacion de informes en entornos empresariales intensivos en texto.
- Atencion al cliente avanzada: conversaciones multi-turno con contexto largo y capacidad de invocar funciones de backend (consultas de estado, gestion de tickets) mediante function calling.
- Despliegue en infraestructura no NVIDIA: la adaptacion FlagOS permite ejecutar el modelo sobre Hygon DCU, relevante para organizaciones con requisitos de soberania tecnologica o entornos domesticos chinos.
- Razonamiento matematico y cientifico asistido: los resultados en Math-500 (95,00) y GPQA Diamond (90,48) lo hacen util para tareas de resolucion de problemas tecnicos con verificacion.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el stack nativo NVIDIA con la adaptacion Hygon/FlagOS:

| Benchmark | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Hygon-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 95,00 |
| GPQA Diamond | 89,58 | 90,48 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 573 GB, por lo que la inferencia requiere agregacion de memoria entre multiples aceleradores.
- Configuracion de referencia: 16 GPU Hygon DCU BW1000 distribuidas en 2 nodos (tensor-parallel-size 8, pipeline-parallel-size 2).
- No cabe en GPU de consumo: el tamano del modelo excede con holgura la memoria de cualquier GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: vLLM 0.24.0 sobre FlagOS con plugins especificos; la model card no menciona soporte para llama.cpp, Ollama ni TGI.
- Parametros de servicio de referencia: `max-model-len 65536`, `gpu-memory-utilization 0.92`, `max-num-batched-tokens 2048`, `max-num-seqs 16`, `block-size 64`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.1-Preview | ~285B | ~17B | 1M | Apache 2.0 | MoE con MLA y DSA; entrenado en plataformas domesticas |
| DeepSeek-V3.2 (referencia estructural) | no disponible | no disponible | no disponible | no disponible | El despliegue mapea `model_type` a `deepseek_v32` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos competidores concretos.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se documentan tasas especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: aunque se declara 1M nativo, el ejemplo de despliegue limita `max-model-len` a 65536; el rendimiento real a contextos muy largos no esta verificado en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del stack FlagOS y de los contenedores asociados.
- Requisitos de infraestructura elevados: el despliegue exige multiples nodos y hardware Hygon DCU especifico; no es viable en entornos de GPU convencionales sin adaptacion.
- Dependencia de `trust-remote-code` y codigo personalizado (`custom_code`), lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Madurez: el repositorio tiene muy pocas descargas (39) y cero likes, y fue creado recientemente; conviene validar estabilidad antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-BF16-hygon-FlagOS
- Imagen de contenedor FlagOS-Hygon: harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-hygon001-gems5.4.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.24.0-sglangnone-sglangflnone-cp310-pt210-dtk2604-x64-none:202611270321
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
