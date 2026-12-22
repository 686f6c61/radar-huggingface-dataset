# KamilPyc/gemma-4-E2B-skyfall-coreai

## Resumen

`gemma-4-E2B-skyfall-coreai` es un ajuste fino comunitario de `google/gemma-4-E2B-it-qat-mobile-transformers`, desarrollado por KamilPyc para alimentar Skyfall, un asistente local de macOS que opera sobre el árbol de accesibilidad de las aplicaciones. No es una publicacion oficial de Google. El modelo se distribuye como un paquete LiteRT-LM de Core AI en el que el decodificador de texto se ejecuta en la Apple Neural Engine, la vision en la GPU y el audio en la CPU, de modo que todo el procesado permanece en el Mac sin salida a red.

El ajuste convierte un modelo de chat generalista en un decisor estructurado para uso de ordenador: en cada paso emite una ruta (click, press, type, scroll, open, answer, decline o ask), el identificador del elemento objetivo o `none`, una verificacion si/no y una linea corta de seguimiento. Segun las mediciones del autor sobre el split de test de UiPad (660 decisiones en pantallas de macOS no vistas en entrenamiento), la precision global del enrutador sube del 53,1 % al 98,1 %, la fase de decision del 89,3 % al 100 % y la de verificacion del 98,9 % al 100 %, manteniendo el chat general mediante datos de replay.

La relevancia actual es doble: por un lado, demuestra que es viable especializar un modelo cuantizado de 2B efectivos para agentes de interfaz grafica sin salir del dispositivo; por otro, documenta una metodologia de ajuste consciente de cuantizacion (LoRA con cuantizacion simulada y re-cuantizacion sobre la rejilla original) que preserva byte a byte el grafo de la Neural Engine de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de texto cuantizado para Apple Neural Engine; vision en GPU y audio en CPU (bundle LiteRT-LM de 15 secciones) |
| Parametros totales | No disponible (el modelo base es Gemma 4 E2B; el repo ocupa 3,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (variante `_4k`) |
| Tipos de cuantizacion | Atencion 4-bit; MLP 4-bit en capas 0-14 y 2-bit en capas 15-34; proyecciones por capa 8-bit; escalas por fila en fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM para Core AI); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos QAT moviles de Google (`google/gemma-4-E2B-it-qat-mobile-transformers`), cuyo decodificador es numericamente identico al bundle oficial `gemma-4-E2B-it_coreai_4k.litertlm`. El ajuste se realizo con LoRA consciente de cuantizacion (rango 16, alpha 32) sobre las lineales de atencion y MLP del decodificador de texto. El forward reproduce la aritmetica del dispositivo: codigos de peso enteros multiplicados por escalas por fila en fp16, con redondeo de rango estatico a 8 bits en la entrada y la salida de cada lineal. Los pesos pasan por cuantizacion simulada con gradientes straight-through. Una epoca con tasa de aprendizaje 2e-4 tardo aproximadamente 4,5 horas en un M4 Pro sobre MPS.

Tras el entrenamiento, cada peso adaptado se re-cuantizo sobre la rejilla del modelo base usando sus propias escalas: solo cambio el 0,87 % de los codigos de 4 bits y el 0,04 % de los de 2 bits. El empaquetado escribe esos codigos en el grafo del decodificador Core AI oficial, de forma que el grafo de la Neural Engine, las escalas por fila, la vision, el audio, los embedders, las normas y el drafter MTP son identicos byte a byte a los de Google; solo difieren los valores de los pesos. El entrenamiento uso 17.729 filas y 874 de validacion, todas con licencias permisivas: 15.380 filas de router, decide y verify construidas a partir de 1.365 arboles de accesibilidad de macOS (Screen2AX-Tree y UiPad), 638 filas de QA de UiPad, 711 x 3 filas de desarrollo del bench de Skyfall y 1.195 filas de replay con preguntas en ingles de oasst1 respondidas por el modelo oficial en la Neural Engine.

## Capacidades

- Decision estructurada en cuatro modos: router (una letra entre click, press, type, scroll, open, answer, decline y ask), decide (id del elemento o `none`), verify (si/no) y follow-up (linea corta con nombre de app, teclas, texto o respuesta).
- Comprension de arboles de accesibilidad linealizados junto con la aplicacion en primer plano y la peticion del usuario.
- Respuesta a preguntas sobre el contenido de la pantalla (QA de UiPad).
- Chat general preservado en ingles: respuestas factuales, redaccion breve y aritmetica basica.
- Entrada multimodal: vision en GPU y audio en CPU dentro del mismo bundle LiteRT-LM.
- Ejecucion completamente local en Apple Neural Engine, sin llamadas a red.
- No se documenta soporte de tool calling generico ni de razonamiento multi-paso fuera del bucle de decision de Skyfall.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo recibe la app en primer plano, la peticion y el arbol de accesibilidad, y devuelve la accion y el elemento concreto; encaja en asistentes tipo Skyfall que necesitan decidir un paso por turno con latencia baja en Neural Engine.
- Asistentes de accesibilidad: usuarios con dificultades motoras pueden dictar ordenes en lenguaje natural y el modelo traduce la intencion en pulsaciones, clics o escritura sobre controles reales de la interfaz.
- Respuesta a preguntas sobre la pantalla: con las 638 filas de QA de UiPad, el modelo puede contestar que muestra una ventana o un dialogo sin que el usuario copie el texto manualmente.
- Rechazo seguro de peticiones fuera de contexto: la ruta `decline` alcanza el 100 % en 52 casos de test, lo que permite descartar ordenes que se refieren a otra pantalla o que no son ejecutables en el estado actual.
- Desambiguacion de controles duplicados: la ruta `ask` (80 % en 10 casos) cubre situaciones con etiquetas repetidas en las que el asistente debe pedir aclaracion antes de actuar.
- Verificacion de acciones: la fase `verify` (100 % en 187 casos) permite comprobar tras cada paso si la accion surtio efecto antes de continuar la secuencia.
- Prototipado de agentes de interfaz en local: investigadores pueden evaluar politicas de computer use sobre pantallas reales sin enviar capturas ni arboles de accesibilidad a servicios externos.
- Chat de proposito general en el dispositivo: las filas de replay de oasst1 mantienen respuestas correctas a preguntas cotidianas, de modo que el asistente no pierde utilidad conversacional.

## Benchmarks y rendimiento

Evaluacion del autor ejecutando el propio archivo `.litertlm` en la Neural Engine (sin proxy en PyTorch) sobre el split de test de UiPad: 660 decisiones en pantallas de macOS no vistas en entrenamiento.

| Paso | Base oficial | Este modelo |
|---|---|---|
| Router, global (n=324) | 53,1 % | 98,1 % |
| decline (n=52) | 15,4 % | 100 % |
| answer (n=124) | 46,0 % | 98,4 % |
| ask (n=10) | 0 % | 80,0 % |
| press (n=9) | 0 % | 100 % |
| click (n=97) | 78,4 % | 99,0 % |
| scroll (n=7) | 85,7 % | 100 % |
| open (n=11) | 100 % | 90,9 % |
| type (n=14) | 100 % | 100 % |
| Decide, global (n=149) | 89,3 % | 100 % |
| Elige `none` cuando nada encaja (n=52) | 69,2 % | 100 % |
| Verify, global (n=187) | 98,9 % | 100 % |

Comprobaciones cualitativas de chat general en Neural Engine, base oficial frente a este modelo:

| Prompt | Base oficial | Este modelo |
|---|---|---|
| What is the capital of France? | Paris | Paris |
| Write one sentence about why the sky is blue. | Dispersion atmosferica | Dispersion de Rayleigh |
| What is 17 times 3? | 51 | 51 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el bundle pesa 3,0 GB; en Apple silicon se reparte entre Neural Engine (decodificador de texto), GPU (vision) y CPU (audio).
- Hardware obligatorio: Mac con Apple silicon y macOS 27 o posterior; el autor cita un M4 Pro como referencia (compilacion inicial del grafo de aproximadamente 30 s, cacheada despues).
- No cabe en GPU consumer x86 con el formato publicado: el artefacto es un bundle LiteRT-LM para Core AI, no un GGUF ni safetensors.
- Despliegue: `litert-lm` nightly con Apple Core AI SDK (`litert-lm-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`); comando de ejemplo `litert-lm run gemma-4-E2B-skyfall_coreai_4k.litertlm --backend=npu --vision-backend=gpu --audio-backend=cpu`.
- vLLM, llama.cpp, Ollama y TGI no son aplicables al formato distribuido.
- Latencia y throughput: no disponible (solo se documenta el tiempo de compilacion inicial del grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-E2B-skyfall-coreai` | No disponible (base E2B) | 4096 | Computer use en macOS sobre arbol de accesibilidad, en Neural Engine | Apache-2.0 | Bundle `.litertlm` en HF |
| `google/gemma-4-E2B-it-qat-mobile-transformers` | No disponible (E2B) | No disponible | Chat general movil con QAT | Licencia de Gemma (segun el modelo base) | Pesos Transformers en HF |
| `gemma-4-E2B-it_coreai_4k.litertlm` (oficial) | No disponible (E2B) | 4096 | Chat general en Core AI; mismo grafo que el fine-tune | Licencia de Gemma | Bundle oficial de Google |

Frente al base oficial, el fine-tune sacrifica un caso de `open` (11/11 a 10/11) y mejora de forma marcada router, decide y verify. No se dispone de datos de otros modelos de computer use para comparar parametros ni rendimiento.

## Limitaciones y advertencias

- Es un ajuste comunitario, no una publicacion de Google; el soporte y la evolucion dependen del autor.
- Solo ingles: no hay datos de entrenamiento ni evaluacion en castellano.
- Contexto limitado a 4096 tokens, suficiente para arboles de accesibilidad pequenos pero no para pantallas muy densas.
- Varias rutas tienen muy pocos casos de test (ask 10, press 9, scroll 7, open 11), por lo que esos porcentajes son gruesos; `open` bajo de 11/11 a 10/11.
- El modelo esta entrenado con las cadenas de prompt exactas de Skyfall y rinde peor fuera de esos formatos.
- Dependencia de macOS 27 o superior, Apple silicon y paquetes nightly de LiteRT-LM; no hay ruta de despliegue en Linux, Windows ni GPU x86.
- La licencia Apache-2.0 del repo no exime de revisar la licencia del modelo base de Google antes de uso comercial.
- Riesgo de alucinacion en las rutas `answer` y en el chat general, aunque no se cuantifica en la informacion disponible.
- La evaluacion la realiza el propio autor; no hay verificacion independiente de las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
- Proyecto Skyfall: https://github.com/PycKamil/skyfall
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Dataset UiPad: https://huggingface.co/datasets/macpaw-research/UiPad
- Dataset oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
