# evan-wys/InfiX-V1-base

## Resumen

InfiX-V1-base es el modelo base preentrenado de InfiX-V1, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por InfiX-ai (publicado en Hugging Face bajo el identificador evan-wys/InfiX-V1-base). Cuenta con 209.000 millones de parametros totales y 14.000 millones activados por token, y ha sido preentrenado sobre 13,36 billones de tokens en chino e ingles. Esta pensado para preentrenamiento continuado, adaptacion a dominio y experimentacion de post-entrenamiento.

El modelo se entrena bajo PACE (Progressive Adaptive Cognitive Expansion), un paradigma que combina crecimiento progresivo del modelo (InfiGrow), co-escalado de datos y modelo (InfiCoScale) y un balanceador de carga de expertos consciente de la comunicacion (InfiEPFlow). La arquitectura emplea atencion hibrida con sumideros de atencion aprendibles, MoE de grano fino y decodificacion especulativa DFlash2.

Su relevancia actual radica en la eficiencia computacional: segun el autor, bajo computo comparable ofrece aproximadamente 8 veces mas "inteligencia por computo" que el siguiente modelo mas eficiente de su comparativa, y compite o supera a modelos base varias veces mayores. El repositorio ocupa 421,3 GB, lo que refleja el peso de los pesos en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (SWA + full attention) y sumideros aprendibles |
| Parametros totales | 209B (excluyendo embeddings y modulo MTP) |
| Parametros activos | 14B por token |
| Longitud de contexto | no disponible (ventana SWA de 512 tokens; contexto total no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino e ingles |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 421,3 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 42 capas organizadas en 10 bloques hibridos: cada bloque contiene tres capas de atencion de ventana deslizante (SWA) seguidas de una capa de atencion completa (FA), con ventana de 512 tokens. Cada capa incorpora un sumidero de atencion aprendible que mantiene accesibles los primeros tokens cuando salen de la ventana y estabiliza el entrenamiento. Las capas SWA tienen mas cabezas y mayor dimension de cabeza que las FA, lo que cierra la brecha frente a una linea base de atencion completa. El MoE es de grano fino: 288 expertos enrutados con 13 activados por token mas 1 experto compartido, con la primera capa densa; el balanceo usa la estrategia de sesgo sin perdida auxiliar con una pequena perdida de balance por secuencia.

El entrenamiento sigue PACE. InfiGrow parte de un modelo menor y lo crece cuatro veces (mas expertos activados, apilado de capas, expansion de expertos enrutados duplicando expertos calientes con ruido y un nuevo aumento de expertos activados); solo el crecimiento en profundidad alcanza la misma perdida con un 20% menos de computo que entrenar a tamano fijo. InfiCoScale ajusta los datos en cada crecimiento: el crecimiento en anchura anade datos de cola larga ricos en conocimiento y el crecimiento en profundidad anade matematicas y codigo complejos. InfiEPFlow reduce el trafico de comunicacion un 30-50% y mejora la eficiencia de entrenamiento mas de un 8% frente al balanceo forzado. El corpus son 13,36 billones de tokens filtrados y deduplicados en chino e ingles (web, codigo, matematicas, libros y papers); el mid-training anade datos reescritos densos en conocimiento, datos de ingenieria de software agentica y datos de contexto largo. La decodificacion especulativa DFlash2 usa un drafter de 5 capas que genera bloques de 7 tokens borrador en una sola pasada, verificados en paralelo por el backbone.

## Capacidades

- Generacion de texto y modelado de lenguaje en chino e ingles.
- Razonamiento matematico y de multiples pasos, reforzado por datos de matematicas y codigo en las etapas de crecimiento en profundidad.
- Generacion de codigo e ingenieria de software, con datos agenticos incorporados en mid-training.
- Conocimiento de dominio amplio gracias a los datos de cola larga introducidos en los crecimientos en anchura.
- Manejo de contexto largo (datos de contexto largo en mid-training; longitud exacta no disponible).
- Capacidad de decodificacion especulativa integrada (DFlash2) para acelerar inferencia.
- Soporte de tool calling / function calling: no disponible (es un modelo base, sin post-entrenamiento de instrucciones).
- Soporte de agentes y razonamiento multi-paso: parcial, via datos agenticos de mid-training, sin post-entrenamiento especifico confirmado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Preentrenamiento continuado: punto de partida para seguir entrenando con datos propios de dominio, aprovechando que es un checkpoint base y no un modelo instruct.
- Adaptacion a dominio especializado: ajuste fino supervisado sobre corpus tecnicos (legal, medico, financiero) en chino o ingles para especializar los expertos enrutados.
- Investigacion de post-entrenamiento: experimentar con RLHF, DPO u otras tecnicas sobre un base de 209B con 14B activos, con coste de inferencia contenido por token.
- Generacion de codigo en pipelines: usar el modelo como base para tareas de completado y sintesis de codigo, apoyandose en los datos de codigo del entrenamiento.
- Razonamiento matematico asistido: resolver problemas de varios pasos en entornos de investigacion, con la decodificacion especulativa DFlash2 para reducir latencia.
- Servicio de generacion de texto multilingue chino-ingles: despliegue en produccion para traduccion o redaccion bilingue con un MoE de 14B activos, mas barato por token que un denso de 209B.
- Procesamiento de documentos largos: aprovechar los datos de contexto largo del mid-training para resumen y extraccion sobre textos extensos (verificar la ventana real antes de desplegar).

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa (base checkpoints, decodificacion greedy, mejor puntuacion en negrita y segunda subrayada), pero los valores numericos no estan disponibles en la informacion proporcionada. El autor afirma que, bajo computo comparable, el modelo ofrece aproximadamente 8 veces la "inteligencia por computo" del siguiente modelo mas eficiente de su comparativa y que iguala o supera a modelos base varias veces mayores. No se reproducen cifras concretas por no estar disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; con 209B parametros totales, los pesos en precision completa superan los 400 GB (el repo ocupa 421,3 GB), por lo que la inferencia requiere multiples GPU o cuantizacion agresiva.
- GPU recomendadas: no disponible en la informacion; por tamano, se necesitarian nodos multi-GPU (A100/H100 de 80 GB en paralelo) o cuantizacion para reducir huella.
- Cabe en GPU de consumo: improbable en precision completa; con cuantizacion de 4 bits los 209B rondarian los 100-110 GB, aun por encima de una RTX 4090 (24 GB). No confirmado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no confirmados para esta arquitectura custom_code.
- Latencia y throughput: no disponibles; la decodificacion especulativa DFlash2 (7 tokens borrador por pasada) esta disenada para mejorar el throughput.

## Comparativa con modelos similares

No se dispone de datos numericos de los modelos de la comparativa del autor ni de especificaciones de alternativas concretas en la informacion proporcionada.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfiX-V1-base | 209B | 14B | no disponible | MIT | Hugging Face |
| Alternativas de la comparativa del autor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de instrucciones: no sigue instrucciones de forma fiable ni esta alineado para conversacion; requiere ajuste o prompting adecuado.
- Riesgo de alucinacion propio de un modelo de lenguaje preentrenado; no hay evaluaciones de seguridad publicadas en la informacion disponible.
- Sesgos potenciales derivados del corpus web en chino e ingles; no se documentan mitigaciones.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta garantizado.
- La ventana de contexto total no esta especificada; la SWA de 512 tokens no implica el limite global, pero debe verificarse antes de produccion.
- Licencia MIT permite uso comercial, pero el tamano (421,3 GB) y los requisitos de hardware condicionan su viabilidad practica.
- La arquitectura usa custom_code en transformers; puede requerir versiones especificas de la libreria y no ser compatible con todos los motores de inferencia.
- No hay datos publicados de cuantizacion ni de despliegue en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/evan-wys/InfiX-V1-base
- Tech Report (referenciado en la model card): https://huggingface.co/InfiX-ai/InfiX-V1-base/blob/main/InfiX_V1_Tech_Report.pdf
- Repositorio de la organizacion InfiX-ai en Hugging Face: https://huggingface.co/InfiX-ai (referenciado en los assets de la model card)
