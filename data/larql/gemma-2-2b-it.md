# larql/gemma-2-2b-it

## Resumen

`larql/gemma-2-2b-it` es un contenedor VINDEX3 del modelo `google/gemma-2-2b-it` (Gemma 2 instruct, 2B parametros) creado por el usuario larql para su uso con LARQL, un runtime de inferencia e inspeccion de modelos. No es un reentrenamiento ni un fine-tune: redistribuye los pesos BF16 originales de Google sin modificaciones e incorpora la estructura del modelo como un grafo ejecutable e inspeccionable.

Su relevancia no esta en mejorar el modelo base, sino en ofrecer una alternativa de ejecucion sobre CPU y Apple Silicon (Metal) con intervenciones LQL y captura de activaciones, util para interpretabilidad y experimentacion con mecanismos internos. Requiere LARQL v0.7.0 o superior y esta pensado para generacion de texto en modo chat.

El repo ocupa 5,3 GB y no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental de un autor individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), empaquetado como grafo VINDEX3 |
| Parametros totales | 2B (segun el modelo base Gemma 2 2B instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor incluye pesos BF16 sin modificar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 originales + grafo de estructura) |

## Arquitectura y entrenamiento

El contenedor no define un entrenamiento propio: encapsula `google/gemma-2-2b-it@299a8560bedf22ed1c72a8a11e7dce4a7f9f51f8`, un transformer decoder-only de 2.000 millones de parametros ajustado para instrucciones. La innovacion del paquete es el formato VINDEX3, que expone la estructura del modelo como grafo inspeccionable y permite aplicar intervenciones LQL (captura de activaciones y modificaciones en runtime) sobre los pesos originales.

Punto tecnico relevante: la implementacion de LARQL aplica el *attention-score capping* propio de Gemma 2, a diferencia de la atencion `sdpa` por defecto de Hugging Face, que no lo aplica; el autor advierte que esto puede producir textos distintos entre ambos backends. En cuanto a precision numerica, con mas de 300 tokens el error maximo de log-probabilidad es de 8,2e-05 en Metal frente a 6,2e-05 en CPU.

## Capacidades

- Generacion de texto en modo chat (LARQL aplica la plantilla de chat del modelo).
- Captura e intervencion mediante LQL sobre las activaciones internas del modelo.
- Ejecucion en CPU y en Apple Silicon via `larql run --metal`.
- Inspeccion de la estructura del modelo como grafo ejecutable (VINDEX3).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Interpretabilidad mecanica: capturar activaciones con LQL para analizar representaciones internas del modelo sin salir del runtime de inferencia.
- Investigacion de circuitos y ediciones de pesos: aplicar intervenciones sobre nodos concretos del grafo VINDEX3 para estudiar el efecto en la generacion.
- Validacion de tecnicas de interpretabilidad en un modelo pequeño: Gemma 2 2B permite iterar rapido en CPU antes de escalar a modelos mayores.
- Desarrollo del propio runtime LARQL: el contenedor sirve como referencia con digests de procedencia verificables (PROVENANCE.md).
- Prototipado de chat local en Apple Silicon: ejecucion en Metal con error numerico bajo respecto a CPU.
- Comparacion de backends de atencion: evaluar el efecto del attention-score capping frente a la atencion `sdpa` de Hugging Face.
- Educacion y demostraciones de arquitectura de transformers: el grafo inspeccionable hace visible la estructura del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos numericos de rendimiento proporcionados por el autor: error maximo de log-probabilidad con mas de 300 tokens de 8,2e-05 en Metal y 6,2e-05 en CPU. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repo ocupa 5,3 GB y los pesos son BF16 sin cuantizar (aproximadamente 4 GB de pesos para 2B parametros en BF16).
- Ejecucion en CPU documentada por el autor.
- Ejecucion en Apple Silicon documentada (`larql run --metal`).
- GPU dedicadas (A100, H100, RTX 4090): no documentadas.
- Opciones de despliegue: unicamente LARQL v0.7.0 o superior, con `larql run` o `larql chat`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| larql/gemma-2-2b-it | 2B | No disponible | VINDEX3 (BF16) | Gemma Terms of Use | Solo LARQL; CPU y Metal; intervenciones LQL |
| google/gemma-2-2b-it | 2B | No disponible aqui | Safetensors, GGUF (ecosistema habitual) | Gemma Terms of Use | Modelo original; amplio soporte en ecosistema |
| Otros modelos de 2B en el ecosistema | No disponible | No disponible | No disponible | No disponible | No se ofrecen datos comparativos fiables en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia estricta de LARQL v0.7.0 o superior; no es directamente usable con transformers, vLLM, llama.cpp ni Ollama.
- Solo se documenta generacion de texto y LQL; no hay tool calling, agentes ni multimodalidad.
- La diferencia de atencion frente a Hugging Face (`sdpa` sin capping) implica que los textos pueden divergir de los obtenidos con el modelo base en otros backends.
- El modelo hereda los sesgos y el riesgo de alucinacion de Gemma 2 2B instruct; no hay evaluacion publicada del contenedor.
- Licencia Gemma Terms of Use: usos restringidos segun la seccion 3.2 y la Gemma Prohibited Use Policy; no es una licencia permisiva tipo Apache o MIT.
- Autor individual, cero descargas y cero likes en el momento de la consulta: madurez y mantenimiento no verificables.
- El paquete redistribuye pesos de terceros sin modificar; los digests de procedencia deben verificarse en PROVENANCE.md antes de usarlo en produccion.
- Idiomas soportados no documentados en la ficha del contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/larql/gemma-2-2b-it
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Contenedor VINDEX3: https://vindex3.org
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Procedencia y digests: PROVENANCE.md en el repositorio del modelo
