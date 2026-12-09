# BunkerOfficial/Fern-LS2

## Resumen

Fern-LS2 (Fern Looping System 2) es un verificador de memoria local de Tier-1 desarrollado por BunkerOfficial para el sistema Fern (`fern-memory`). Se construye sobre el modelo base ByteDance/Ouro-1.4B, un transformer con mecanismo de bucles (looped transformer) de 1.400 millones de parametros, al que se anaden adaptadores LoRA por bucle y cabezas de memoria especializadas. Su funcion no es la generacion de texto libre, sino la verificacion de hechos multi-salto sobre archivos indexados (codigo, documentos y sesiones previas de agentes), citando los pasajes exactos que sustentan cada respuesta.

El modelo resuelve un problema concreto en el contexto de agentes de codificacion: cuando un agente necesita recuperar informacion de un archivo de memoria de gran tamano, Fern-LS2 decide si la evidencia existe, la localiza y la cita, o bien devuelve `UNKNOWN` cuando el archivo carece de sustento suficiente. Esta abstención calibrada es una de sus caracteristicas diferenciales frente a modelos de recuperacion convencionales, que tienden a alucinar respuestas ante consultas sin evidencia.

La relevancia actual de Fern-LS2 radica en su especializacion para contextos largos (hasta 262k tokens en las evaluaciones publicadas) y en su integracion con el protocolo MCP para arneses de agentes de codificacion. Frente a su predecesor Fern-LS1, mejora notablemente en consultas parafraseadas (40/48 frente a 26/48) y en resolucion de conflictos multi-salto sobre archivos largos (55,5% de media frente al 38% de LS1 a 262k tokens). Se distribuye bajo licencia Apache-2.0 en formato safetensors de aproximadamente 2,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre ByteDance/Ouro-1.4B, con adaptadores LoRA por bucle y cabezas de memoria |
| Parametros totales | 1.400 millones (modelo base Ouro-1.4B); adaptadores LoRA adicionales con rank=12 en 4 bucles |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 262k tokens en las evaluaciones publicadas (no se especifica el maximo arquitectonico exacto) |
| Tipos de cuantizacion | safetensors en precision completa (~2,8 GB); fallback FP8 (~1,6 GB) mediante Fern-LS1, no del propio LS2 |
| Idiomas soportados | ingles (tag `en` en la model card; el campo de idiomas de Hugging Face figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`Fern-LS2.safetensors` + `config.json`, sin pickle) |

## Arquitectura y entrenamiento

Fern-LS2 parte del backbone ByteDance/Ouro-1.4B, un transformer con mecanismo de bucles (looped transformer) en el que las capas se reutilizan iterativamente para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Sobre este backbone se anaden adaptadores LoRA por bucle (`rank=12`, `num_loops=4`) aplicados a las proyecciones `q`, `v`, `o`, `gate`, `up` y `down`, lo que permite especializar cada iteracion del bucle en una fase distinta del razonamiento de verificacion.

El modelo incorpora cabezas de memoria dedicadas: `d_fast=512`, `d_slow=256`, cabeza de eleccion, cabeza de span, cabeza de estado, cabeza de multi-evidencia y una cabeza de parada con optimal stopping, ademas de un `unk_bias` calibrado que gobierna la abstitucion. Esta combinacion esta disenada especificamente para la tarea de verificacion con citas, no para generacion abierta. El checkpoint se distribuye en safetensors puro (`Fern-LS2.safetensors`, ~2,8 GB) junto con `config.json`, sin componentes pickle. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Verificacion de hechos multi-salto sobre archivos indexados de codigo, documentos y sesiones pasadas de agentes.
- Citacion de pasajes exactos de soporte para cada respuesta emitida.
- Abstitucion calibrada: devuelve `UNKNOWN` cuando el archivo no contiene evidencia suficiente (11/12 casos no respondibles rechazados en la sonda publicada).
- Resolucion de conflictos temporales: los hechos mas recientes prevalecen sobre los antiguos (42/48 en la sonda de sobrescritura temporal).
- Manejo de consultas parafraseadas (40/48 correctas y citadas en la sonda de 41k tokens).
- Procesamiento de contextos largos, con evaluaciones hasta 262k tokens.
- Integracion con el protocolo MCP y con arneses de agentes de codificacion a traves de `fern-memory`.
- Soporte de recuperacion hibrida densa y lexica en combinacion con el verificador.
- Capacidad de parada optima (optimal stopping) para decidir cuando dejar de buscar evidencia.

## Casos de uso

- Verificacion de memoria en agentes de codificacion: el modelo se invoca como Tier-1 para comprobar si un hecho recuperado de sesiones previas esta respaldado por el archivo indexado, citando el pasaje exacto y evitando que el agente opere sobre informacion alucinada.
- Atencion al cliente con base de conocimiento auditada: dada una consulta multi-turno, Fern-LS2 localiza el pasaje que la responde en la documentacion indexada y devuelve la cita, o `UNKNOWN` si la base no cubre la pregunta, lo que permite respuestas trazables.
- Asistentes de investigacion sobre corpus largos: con soporte de hasta 262k tokens evaluados, puede rastrear hechos que requieren combinar dos o mas pasajes distantes en el tiempo o en el documento (multi-hop).
- Auditoria de documentacion tecnica: la sonda de sobrescritura temporal (87,5% correcta y citada) lo hace adecuado para detectar que version de un hecho es la vigente cuando el corpus contiene actualizaciones contradictorias.
- Pipelines de CI/CD con memoria de repositorio: integrado via `fern-memory` y MCP, permite que agentes de codificacion consulten decisiones pasadas, issues o commits indexados y citen la evidencia antes de proponer cambios.
- Sistemas RAG con control de abstitucion: como verificador de segunda etapa sobre recuperaciones densas y lexicas, filtra respuestas sin evidencia y reduce falsos positivos en produccion.
- Gestion de conocimiento interno: sobre archivos de documentacion corporativa indexados, responde consultas parafraseadas (83,3% correctas y citadas en la sonda de 41k tokens) manteniendo la trazabilidad de la fuente.

## Benchmarks y rendimiento

MemoryAgentBench, resolucion de conflictos (50 preguntas por celda, 4 bucles):

| Longitud del archivo | Precision single-hop | Precision multi-hop |
|---|---:|---:|
| 6k tokens | 94% (47/50) | 68% (34/50) |
| 32k tokens | 94% (47/50) | 58% (29/50) |
| 64k tokens | 92% (46/50) | 52% (26/50) |
| 262k tokens | 90% (45/50) | 44% (22/50) |
| **Media** | **92,5%** | **55,5%** |

Sondas de citacion, temporal, parafraseo y abstitucion (cuatro pasadas):

| Evaluacion | Resultado |
|---|---|
| Sonda de citacion multi-hop parafraseada (41k tokens) | 40/48 (83,3%) correctas y citadas (frente a 26/48 en Fern-LS1) |
| Sonda de sobrescritura temporal (41k tokens) | 42/48 (87,5%) correctas y citadas |
| Sonda principal de citacion 2-hop (41k tokens) | 32/48 correctas y citadas; ambos hechos recuperados en 34/48 |
| Sonda de abstitucion | 11/12 (91,7%) no respondibles rechazadas; 12/12 (100,0%) respondibles retenidas |

No se han publicado resultados en benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: aproximadamente 2,8 GB solo para los pesos, mas overhead de activaciones y cabezas de memoria; se recomienda al menos 6-8 GB de VRAM para uso comodo con contexto largo.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para el checkpoint completo; en entornos de servidor, A100 o H100 no son necesarias pero permiten mayor throughput y contextos mas largos.
- Cabe en GPU consumer: si, dado el tamano de 1.400 millones de parametros y los ~2,8 GB de pesos.
- Opciones de despliegue: `fern-memory` (via `uv tool install fern-memory --torch-backend=auto`), descarga manual con `hf download` y variable `FERN_LS2_CKPT` para uso offline; fallback a Fern-LS1 en FP8 (~1,6 GB) mediante `FERN_VERIFIER=ls1` si la VRAM es limitada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS2 | 1,4B | hasta 262k tokens evaluados | Verificador de memoria con citas y abstitucion | Apache-2.0 | Hugging Face + `fern-memory` |
| Fern-LS1 | no disponible (backbone Ouro-1.4B) | no disponible | Verificador de memoria Tier-1, FP8 ~1,6 GB | Apache-2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | 1,4B | no disponible en esta ficha | Modelo base con looped transformer | no disponible en esta ficha | Hugging Face |

Frente a Fern-LS1, LS2 mejora en consultas parafraseadas (40/48 frente a 26/48) y en resolucion de conflictos a 262k tokens (44% frente a 38%), manteniendo la abstitucion calibrada. No se dispone de datos de benchmarks comparables con otros verificadores de memoria de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en verificacion y recuperacion con citas; no esta disenado para generacion de texto abierta, codigo o matematicas.
- Idioma principal el ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Precision multi-hop del 55,5% de media y 44% a 262k tokens: en contextos muy largos, mas de la mitad de las consultas multi-salto no se resuelven correctamente, lo que exige supervision humana en flujos criticos.
- Riesgo de falsos negativos por la abstitucion: aunque rechaza el 91,7% de las no respondibles, puede descartar evidencia valida en casos limite.
- Requiere el ecosistema `fern-memory` y, para uso completo, integracion con MCP; no es un modelo autonomo de proposito general.
- La carga del backbone Ouro-1.4B esta fijada a un commit concreto; `FERN_TRUST_REMOTE_CODE=0` desactiva la carga, lo que puede romper la integracion si no se gestiona.
- El fallback de bajo VRAM (~1,6 GB FP8) corresponde a Fern-LS1, no a LS2, por lo que en equipos muy limitados se pierde la mejora de LS2.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Ouro-1.4B debe verificarse por separado para confirmar compatibilidad.
- No se han publicado datos de sesgos, robustez adversarial ni evaluaciones fuera del dominio de memoria y recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS2
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B
- Predecesor Fern-LS1: https://huggingface.co/BunkerOfficial/Fern-LS1
- Sitio oficial de Fern: https://www.coelfern.com
- Paquete PyPI `fern-memory`: https://pypi.org/project/fern-memory/
