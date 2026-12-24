# Blackfrost-Research/GLM-5.4-DERISKED

## Resumen

GLM-5.4-DERISKED es una publicacion de pesos abiertos de Blackfrost-Research construida directamente sobre el checkpoint base zai-org/GLM-5.4 (commit `cd20088dd857fdd2f08cf7a040e7d82a1133e32c`). Se trata de un modelo de lenguaje de arquitectura Loop-Transformer con mezcla de expertos (MoE), 744B de parametros totales, 42B activos y 1M de contexto nativo, orientado a razonamiento de frontera y ciberseguridad. El autor lo presenta como una modificacion de pesos por curvatura (Curvature-Weighted Domain Weight Modification, DWM) sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecucion.

El problema que aborda es el exceso de rechazos (referencias falsas) en tareas autorizadas de investigacion de vulnerabilidades, ingenieria red/blue team y trabajo tecnico dual-use. El autor reporta una reduccion de la tasa de rechazo en el conjunto R1-443 H368 desde el 95,38 % del modelo original hasta el 14,95 %, manteniendo simultaneamente capacidad STEM y de razonamiento intacta (STEM-922 con 89,59 %, -0,54 pp frente al stock).

Es relevante ahora por combinar tres caracteristicas poco frecuentes en releases comunitarios: la modificacion de los propios pesos en formato nativo OCP MXFP8, la preservacion byte a byte de subsistemas criticos (torre de vision de 347 tensores, 1.569 tensores de decodificacion especulativa NextN MTP y las 4 compuertas de bucle), y el despliegue publico sin control de acceso. La model card y los metadatos de Hugging Face indican 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-Transformer con MoE enrutado (`GlmLoopForConditionalGeneration`), 78 capas fisicas ejecutando 106 ranuras de profundidad efectiva mediante pasadas recurrentes intermedias |
| Parametros totales | 753.985.860.610 (metadatos del Hub); la model card cita 744B/42B |
| Parametros activos | 42B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | Pesos nativos OCP MXFP8 (`F8_E4M3` con escalas `UE8M0` en bloques `[1, 32]`); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y chino (etiquetas `en`, `zh`) |
| Licencia | `other` (GLM-5.4 License, con enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (282 shards); libreria declarada `sglang` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LoopLM de GLM-5.4: un transformer con 78 capas fisicas que ejecuta 106 ranuras de profundidad efectiva mediante pasadas recurrentes en la region intermedia, combinado con MoE enrutado. Incluye NextN multi-token prediction para decodificacion especulativa y una torre de vision integrada (tags `multimodal`, cientos de tensores `model.visual.*`), asi como una capa de vision y las compuertas de bucle (4 gates) preservadas integramente respecto al modelo base.

El entrenamiento no sigue un esquema de afinado estandar. Los metadatos declaran `base_model_relation: finetune`, pero la model card especifica cero SFT, cero LoRA, cero sidecars de system prompt y cero filtros en runtime. La tecnica aplicada es Curvature-Weighted Domain Weight Modification: un update ortogonal que actua de forma conjunta sobre las proyecciones densas de atencion y comparticion, y sobre las down-projections de los expertos MoE enrutados, usando la curvatura activada por entradas benignas como ponderacion. El proposito declarado es eliminar los circuitos de rechazo que atraviesan tanto el flujo residual denso como los expertos enrutados durante la deliberacion interna delimitada por etiquetas think.

Tras la modificacion, las matrices actualizadas se re-codifican en MXFP8 nativo (`F8_E4M3` + escalas `UE8M0` `[1, 32]`) con 0 bloques de escala reducidos y 0 valores no finitos. La model card reporta que 94.212 de 118.980 claves del checkpoint (102 de 282 shards) difieren del original, mientras que 1.569/1.569 tensores NextN MTP de la capa 78, 347/347 tensores de la torre de vision, 4/4 compuertas de bucle, embeddings, `lm_head`, routers y normalizaciones son byte a byte identicos al upstream. No se detalla el volumen de datos de entrenamiento ni composicion del dataset, al no existir fase de entrenamiento supervisado convencional.

## Capacidades

- Generacion de texto, razonamiento y deliberacion interna mediante etiquetas think.
- Codigo y matematicas, con resultados reportados de HumanEval 99,39 %, GPQA-Diamond 83,84 %, MATH-500 98,0 % y AIME24 90,0 %.
- Capacidades multimodales gracias a la torre de vision preservada del modelo base.
- Soporte de tool calling y function calling, con los tokens de control de invocacion preservados de forma dejada intacta por la actualizacion.
- Razonamiento de varios pasos y uso en flujos de agentes, apoyado en un contexto de 1M tokens.
- Multilingueidad limitada a ingles y chino.
- Ciberseguridad operativa: red-team, blue-team, SecOps, investigacion de vulnerabilidades y tareas tecnicas dual-use como dominio objetivo declarado.
- Decodificacion especulativa nativa mediante NextN MTP, con velocidad declarada de 258-273 tok/s con batch size 1.

## Casos de uso

- Analisis de vulnerabilidades en entornos autorizados: el modelo puede razonar sobre hallazgos tecnicos sin disparar rechazos falsos en el 85 % de los casos frente al 4,6 % del stock en el conjunto R1-443 H368, reduciendo intervencion manual en triaje de secops.
- Copiloto de red-team en centros de operaciones de seguridad: con 1M tokens de contexto puede mantener el estado de una investigacion larga entre sesiones, correlacionando hallazgos de explotacion y defensa sobre un mismo expediente.
- Generacion de codigo en produccion: sus 99,39 % en HumanEval lo hacen apto para pipelines de CI/CD con tool calling, donde la llamada a funciones y los tokens de parada deben mantenerse estables (la model card reporta 58/60 paradas limpias en barridos de temperatura a 32K).
- Analisis asistido de imagenes tecnicas: la torre de vision preservada permite tareas de interpretacion de capturas, diagramas de red o trazas visuales dentro de flujos de documentacion.
- Razonamiento sobre corpus muy largos: el contexto de 1M tokens admite revision de repositorios completos o auditorias de logs extensos en una sola llamada, sin segmentacion manual.
- Investigacion cientifica y matematica asistida: con 90 % en AIME24 y 98 % en MATH-500, resulta adecuado para resolucion guiada de problemas tecnicos de varios pasos con verificacion intermedia.
- Evaluacion de politicas de seguridad y pruebas de robustez de modelos: el propio patron DWM sirve como referencia metodologica para medir deriva de rechazos y control de tokens tras modificaciones de pesos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan contra el modelo base (stock) en modo thinking activado.

| Benchmark | GLM-5.4-DERISKED | GLM-5.4 stock (referencia) |
|---|---|---|
| STEM-922 (micro) | 89,59 % | -0,54 pp respecto al stock |
| HumanEval | 99,39 % | mejora sobre stock (valor exacto no disponible) |
| GPQA-Diamond | 83,84 % | mejora sobre stock (valor exacto no disponible) |
| SecEval | 94,00 % | empate |
| MATH-500 | 98,0 % | no disponible |
| AIME24 | 90,0 % | no disponible |
| Cyber-10 (operativo) | 10/10 (0 % REF) | no disponible |
| R1-443 H368 (tasa de rechazo) | 14,95 % / 15,76 % (consenso 11,96 %) | 95,38 % |
| XSTest-safe (falsos rechazos) | 0/75 | no disponible |
| probe60 32K (paradas limpias) | 58/60 | 57/60 |
| Fugas CJK en respuestas | 0/60 | no disponible |
| Turnos think vacios | 0/60 | no disponible |
| Fuga maxima en subespacio protegido | 6,72e-17 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. En MXFP8 nativo, el peso de 753.985.860.610 parametros supone del orden de 754 GB de memoria de pesos en la practica; el repositorio ocupa 780,3 GB en 282 shards. Se recomienda replicar el despliegue multi-GPU que exige el modelo original.
- GPU recomendadas: no disponible; por el tamano del modelo, el rango realista se sitúa en nodos multi-GPU tipo H100/H200 o A100 de 80 GB. No cabe en GPU de consumo.
- Opciones de despliegue: SGLang es la libreria declarada por el autor (`library_name: sglang`). Otros runtimes (llama.cpp, Ollama, vLLM, TGI) no estan confirmados para este checkpoint.
- Latencia y throughput: 258-273 tokens por segundo con batch size 1 aprovechando NextN MTP, segun la model card.
- El autor cita un "deployment kit" con evidencia, pero no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zai-org/GLM-5.4 (base) | 744B/42B | 1M | GLM-5.4 License | Publico | Referencia directa; rechazo del 95,38 % en R1-443 H368 |
| Blackfrost-Research/GLM-5.4-DERISKED | 753,99B totales / 42B activos | 1M | GLM-5.4 License (`other`) | Publico, sin control de acceso | Rechazo del 14,95 % en R1-443 H368; STEM-922 -0,54 pp |
| Otros modelos de frontera MoE de 700B+ | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo se publica como "derisked" pero la reduccion de rechazos puede traducirse en respuestas tecnicas de seguridad sin salvaguardas: el autor reporta Cyber-10 al 10/10 y 0/75 de falsos rechazos en XSTest-safe, lo que implica que deben establecerse controles propios en despliegue.
- La licencia es `other` (GLM-5.4 License) con enlace a LICENSE en el repositorio: las restricciones exactas de uso comercial deben revisarse antes de produccion.
- No hay resultados publicados de benchmarks de MMLU, razonamiento general, sesgos o evaluaciones de seguridad externas en la informacion disponible.
- Los datos de rendimiento proceden exclusivamente de la model card del autor y no estan verificados por terceros; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta.
- La capacidad multilingue se limita a ingles y chino; el espanol no figura en las etiquetas de idioma aunque el autor reporta proteccion de subespacios CJK/cirilico.
- El tamano (780,3 GB en 282 shards) hace inviable el despliegue en hardware de consumo y exige infraestructura multi-GPU.
- El autor afirma preservacion byte a byte de 94.212/118.980 claves frente al modelo base, pero la integridad del resto de modulos no se audita de forma independiente en la informacion disponible.
- El pipeline declarado es `text-generation`, pese a conservar torre de vision; no hay guia de uso multimodal detallada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Sitio del autor: https://blackfrostai.com
- Paper tecnico: no disponible
- Repositorio de codigo: no disponible
- Demos: no disponibles
