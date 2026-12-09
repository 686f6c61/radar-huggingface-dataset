# JamieBradfield/JamieBradfield

## Resumen

JamieBradfield/JamieBradfield no es un modelo de lenguaje, sino un repositorio de tipo perfil publicado en Hugging Face bajo la etiqueta `profile`, con licencia Apache 2.0. El autor, Jamie Bradfield, lo utiliza como tarjeta de presentacion tecnica de su trabajo en torno a sistemas LLM locales: fine-tuning (QLoRA, DPO), evaluacion, cuantizacion GGUF y serving sobre hardware AMD con ROCm. No contiene pesos, tokenizador ni configuracion de inferencia.

El contenido del repositorio describe varios proyectos propios: un fine-tune de tool calling sobre un destilado de 9B con 1.090 conversaciones en formato ShareGPT y rango LoRA 16 (0,32 % de parametros entrenables, 274 pasos), un fine-tune fallido documentado con cuatro defectos concretos, un adaptador GRPO entrenado en ROCm para coordinacion multiagente y un archivo de benchmarks de throughput en tarjetas AMD. Tambien incluye enlaces a releases cuantizados en GGUF y un espacio de Hugging Face con estudios de rendimiento.

Por tanto, esta ficha documenta un artefacto de tipo perfil y no un modelo evaluable: no hay arquitectura, parametros, contexto ni resultados de benchmarks del propio repositorio. Cualquier dato de rendimiento que aparezca en la model card corresponde a los modelos referenciados por el autor, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de tipo perfil, sin pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no contiene pesos; los proyectos enlazados usan BF16 y GGUF) |

## Arquitectura y entrenamiento

No aplica. El repositorio es una pagina de perfil con la etiqueta `profile` y no incluye codigo de entrenamiento, configuracion de modelo ni artefactos de pesos. La model card describe practicas de entrenamiento aplicadas a otros proyectos: QLoRA con rango 16 y 0,32 % de parametros entrenables sobre 274 pasos para un fine-tune de tool calling, renderizado del corpus al chat template objetivo, y un adaptador GRPO entrenado sobre ROCm en el que dos agentes aprenden a coordinarse mediante un entorno Kanban compartido con llamadas a herramientas deterministas.

Tambien se documenta un caso de fallo de entrenamiento con cuatro defectos identificados: corpus que no cubria el comportamiento objetivo, 92 % del banco de prompts reciclado de otra linea de modelos, ausencia de loss masking y una perdida que descendio a 0,14 por repeticion del system prompt en lugar de convergencia real, con un 91,8 % del modelo estructuralmente no entrenable por su diseno de expertos enrutados. Estos datos pertenecen a proyectos distintos y no describen el presente repositorio.

## Capacidades

- No es un modelo de inferencia: no genera texto, no razona, no ejecuta codigo ni soporta tool calling.
- Funciona como portafolio tecnico: enlaza fine-tunes de tool calling, adaptadores de RL, releases GGUF y estudios de throughput.
- Documenta metodologia de evaluacion: splits held-out sin fuga, ejecuciones repetidas y reporte de la dispersion.
- Documenta practicas de cuantizacion GGUF para AMD con verificacion del requant frente a los pesos fuente.
- Documenta serving con llama.cpp, vLLM y llama-swap bajo un presupuesto de VRAM fijo.
- No dispone de capacidades multilingues, vision, audio ni modo de razonamiento propias.

## Casos de uso

- Referencia para evaluar la metodologia de un ingeniero de LLM: el perfil enumera practicas concretas (QLoRA, DPO, GRPO, cuantizacion, serving) y sirve para valorar experiencia antes de una colaboracion.
- Consulta de recetas de fine-tuning de tool calling: el proyecto enlazado describe corpus de 1.090 conversaciones en ShareGPT con esquemas de herramientas en el system prompt y rango LoRA 16.
- Estudio de casos de fallo: la documentacion del fine-tune fallido permite extraer lecciones sobre loss masking, cobertura del corpus y limites de entrenabilidad en arquitecturas MoE.
- Reproduccion de benchmarks en AMD: el espacio bench-archive recoge seis estudios de throughput con metodo, fallos previos y limites de validez declarados.
- Seleccion de releases GGUF para GPUs AMD: los repositorios enlazados incluyen requants verificados y chat templates corregidos.
- Aprendizaje de RL en hardware de consumo: el adaptador GRPO sobre ROCm sirve como ejemplo de entrenamiento multiagente con recursos limitados.
- Localizacion de contactos profesionales: la model card indica Upwork y las discusiones de los repositorios como vias de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del repositorio en la informacion disponible. Los unicos datos numericos de la model card pertenecen a proyectos enlazados y no son atribuibles a este artefacto:

| Proyecto referenciado | Metrica declarada |
|---|---|
| qwen3.8-9b-hermes-function-calling-v1 | 43/45 en sonda de 45 filas frente a 39/45 del modelo base |
| BOGO-35B-A3B-GGUF | Perdida de 0,14 por repeticion del system prompt; 91,8 % del modelo no entrenable |
| Spark-X2.6-4B-AgentFast | 39,4 % mas rapido por llamada, con dano al canal de razonamiento |
| LFM3-1.7B-Cooperation-Reflex-LoRA | Sin metricas cuantitativas en la informacion disponible |

## Requisitos de hardware

- VRAM para inferencia: no aplica, el repositorio no contiene pesos.
- GPU recomendadas: no aplica para este repositorio; los proyectos enlazados se orientan a tarjetas AMD con ROCm.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica; el autor documenta experiencia con llama.cpp, vLLM y llama-swap en sus propios proyectos.
- Latencia y throughput: no disponibles para este repositorio; el espacio bench-archive recoge mediciones de terceros proyectos.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto es un perfil de autor y no un modelo de lenguaje. La comparacion con LLM de 9B, 4B o 35B-A3B resultaria invalida al no compartir categoria.

## Limitaciones y advertencias

- No es un modelo: no puede desplegarse, ejecutarse ni evaluarse como tal; cualquier intento de cargarlo con transformers, llama.cpp o vLLM fallara.
- Los datos de rendimiento citados en la model card corresponden a otros repositorios y no han sido verificados de forma independiente.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual en la mayoria de entornos, lo que sugiere un posible error de metadatos o de reloj en el registro.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- La licencia Apache 2.0 se aplica al contenido del repositorio, pero no concede derechos sobre los modelos de terceros referenciados, que mantienen sus propias licencias.
- El perfil depende de enlaces externos (Upwork, espacios y repositorios de Hugging Face) cuya disponibilidad puede cambiar.
- No se declaran sesgos, riesgos de alucinacion ni limitaciones de idioma porque no hay modelo subyacente que los presente.

## Enlaces

- Repositorio de perfil: https://huggingface.co/JamieBradfield/JamieBradfield
- Fine-tune de tool calling: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-function-calling-v1
- Fine-tune fallido documentado: https://huggingface.co/JamieBradfield/BOGO-35B-A3B-GGUF
- Adaptador GRPO en ROCm: https://huggingface.co/JamieBradfield/LFM3-1.7B-Cooperation-Reflex-LoRA
- Archivo de benchmarks: https://huggingface.co/spaces/JamieBradfield/bench-archive
- SFT con salida temprana: https://huggingface.co/JamieBradfield/Spark-X2.6-4B-AgentFast
- Release GGUF cuantizado: https://huggingface.co/JamieBradfield/Dirk-Qwen3.8-9B-GGUF
