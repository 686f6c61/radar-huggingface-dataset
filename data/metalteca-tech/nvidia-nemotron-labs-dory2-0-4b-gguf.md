# metalteca-tech/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la conversion a formato GGUF (BF16) de Dory2.0-4B, un modelo de lenguaje de 4.116.202.816 parametros desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su rasgo diferencial es la arquitectura: un modelo híbrido de tipo "looped" que combina bloques de Gated Delta Product (GDP) con atencion, y que aplica repetidamente un bloque compartido de 24 capas un numero configurable de veces (k de 1 a 4) por peticion. De este modo, el modelo puede incrementar el computo de inferencia por token sin anadir parametros, ajustando la precision frente al coste con un unico checkpoint.

El modelo esta pensado para razonamiento general con una huella pequena: soporta contextos de hasta 256K tokens, admite decodificacion especulativa con el propio checkpoint (borrador a 1 loop, verificacion a mas loops) y cache KV de ultimo loop, lo que mantiene la memoria de atencion en la huella de un solo loop. Los datos publicados indican mejoras claras al aumentar k: AIME25 pasa de 74,8 (k=1) a 94,6 (k=4) y SWE-bench Verified de 47,1 a 65,5, compitiendo con modelos de mas parametros como Qwen3.5 9B, Gemma4 12B o Qwen3.6 35B-A3B.

Esta publicacion concreta es un repo de terceros (metalteca-tech) que empaqueta los pesos en GGUF para llama.cpp, con licencia OpenMDW 1.1 y uso comercial permitido. Es relevante para desarrolladores que quieran ejecutar el modelo en local con llama.cpp/Ollama y decidir el numero de loops segun el presupuesto de computo disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion; bloque compartido de 24 capas ejecutado k veces (k=1..4), con bloque de entrada de 14 capas y bloque de salida de 14 capas |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No es MoE; el computo se escala con k loops reutilizando los mismos parametros |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF en BF16 (este repo); el modelo original se distribuye tambien en BF16 y NVFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia "other", con nombre openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); versiones originales en BF16 y NVFP4 |

## Arquitectura y entrenamiento

Dory2.0 emplea una arquitectura hibrida de Gated Delta Product (GDP) combinada con atencion y un esquema de recurrencia latente elastica ("Elastic Latent Recurrence"). La red se organiza en un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se aplica k veces (k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas antes de la cabeza LM. En cada loop se reinyecta la salida del bloque de entrada (h_in) y se anade una condicion de loop (c_i) que codifica la posicion del loop y el presupuesto de loops. El modelo fue entrenado junto con los datasets listados en la card (nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3); la informacion disponible no detalla el numero de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO, con las fechas de corte marcadas como pendientes ("TODO") en la model card.

Innovaciones tecnicas destacadas: escalado del computo de inferencia sin nuevos parametros mediante el numero de loops; cache KV de ultimo loop, que mantiene la memoria de atencion en la huella de un solo loop independientemente de k; decodificacion especulativa "self-speculative" (el mismo checkpoint genera borradores a k=1 y los verifica a k mayor); y razonamiento mas eficiente en tokens, ya que el computo adicional se invierte en "pensar" en espacio latente en lugar de alargar las salidas. La card menciona "thinking mode" solo de forma implicita via razonamiento latente; no describe etiquetas de razonamiento explicitas.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento general.
- Razonamiento matematico de competicion (AIME25, AIME26, IMO-AnswerBench evaluados en la card).
- Razonamiento agente y uso de herramientas (evaluado en τ³-Banking y GDPval, segun la card).
- Resolucion de tareas de ingenieria de software (SWE-bench Verified).
- Razonamiento sobre contextos largos (AA-LCR, con ventana de hasta 256K tokens).
- Multi-step reasoning y modo "pensar en latente" controlado por el numero de loops k (1 a 4).
- Conversacional (tag conversational, formato chat para llama.cpp).
- Decodificacion especulativa integrada con el propio modelo (sin modelo borrador externo).
- Soporte bilingue: no; solo ingles.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo: con 4B parametros en GGUF (repo de 8,2 GB en BF16) cabe en GPU de consumo con cuantizacion adecuada y permite fijar k=1 para latencia y k=4 para precision segun la consulta.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, apoyandose en los hasta 256K tokens de contexto y la cache KV de ultimo loop para no multiplicar memoria al subir k.
- Generacion y revision de codigo en CI/CD: SWE-bench Verified de 65,5 a k=4 sugiere uso en agentes de parcheo de repositorios; en pipelines de integracion se elegiria k=2 para coste/beneficio, reservando k=4 para tareas dificiles.
- Razonamiento matematico asistido: la caida de AIME25 de 94,6 a 74,8 al pasar de k=4 a k=1 muestra que el modelo se adapta a resolucion de problemas con presupuesto de computo variable, util en tutores o validadores de problemas.
- Agentes de banca o back-office con herramientas: los resultados en τ³-Banking y GDPval indican aptitud para flujos de tool calling multi-paso en tareas administrativas, siempre en ingles.
- Analisis de documentos extensos en ingles (AA-LCR): resumenes y preguntas sobre contratos, informes tecnicos o logs con hasta 256K tokens de ventana.
- Prototipado rapido con llama.cpp/Ollama: un unico archivo GGUF sirve para experimentar con distintos niveles de profundidad (k) sin cambiar de checkpoint.

## Benchmarks y rendimiento

Los datos publicados en la model card (cifras exactas de la imagen/tabla parcial, complementadas con los valores citados en Highlights):

| Benchmark | Dory2.0-4B k=1 | k=2 | k=3 | k=4 |
|---|---|---|---|---|
| AIME25 | 74,8 | no disponible | no disponible | 94,6 |
| SWE-bench Verified | 47,1 | no disponible | no disponible | 65,5 |
| τ³-Banking | no disponible | no disponible | no disponible | mejor del grupo comparable |
| AIME26 | no disponible | no disponible | no disponible | mejor del grupo comparable |
| IMO-AnswerBench | no disponible | no disponible | no disponible | mejor del grupo comparable |
| AA-LCR | no disponible | no disponible | no disponible | mejor del grupo comparable |

Comparativa de referencia mencionada en la card: Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B; los valores numericos de esos modelos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en GGUF BF16 el repo ocupa 8,2 GB, por lo que se necesitan aproximadamente 9-10 GB de VRAM solo para los pesos; con cuantizaciones menores (no incluidas en este repo) bajaría a rangos de 2,5-4 GB, aunque no se facilitan cuantizaciones distintas de BF16.
- GPU recomendadas: el modelo es de 4B y cabe en GPU de consumo; para BF16 son adecuadas RTX 4090 (24 GB), RTX 4080 (16 GB) o incluso RTX 4070 (12 GB); en datacenter, A100/H100 sobran y permiten contextos de 256K con k=4 y batching amplio.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 12 GB o mas usando el GGUF BF16; con cuantizaciones de menor precision cabría en 8 GB o menos, pero no estan disponibles en esta publicacion.
- Opciones de despliegue: llama.cpp (formato nativo de este repo), Ollama (derivado de llama.cpp), servers compatibles con la API de llama.cpp; el original NVIDIA se puede servir en BF16/NVFP4 con el stack de NVIDIA y, previsiblemente, vLLM/TGI si hay soporte de la arquitectura GDP (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles; la card solo indica que k adicional reduce el numero de tokens generados y que, con k=2, baja el coste por tarea resuelta frente a k=1 en la mayoria de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Dory2.0-4B | 4B (looped GDP+atencion) | 256K | OpenMDW-1.1 | GGUF, BF16, NVFP4 | AIME25 94,6 y SWE-bench Verified 65,5 con k=4 |
| Qwen3.5 4B | 4B | no disponible | no disponible | no disponible | referencia sin cifras en la info |
| Qwen3.5 9B | 9B | no disponible | no disponible | no disponible | referencia sin cifras en la info |
| Gemma4 12B | 12B | no disponible | no disponible | no disponible | referencia sin cifras en la info |
| Gemma4 26B-A4B | 26B totales (MoE, 4B activos) | no disponible | no disponible | no disponible | referencia sin cifras en la info |
| Qwen3.6 35B-A3B | 35B totales (MoE, 3B activos) | no disponible | no disponible | no disponible | referencia sin cifras en la info |

Segun la card, Dory2.0-4B con k=4 obtiene la mejor puntuacion entre estos modelos en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, con un completo menor de parametros que alternativas de 9B a 35B.

## Limitaciones y advertencias

- Idioma: soportado solo en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no se detallan sesgos conocidos en la informacion proporcionada; al ser entrenado con datasets de NVIDIA, heredara los sesgos de esos corpus.
- Alucinacion: como cualquier LLM, puede inventar hechos; no hay tasas de alucinacion publicadas para esta version.
- Licencia: OpenMDW-1.1 permite uso comercial ("ready for commercial or non-commercial use"), pero conviene revisar los terminos completos de la licencia.
- Repositorio de terceros: metalteca-tech es el autor de este empaquetado GGUF, no NVIDIA; los pesos originales estan en nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. El repo tiene 0 descargas y 0 likes, lo que no implica calidad pero reduce la trazabilidad y el soporte comunitario.
- Compatibilidad de llama.cpp: la arquitectura GDP/looped puede no estar soportada en versiones antiguas de llama.cpp; hay que verificar la version minima que soporte Dory2.0, y la informacion proporcionada no la especifica.
- Contexto: aunque la ventana es de 256K tokens, el uso en llama.cpp a esa longitud exige memoria y computo considerables y no se dan cifras de degradacion con contextos largos.
- Fechas de corte de datos: marcadas como "TODO" en la model card, por lo que se desconoce el corte temporal de pre-entrenamiento y post-entrenamiento.
- Razonamiento en latente: el ajuste de k modifica el comportamiento del modelo; un k mal elegido puede degradar la precision (p. ej., AIME25 de 94,6 a 74,8 entre k=4 y k=1).

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/metalteca-tech/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo original BF16 en NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe tecnico (arXiv 2612.47240): https://arxiv.org/abs/2612.47240
- Segundo articulo arXiv referenciado en tags: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Research sobre Dory2.0: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto completo de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
