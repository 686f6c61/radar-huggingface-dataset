# bmars8218/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino especializado del modelo IBM Granite 4.0 H Micro, orientado a una tarea muy concreta: la compactacion (compaction) de sesiones de agentes de codigo en contextos de hasta 120.000 tokens. El modelo lee una sesion completa de un agente de programacion y genera un resumen estructurado con nueve encabezados fijos y listas numeradas y contadas, de modo que la generacion termina de forma limpia y predecible. Lo publica el usuario bmars8218 dentro del ecosistema Microtensor, una plataforma de evaluacion de modelos pequenos especializados.

El modelo parte de la arquitectura hibrida de Granite 4.0 H Micro (combinacion de atencion y capas Mamba), con aproximadamente 3.190 millones de parametros totales, y se ha entrenado mediante LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion, la proyeccion de entrada de Mamba (in_proj) y el MLP compartido, fusionado despues en bf16. La relevancia actual reside en que aborda un problema practico de los agentes de codigo de larga duracion: como reducir el historial de una sesion a un resumen fiable que preserve la informacion esencial sin desbordar la ventana de contexto.

Su alcance es deliberadamente estrecho: no es un modelo de proposito general, sino un componente de infraestructura para pipelines de agentes. La licencia es "microtensor-submission" (no estandar), lo que condiciona su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba (granitemoehybrid), base Granite 4.0 H Micro |
| Parametros totales | 3.191.396.096 (~3,19 mil millones) |
| Parametros activos | no disponible (el modelo base es de tipo hibrido; no se confirma si es MoE) |
| Longitud de contexto | hasta 120.000 tokens (objetivo de la tarea de compactacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (otra; enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Granite 4.0 H Micro de IBM, una arquitectura hibrida que combina mecanismos de atencion con capas Mamba (el tag "granitemoehybrid" sugiere un diseno hibrido con posible componente de mezcla de expertos, aunque la model card no detalla la configuracion exacta). Sobre esa base se aplico un ajuste fino supervisado mediante LoRA con rango 64 y alpha 128, dirigido a las capas de atencion, a la proyeccion de entrada de Mamba y al MLP compartido, y posteriormente fusionado en precision bf16. La receta completa se conserva en `training/recipe.json`.

Los datos de entrenamiento proceden del split publico de la arena `microtensor-io/ctx-compress-3b-120k`. Los objetivos (targets) se construyen de forma determinista a partir de la sesion y sus etiquetas, lo que implica un formato de salida altamente controlado: un resumen con nueve encabezados y listas numeradas y contadas que permiten que el modelo termine de forma limpia. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Compactacion de sesiones de agentes de codigo: lee una sesion completa y genera un resumen estructurado con nueve encabezados fijos.
- Generacion de listas numeradas y contadas, garantizando un final limpio y predecible de la generacion.
- Manejo de contextos largos de hasta 120.000 tokens, adecuado para sesiones de agente extensas.
- Especializacion en tareas de resumen y condensacion de informacion tecnica de programacion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- No se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Compactacion de historial en agentes de codigo de larga duracion: cuando una sesion de agente supera un umbral de tokens, el modelo genera un resumen con los nueve encabezados para sustituir el historial completo y liberar contexto, manteniendo la coherencia de la tarea.
- Pipeline de gestion de contexto en asistentes de programacion: integrado como paso previo a cada turno, condensa sesiones de hasta 120k tokens en un resumen compacto y estructurado que se reinyecta en el prompt.
- Evaluacion y benchmarking en la arena ctx_compress-3b-120k: sirve como modelo de referencia para medir la calidad de compactacion frente a otras propuestas de la misma arena.
- Automatizacion de notas de sesion para equipos de desarrollo: convierte sesiones de agente en resumenes con estructura fija que pueden archivarse o revisarse posteriormente.
- Reduccion de costes de inferencia: al condensar el historial, disminuye el numero de tokens enviados al modelo principal en cada llamada, reduciendo el coste por sesion.
- Base para ajustes posteriores: al ser un modelo pequeno (3,19B) y especializado, puede servir como punto de partida para adaptar la compactacion a otros formatos de sesion o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19B parametros x 2 bytes), mas overhead de activaciones y cache KV, que con contextos de 120k tokens puede ser considerable.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; los pesos se publican en safetensors (bf16). El tamano del repo es de 25,5 GB, lo que incluye artefactos de entrenamiento.
- GPU recomendadas: para contextos largos de 120k tokens se recomienda al menos una GPU con 24 GB (RTX 4090, A10G) o superior (A100 40/80 GB, H100) para evitar cuellos de botella de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para contextos moderados; para la ventana completa de 120k se necesita mas memoria por la cache KV.
- Opciones de despliegue: vLLM, TGI o transformers (AutoModelForCausalLM); llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no se proporcionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ~3,19B | hasta 120k | microtensor-submission | Compactacion de sesiones de agente |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (hibrido) | no disponible | Apache 2.0 | Proposito general |
| Otros modelos de la arena ctx_compress-3b-120k | no disponible | hasta 120k | variable | Compactacion de contexto |

La comparacion directa con alternativas especificas de la misma arena no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia clave es la especializacion en la tarea de compactacion y la licencia restrictiva.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compactacion de sesiones de agente es incierto y probablemente deficiente.
- Licencia "microtensor-submission" no estandar: restringe el uso comercial y la redistribucion; es necesario revisar los terminos en el enlace de licencia antes de cualquier uso en produccion.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion en el resumen: al condensar sesiones largas, puede omitir o distorsionar detalles tecnicos relevantes.
- Dependencia del formato de salida: el modelo esta entrenado para producir nueve encabezados y listas contadas; desviaciones del formato esperado pueden degradar la calidad.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Pocas descargas (42) y sin likes: ecosistema de validacion limitado, lo que reduce la confianza en su robustez.
- El tamano del repo (25,5 GB) incluye artefactos de entrenamiento que no deben usarse para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/bmars8218/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
