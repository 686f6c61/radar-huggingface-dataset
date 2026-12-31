# badoot/ztd-primary-e4b-v2

## Resumen

`ztd-primary-e4b-v2` (denominado «Sage» en la model card) es un ajuste fino orientado a tool calling y agentes desarrollado por el usuario `badoot` a partir de `google/gemma-4-E4B-it`. Se distribuye como un unico archivo GGUF cuantizado en `Q4_K_M` de 5,2 GB y esta pensado para ejecucion local sin conexion (air-gapped) y sin coste de API, dentro del marco de gobernanza criptografica ZTD (Zero Trust Data) del proyecto `zerotrustdata/ztd`.

El modelo se presenta como agente «soberano» de 4B parametros para tareas de DevOps y seguridad, con enfasis en generacion valida de llamadas a herramientas (0 completaciones invalidas en la suite reportada). La relevancia declarada por el autor es que un modelo local pequeno, tras post-entrenamiento especifico, supera a modelos hospedados mucho mayores en su suite `default-suite@1.49.0` (83/104, 79,8 % frente a 74/104, 71,2 % del Gemma base), con un coste de API de 0 USD por cada 100 tareas.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; no se dispone de detalles adicionales verificables sobre hiperparametros, composicion del dataset de ajuste ni resultados en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-E4B-it`; detalles internos no disponibles) |
| Parametros totales | 4B (segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (32768 tokens, segun el ejemplo de despliegue con `--inference-llamacpp-ctx-size=32768`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unico artefacto publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (relacion `finetune`), un transformer decoder-only de 4B parametros. No se publican en la informacion disponible detalles sobre el numero de capas, atencion, ventana de contexto original ni si incorpora mecanismos híbridos o de atencion lineal; el contexto operativo documentado es de 32K tokens mediante `llama.cpp`.

El post-entrenamiento se describe como «SMPO + governed trace post-training», es decir, ajuste sobre trazas gobernadas generadas por el propio sistema ZTD, con el dataset `badoot/ztd-datasets`. No se especifica numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o decodificacion especulativa. Tampoco se detalla el procedimiento de cuantizacion mas alla del resultado `Q4_K_M` (5,2 GB) y su SHA-256 (`0448c3ab5b527a4e3cf8196c67e4a33e2496b8dab4adce2eb2794e546e0eef26`).

## Capacidades

- Generacion de texto en ingles orientada a tareas de agentes y DevOps.
- Tool calling / function calling como capacidad principal, con 0 completaciones invalidas reportadas en la suite de evaluacion del autor.
- Ejecucion de agentes y razonamiento multi-paso dentro del marco ZTD.
- Soporte de contexto de 32K tokens para trazas y conversaciones multi-turno.
- Integracion con el stack `zerotrustdata/ztd` (gobernanza criptografica, procedencia, observador).
- Ejecucion 100 % local y offline (air-gapped) mediante `llama.cpp`.
- Capacidades de vision, audio o modo think: no disponibles en la informacion publicada.

## Casos de uso

- Automatizacion DevOps local: el modelo gestiona planes de despliegue y llamadas a herramientas CLI dentro de un entorno aislado, con contexto de 32K tokens para incluir logs y configuracion.
- Orquestacion de agentes en entornos air-gapped: se ejecuta en una sola GPU de 8-16 GB sin dependencia de APIs externas, lo que permite desplegar workflows de agentes en redes sin salida a internet.
- Generacion de llamadas a herramientas en pipelines de seguridad: la tasa de 0 completaciones invalidas en la suite del autor reduce la necesidad de validadores adicionales sobre el JSON de las tool calls.
- Gobernanza y procedencia de inferencias: al integrarse con `ztd operator`, permite registrar y verificar trazas de ejecucion con quorum post-cuantico, util en auditorias de cumplimiento.
- Asistente de operaciones en entornos regulados: al ser Apache 2.0 y ejecutarse localmente, se puede desplegar en infraestructura propia donde no se permiten servicios hospedados.
- Prototipado de bajo coste: con coste de API 0 USD y cuantizacion Q4_K_M de 5,2 GB, sirve para evaluar agentes tool-calling en portatiles o estaciones con GPU consumer.
- Evaluacion comparativa en investigacion: como baseline local frente a modelos hospedados en la suite `default-suite@1.49.0` descrita por el autor.

## Benchmarks y rendimiento

Resultados reportados por el autor en `default-suite@1.49.0` (consenso 3-de-5 en vivo):

| Modelo | Parametros | Tasa de aprobados | Completaciones invalidas | Coste API / 100 tareas |
|---|---|---|---|---|
| `ztd-primary-e4b-v2` (local Q4_K_M) | 4B | 83/104 (79,8 %) | 0 | 0,00 USD |
| `MiniMax-M3.1-Flash` (hospedado) | Hospedado | 81/104 (77,9 %) | 5 | API hospedada |
| `Qwen4-35B-A3B` (hospedado) | 35B MoE | 78/104 (75,0 %) | 2 | 0,055 USD |
| `GPT-6.1-Terra` (hospedado) | Hospedado | 78/104 (75,0 %) | 0 | API hospedada |
| `Nemotron-3.5-Super-VL` (hospedado) | Hospedado | 77/104 (74,0 %) | 0 | API hospedada |
| `GPT-OSS-120B` (hospedado) | 120B | 74/104 (71,2 %) | 2 | API hospedada |
| `gemma-4-E4B-it` base (local, sin ajuste) | 4B | 74/104 (71,2 %) | 0 | 0,00 USD |
| `Grok-4.20` (hospedado) | Hospedado | 72/104 (69,2 %) | 0 | API hospedada |

El autor reporta una mejora de +8,65 pp sobre el Gemma base (IC 95 % [+0,96, +16,35], McNemar exacto p = 0,0490). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,2 GB de pesos en Q4_K_M; el autor indica un rango operativo de ~6,0-7,5 GiB con contexto de 32K.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor menciona «single 8-16 GB consumer GPU».
- Cabe en GPU consumer: si, en tarjetas de 8 GB en adelante (por ejemplo, RTX 3060 Ti/4060 Ti 8 GB o superiores); no se especifican modelos concretos probados.
- Opciones de despliegue: `llama.cpp` mediante el comando `ztd operator start` con `--inference-llamacpp-*`; tambien es desplegable en cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ztd-primary-e4b-v2` | 4B | 32K | 83/104 (79,8 %) | Apache 2.0 | GGUF en HF, local |
| `google/gemma-4-E4B-it` | 4B | no disponible | 74/104 (71,2 %) | Apache 2.0 (modelo base) | HF |
| `Qwen4-35B-A3B` | 35B MoE | no disponible | 78/104 (75,0 %) | no disponible | hospedado |
| `GPT-OSS-120B` | 120B | no disponible | 74/104 (71,2 %) | no disponible | hospedado |

La comparativa se limita a los datos de la suite del autor; no hay resultados comparativos en benchmarks publicos independientes.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Los unicos resultados de rendimiento provienen de la suite propietaria del autor (`default-suite@1.49.0`) y no han sido validados por terceros.
- Riesgo de alucinacion no evaluado en la informacion disponible; el enfasis en tool calling no garantiza correccion semantica de las llamadas.
- El modelo esta acoplado al marco ZTD (`zerotrustdata/ztd`) para sus casos de uso de gobernanza; fuera de ese ecosistema las ventajas declaradas no son verificables.
- La model card no documenta sesgos conocidos ni datos de entrenamiento detallados, lo que dificulta evaluar riesgos de seguridad.
- El autor declara compatibilidad de licencia Apache 2.0 con `google/gemma-4-E4B-it`; conviene verificar los terminos reales del modelo base antes de uso comercial en produccion.
- Un unico artefacto GGUF Q4_K_M: no hay versiones en precision completa ni otras cuantizaciones publicadas, lo que limita el ajuste calidad/rendimiento.
- No se reportan latencias ni throughput, por lo que no se puede estimar capacidad de produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/badoot/ztd-primary-e4b-v2
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Repositorio de codigo: https://github.com/zerotrustdata/ztd
- Leaderboard: https://opendevops.ai/
- Dataset: https://huggingface.co/datasets/badoot/ztd-datasets
