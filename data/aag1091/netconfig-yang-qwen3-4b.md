# aag1091/netconfig-yang-qwen3-4b

## Resumen

netconfig-yang-qwen3-4b es un ajuste fino completo de Qwen/Qwen3-4B-Base, desarrollado por el autor independiente aag1091 dentro del proyecto NetConfig SLM. El modelo está especializado en razonar sobre el esquema YANG nativo de Cisco IOS XE (release 26.2.1, conjunto de módulos cat9k de la familia Catalyst 9300): interpretar el tipo de una hoja (leaf), validar si una instancia de configuración cumple el esquema y explicar por qué, reconstruir el estado completo de una interfaz, expresar ediciones tipadas y dictaminar si un perfil de despliegue más estricto admite un valor dado.

Se trata de un transformer denso de 4.022.468.096 parámetros (unos 4B), con contexto de entrenamiento de 1536 tokens y licencia Apache 2.0. Su relevancia radica en que aborda una tarea de nicho con verificación mecánica: las etiquetas del corpus se generaron con pyang y los veredictos de validez con yangson 1.7.9 contra una biblioteca RFC 7895 acotada, de modo que el modelo no se evalúa por impresión subjetiva sino por coincidencia exacta de expresiones de tipo, veredictos y citas de reglas.

El modelo se publica como artefacto de investigación de un proyecto construido en abierto, con dos ejecuciones de entrenamiento documentadas (run 1 y run 2) y un benchmark propio de 217 ítems. No está pensado como herramienta de producción para redes, y el propio autor lo advierte: que una configuración sea válida según el esquema YANG no implica que un dispositivo IOS XE real la acepte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1536 tokens de longitud maxima de entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repositorio; otros tipos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y se somete a un ajuste fino completo (full fine-tune) de 2 épocas, con batch efectivo de 16, learning rate 1e-5 con decaimiento coseno, longitud máxima de 1536 tokens y pérdida calculada solo sobre la completación (completion-only loss). No se documenta en la información disponible ninguna modificación arquitectónica respecto al modelo base: se trata de un transformer denso convencional adaptado por datos, no por cambios estructurales.

El corpus de entrenamiento se organiza en cinco familias de tareas: significado de rutas, validez de instancias, reconstrucción de estado, ediciones tipadas y juicios sobre esquemas o perfiles revisados. La ejecución actual (run 2, 2026-11-27) emplea 1.418 registros de entrenamiento (corpus v1 más 434 registros adicionales de v2) y alcanza una pérdida final de entrenamiento de 0,213; el run 1 usó 1.047 registros y obtuvo 0,184. La innovación metodológica destacable es la separación estricta de herramientas de etiquetado: cada hecho se extrajo con pyang y cada veredicto de instancia lo produjo yangson 1.7.9, de forma que etiquetas y veredictos nunca provienen del propio modelo ni de la misma herramienta. Las adiciones de v2 se dirigieron a tres carencias medidas en el run 1: recall de expresiones de tipo del esquema, citas exactas de reglas y parada limpia de la generación. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1 (módulos cat9k): interpretación del significado y del tipo de una hoja o ruta del esquema.
- Validación de instancias de configuración: emite un veredicto de validez según esquema y lo justifica.
- Reconstrucción de estado: genera el estado completo de una interfaz en formato JSON (evaluado por igualdad profunda de JSON).
- Ediciones tipadas: expresa modificaciones de configuración respetando los tipos declarados en el esquema.
- Juicios sobre esquemas o perfiles revisados: dictamina si un valor es admisible bajo un perfil de despliegue más estricto, con cita de la regla aplicable.
- Generación de texto conversacional mediante plantilla ChatML, con parada limpia de la generación en el 95,4 % de los casos en el run 2.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia a ingenieros de red en la redacción de configuraciones IOS XE: el modelo traduce una intención expresada en lenguaje natural a una edición tipada conforme al esquema YANG, lo que reduce errores de tipo antes de llegar al dispositivo. Es adecuado porque las ediciones tipadas son su familia de tareas con mejor resultado (97,6 % en el run 2).
- Revisión previa de cambios en pipelines de automatización: dado un fragmento de configuración candidato, el modelo emite un veredicto de validez de esquema y una explicación, actuando como primera barrera antes de aplicar el cambio en un laboratorio. Conviene combinarlo con validación real en dispositivo, dado que su detección de instancias inválidas tiende a decir "válido".
- Documentación y formación interna: el modelo explica qué significa una ruta del esquema y qué tipo tiene cada hoja, lo que sirve para generar material didáctico sobre el modelo de datos cat9k. Su recall de expresiones de tipo verbatim es del 64,7 %, por lo que la salida debe revisarse contra pyang.
- Reconstrucción de estado para inventario y auditoría: a partir de una descripción, genera el JSON de estado completo de una interfaz, tarea en la que obtiene el 100 % en el benchmark. Útil para prototipar herramientas de comparación de estado deseado frente a estado observado.
- Evaluación de políticas de despliegue: el modelo dictamina si un valor concreto es admisible bajo un perfil más estricto que el estándar, con cita de la regla. Es adecuado para explorar políticas antes de codificarlas, pero solo alcanza el 42,9 % cuando se exige veredicto y cita exacta, y regresiona en perfiles no vistos en entrenamiento.
- Prototipado local sin GPU de gama alta: el GGUF Q4_K_M incluido permite ejecutar el modelo con Ollama o llama.cpp en estaciones de trabajo, lo que facilita experimentar con el esquema YANG sin infraestructura dedicada.
- Investigación sobre ajuste fino de modelos pequeños en dominios técnicos verificables: el par de ejecuciones con corpus congelado por commit y evaluación mecánica sirve como referencia metodológica para otros dominios con validadores formales.

## Benchmarks y rendimiento

Resultados del bench v1 propio (217 ítems, corrección mecánica, perfiles e interfaces disjuntos del entrenamiento):

| Familia de tarea | Run 2 | Run 1 |
|---|---|---|
| Reconstrucción de estado | 40/40 = 100 % | 40/40 = 100 % |
| Ediciones tipadas | 41/42 = 97,6 % | 38/42 = 90,5 % |
| Significado de ruta (tipo verbatim) | 22/34 = 64,7 % | 13/34 = 38,2 % |
| Validez de instancia (veredicto) | 53/73 = 72,6 % | 56/73 = 76,7 % |
| Esquema revisado (solo veredicto) | 23/28 = 82,1 % | 26/28 = 92,9 % |
| Esquema revisado (veredicto + cita exacta) | 12/28 = 42,9 % | 13/28 = 46,4 % |
| Global | 168/217 = 77,4 % | 160/217 = 73,7 % |

Generaciones con parada limpia: 95,4 % en el run 2 frente a 69,1 % en el run 1. En el split de desarrollo original de 78 registros, el run 2 obtiene 85,9 % (run 1: 80,8 %). El run 2 se evaluó con un trabajo de generación por lotes separado (batch 16), mientras que el run 1 generó secuencialmente dentro de su trabajo de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 8 GB solo para pesos (4,02B parámetros × 2 bytes); en Q4_K_M, alrededor de 2,5-3 GB para pesos más overhead de contexto y runtime.
- GPU recomendadas: A100 o H100 para el modelo completo en FP16 con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para FP16 en una sola tarjeta; RTX 4060 Ti de 16 GB o superior para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M o Q5_K_M en tarjetas de 8 GB o más; en FP16 requiere al menos 10-12 GB de VRAM efectiva.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF incluido; vLLM o TGI para safetensors en FP16; el repositorio está marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación greedy es la recomendada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netconfig-yang-qwen3-4b | 4,02B | 1536 (entrenamiento) | Esquema YANG IOS XE 26.2.1 | Apache 2.0 | Hugging Face, GGUF incluido |
| netconfig-slm-qwen3-4b | no disponible | no disponible | Generacion de CLI IOS XE | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en la informacion proporcionada | Modelo base generalista | no disponible en la informacion proporcionada | Hugging Face |

La comparación con modelos generalistas de tamaño similar no es significativa para esta tarea, ya que ninguno de ellos se ha entrenado sobre el esquema YANG acotado ni dispone de evaluación mecánica contra yangson. El sibling netconfig-slm-qwen3-4b cubre la generación de CLI, tarea complementaria a la validación de esquema de este modelo.

## Limitaciones y advertencias

- Validez de esquema no equivale a aceptación por el dispositivo: los veredictos describen el esquema YANG, no el comportamiento de un IOS XE real, que aplica comprobaciones adicionales. Debe verificarse contra un dispositivo o laboratorio antes de cualquier uso.
- La detección de instancias inválidas tiende a decir "válido": 13 de las 33 instancias inválidas del benchmark se clasificaron como válidas.
- Regresión en perfiles no vistos en entrenamiento: en esquemas revisados el veredicto acierta menos que en el run 1 (82,1 % frente a 92,9 %) y la cita exacta de la regla se omite habitualmente (42,9 % de acierto conjunto).
- Recall limitado de expresiones de tipo verbatim (64,7 %), lo que obliga a contrastar las respuestas de tipo con pyang.
- El alcance de plataforma es el conjunto de módulos cat9k; el comportamiento por SKU concreto (por ejemplo, un modelo específico de Catalyst 9300) no está verificado por separado.
- Idioma limitado al inglés, tanto en entrenamiento como en uso.
- Artefacto de investigación de un proyecto abierto, no una herramienta de red de producción; no se documentan sesgos adicionales más allá de los derivados del modelo base.
- No se documentan restricciones de licencia para uso comercial más allá de las de Apache 2.0, si bien el modelo base puede arrastrar condiciones propias que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-yang-qwen3-4b
- Modelo hermano (generación de CLI IOS XE): https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Repositorio del proyecto NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Registro público del proyecto: https://slm.aag1091.com
- Análisis de resultados del run 2: `yang-learn/RUN2_RESULTS.md` en el repositorio del proyecto
- Análisis de resultados del run 1: `yang-learn/RUN1_RESULTS.md` en el repositorio del proyecto
- Corpus de entrenamiento: `yang-learn/corpus/` (v1 congelado en el commit `5189d33`, adiciones v2 en `f3a9b1d`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
