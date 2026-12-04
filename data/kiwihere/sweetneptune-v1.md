# KiwiHere/SweetNeptune-v1

## Resumen

SweetNeptune-v1 es un modelo de lenguaje derivado de ibm-granite/granite-3.3-2b-instruct, publicado por el usuario KiwiHere en Hugging Face. Se trata de un fine-tune de tipo "abliterated", es decir, se ha identificado y eliminado la direccion de rechazo (refusal direction) de las activaciones internas del modelo mediante ortogonalizacion, con el objetivo de reducir el comportamiento de negativa ante ciertas peticiones. Ademas, se ha aplicado un ajuste supervisado (SFT) con QLoRA para dotar al modelo de una identidad propia denominada SweetNeptune.

El modelo conserva la arquitectura del Granite 3.3 2B Instruct de IBM, un transformer denso de aproximadamente 2.530 millones de parametros, y hereda su ventana de contexto y capacidades generales. La relevancia de esta ficha radica en que documenta un caso de fine-tune comunitario de bajo coste computacional (entrenamiento en CPU con QLoRA) sobre una base corporativa, con una licencia Apache 2.0 declarada en el repositorio, aunque el modelo base original de IBM tiene su propia licencia Granite.

Se trata de un modelo de nicho, con un conjunto de entrenamiento muy reducido (alrededor de 200 ejemplos) y descargas minimas, orientado a uso personal y experimental. No dispone de pipeline declarado ni de resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de IBM Granite 3.3 2B Instruct) |
| Parametros totales | 2.533.539.840 (~2,53 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF (el autor menciona conversion a GGUF); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (declarada en el repositorio); el modelo base es IBM Granite license |
| Formato de pesos | safetensors (repo de 5,1 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-3.3-2b-instruct, un transformer denso de aproximadamente 2,53 mil millones de parametros. Sobre esta base, el autor aplico dos procesos secuenciales. Primero, un ajuste supervisado con QLoRA (rango r=32, alpha=64, 2 epocas, ejecutado en CPU) sobre un conjunto de aproximadamente 200 ejemplos, con el objetivo de ensenar la identidad SweetNeptune y un comportamiento de chat directo. Posteriormente, se realizo una ablacion de la direccion de rechazo (abliteration): se identifico la direccion de rechazo contrastando activaciones sobre prompts daninos frente a inofensivos, y se ortogonalizo dicha direccion en las siete proyecciones de atencion y MLP, asi como en lm_head, en multiples capas seleccionadas automaticamente (aquellas con |d de Cohen| >= 5,0).

El flujo de trabajo declarado por el autor es: entrenar, fusionar (merge), abliterar y convertir a GGUF. No se especifica el numero de tokens de entrenamiento total, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es la aplicacion de abliteration multi-capa sobre un modelo pequeno, una tecnica que busca reducir negativas sin reentrenar desde cero, aunque el propio autor advierte que no es perfecta.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas del modelo base Granite 3.3 2B Instruct.
- Comportamiento de chat con una identidad definida (SweetNeptune) y un estilo directo y calmado, segun la model card.
- Reduccion del comportamiento de rechazo gracias a la abliteration, lo que amplia el rango de peticiones que el modelo atendera.
- Capacidades de razonamiento y codigo heredadas del modelo base (no verificadas en esta ficha por ausencia de benchmarks).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Experimentacion con tecnicas de abliteration: el modelo sirve como caso de estudio reproducible para investigadores interesados en medir el efecto de eliminar la direccion de rechazo en modelos pequenos, comparando activaciones y comportamiento antes y despues.
- Prototipado de asistentes conversacionales en ingles: al ser un modelo de 2,5 mil millones de parametros, puede ejecutarse en hardware modesto para validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: su tamano permite inferencia en CPU o en GPU de consumo mediante cuantizacion GGUF, util para demos locales y pruebas offline.
- Generacion de texto creativo y de personaje: el SFT orientado a persona lo hace adecuado para experimentar con voces y estilos narrativos definidos, aunque con un rango de persona estrecho segun el autor.
- Investigacion sobre sesgos y seguridad: permite estudiar como cambia la tasa de rechazo y la calidad de respuesta tras la abliteration, un tema relevante en la evaluacion de alineamiento.
- Base para fine-tunes comunitarios: dado su licencia Apache 2.0 declarada y su tamano reducido, puede servir como punto de partida para nuevos ajustes experimentales en proyectos personales.
- Educacion y divulgacion: util para explicar de forma practica que es la abliteration, el QLoRA y la conversion a GGUF en talleres y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 6-8 GB.
- Cuantizacion GGUF: el autor menciona conversion a GGUF, por lo que es viable en configuraciones de 4 bits (aproximadamente 1,5-2 GB de pesos) y 8 bits (aproximadamente 3 GB).
- GPU recomendadas: tarjetas de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) son mas que suficientes; tambien cabe en GPUs de gama media con 8 GB en cuantizacion.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas, y en cuantizacion incluso en equipos con menos VRAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en fp16; tambien transformers con bitsandbytes para cuantizacion en carga.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SweetNeptune-v1 | ~2,53 B | no disponible | Apache 2.0 (repo); base IBM Granite license | Hugging Face, 17 descargas | Abliterated, SFT de ~200 ejemplos |
| ibm-granite/granite-3.3-2b-instruct | ~2,53 B | no disponible | IBM Granite license | Hugging Face (oficial IBM) | Modelo base, sin abliteration, con alineamiento estandar |
| Modelos abliterated comunitarios de tamano similar | variable | variable | variable | Hugging Face | Alternativas de la misma practica; no se dispone de datos concretos en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration no es perfecta: el autor advierte que pueden persistir algunos rechazos y que la capacidad general puede degradarse ligeramente.
- El conjunto de entrenamiento es muy pequeno (~200 ejemplos), por lo que la persona resultante es estrecha y puede no generalizar bien.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia declarada en el repositorio es Apache 2.0, pero el modelo base es IBM Granite license; conviene revisar los terminos del modelo base antes de un uso comercial, ya que pueden imponer restricciones adicionales.
- El uso previsto declarado por el autor es personal con modelos abliterated; no se recomienda para produccion sin evaluacion previa de seguridad y calidad.
- Al haberse eliminado la direccion de rechazo, el modelo puede generar contenido que un modelo alineado rechazaria; es responsabilidad del usuario aplicar filtros y salvaguardas.
- Sin pipeline declarado ni benchmarks, la evaluacion objetiva del modelo queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/KiwiHere/SweetNeptune-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
