# caid-technologies/parti-agent

## Resumen

Parti Agent es una publicación de Caid Technologies orientada a la planificación de montajes de hardware mediante agentes. No se distribuye como un checkpoint de pesos entrenados, sino como la documentación y el punto de entrada de un flujo de trabajo de referencia que redacta un plano de construcción (blueprint) combinando lista de piezas, requisitos de diseño y pasos de ensamblaje en un único documento estructurado, y que después valida la coherencia interna de esas secciones.

El flujo de referencia utiliza Parti Vision como autor del borrador del blueprint y un orquestador configurable que traduce los hallazgos de validación en instrucciones de corrección. Las reparaciones solo pueden sustituir las secciones asignadas y, tras el cambio, el plano completo vuelve a pasar por la validación. El resultado incluye los hallazgos que siguen abiertos para revisión humana.

Es relevante ahora porque ejemplifica un patrón de agentes con verificación iterativa aplicado a un dominio físico (hardware), donde la comprobación de dependencias entre pasos, referencias a componentes inexistentes y descuadres entre totales de compra y sus líneas es crítica. El propio autor lo etiqueta como research preview: el repositorio de Hugging Face contiene únicamente la model card y el whitepaper, no pesos, y la ejecución del flujo requiere el código de orquestación de Caid y acceso a los endpoints del autor y del orquestador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (flujo de agentes sobre Parti Vision como autor y un orquestador configurable) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (la model card indica que la licencia de la documentación no está especificada) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal concreta ni datos de entrenamiento (número de tokens, composición del dataset, RLHF o DPO). Lo que se documenta es la arquitectura del sistema: un autor (`caid-technologies/parti-vision`) que redacta el blueprint a partir de una petición en lenguaje natural, un brief de diseño opcional y, como máximo, una imagen conceptual opcional; un orquestador configurable que convierte los hallazgos de validación en instrucciones de corrección; y un mecanismo de reparación restringido a las secciones asignadas, seguido de una revalidación completa del plano.

Las comprobaciones implementadas cubren la coherencia entre dependencias declaradas de los pasos y su orden en el blueprint, las referencias a componentes inexistentes y las discrepancias entre los totales de compra y sus líneas de detalle. La salida se estructura en tres campos: `record` (el blueprint en JSON con componentes, requisitos, relaciones, instrucciones y compras), `fails` (identificadores de regla y mensajes de los hallazgos restantes) y `clean` (verdadero si las comprobaciones implementadas no devuelven hallazgos).

## Capacidades

- Generación de planos de construcción de hardware estructurados en JSON, con componentes, requisitos, relaciones, instrucciones de ensamblaje y datos de compra.
- Validación automática de dependencias entre pasos frente al orden declarado en el blueprint.
- Detección de referencias a componentes que no existen en el plano.
- Detección de discrepancias entre totales de compra y sus líneas de detalle.
- Reparación iterativa: corrección de secciones concretas y revalidación del plano completo tras cada cambio.
- Aceptación de briefs de diseño para incorporar restricciones y supuestos, y de una imagen conceptual opcional.
- Salida de hallazgos abiertos para revisión humana (`fails`) y señal de limpieza (`clean`).
- Soporte de orquestación con un modelo orquestador configurable.
- No se documentan capacidades de tool calling genérico, razonamiento multi-paso fuera del bucle de validación-reparación, visión nativa en este componente (la visión reside en Parti Vision) ni soporte multilingüe más allá del inglés.

## Casos de uso

- Revisión previa a la revisión humana de un plan de montaje: el flujo redacta el blueprint y ejecuta una pasada automática de comprobación y reparación, de modo que el ingeniero recibe un documento con los hallazgos aún abiertos en lugar de un borrador sin verificar.
- Detección de errores de secuenciación en ensamblajes: comprueba que las dependencias declaradas de cada paso sean coherentes con el orden del blueprint, lo que permite detectar inspecciones programadas antes de su requisito previo.
- Control de integridad de la lista de materiales: identifica referencias a componentes ausentes del plano, útil antes de cerrar una lista de piezas para compra.
- Conciliación de presupuestos de compra: contrasta los totales de compra con sus líneas de detalle para localizar descuadres antes de aprobar el pedido.
- Generación de documentación de montaje a partir de una petición en lenguaje natural y un brief de diseño: produce un documento único con requisitos, pasos y piezas que sirve como base documental del proyecto.
- Incorporación de restricciones de diseño desde una imagen conceptual: con una imagen opcional y un brief, el autor genera un borrador que refleja supuestos y limitaciones del proyecto.
- Integración en un pipeline interno de planificación: al ser un flujo con orquestador configurable y salida JSON, puede encadenarse con herramientas propias de gestión de proyectos o de compras, siempre que se disponga del código de orquestación de Caid y de acceso a los endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el éxito comparativo en tareas, el cumplimiento de restricciones, la validez de artefactos, la preferencia humana, la latencia y el coste están marcados como TBD y que la comparación propuesta no se ha ejecutado. El whitepaper traza un error de pedido sintético a través de las comprobaciones implementadas con respuestas de modelo guionizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos ni especifica tamaños de modelo).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; la ejecución del flujo de referencia requiere el código de orquestación de Caid y acceso a los endpoints del autor y del orquestador.
- Latencia y throughput: no disponibles; la model card los lista como TBD.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos descargables | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Parti Agent | Flujo de agentes para planificación de montajes de hardware | No (solo model card y whitepaper) | no disponible | no disponible | Research preview |
| Parti Base | Checkpoint para redactar un blueprint a partir de texto | Sí, según su model card | no disponible | no disponible | Disponible |
| Parti Vision | Checkpoint para redactar a partir de una petición y una imagen opcional | Sí, según su model card | no disponible | no disponible | Disponible |

No se dispone de datos de rendimiento comparativo entre estos componentes ni frente a alternativas externas; la propia model card deja la comparación como TBD.

## Limitaciones y advertencias

- No es un modelo con pesos publicados: el repositorio contiene únicamente la model card y el whitepaper, y el flujo de referencia no se puede ejecutar sin el código de orquestación de Caid y acceso a los endpoints del autor y del orquestador.
- Los ejemplos públicos utilizan piezas y pasos inventados; no hay evidencia publicada de funcionamiento sobre proyectos reales.
- Las métricas de éxito, cumplimiento de restricciones, validez de artefactos, preferencia humana, latencia y coste no se han medido (TBD).
- `clean` igual a verdadero solo indica que las comprobaciones implementadas no devuelven hallazgos; la viabilidad física sigue requiriendo revisión de ingeniería independiente de piezas, ajustes y condiciones de operación.
- La licencia no está especificada, lo que impide confirmar condiciones de uso comercial.
- El único idioma declarado es el inglés.
- No se documentan sesgos conocidos ni tasas de alucinación; al operar sobre un dominio físico, los errores en componentes o pasos pueden tener consecuencias materiales si no se validan manualmente.
- Es un research preview: la interfaz de salida y el comportamiento del orquestador pueden cambiar sin garantías de estabilidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caid-technologies/parti-agent
- Whitepaper técnico (PDF): https://huggingface.co/caid-technologies/parti-agent/resolve/main/Parti-Agent-Whitepaper.pdf
- Familia Parti en Hugging Face: https://huggingface.co/caid-technologies
- Parti Base: https://huggingface.co/caid-technologies/parti-base
- Parti Vision: https://huggingface.co/caid-technologies/parti-vision
