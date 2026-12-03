# janemf/slayer-human-patch-qwen3.5-4b

## Resumen

Slayer Human Patch Qwen3.5-4B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B desarrollado por el usuario janemf, orientado a una tarea muy concreta: la extraccion de texto a JSON de peticiones explicitas de dimensiones humanas adultas. El modelo no es un asistente general, sino un extractor especializado que emite un parche estatico (patch) con solo aquellas dimensiones que la peticion nombra explicitamente (estatura, diametros de referencia, ratios de anchura de hombros, cadera y nariz). Un renderizador o editor externo debe validar el parche antes de aplicarlo.

Tecnicamente parte de la familia Qwen3.5 de 4B parametros, aunque la model card no detalla la arquitectura interna del modelo base. Se distribuye como exportacion nativa para MLX en 4 bits (cuantizacion afin con tamano de grupo 64), lo que lo hace apto para ejecucion en Apple Silicon. El repositorio ocupa 2,4 GB y la licencia es Apache 2.0.

Su relevancia es acotada: se trata de un artefacto de investigacion y herramienta interna del proyecto Slayer, no de un modelo de proposito general. La model card es explicita en que no dispone de estado de escena, operador de edicion relativa ni capacidad de previsualizacion en esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX, cuantizacion afin, group size 64); tensores auxiliares en BF16 y F32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (weights.safetensors, exportacion nativa MLX fusionada) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint Qwen/Qwen3.5-4B en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El ajuste parte de un LoRA previo del proyecto Slayer (blend-95 human-dimension, adaptador con SHA-256 `dd57b004e67b3efcdfb1bf5a879d46607d9e607b3c4d9032413802a03e1cf7c9`), que se continuo con 36 actualizaciones del optimizador usando Adam con learning rate 0.000002. Se entrenaron adaptadores de rango 8 y escala 10 sobre ocho capas, con tamano de lote uno, perdida sobre tokens de asistente, semilla de muestreo 229234 y limite de cache de 1024 MB. La validacion sobre ocho filas historicas paso de 0.014047 a 0.005157.

Los datos de entrenamiento fueron 36 filas historicas de peticion-y-parche del proyecto Slayer, extraidas de una repeticion de referencia aceptada; los objetivos eran completaciones reales del modelo aceptadas por el verificador semantico. Se excluyeron los parches vacios aportados por la cabeza. Ocho filas historicas adicionales formaron el split de diagnostico. La exportacion fusiono la continuacion en BF16 antes de aplicar cuantizacion afin a 4 bits con group size 64. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Extraccion texto-a-JSON de peticiones explicitas de dimensiones humanas adultas.
- Emision de parches estaticos con solo los campos nombrados: `stature_m`, `reference_chart_diameter_mm`, `left_reference_chart_diameter_mm`, `right_reference_chart_diameter_mm`, `shoulder_breadth_ratio`, `hip_breadth_ratio`, `nasal_breadth_ratio`.
- Declinacion de peticiones fuera de alcance (aunque con rendimiento imperfecto, ver benchmarks).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica ausencia de estado de escena y de operador de edicion relativa.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna mas alla de la extraccion estructurada; sin vision, sin audio, sin modo thinking.

## Casos de uso

- Extraccion de dimensiones absolutas en un editor 3D: el modelo recibe una peticion en lenguaje natural ("estatura de 1,75 m") y devuelve un parche JSON con `stature_m` que un renderizador valida y aplica.
- Integracion en la CLI nativa de Slayer: uso del modelo a traves del comando nativo o de la ruta `human-patch` verificada de Slayer para generar parches estaticos en un flujo de autoria.
- Pruebas de humo de paquetes descargados: verificacion de que el paquete de 4 bits se instala correctamente, acepta una edicion de estatura, preserva la estructura del conjunto y restaura el estado previo al deshacer.
- Generacion de parches de referencia para validacion semantica: alimentar al verificador del proyecto con propuestas que luego se contrastan contra la peticion original.
- Investigacion sobre extraccion estructurada con modelos pequenos: caso de estudio de finetune LoRA de rango bajo sobre un modelo de 4B para una tarea de esquema fijo.
- Despliegue local en Apple Silicon: ejecucion del export MLX de 4 bits en un Mac para prototipado sin GPU dedicada, dado el tamano de 2,4 GB del repositorio.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Split de diagnostico historico (8 filas) | Exacto en las 8 filas para el padre, el adaptador continuado, la referencia BF16 fusionada y el export de 4 bits |
| Evaluacion fresca (4 familias de peticion, 7 campos) | Exacto en 9 de 9 peticiones absolutas explicitas |
| Declinacion de peticiones fuera de alcance | Correcta en 0 de 3 peticiones fuera de alcance |
| Total evaluacion fresca | 9 de 12 |
| Peticion solo relativa | Produjo un ratio absoluto de aspecto valido (fallo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,4 GB en 4 bits, por lo que la inferencia requiere del orden de esa cifra mas overhead de runtime.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips de la serie M). No se mencionan GPU NVIDIA ni AMD.
- Cabe en consumer GPU: el formato MLX esta pensado para Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA en esta distribucion.
- Opciones de despliegue: CLI nativa de MLX y la ruta `human-patch` de Slayer. La model card indica que GGUF y otros runtimes no estan cualificados en esta distribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer Human Patch Qwen3.5-4B | 4B | no disponible | Extraccion texto-JSON de dimensiones humanas | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo extrae dimensiones humanas adultas explicitas; no es un asistente general ni admite edicion relativa.
- Sin estado de escena ni previsualizacion: el parche debe validarse siempre contra la peticion antes de aplicarse.
- Fallo documentado en peticiones relativas: una peticion solo relativa produjo un ratio absoluto de aspecto valido, lo que puede inducir a error si no se verifica.
- Declinacion imperfecta: no rechazo ninguna de las 3 peticiones fuera de alcance en la evaluacion fresca.
- Solo ingles: no soporta otros idiomas.
- Sin vision ni audio; sin soporte de tool calling documentado.
- Formato limitado a MLX: GGUF y otros runtimes no estan cualificados.
- Riesgo de alucinacion en campos no solicitados o en peticiones ambiguas; requiere verificacion semantica externa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de la licencia y terminos del modelo base Qwen3.5-4B, que deben verificarse por separado.
- Artefacto de investigacion del proyecto Slayer: la model card lo describe como herramienta interna con cualificacion limitada, no como producto listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janemf/slayer-human-patch-qwen3.5-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Codigo fuente de Slayer: https://github.com/janearc/slayer
- Instalacion local y peticion sintetica: INSTALL.md (referenciado en la model card)
- Licencia y atribucion: NOTICE (referenciado en la model card)
- Receta de finetune y datos sinteticos: native-runtime/fine-tune/README.md (referenciado en la model card)
