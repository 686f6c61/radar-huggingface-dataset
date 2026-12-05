# leoncca/Hy4-flash-AWQ-g32

## Resumen

Hy4-flash-AWQ-g32 es una cuantizacion AWQ de 4 bits del modelo Tencent Hy4-flash, publicada por el usuario leoncca bajo el identificador `leoncca/Hy4-flash-AWQ-g32`. El modelo base es un transformer de gran escala desarrollado por el equipo Tencent Hy, con 220.251.201.958 parametros totales segun los pesos en safetensors, orientado a generacion de texto, conversacion, razonamiento y tool calling. Esta version cuantizada existe para hacer viable el despliegue del modelo en hardware con menos memoria, en concreto GPUs NVIDIA V100, mediante el runtime ReVolta desarrollado por el mismo autor.

La relevancia de esta ficha radica en que se trata de una cuantizacion temprana y de validacion, no de una version final de alta fidelidad. El autor indica explicitamente que la publico para comprobar que ReVolta podia cargar y servir Hy4-flash en V100, y que si produce una cuantizacion de mayor calidad la publicara en el mismo repositorio. El checkpoint ocupa 167,24 GB repartidos en 50 shards de safetensors, con expertos enrutados cuantizados a W4A16 con grupo de 32 y tablas Engram en E4M3.

La licencia es la Tencent Hy License, Version 1.0, distinta de las licencias open source habituales, por lo que cualquier uso comercial debe revisarse contra el texto de la licencia. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y tablas Engram; 41 capas con expertos enrutados segun la model card |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16, grupo de 32, zero points enteros asimetricos, escalas FP16; tablas Engram en E4M3 con escalas BF16 por fila |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | safetensors (50 shards, 167,24 GB) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer con mezcla de expertos (MoE), ya que la model card de la cuantizacion menciona "expertos enrutados" en 41 capas y cuatro tablas Engram. No se dispone de informacion detallada sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal en la informacion disponible.

La cuantizacion se realizo con AWQ sobre los expertos enrutados: proyecciones gate y up con escalas por canal seleccionadas a partir de activaciones capturadas en 100.513 posiciones de token con teacher forcing sobre el modelo en BF16, seguidas de compensacion de error GPTQ amortiguada durante la cuantizacion de pesos. Las cuatro tablas Engram se cuantizaron a E4M3 con escalas BF16 por fila. El autor valido el checkpoint con el runtime ReVolta sobre cuatro NVIDIA V100 con paralelismo tensorial, y comprobo servicio de texto para razonamiento, respuestas directas, tool calls y reutilizacion de prefijo.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la validacion del autor.
- Razonamiento y respuestas directas: el autor verifico ambos modos en el runtime ReVolta.
- Tool calling / function calling: validado explicitamente en las pruebas de servicio del autor.
- Reutilizacion de prefijo (prefix reuse), util para prompts largos y conversaciones con contexto compartido.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en produccion sobre GPUs V100: la cuantizacion W4A16 reduce el peso de los expertos enrutados y permite cargar el modelo en cuatro V100 con paralelismo tensorial, un escenario que el autor valido con ReVolta para conversacion y respuestas directas.
- Asistentes con tool calling: al estar validado el function calling, el modelo puede integrarse en agentes que consulten APIs, bases de datos o servicios internos y encadenen llamadas a herramientas dentro de un flujo multi-paso.
- Razonamiento asistido en entornos con presupuesto de memoria ajustado: el checkpoint cuantizado permite desplegar un modelo de 220.000 millones de parametros totales en infraestructura de generacion anterior (V100) en lugar de requerir GPUs de ultima generacion.
- Reutilizacion de prefijo en aplicaciones con system prompt largo: el soporte de prefix reuse reduce el coste de recomputar el contexto comun en cada peticion, adecuado para asistentes con instrucciones extensas o RAG con contexto fijo.
- Evaluacion y prototipado de pipelines de cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, lo que lo convierte en una referencia util para comparar runtimes y metodos de cuantizacion en modelos MoE grandes.
- Despliegue interno de bajo coste: para equipos que ya disponen de V100 y quieren probar un modelo de gran escala sin adquirir hardware nuevo, esta cuantizacion ofrece un punto de partida operativo con licencia Tencent Hy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una validacion de fidelidad de la cuantizacion frente al modelo BF16, medida como KL de vocabulario completo y acuerdo top-1 sobre 8.675 posiciones con teacher forcing de 28 registros de texto reservados:

| Checkpoint y runtime | KL media (nats) | KL mediana (nats) | KL p95 (nats) | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| RTN G32 en ReVolta | 0,1571 | 0,0069 | 0,5160 | 90,37% |
| AWQ G32 en ReVolta | 0,1222 | 0,0041 | 0,3097 | 92,31% |
| AWQ G32 en referencia eager | 0,1204 | 0,0042 | 0,3418 | 92,41% |

En un prompt de diagnostico separado de 3.025 tokens, el acuerdo top-1 con BF16 fue del 64,40% para AWQ eager y del 63,60% para AWQ en ReVolta. El autor senala que la tabla de retencion cubre los 28 registros de texto mas cortos. No se proporcionan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 167,24 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria agregada; con cuatro V100 de 32 GB se cubre el checkpoint, tal como valido el autor.
- GPUs recomendadas: NVIDIA V100 (configuracion validada por el autor con cuatro unidades y paralelismo tensorial). Para otros modelos de GPU no hay datos publicados.
- GPU de consumo: no hay confirmacion de que quepa en GPUs consumer; 167 GB superan la memoria de cualquier GPU consumer individual, por lo que requeriria multiples unidades o descarga parcial a CPU.
- Opciones de despliegue: runtime ReVolta (probado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leoncca/Hy4-flash-AWQ-g32 | 220.251.201.958 | no disponible | AWQ W4A16 G32 | Tencent Hy License 1.0 | Hugging Face, 146 descargas |
| tencent/Hy4-flash (base BF16) | no disponible en esta ficha | no disponible | BF16 | Tencent Hy License 1.0 | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de validacion temprana: el autor la describe como una release inicial para comprobar carga y servicio en V100, y advierte de que una version de mayor fidelidad se publicara mas adelante; no debe tratarse como la cuantizacion definitiva.
- Perdida de fidelidad medible: el acuerdo top-1 frente a BF16 es del 92,31% en texto reservado y cae al 63,60% en un prompt de diagnostico largo de 3.025 tokens, lo que indica degradacion en contextos largos o prompts complejos.
- Licencia restrictiva: la Tencent Hy License, Version 1.0, no es una licencia open source estandar; es obligatorio revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Idiomas, contexto y sesgos: no hay informacion publicada sobre idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion.
- Dependencia de runtime: la validacion se hizo exclusivamente con ReVolta; no hay evidencia de funcionamiento correcto en otros motores de inferencia.
- Soporte limitado: 146 descargas y 0 likes en el momento de la consulta, sin comunidad de usuarios que reporte incidencias.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no hay evaluaciones publicadas que lo cuantifiquen para este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leoncca/Hy4-flash-AWQ-g32
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Revision base concreta: https://huggingface.co/tencent/Hy4-flash/tree/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
- Licencia: LICENSE (incluida en el repositorio)
- Aviso de cambios: NOTICE (incluido en el repositorio)
- Integridad de payload: SHA256SUMS (incluido en el repositorio)
