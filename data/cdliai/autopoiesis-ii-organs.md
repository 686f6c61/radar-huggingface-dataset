# CDLIai/autopoiesis-ii-organs

## Resumen

autopoiesis-ii-organs es un modelo de investigacion publicado por CDLIai que parte del checkpoint Qwen/Qwen3-4B-Instruct-2507 y le anade un mecanismo denominado "neuromodulacion" basado en capas FiLM (Feature-wise Linear Modulation) junto con un estado continuo ("continual-state"). El objetivo declarado por las etiquetas del repositorio es explorar la adaptacion dinamica del comportamiento del modelo mediante senales de modulacion, en lugar de reentrenar los pesos base.

El modelo se distribuye en formato safetensors, esta etiquetado para ingles y turco, y se libera bajo la licencia propia cdli-451-v1 con acceso restringido (gated). Por su base, hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y, presumiblemente, su ventana de contexto nativa, aunque la model card no detalla cambios en la configuracion de atencion.

Es relevante ahora porque representa una linea de trabajo poco comun: modulacion por capas y estado persistente entre turnos sobre un modelo instructivo de 4 mil millones de parametros, un tamano manejable en GPU de consumo. No obstante, al tratarse de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, no hay evidencia publica de evaluacion ni de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3) con modulacion FiLM y estado continuo ("neuromodulation", "continual-state") |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B-Instruct-2507); numero exacto tras la modificacion no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Qwen3-4B-Instruct-2507 no se detalla aqui) |
| Tipos de cuantizacion | no disponible (solo se indica safetensors como formato) |
| Idiomas soportados | en, tr |
| Licencia | cdli-451-v1 (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tune de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros con post-entrenamiento instructivo. Sobre esa base, CDLIai incorpora dos componentes identificados por las etiquetas del repositorio: "neuromodulation" y "film". FiLM aplica transformaciones afines por caracteristica (escala y desplazamiento condicionados) a las activaciones intermedias, lo que permite modular el comportamiento del modelo sin alterar los pesos principales. El termino "continual-state" sugiere un estado persistente que se actualiza a lo largo de la interaccion, aunque no se especifica si reside en el prompt, en un buffer externo o en parametros adicionales.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre hiperparametros del ajuste. Tampoco se documenta si el estado continuo se entrena de forma conjunta con los adaptadores FiLM o si se inicializa de forma analitica. Cualquier afirmacion sobre innovaciones adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos) seria especulativa y no consta en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y turco, heredada del modelo base instructivo.
- Razonamiento y seguimiento de instrucciones, presumiblemente conservados del checkpoint Qwen3-4B-Instruct-2507.
- Modulacion dinamica del comportamiento mediante senales de neuromodulacion (FiLM), segun las etiquetas del repositorio.
- Estado continuo entre interacciones ("continual-state"), orientado a escenarios de investigacion sobre memoria o adaptacion persistente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el repositorio no declara modalidades adicionales.
- Modo de pensamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre modulacion de activaciones: el modelo permite estudiar como senales externas aplicadas mediante capas FiLM alteran el estilo, la verbosidad o la cautela de las respuestas sin reentrenar los pesos, lo que facilita experimentos controlados con una unica base de 4B parametros.
- Experimentos de memoria persistente en dialogo: el estado continuo puede emplearse para evaluar si un asistente mantiene preferencias o hechos del usuario a lo largo de sesiones, comparando frente al modelo base sin estado.
- Ajuste de tono y registro en generacion de contenido: las capas FiLM permiten condicionar la salida (formal, tecnico, divulgativo) mediante un vector de modulacion, util en pipelines que sirven varios estilos con un solo checkpoint.
- Prototipado academico de agentes conversacionales: con 4B parametros cabe en GPU de consumo, lo que lo hace adecuado para laboratorios que iteran sobre politicas de dialogo sin infraestructura de gran escala.
- Evaluacion comparativa de tecnicas de adaptacion ligera: sirve como referencia para medir coste y beneficio de FiLM frente a LoRA o ajuste completo en tareas de instruccion en ingles y turco.
- Generacion de texto en turco para estudios linguisticos: al declarar soporte de turco, puede utilizarse en corpus de evaluacion bilingue, siempre que se valide la calidad frente al Qwen3 base.
- Docencia y formacion: el caracter experimental y el tamano reducido permiten inspeccionar el efecto de la modulacion en un entorno de aula o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones bilingues ingles-turco, y no hay comparaciones con el modelo base Qwen/Qwen3-4B-Instruct-2507.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8-9 GB solo para pesos (4B parametros a 2 bytes), mas memoria para KV cache y activaciones; con contexto largo la cifra crece de forma proporcional al numero de tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3,5 GB. Son estimaciones genericas basadas en el tamano de la base; no consta que el repositorio publique pesos cuantizados.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para servicio con lotes y contexto amplio; RTX 4090 (24GB) o RTX A6000 (48GB) para inferencia en fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 en fp16 con contexto moderado; en tarjetas de 8-12 GB requeriria cuantizacion a 8 o 4 bits, no verificada por el autor.
- Opciones de despliegue: no disponibles de forma especifica. Al ser safetensors con base Qwen3, cabria esperar compatibilidad con vLLM, TGI o llama.cpp tras conversion a GGUF, pero la presencia de capas FiLM y estado continuo puede requerir codigo personalizado no incluido en el repositorio.
- Latencia y throughput: no disponibles. El repositorio indica un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que la medicion no se ha actualizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDLIai/autopoiesis-ii-organs | 4B (base Qwen3-4B-Instruct-2507) | no disponible | no disponible | cdli-451-v1 | Gated en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Publico en Hugging Face |
| Qwen3 (familia, otros tamanos) | distinto por variante | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Publico en Hugging Face |

La comparativa se limita al modelo base porque no se han identificado en la informacion proporcionada alternativas equivalentes con modulacion FiLM y estado continuo. Cualquier comparacion de rendimiento con otros modelos de 4B seria especulativa.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: cero descargas, cero likes y ningun benchmark en la informacion disponible; no hay evidencia de que el ajuste FiLM o el estado continuo mejoren al modelo base.
- Riesgo de alucinacion: heredado de Qwen3-4B-Instruct-2507, agravado por la falta de validacion del fine-tune. No se recomienda su uso en tareas factuales sin verificacion.
- Idiomas limitados a ingles y turco segun el etiquetado; el comportamiento en castellano no esta documentado y no deberia asumirse.
- La modulacion FiLM y el estado continuo requieren codigo de inferencia adicional; no se indica si el repositorio incluye scripts, por lo que la reproducibilidad no esta garantizada.
- El repositorio reporta un tamano de 0.0 GB, lo que puede indicar pesos no subidos o una carga incompleta; conviene verificarlo antes de planificar despliegues.
- Licencia cdli-451-v1 distinta de las licencias abiertas habituales: las condiciones de uso comercial, redistribucion y obras derivadas no estan disponibles en la informacion proporcionada y deben revisarse.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade un paso de autorizacion a cualquier integracion automatizada.
- Modelo de investigacion: no se documentan garantias de seguridad, filtros de contenido ni soporte a largo plazo del autor.
- No consta soporte de tool calling ni de razonamiento multi-paso, capacidades relevantes para pipelines de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CDLIai/autopoiesis-ii-organs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
