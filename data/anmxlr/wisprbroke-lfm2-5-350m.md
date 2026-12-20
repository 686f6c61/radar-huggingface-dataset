# anmxlr/wisprbroke-lfm2.5-350m

## Resumen

`anmxlr/wisprbroke-lfm2.5-350m` es un modelo de generacion de texto afinado a partir de `LiquidAI/LFM2.5-350M` (354.483.968 parametros) y publicado por el usuario anmxlr bajo licencia Apache 2.0. Su proposito es muy concreto: limpiar y corregir texto transcrito por dictado (puntuacion, mayusculas, muletillas, errores de reconocimiento) sin necesidad de utilizar system prompts, algo que el autor presenta como alternativa mas rapida a emplear un LLM de proposito general con instrucciones de sistema.

El modelo se distribuye en formato GGUF y esta pensado para ejecutarse integramente en el dispositivo del usuario, dentro de la aplicacion WisprBroke. Al estar construido sobre un modelo base de 350 millones de parametros, su huella en disco es de aproximadamente 0,4 GB, lo que lo hace viable en portatiles, moviles o entornos de escritorio sin GPU dedicada. Su ambito linguistico declarado es unicamente el ingles.

La relevancia practica radica en el patron de uso: en lugar de cargar un modelo grande con un prompt de sistema largo para una tarea de transformacion de texto muy acotada, se especializa un modelo pequeno en esa unica tarea, reduciendo latencia y coste computacional. Es un ejemplo claro de destilacion de funcionalidad hacia modelos compactos para aplicaciones de dictado y productividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2.5-350M; la model card no detalla la arquitectura) |
| Parametros totales | 354.483.968 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que deriva de `LiquidAI/LFM2.5-350M` y de que se usa para generacion de texto (`pipeline_tag: text-generation`). El autor no publica en la model card el numero de tokens de entrenamiento, la composicion del dataset de afinado, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas especificas del afinado.

Lo unico que se explicita es el objetivo del ajuste: eliminar la dependencia de system prompts para la tarea de limpieza de transcripciones. Esto sugiere un entrenamiento supervisado sobre pares de texto transcrito crudo y texto limpio, pero el proceso concreto no esta documentado en la informacion proporcionada.

## Capacidades

- Generacion de texto orientada a la limpieza y correccion de transcripciones de voz.
- Correccion de puntuacion, mayusculas y errores tipicos de reconocimiento automatico del habla.
- Funcionamiento sin system prompts: la tarea de limpieza esta incorporada en el comportamiento del modelo.
- Ejecucion local en dispositivo (el autor indica que corre enteramente en local).
- Conversacional segun los tags del Hub (`conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Limpieza de dictado en aplicaciones de escritorio: el modelo recibe la salida cruda del motor de reconocimiento de voz y devuelve texto con puntuacion y mayusculas corregidas, sin necesidad de construir un prompt de sistema, lo que reduce el coste por peticion frente a un LLM general.
- Integracion en la app WisprBroke: es el caso de uso para el que fue construido explicitamente, segun la model card, y se ejecuta en local en el dispositivo del usuario.
- Correccion de notas de reuniones transcritas: se puede pasar la transcripcion bruta de una reunion y obtener un texto legible para archivar o compartir, con la ventaja de que el proceso no sale del equipo.
- Preprocesado de subtitulos y transcripciones de video: limpiar la salida de un ASR antes de generar subtitulos, eliminando muletillas y anadiendo puntuacion.
- Dictado en entornos con privacidad estricta: al ejecutarse en local con 0,4 GB de pesos, encaja en escenarios donde no se permite enviar audio o texto a servicios en la nube.
- Prototipado de pipelines de voz a texto en movil o edge: su tamano de 350 millones de parametros permite incluirlo en aplicaciones donde un modelo de miles de millones no cabria.
- Filtrado previo en sistemas de atencion al cliente basados en voz: normalizar la transcripcion del cliente antes de pasarla a un sistema de enrutamiento o a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 354 millones de parametros en GGUF, el peso en disco es de aproximadamente 0,4 GB, por lo que la memoria necesaria es del orden de unos cientos de MB segun la cuantizacion.
- GPU recomendadas: no se especifican; por tamano, el modelo es apto para GPU de consumo e incluso para CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: al distribuirse en GGUF, es compatible con llama.cpp y con runners basados en GGUF como Ollama; el Hub lo marca como `endpoints_compatible`. Otras opciones (vLLM, TGI) no estan documentadas para este modelo.
- Latencia y throughput estimados: el autor afirma que es "significativamente mas rapido" que usar LLMs de proposito general con system prompts, pero no se publican cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anmxlr/wisprbroke-lfm2.5-350m | 354.483.968 | No disponible | Apache 2.0 | GGUF | Afinado para limpieza de transcripciones en ingles |
| LiquidAI/LFM2.5-350M | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Modelo base del que deriva el anterior |
| Modelos generales de 350M-1B | Variable | Variable | Variable | Variable | No se dispone de datos concretos de comparacion en la informacion proporcionada |

La unica comparacion solida que permite la informacion disponible es con su modelo base, `LiquidAI/LFM2.5-350M`, del que hereda el tamano y al que anade el ajuste especifico para limpieza de texto dictado. No se dispone de datos de benchmarks ni de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo pequeno especializado en reescritura de texto, puede introducir cambios no deseados en el contenido si la entrada se aleja del dominio de transcripciones.
- Limitaciones de idioma: el modelo declara unicamente ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base `LiquidAI/LFM2.5-350M` por si anaden terminos adicionales.
- Caveats para produccion: el modelo esta afinado para una tarea muy concreta (limpieza de transcripciones) y no debe esperarse de el un comportamiento generalista; no hay documentacion sobre longitud de contexto, cuantizaciones recomendadas ni evaluaciones de calidad.
- La model card no incluye informacion sobre datos de entrenamiento, evaluacion ni limitaciones conocidas del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/anmxlr/wisprbroke-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Sitio del autor / aplicacion WisprBroke: https://www.anmxlr.dev/wisprbroke
