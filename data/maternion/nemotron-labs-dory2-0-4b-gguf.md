# maternion/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF, lista para llama.cpp, del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 desarrollado por NVIDIA. Se trata de un modelo de lenguaje de 4.000 millones de parametros con una arquitectura hibrida de "Gated Delta Product" (GDP) y atencion, disenada para funcionar con recurrencia latente elastica: un bloque compartido de capas se ejecuta entre una y cuatro veces por token, de modo que el coste de inferencia se ajusta por peticion sin cambiar de checkpoint.

El modelo esta pensado para razonamiento general con una huella reducida y una ventana de contexto de hasta 256K tokens. Su principal innovacion es que el numero de bucles (k de 1 a 4) se elige en tiempo de inferencia: mas bucles aumentan la precision en tareas de razonamiento y reducen el numero de tokens generados, lo que permite competir con modelos de mayor tamano. Incluye soporte de decodificacion autoespeculativa (el mismo checkpoint redacta con un bucle y verifica con mas) y cache KV de ultimo bucle para mantener el consumo de memoria de atencion constante.

Esta publicacion concreta (maternion/Nemotron-Labs-Dory2.0-4B-GGUF) es un derivado comunitario en GGUF del modelo base de NVIDIA, con licencia OpenMDW 1.1 y soporte unicamente de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con recurrencia latente elastica |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF (la model card no detalla los niveles concretos); el modelo base tambien se ofrece en BF16 y NVFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (para llama.cpp); base en BF16 |
| Precision de referencia | BF16 (GGUF) |
| Fecha de publicacion | 22 de diciembre de 2026 |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

Dory2.0 utiliza una arquitectura hibrida que combina capas de Gated Delta Product (GDP) con atencion. Segun el diagrama de la model card, el modelo se compone de un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por peticion), un bloque de salida de 14 capas y la cabeza LM. En cada bucle se reinyecta la salida del bloque de entrada (h^in) y se anade una condicion de bucle (c_i) que codifica la posicion del bucle y el presupuesto de computo. El entrenamiento emplea "Elastic Latent Recurrence", que permite que un mismo checkpoint opere con distintos presupuestos de computo sin reentrenar.

Los datos de entrenamiento proceden de los conjuntos de NVIDIA: nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. La model card no especifica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO; las fechas de corte de los datos figuran como "TODO" en la propia model card. Entre las innovaciones tecnicas destacadas estan la cache KV de ultimo bucle (que mantiene la memoria de atencion al nivel de un solo bucle independientemente de k), la decodificacion autoespeculativa (borrador a un bucle, verificacion a mas bucles) y la eficiencia de tokens en razonamiento, ya que el computo extra se invierte en "pensar" en espacio latente en lugar de generar salidas mas largas.

## Capacidades

- Generacion de texto en ingles con razonamiento general y ajuste del esfuerzo de computo mediante el numero de bucles (k = 1 a 4).
- Razonamiento matematico y de competicion: la model card reporta mejoras de AIME25 de 74,8 a 94,6 y de SWE-bench Verified de 47,1 a 65,5 al pasar de uno a cuatro bucles.
- Razonamiento de codigo y tareas de ingenieria de software (SWE-bench Verified).
- Razonamiento de agentes y uso de herramientas en escenarios tipo tau3-Banking.
- Razonamiento de contexto largo (AA-LCR) gracias a la ventana de hasta 256K tokens.
- Decodificacion autoespeculativa integrada para acelerar la generacion sin modelo borrador externo.
- Modo de razonamiento token-eficiente: con bucles, el modelo requiere menos tokens generados para resolver una tarea.
- Capacidades multilingues: no disponibles; solo ingles.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos o de investigacion: con k=4 el modelo alcanza 94,6 en AIME25 y puede ajustarse a k=1 cuando la latencia importa mas que la precision, usando un unico checkpoint desplegado.
- Agentes de atencion al cliente con contexto largo: la ventana de 256K tokens y el rendimiento en tau3-Banking permiten gestionar conversaciones multi-turno con historial extenso y decisiones de herramientas.
- Generacion y revision de codigo en pipelines de CI/CD: el rendimiento en SWE-bench Verified (65,5 a cuatro bucles) lo hace apto para tareas de reparacion de codigo y resolucion de issues, con la decodificacion autoespeculativa reduciendo la latencia de generacion.
- Analisis de documentos extensos: la ventana de 256K tokens y el benchmark AA-LCR permiten resumir o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue en hardware modesto con llama.cpp: el formato GGUF permite ejecutar el modelo en GPU de consumo o en CPU, ajustando el numero de bucles al presupuesto de computo disponible.
- Prototipado rapido de aplicaciones de razonamiento en local: un modelo de 4B con razonamiento ajustable por peticion sirve para experimentar con distintos niveles de esfuerzo sin cambiar de modelo ni de infraestructura.
- Evaluacion comparativa de tecnicas de recurrencia elastica: investigadores pueden reproducir los resultados de la model card variando k entre 1 y 4 sobre el mismo checkpoint GGUF.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks (imagen y tabla desplegable) que compara Dory2.0-4B con k=1 a 4 frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los datos numericos completos de la tabla no estan disponibles en la informacion proporcionada (la tabla aparece truncada); solo se citan en el texto de la model card las siguientes cifras:

| Benchmark | Dory2.0-4B (k=1) | Dory2.0-4B (k=4) |
|---|---|---|
| AIME25 | 74,8 | 94,6 |
| SWE-bench Verified | 47,1 | 65,5 |

La model card afirma que, a cuatro bucles, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con bastantes mas parametros. No se dispone del resto de cifras por benchmark ni de los resultados de los modelos de comparacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en GGUF, el peso en BF16 ronda los 8 GB y las cuantizaciones de menor precision reducen esa cifra proporcionalmente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base se distribuye tambien en NVFP4, orientado a GPU NVIDIA con soporte de ese formato.
- Cabe en GPU de consumo: si, al estar en formato GGUF para llama.cpp; los niveles concretos de cuantizacion y sus requisitos no se detallan en la model card.
- Opciones de despliegue: llama.cpp (libreria declarada); el modelo base BF16 y NVFP4 admite otros runners, no especificados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona que la decodificacion autoespeculativa acelera la generacion y que la cache KV de ultimo bucle mantiene la memoria de atencion en el nivel de un solo bucle, pero no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

La model card compara Dory2.0-4B con los siguientes modelos; los datos de parametros y contexto de los comparadores no se detallan en la informacion proporcionada, salvo lo que indican sus nombres:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B | 4B | Hasta 256K | OpenMDW 1.1 | BF16, NVFP4 y GGUF |
| Qwen3.5 4B | 4B (segun nombre) | no disponible | no disponible | no disponible |
| Qwen3.5 9B | 9B (segun nombre) | no disponible | no disponible | no disponible |
| Gemma4 12B | 12B (segun nombre) | no disponible | no disponible | no disponible |
| Gemma4 26B-A4B | 26B totales, 4B activos (MoE, segun nombre) | no disponible | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B totales, 3B activos (MoE, segun nombre) | no disponible | no disponible | no disponible |

Segun la model card, Dory2.0-4B a cuatro bucles supera a todos ellos en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR. No se dispone de los resultados completos del resto de benchmarks ni de las condiciones de evaluacion de los comparadores.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma explicita; como todo modelo de lenguaje generativo, existe riesgo en tareas factuales.
- Fechas de corte de datos: la model card las marca como "TODO", por lo que se desconoce la actualidad de los conocimientos del modelo.
- Licencia: OpenMDW 1.1; la model card indica que el modelo es apto para uso comercial y no comercial, pero conviene revisar los terminos completos del acuerdo antes de desplegarlo en produccion.
- Derivado comunitario: esta publicacion GGUF la mantiene el usuario maternion, no NVIDIA; no hay garantias de soporte ni de que las cuantizaciones concretas se hayan validado frente al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o la publicacion es muy reciente; conviene verificar la integridad de los archivos antes de usarlo.
- El ajuste del numero de bucles implica un compromiso entre precision y coste computacional; los resultados reportados corresponden a configuraciones k=1 a 4 y no se han detallado los umbrales de rendimiento para otros valores.
- No se dispone de informacion sobre el proceso de post-entrenamiento (RLHF, DPO) ni sobre posibles filtros de seguridad aplicados.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/maternion/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper (arXiv): https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
