# lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288 es un checkpoint cuantizado de forma agresiva del modelo MoE DeepSeek-V4.1-Flash-1214-Uncensored (552B parametros totales, 37B activos, 40 capas y 384 expertos por capa), publicado por el usuario lindend. Su rasgo diferencial es el uso de la tecnica Spiky-MoE junto con un atlas canonico de 47 especialidades para reasignar el presupuesto de bits hacia dominios STEM, medicina, derecho y finanzas, en lugar de repartirlo de forma uniforme entre conocimiento general.

El checkpoint poda 96 expertos por capa (de 384 a 288) y codifica 98 expertos por capa a 4.00 bpw desde los pesos MXFP4 originales, dejando la cola restante en precision mixta de 1.75 a 2.70 bpw. El resultado es un formato Sushi STQ de 131.5 GiB (141.2 GB en disco) disenado para ejecutarse integramente en memoria unificada de Apple Silicon, con decodificacion especulativa DSpark MTP de 3 etapas.

Es relevante porque demuestra una via practica para servir modelos MoE de escala muy grande en hardware de consumo profesional (Mac Studio de 192 GB o superior) sin sacrificar precision en dominios cientificos criticos, manteniendo el backbone general de ingles intacto (0 de 50 expertos generales podados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso), 40 capas, 384 expertos por capa en el modelo base |
| Parametros totales | 552B (modelo base); no disponible el recuento exacto tras la poda |
| Parametros activos | 37B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sushi STQ con precision mixta: 4.00 bpw en 98 expertos por capa, 1.75-2.70 bpw en la cola; tronco a 6.0 bpw; formato pair1-w16-v1 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (87 shards), layout canonico sin trocear, diseno Sushi STQ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa, 552B parametros totales y 37B activos. Sobre esa base, el checkpoint aplica una cuantizacion selectiva por experto: se eliminan los 96 expertos de menor utilidad por capa (cola no-STEM), se codifican 98 expertos por capa a 4.00 bpw directamente desde los pesos MXFP4 nativos (aproximadamente el 99% de la precision original) y se mantienen los 190 expertos restantes en precision mixta STQ de 1.75 a 2.70 bpw. Los 50 expertos principales del backbone general de ingles no se podan, lo que segun el autor evita bucles de formato Markdown o degradacion de tablas.

La asignacion de bits se guia mediante un atlas canonico de 47 especialidades (25 especialidades medicas, 13 campos STEM, derecho y finanzas) y un fichero `expert_usage.json` que permite fijar en RAM los expertos STEM de mayor utilidad en equipos con menos memoria. El checkpoint incluye decodificacion especulativa DSpark MTP de 3 etapas con profundidad configurable (5 a 8), y el tronco se codifica a 6.0 bpw. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Razonamiento cientifico y tecnico reforzado en medicina (25 especialidades), STEM (13 campos), derecho y finanzas, gracias a la concentracion de bits en esos expertos.
- Generacion de codigo y matematicas cuantitativas, con velocidades medidas de 97.2 a 104.8 tok/s en generacion de codigo.
- Decodificacion especulativa DSpark MTP de 3 etapas con profundidad 5 a 8.
- Ejecucion en memoria unificada de Apple Silicon mediante Sushi, con paralelismo tensorial por RDMA Thunderbolt 5 entre varios Macs.
- Modelo "uncensored" heredado del base: sin filtros de rechazo en el modelo original.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Razonamiento clinico y farmacologico: el checkpoint concentra 4.00 bpw en expertos medicos y en una consulta real de farmacologia/oftalmologia el 73% de los enrutamientos (11 de 15) cayeron en la corona STEM, lo que lo hace adecuado para asistencia en consultas medicas con hardware local.
- Generacion de codigo en estaciones de trabajo Apple: con 97.2 a 104.8 tok/s en generacion de codigo y ejecucion 100% en RAM, es viable como asistente de programacion interactivo en un Mac Studio de 192 GB o superior.
- Analisis matematico y regulatorio: el autor reporta 85.1 tok/s en matematicas cuantitativas y regulatorias, util para calculo financiero o normativo en entornos con requisitos de privacidad.
- Investigacion STEM sin conexion: al ejecutarse integramente en memoria unificada sin lecturas de SSD (0.0 MB/s), permite trabajar con datos sensibles de laboratorio o ingenieria en equipos aislados.
- Despliegue en cluster de Macs: mediante Sushi v1.10.0+ y RDMA Thunderbolt 5 (por ejemplo 7:7:4 sobre 64+64+48 GB) se puede servir el modelo en paralelo tensorial para varios usuarios o tareas concurrentes.
- Ajuste de especialidad bajo demanda: el toolkit Spiky-MoE y el atlas de 47 especialidades permiten reconstruir el checkpoint con otro reparto de bits (por ejemplo, oncologia computacional y quimica organica) para nichos concretos.
- Evaluacion de tecnicas de cuantizacion por experto: como referencia reproducible para investigadores que comparan asignacion uniforme frente a asignacion guiada por utilidad en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de rendimiento en hardware real:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion en codigo | 97.2 - 104.8 tok/s |
| Velocidad en matematicas cuantitativas/regulatorias | 85.1 tok/s |
| Media de suite de 5 prompts | 82.2 - 84.7 tok/s |
| Media de sonda clinica de 25 especialidades | 74.0 tok/s |
| Lecturas de SSD | 0.0 MB/s (100% residente en RAM) |
| Concentracion de enrutamiento en corona STEM | 73% (11/15) en consulta clinica real |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 128.9 GB de RAM cableada para el checkpoint (131.5 GiB), mas las tablas Engram estaticas de unos 190 GB si no se reutilizan desde otro directorio.
- GPU recomendadas: Apple Silicon con memoria unificada de 192 GB, 256 GB o 512 GB (Mac Studio); en equipos de 64 a 128 GB Sushi fija los expertos STEM de mayor utilidad y transmite la cola fria desde NVMe.
- Clusters: configuraciones verificadas de 64+64+48 GB (176 GB, reparto 7:7:4) mediante RDMA Thunderbolt 5; tambien 2x96 GB (9,9) o 3x64 GB (6,6,6).
- Cabe en GPU de consumo: no en tarjetas graficas convencionales; el formato esta orientado a Apple Silicon con Sushi.
- Opciones de despliegue: Sushi v1.10.0+ (`sushi serve`), con `--engram-dir`, `--engram-resident-scales`, `--mtp-min-depth 5 --mtp-max-depth 8`; el checkpoint es canonico y sin trocear, y Sushi lo divide automaticamente al cargar.
- Latencia y throughput: 74 a 105 tok/s segun tarea en el cluster de 176 GB; no disponible la latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (base) | 552B totales / 37B activos | no disponible | MIT | Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | no disponible | no disponible | Hugging Face (incluye tablas Engram) |
| Este checkpoint (Spiky MAX-STEM 288) | 552B base, 288/384 expertos por capa | no disponible | MIT | Hugging Face, 141.2 GB |

Frente al base sin cuantizar, este checkpoint reduce el tamano a 141.2 GB en disco a cambio de podar 96 expertos por capa y concentrar precision en STEM. Frente a la variante Sushi STQ de 2.7 bpw, ofrece 4.00 bpw en la corona STEM a costa de un mayor tamano y de requerir las tablas Engram por separado.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La poda de 96 expertos por capa puede degradar dominios fuera de STEM, derecho y finanzas (cultura general, trivia, conversacion no tecnica).
- El modelo base es "uncensored": no aplica filtros de rechazo, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion no evaluado: no hay benchmarks de fidelidad ni de tasas de error publicados.
- Requiere hardware Apple Silicon de alta memoria o un cluster con RDMA Thunderbolt 5; no es desplegable en GPUs NVIDIA convencionales con los formatos indicados.
- Las tablas Engram (190 GB) no estan incluidas; hay que apuntar `--engram-dir` a otro repositorio o duplicarlas.
- El recuento de parametros del checkpoint tras la poda no esta verificado y no debe inferirse del tamano del repositorio.
- Las metricas de velocidad proceden de un unico entorno de pruebas del autor y no han sido replicadas de forma independiente.
- La licencia MIT del checkpoint deriva del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Toolkit Spiky-MoE: https://github.com/lindendoss/spiky-moe
- Atlas de 47 especialidades: https://huggingface.co/datasets/lindend/spiky-moe-atlas
- Variante Sushi STQ 2.7 bpw (tablas Engram): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
