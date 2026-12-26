# KamilPyc/gemma-4-E2B-skyfall-coreai

## Resumen
gemma-4-E2B-skyfall-coreai es un fine-tune comunitario del modelo Gemma 4 E2B en su variante QAT para movil de Google, desarrollado por KamilPyc (PycKamil) para Skyfall, un asistente local de macOS que opera sobre el arbol de accesibilidad del sistema. Resuelve el problema de la automatizacion de interfaz en local: decidir que accion ejecutar (click, press, type, scroll, open, answer, decline o ask) y sobre que elemento de la pantalla, sin enviar datos fuera del Mac.

Se distribuye como bundle LiteRT-LM Core AI (`.litertlm`) de 3,0 GB con contexto de 4096 tokens, donde el decodificador de texto se ejecuta en el Apple Neural Engine, la vision en la GPU y el audio en la CPU. La version 1.1 incorpora entrenamiento con capturas de pantalla ademas de arboles de accesibilidad, lo que multiplica casi por dos los aciertos de senalizacion de controles sobre captura.

Es relevante ahora porque demuestra un caso realista de un modelo de ~2B parametros ajustado y cuantizado para ejecucion on-device en Apple silicon, con datos de evaluacion medidos sobre el propio artefacto `.litertlm` en el Neural Engine y no mediante proxies en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador Gemma 4 E2B, base `google/gemma-4-E2B-it-qat-mobile-transformers`) |
| Parametros totales | ~2B (E2B); cifra exacta no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | QAT del base: atencion 4-bit; MLP 4-bit en capas 0-14 y 2-bit en capas 15-34; proyecciones por capa 8-bit |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, bundle de 15 secciones); pesos base en transformers |

## Arquitectura y entrenamiento
El modelo parte de los pesos QAT para movil de Google (`google/gemma-4-E2B-it-qat-mobile-transformers`), cuyo decodificador es numericamente identico al bundle oficial de Core AI: atencion en 4-bit, MLP en 4-bit en las capas 0-14 y en 2-bit en las 15-34, y proyecciones por capa en 8-bit. El ajuste se realizo con LoRA con cuantizacion consciente (QAT LoRA, rango 16, alpha 32) sobre las lineales de atencion y MLP del decodificador de texto; la model card se corta en ese punto, por lo que el resto de hiperparametros no esta disponible.

Los datos de entrenamiento combinan `macpaw-research/Screen2AX-Tree`, `macpaw-research/Screen2AX-Task`, `macpaw-research/UPad` y `OpenAssistant/oasst1`, con mezcla de datos de replay para preservar el chat general del modelo base. La version 1.1 anade capturas de pantalla al entrenamiento, mas practica con listas, tablas y peticiones de varios pasos. El modelo se entrena sobre cadenas de prompt concretas definidas en el codigo de Skyfall, con modos Router (una letra), Decide (id del elemento o `none`), Verify (si/no), Follow-up (linea corta), Point (posicion sobre captura) y Second opinion (riesgo de una accion).

## Capacidades
- Generacion de texto y respuesta a preguntas generales en ingles, preservada mediante datos de replay (por ejemplo, capital de Francia, aritmetica simple).
- Seleccion de tipo de accion en interfaces: router de una letra entre click, press, type, scroll, open, answer, decline y ask.
- Seleccion de elemento objetivo sobre un arbol de accesibilidad linealizado, o `none` cuando nada encaja.
- Verificacion de pasos (si/no) y generacion de lineas de seguimiento (nombre de app, teclas a pulsar, texto a escribir, respuesta).
- Senalizacion de controles sobre captura de pantalla ("Point to the ..."), util cuando una app no describe sus controles.
- Segunda opinion sobre riesgo de una accion, como capa adicional sobre las reglas de Skyfall.
- Comprension de preguntas sobre listas y tablas visibles en pantalla.
- Capacidad de vision (backend GPU) y audio (backend CPU) presentes en el bundle.
- Ejecucion 100% local on-device en Apple Neural Engine, sin salida de datos.
- Soporte multilingue limitado al ingles; tool calling generico o agentes fuera de Skyfall no disponibles como capacidad documentada.

## Casos de uso
- Automatizacion de macOS en local: Skyfall usa el modelo para elegir en cada paso la accion y el elemento del arbol de accesibilidad de la app en primer plano, sin enviar pantalla ni texto a la nube.
- Control de aplicaciones sin descripcion de controles: para apps con arbol de accesibilidad pobre, el modo Point localiza el control sobre una captura; en el conjunto de prueba 1.1 acerto 96 de 200 objetivos frente a 53 de 1.0.
- Asistentes de accesibilidad: el modelo interpreta comandos hablados o escritos y los traduce en pasos concretos sobre la interfaz, con un router que alcanza 99,4% de acierto en el split de test de UiPad (n=324).
- Automatizacion de tareas administrativas repetitivas: rellenar formularios, abrir apps y pulsar botones encadenando modos Router, Decide y Verify, con verificacion de cada paso (100% en Verify, n=187).
- Respuesta a preguntas sobre contenido en pantalla: consultas sobre listas y tablas de la ventana activa (70 de 77 aciertos en 1.1), sin copiar manualmente el contenido.
- Salvaguarda de acciones: el modo Second opinion marca pasos arriesgados (34 de 40 en 1.1) y reduce falsos positivos sobre pasos inocuos (1 de 40 frente a 3 de 40 en 1.0).
- Prototipado de agentes de interfaz en Mac: sirve como componente de decision para desarrolladores que quieran construir asistentes locales sobre el arbol de accesibilidad, con el codigo y formatos de prompt en el repositorio de Skyfall.
- Asistente de chat local de bajo consumo: gracias a los datos de replay mantiene respuestas generales basicas en ingles sobre Neural Engine, adecuado para consultas sencillas sin conexion.

## Benchmarks y rendimiento

Resultados medidos ejecutando el `.litertlm` en el Neural Engine (sin proxy PyTorch). El conjunto es el split de test de UiPad: 660 decisiones sobre pantallas macOS no vistas en entrenamiento.

| Paso | Base oficial | 1.0 | 1.1 |
|---|---|---|---|
| Router, global (n=324) | 53,1% | 98,1% | 99,4% |
| decline (n=52) | 15,4% | 100% | 100% |
| answer (n=124) | 46,0% | 98,4% | 100% |
| ask (n=10) | 0% | 80,0% | 90,0% |
| press (n=9) | 0% | 100% | 100% |
| click (n=97) | 78,4% | 99,0% | 99,0% |
| scroll (n=7) | 85,7% | 100% | 100% |
| open (n=11) | 100% | 90,9% | 100% |
| type (n=14) | 100% | 100% | 100% |
| Decide, global (n=149) | 89,3% | 100% | 100% |
| Decide, "none" (n=52) | 69,2% | 100% | 100% |
| Verify, global (n=187) | 98,9% | 100% | 100% |

Comparativa interna entre versiones 1.0 y 1.1, ambas ejecutadas en Neural Engine:

| Prueba | 1.0 | 1.1 |
|---|---|---|
| Encuentra el control en una captura (200) | 53 | 96 |
| Imagen de una sola ventana (109) | 40 | 69 |
| Imagen de escritorio completo (91) | 13 | 27 |
| Elige el tipo de paso, test UiPad (324) | 318 | 322 |
| Preguntas sobre listas y tablas en pantalla (77) | 68 | 70 |
| Comandos de estilo hablado no vistos (30) | 23 | 25 |
| Tareas completas en el task bench de Skyfall (52) | 50 | 49 |
| Detecta pasos arriesgados (40) | 35 | 34 |
| Marca pasos inocuos como arriesgados (40, menor es mejor) | 3 | 1 |

## Requisitos de hardware
- Plataforma: Mac con Apple silicon y macOS 27 o posterior; el decodificador de texto corre en el Apple Neural Engine, la vision en GPU y el audio en CPU.
- VRAM/unificado: bundle `.litertlm` de 3,0 GB; requisito exacto de memoria unificada no disponible.
- Se ejecuta en el Neural Engine del propio Mac, por lo que equivale a inferencia on-device en chips Apple (M4 Pro citado en la documentacion para compilacion de grafo, ~30 s la primera carga, con cache posterior); no aplica a GPU NVIDIA ni CUDA.
- Despliegue: LiteRT-LM nightly (`litert-lm-nightly`) y Apple Core AI SDK (`ai-edge-litert-sdk-apple-coreai-nightly`), con comando `litert-lm run ... --backend=npu --vision-backend=gpu --audio-backend=cpu`.
- vLLM, llama.cpp, Ollama o TGI no estan soportados segun la informacion disponible; el formato es LiteRT-LM.
- Latencia y throughput detallados no disponibles; solo se indica el tiempo de compilacion inicial (~30 s en M4 Pro) y su almacenamiento en cache.

## Comparativa con modelos similares

| Modelo | ID | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| gemma-4-E2B-skyfall-coreai (este) | KamilPyc/gemma-4-E2B-skyfall-coreai | ~2B (E2B) | 4096 | computer use sobre arbol de accesibilidad y captura | apache-2.0 |
| Gemma 4 E2B QAT movil (base) | google/gemma-4-E2B-it-qat-mobile-transformers | ~2B (E2B) | no disponible | chat general movil | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su base oficial, el fine-tune mejora sensiblemente en tareas de interfaz: Router de 53,1% a 99,4%, Decide de 89,3% a 100% y Verify de 98,9% a 100% en el split de test de UiPad, conservando respuestas basicas de chat general.

## Limitaciones y advertencias
- Es un fine-tune comunitario, no un lanzamiento oficial de Google.
- Solo ingles: la model card declara `language: en`; no se garantiza uso en castellano u otros idiomas.
- Depende de Mac con Apple silicon y macOS 27 o posterior, y de paquetes nightly de LiteRT-LM y Apple Core AI SDK; no hay caminos de despliegue alternativos documentados.
- El modelo esta entrenado sobre los formatos de prompt exactos definidos en el codigo de Skyfall; fuera de esas cadenas el rendimiento no esta garantizado.
- Los datos de evaluacion son internos (UPad, benches de Skyfall) y con muestras pequenas en varias categorias (ask n=10, scroll n=7, press n=9), por lo que diferencias de pocos casos pueden ser ruido.
- En la version 1.1 la tarea completa en el task bench baja ligeramente respecto a 1.0 (49 frente a 50) y la deteccion de pasos arriesgados pasa de 35 a 34.
- Riesgo de alucinacion no medido en la informacion disponible; las acciones sobre interfaz se verifican con el modo Verify y las reglas del host.
- Sesgos documentados: no disponibles; el uso de `OpenAssistant/oasst1` y conjuntos de MacPaw puede introducir sesgos de escritorio macOS y de idioma ingles.
- Licencia apache-2.0 en el repositorio, pero el uso comercial debe revisarse tambien respecto a las condiciones del modelo base de Google, no detalladas aqui.
- La model card se encuentra truncada en la seccion de construccion; faltan detalles de datos e hiperparametros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
- Proyecto Skyfall: https://github.com/PycKamil/skyfall
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Datasets: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree , https://huggingface.co/datasets/macpaw-research/Screen2AX-Task , https://huggingface.co/datasets/macpaw-research/UPad , https://huggingface.co/datasets/OpenAssistant/oasst1
- Otros enlaces (paper, blog o demo): no disponibles
