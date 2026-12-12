# chendren/cx-decider-2b-v1

## Resumen

`chendren/cx-decider-2b-v1` es un repositorio de Hugging Face que funciona exclusivamente como tarjeta de modelo (card only): los pesos no estan publicados. El autor lo mantiene para que enlaces antiguos sigan resolviendo. La model card describe un diseno de "loop gate" de cuatro decisiones (`next_tool`, `safe_to_log`, `needs_case`, `urgency`) construido sobre el modelo base `Qwen/Qwen3.5-2B-Base`, orientado a tareas de experiencia de cliente (CX).

Segun la propia tarjeta, se entreno y rechazo una cabeza conjunta de 24 decisiones que mezclaba esas cuatro tareas de bucle con 20 tareas aplicadas de CX: la metrica `safe_to_log` cayo de 1.0000 a 0.7819, motivo por el que el checkpoint no se publico. El autor indica ademas que la ruta de control en produccion son motores deterministas, no este modelo, y advierte explicitamente de que no debe tratarse un checkpoint conversacional con "decision" en el nombre como una cabeza de tipo System One.

El interes del repositorio es, por tanto, documental y de trazabilidad: registra un experimento fallido y redirige hacia los artefactos vivos (dataset de etiquetas de oro, Space de evaluacion y una cabeza aplicada no bloqueante). No es un modelo usable para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-2B-Base; arquitectura del base no detallada en la informacion) |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B-Base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados; repo de 0.1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `Qwen/Qwen3.5-2B-Base`, mas alla de que se trata de un transformer de 2.000 millones de parametros. Sobre esa base se anadio una cabeza de clasificacion de 24 decisiones: cuatro tareas de bucle de control (`next_tool`, `safe_to_log`, `needs_case`, `urgency`) y veinte tareas aplicadas de CX. La libreria declarada es `strands-decider` y el pipeline es `text-classification`.

El entrenamiento conjunto fue rechazado por degradacion de una metrica critica de seguridad: `safe_to_log` paso de 1.0000 a 0.7819 al mezclar las tareas de bucle con las aplicadas. No se especifican en la informacion proporcionada el volumen de tokens, la composicion del dataset, ni si hubo RLHF o DPO. La tarjeta menciona que la cabeza aplicada alternativa (`chendren/cx-decider-applied-v1`) se entreno con etiquetas sinteticas juzgadas por un LLM, y que las etiquetas de oro y las reglas de hits prohibidos residen en el dataset `Immortalis/cx-comply`.

## Capacidades

- Clasificacion de texto multietiqueta sobre cuatro decisiones de bucle: seleccion de herramienta (`next_tool`), seguridad de registro (`safe_to_log`), necesidad de caso (`needs_case`) y urgencia (`urgency`).
- Capacidad teorica de cubrir 20 tareas aplicadas de CX en la cabeza conjunta, si bien ese entrenamiento fue rechazado.
- Idioma: unicamente ingles.
- No hay evidencia de soporte de tool calling generativo, agentes multi-paso, vision, audio ni modo de razonamiento: la informacion disponible no lo menciona.
- Las capacidades descritas corresponden al diseno documentado, no a un checkpoint distribuido: los pesos no estan publicados.

## Casos de uso

- Trazabilidad de experimentos de ML: el repositorio sirve como registro de un entrenamiento rechazado y de la metrica que provoco el descarte (`safe_to_log` de 1.0000 a 0.7819), util para equipos que disenen cabezas de decision sobre modelos base pequenos.
- Enrutamiento de enlaces antiguos: mantener la tarjeta publicada evita enlaces rotos en documentacion, issues o pipelines internos que apuntaban a este ID.
- Referencia de diseno para gates de bucle en agentes: las cuatro etiquetas (`next_tool`, `safe_to_log`, `needs_case`, `urgency`) sirven como plantilla conceptual para construir clasificadores de control en sistemas de atencion al cliente.
- Punto de entrada a los artefactos vivos: la tarjeta redirige al dataset `Immortalis/cx-comply` y al Space `Immortalis/cx-comply-eval`, que son los recursos que un equipo de CX deberia evaluar en lugar de este checkpoint.
- Comparacion con la cabeza aplicada: permite contrastar el enfoque de gate bloqueante (rechazado) frente a la cabeza aplicada no bloqueante de `chendren/cx-decider-applied-v1`.
- Formacion y auditoria: documenta el riesgo de mezclar tareas de seguridad con tareas aplicadas en una sola cabeza de clasificacion, un caso de estudio concreto para revisiones de diseno.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye una metrica del entrenamiento rechazado, sin tabla comparativa publicada:

| Metrica | Cabeza de 4 decisiones | Cabeza conjunta de 24 decisiones |
|---|---|---|
| `safe_to_log` | 1.0000 | 0.7819 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia: los pesos no estan publicados (`Weights are not published`).
- El modelo base declarado es de 2B parametros; como referencia orientativa, un modelo de ese tamano en FP16 requiere del orden de 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB, aunque no hay datos oficiales de este checkpoint.
- No hay informacion sobre GPUs recomendadas, latencia ni throughput.
- Opciones de despliegue: no disponibles, al no existir pesos distribuidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (cabezas de decision para CX) ni datos de rendimiento de alternativas. Como referencias internas del mismo autor se mencionan `chendren/cx-decider-applied-v1` (cabeza aplicada no bloqueante) y el dataset `Immortalis/cx-comply`, pero sin especificaciones comparables publicadas.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio es solo tarjeta y no permite inferencia ni evaluacion directa.
- El entrenamiento conjunto de 24 decisiones fue rechazado por degradacion de `safe_to_log` (de 1.0000 a 0.7819), una metrica de seguridad de registro.
- El autor advierte explicitamente de que la ruta de control en produccion son motores deterministas, no este checkpoint.
- Advertencia del autor: no tratar un checkpoint conversacional con "decision" en el nombre como una cabeza de tipo System One.
- Las pausas por PCI, el consentimiento TCPA y la contencion de situaciones de angustia deben permanecer en codigo, no delegarse a un modelo de este tipo.
- Idioma limitado a ingles.
- Riesgo de alucinacion y sesgos: no evaluables, al no haber pesos ni resultados publicados.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero al no existir pesos el punto es en la practica irrelevante para despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chendren/cx-decider-2b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de etiquetas de oro y reglas de hits prohibidos: https://huggingface.co/datasets/Immortalis/cx-comply
- Space de evaluacion: https://huggingface.co/spaces/Immortalis/cx-comply-eval
- Cabeza aplicada no bloqueante: https://huggingface.co/chendren/cx-decider-applied-v1
