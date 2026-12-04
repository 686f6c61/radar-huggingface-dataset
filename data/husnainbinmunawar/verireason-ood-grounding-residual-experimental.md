# husnainbinmunawar/verireason-ood-grounding-residual-experimental

## Resumen

VeriReason OOD source-grounding residual candidate es un modulo experimental de ajuste fino publicado por el usuario husnainbinmunawar, orientado a mejorar el grounding de fuentes en tareas de inferencia de lenguaje natural (NLI) sobre el dataset FEVER. No se trata de un modelo de lenguaje generativo completo, sino de una red residual pequeña denominada `GroundingResidual` que se entrena sobre un flagship congelado de la familia VeriReason y que modifica sus decisiones de clasificacion cuando se dispone del titulo de la pagina de evidencia.

El problema que aborda es la degradacion de rendimiento fuera de distribucion (OOD) en verificacion de hechos: el flagship original cae a una precision de 0,298 sobre FEVER 2.0 cuando solo se le proporciona contexto de titulo, y este residual eleva esa cifra hasta 0,539. El entrenamiento se realizo sobre las 145.449 afirmaciones oficiales de entrenamiento de FEVER y la seleccion de la fuerza del residual se hizo exclusivamente sobre el split de desarrollo oficial de 19.998 filas, dejando intacto el split de 1.174 filas de FEVER 2.0 hasta la evaluacion final.

La relevancia es metodologica: documenta un protocolo estricto de evaluacion OOD con verificacion de hash, artefactos reproducibles y sin redistribucion de datos fuente. El repositorio es de tamano practicamente nulo (0,0 GB) y el modelo esta marcado como experimental, sin pipeline definido ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual `GroundingResidual` sobre flagship VeriReason congelado (no disponible el detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria declarada: pytorch) |

## Arquitectura y entrenamiento

El componente es una red residual denominada `GroundingResidual` que se aplica sobre un flagship VeriReason congelado (evidence-refined). El residual se entrena para corregir la decision del modelo base cuando se dispone del titulo de la pagina de evidencia como contexto adicional. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas ni el numero de parametros del residual.

El entrenamiento utilizo las 145.449 afirmaciones oficiales del split de train de FEVER con contexto de titulo de pagina de evidencia. La fuerza del residual se selecciono unicamente sobre el split de desarrollo oficial de 19.998 filas, y el split de 1.174 filas de FEVER 2.0 se mantuvo sin tocar hasta la evaluacion OOD final. El autor declara verificacion local y de recarga remota con hash SHA-256 del checkpoint (`302e35887014d570d092c01f3f39d30dc67a96161a7084e68b3467e7855f4fd5`) y confirma que el flagship VeriReason existente permanece sin cambios. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion NLI de afirmaciones con contexto de titulo de pagina de evidencia.
- Grounding de fuentes a nivel de pagina (no de frase ni de span humano).
- Mejora de calibracion: reduce ECE de 0,242 a 0,158 y NLL de 1,304 a 1,063 en FEVER 2.0 con contexto de titulo.
- Robustez OOD: mantiene comportamiento no regresivo en claim-only OOD, clasificacion SNLI intacta, decisiones de stress y metricas de tokens de evidencia.
- No soporta generacion de texto, tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Verificacion de hechos en pipelines de moderacion de contenido: el residual eleva la precision sobre FEVER 2.0 de 0,298 a 0,539 cuando solo se dispone del titulo de la pagina de evidencia, lo que permite filtrar afirmaciones con contexto limitado en entornos de produccion.
- Auditoria de sistemas de retrieval aumentado: al no requerir el texto de la frase de evidencia, encaja en arquitecturas donde solo se indexan titulos de pagina, reduciendo el coste de almacenamiento y latencia.
- Investigacion en calibracion de modelos NLI: la reduccion de ECE de 0,242 a 0,158 lo hace util como referencia para estudiar tecnicas de calibracion post-hoc sobre clasificadores congelados.
- Evaluacion OOD reproducible: el protocolo con splits estrictos y hashes verificados sirve como plantilla para experimentos de generalizacion fuera de distribucion en NLI.
- Deteccion de desinformacion en dominios con metadata limitada: integrable en sistemas que solo disponen de identificadores de pagina, no de spans humanos.
- Baseline para experimentos de residual learning: el checkpoint congelado del flagship permite aislar el efecto del residual en ablaciones controladas.

## Benchmarks y rendimiento

| Metrica (FEVER 2.0, contexto de titulo) | Flagship original | Con residual |
|---|---|---|
| Accuracy | 0,298126 | 0,539182 |
| Macro-F1 | 0,291936 | 0,539602 |
| ECE | 0,241992 | 0,158262 |
| NLL | 1,303770 | 1,063483 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB, lo que sugiere un componente de muy pequeño tamano, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dado el tamano del repositorio, pero no confirmado en la informacion disponible.
- Opciones de despliegue: no disponible (libreria declarada pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriReason OOD grounding residual | no disponible | no disponible | NLI con grounding de titulo | Apache 2.0 | Hugging Face |
| Flagship VeriReason (base congelada) | no disponible | no disponible | NLI evidence-refined | no disponible | no disponible |
| Alternativas NLI comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Es un experimento de grounding a nivel de titulo de pagina, no de recuperacion de frases: no reclama retrieval a nivel de frase, spans humanos de evidencia, factualidad amplia ni abstencion segura.
- El autor advierte explicitamente que los metadatos locales de FEVER exponen identificadores de pagina en lugar de texto de frase de evidencia, lo que limita el alcance del componente.
- Modelo marcado como experimental y candidato strict-pass; no hay garantia de estabilidad ni soporte.
- Sin pipeline definido ni idiomas declarados: el uso en produccion multilingue no esta respaldado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Los datos fuente no se redistribuyen; los artefactos de evaluacion contienen URLs y hashes reproducibles, pero no los datos en si.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la ausencia de benchmarks generativos desaconsejan su uso directo en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/verireason-ood-grounding-residual-experimental
- Dataset FEVER (referencia del autor, no redistribuido): no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
