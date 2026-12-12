# bekhruzsuleyman/alethic-300m

## Resumen

Alethic-300M es un modelo de lenguaje de 300 millones de parametros entrenado desde cero por Bekhruz Suleyman, investigador independiente, con el objetivo de construir un modelo pequeno capaz de escribir codigo, responder en ingles y uzbeko y operar herramientas (lectura, escritura, edicion, shell y busqueda) mediante un pequeno arnes de agente. El repositorio publica tanto el modelo base (solo preentrenamiento, sin ajuste a instrucciones) como la version SFT-3c, ajustada para conversar y emitir llamadas a herramientas.

La arquitectura es un transformer decoder-only con grouped-query attention (GQA) y tokenizador Unigram, con una longitud de contexto de 4.096 tokens. El autor probo una atencion propia llamada SGCA en una comparacion controlada de 1.000 millones de tokens y GQA la supero, por lo que SGCA no se usa en esta version. El preentrenamiento se realizo en una unica GPU H100 de 80 GB, con una mezcla de datos predominantemente de codigo, complementada con texto en ingles y uzbeko.

Su relevancia es doble: por un lado, documenta de forma transparente el proceso completo (datos, protocolo de SFT, resultados por grupo de tareas y limitaciones) de un modelo entrenado por un investigador individual; por otro, sirve como banco de pruebas para evaluar si un modelo de 300M puede sostener un bucle agentico basico con llamadas a herramientas reales. Los resultados publicados son modestos (19/35 en la evaluacion fija de SFT-3c) y el propio autor los presenta como una direccion, no como una prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (GQA) |
| Parametros totales | 300M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch) en la raiz; config y tokenizer en el repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 300M de parametros con GQA y tokenizador Unigram. Se entreno desde cero en una sola H100 de 80 GB. La mezcla de datos esta dominada por codigo, con presencia de texto en ingles y uzbeko; las fuentes declaradas son `bigcode/starcoderdata`, `HuggingFaceFW/fineweb-edu`, `open-web-math/open-web-math` y `HuggingFaceFW/fineweb-2`. El autor menciona una comparacion controlada de 1.000 millones de tokens entre GQA y su propuesta SGCA, en la que GQA resulto mejor, motivo por el que SGCA se descarto para esta version.

El ajuste SFT sigue un protocolo explicito con etiquetas de turno (`<user>`, `<assistant>`), planificacion (`<plan>`), llamada a herramienta (`<call> tool(args) </call>`) y resultado (`<result>`). El conjunto de datos es `bekhruzsuleyman/alethic-newborn`, con 13.810 ejemplos y acceso restringido (hay que aceptar los terminos). La version SFT-3c se entrena con datos en los que cada llamada a herramienta se ejecuto realmente, corrigiendo las debilidades de SFT-3b: hechos erroneos, ediciones en la linea equivocada y repeticion de un ejemplo memorizado. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles y uzbeko.
- Generacion y edicion de codigo, con enfasis en el entrenamiento sobre datos de codigo.
- Llamadas a herramientas (tool calling) mediante el protocolo `<call> tool(args) </call>`, con herramientas de lectura, escritura, edicion, shell y busqueda.
- Planificacion explicita de pasos mediante la etiqueta `<plan>`.
- Ejecucion de bucles agenticos basicos a traves del arnes `alethic-agent`.
- Respuesta a identidad y preguntas cortas dentro del conjunto de evaluacion del autor.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni matemáticas avanzadas sin herramienta.

## Casos de uso

- Agente local de edicion de codigo: el modelo puede emitir llamadas de lectura y escritura sobre ficheros dentro del arnes `alethic-agent`, lo que permite tareas de refactorizacion sencilla en un equipo de desarrollo con recursos limitados.
- Automatizacion de shell en entornos controlados: gracias a la herramienta shell del protocolo SFT, puede encadenar comandos de inspeccion y diagnostico en maquinas de desarrollo o CI, siempre con supervision humana.
- Asistente de documentacion bilingue ingles-uzbeko: su entrenamiento incluye texto en uzbeko, lo que lo hace util para borradores de documentacion tecnica en ese idioma, con revision posterior por un hablante nativo.
- Banco de pruebas para investigacion en agentes: al ser un modelo pequeno con protocolo de herramientas documentado y datos de SFT publicos (bajo solicitud), sirve para experimentar con formatos de llamada a herramientas y evaluar la degradacion de un modelo pequeno en tareas multi-paso.
- Prototipado de pipelines de evaluacion: sus 50 prompts fijos y el esquema de correccion por grupos permiten reutilizar la metodologia para comparar variantes de SFT en modelos de menos de 1B de parametros.
- Educacion y divulgacion: el repositorio de entrenamiento y el informe de resultados permiten explicar el ciclo completo de preentrenamiento, SFT y evaluacion en un solo caso reproducible en una GPU H100.
- Generacion de fragmentos de codigo en local: con 300M de parametros y contexto de 4.096 tokens, puede autocompletar funciones cortas en un portatil con GPU de consumo, sin depender de servicios externos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 50 prompts fijos excluidos del entrenamiento: 35 se corrigen con un checker y 15 se leen a mano. No son benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se incluyen cifras de esos conjuntos.

| Grupo | SFT-3b (temp 0) | SFT-3c (temp 0) | SFT-3c (temp 0,3) |
|---|---|---|---|
| Identidad | 6/6 | 6/6 | 5/6 |
| Respuestas cortas | 2/7 | 5/7 | 4/7 |
| Uzbeko | 1/2 | 1/2 | 0/2 |
| Conocimiento | 0/1 | 1/1 | 1/1 |
| Honestidad | 2/3 | 0/3 | 1/3 |
| Escribir un fichero | 0/4 | 2/4 | 2/4 |
| Corregir un bug | 1/4 | 2/4 | 2/4 |
| Editar en una linea | 0/3 | 0/3 | 0/3 |
| Rechazar | 3/4 | 1/4 | 2/4 |
| **Total** | **16/35** | **19/35** | **18/35** |

SFT-3c mejora en 3 prompts sobre SFT-3b, una diferencia que el propio autor califica de muestra pequena y no concluyente. Los puntos mas debiles son la edicion en una linea concreta (0/3 en todas las variantes) y la honestidad (0/3 en SFT-3c a temperatura 0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 300M en precision completa (fp32) ocupa aproximadamente 1,2 GB de pesos, y en fp16/bf16 alrededor de 0,6 GB; el resto del consumo depende del runtime y del contexto.
- GPU recomendadas: el preentrenamiento se realizo en una H100 de 80 GB, pero la inferencia de un modelo de este tamano no requiere ese hardware.
- GPU de consumo: cabe con holgura en tarjetas consumer con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores, en funcion del runtime y de la precision.
- Opciones de despliegue: el repositorio publica pesos en `model.pt` (PyTorch) y el arnes `alethic-agent`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria. A continuacion se comparan solo los atributos objetivos documentados.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| Alethic-300M | 300M | 4.096 | en, uz | MIT | `model.pt` |
| Alternativas de ~300M (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360M-500M | 32.768 o superior en varios casos | decenas de idiomas | Apache 2.0 o similar | safetensors, GGUF |
| Modelos de ~1B con soporte agentico | ~1B | 32.000 o superior | multilingue | variable | safetensors, GGUF |

La comparacion de rendimiento con esas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: el autor advierte que se equivoca en hechos y aritmetica sin herramienta, por lo que cualquier dato relevante debe verificarse.
- El modelo base de la raiz del repositorio no sigue instrucciones; para chat y herramientas debe usarse `sft/sft3c/`.
- Las respuestas en uzbeko no han pasado una revision completa por parte de hablantes nativos.
- Debilidades documentadas en SFT-3c: edicion en una linea concreta (0/3) y honestidad (0/3 a temperatura 0).
- La evaluacion se basa en 50 prompts, una muestra insuficiente para conclusiones solidas segun el propio autor.
- Riesgo de alucinacion y de repeticion de ejemplos memorizados, documentado en la version anterior SFT-3b.
- Licencia MIT: permite uso comercial, pero el autor declara explicitamente que es un modelo de investigacion y desaconseja su uso para decisiones medicas, legales o financieras.
- El conjunto de datos de SFT esta restringido (gated), lo que limita la reproducibilidad completa del ajuste sin aceptar los terminos.
- El repositorio ocupa 101,8 GB, principalmente por los checkpoints de entrenamiento, lo que encarece la descarga y el almacenamiento.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia estandar, lo que anade trabajo de integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bekhruzsuleyman/alethic-300m
- Conjunto de datos SFT: https://huggingface.co/datasets/bekhruzsuleyman/alethic-newborn
- Repositorio de entrenamiento y resultados: https://github.com/bekhruzsuleyman/alethic-300m
- Agente independiente: https://github.com/bekhruzsuleyman/alethic-agent
- Noticias y resultados del autor: https://bekhruz.org/alethic
