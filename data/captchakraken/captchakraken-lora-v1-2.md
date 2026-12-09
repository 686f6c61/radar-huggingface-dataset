# CaptchaKraken/CaptchaKraken-Lora-v1.2

## Resumen

CaptchaKraken-Lora-v1.2 es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo multimodal Qwen/Qwen3.5-9B para la resolucion automatica de captchas de tipo puzzle. Lo desarrolla el proyecto CaptchaKraken y se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,8 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo base completo.

La version 1.2 introduce dos cambios sustantivos respecto a las versiones anteriores: es el primer modelo de la familia con soporte para desafios animados (presentados como secuencias de fotogramas clave en un unico prompt multi-imagen) y el primero entrenado contra la generacion 2 de prompts del ecosistema CaptchaKraken. Esta segunda caracteristica implica una dependencia estricta del cliente: un cliente anterior a la version 2.5.0 no falla de forma explicita, sino que degrada silenciosamente en todos los puzzles, ya que envia texto de prompt de generacion 1.

El modelo resuelve la tarea de image-text-to-text devolviendo coordenadas normalizadas en una escala 0-1000 (origen en la esquina superior izquierda), e incorpora un contrato de preprocesado estricto en cuanto a presupuesto de pixeles (MIN_PIXELS=200704 y MAX_PIXELS=518400). Su relevancia practica reside en que es un adaptador pequeno y desplegable sobre un modelo base de 9B, con evaluacion contra captchas reales no vistos durante el entrenamiento y una licencia LGPL-3.0 que permite uso comercial y en servicios alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-9B |
| Parametros totales | no disponible para el adaptador; modelo base de 9B (parametros exactos del adaptador no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0-only |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Rango LoRA | r=64, alpha=128, dropout 0.05 |
| Modulos objetivo | torre de lenguaje + torre visual (merger excluido) |
| Presupuesto de pixeles | MIN_PIXELS=200704 (448²), MAX_PIXELS=518400 (720²) |
| Escala de coordenadas | normalizada 0-1000 |
| Version de cliente requerida | captchakraken >= 2.5.0 |
| Generacion de prompt | generacion 2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text. La adaptacion LoRA emplea rango 64, alpha 128 y dropout 0,05, y se aplica tanto a la torre de lenguaje como a la torre visual, excluyendo el modulo merger. Esto significa que el entrenamiento no solo ajusta la generacion de texto, sino tambien la representacion visual de los puzzles, lo cual es coherente con una tarea que exige localizar elementos en la imagen y devolver coordenadas.

El entrenamiento se ejecuto durante 3 epocas con tasa de aprendizaje 1e-4, batch de 1 y acumulacion de gradientes de 8, sobre 58.500 entradas de entrenamiento y 1.548 de validacion. La composicion del dataset es exclusivamente salida de generadores sinteticos propios de CaptchaKraken; los captchas reales capturados se excluyen deliberadamente del entrenamiento y se reservan para evaluacion. Esta separacion es una decision de diseno explicita del autor para detectar cuando un generador deja de reproducir la distribucion de los puzzles reales. No se menciona en la informacion disponible el uso de RLHF o DPO.

Una innovacion operativa destacable es el tratamiento de puzzles animados: se envian como un unico prompt multi-imagen compuesto por fotogramas clave, y la respuesta debe nombrar el fotograma sobre el que se actua, segun la regla de seleccion documentada en `prompts.json`. Ademas, el autor advierte que el parser de razonamiento debe desactivarse con `chat_template_kwargs = {"enable_thinking": false}`, ya que en caso contrario la respuesta se enruta al campo `reasoning` y deja `content` vacio.

## Capacidades

- Resolucion de captchas de tipo puzzle en imagenes estaticas, devolviendo coordenadas normalizadas en escala 0-1000.
- Soporte de captchas animados ("video") mediante prompts multi-imagen de fotogramas clave, indicando el fotograma accionado.
- Comprension visual detallada bajo un presupuesto de pixeles fijo (banda 448²-720²), lo que condiciona la escala a la que el modelo lee el puzzle.
- Generacion de respuestas estructuradas en formato de coordenadas, apta para consumo programatico.
- Compatibilidad con el ecosistema de cliente CaptchaKraken >= 2.5.0, que incluye un registro de modelos que mapea el repositorio a la generacion 2 y sirve las plantillas correspondientes.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; de hecho, el modo de pensamiento debe desactivarse para el uso previsto.

## Casos de uso

- Automatizacion de pruebas end-to-end en CI/CD: el adaptador puede integrarse en suites que recorren fixtures HTML reales, tal como hace la puerta de evaluacion Tier 3 del autor, resolviendo los captchas que aparecen en formularios de prueba sin intervencion manual.
- Monitorizacion de disponibilidad de servicios propios: en entornos donde la organizacion controla el sitio, el modelo permite verificar de forma automatizada que el captcha propio sigue siendo resoluble y no se ha degradado tras un despliegue.
- Investigacion en robustez de captchas: al estar entrenado solo con datos sinteticos y evaluado contra capturas reales retenidas, sirve como banco de pruebas para medir la brecha entre generador y distribucion real.
- Procesamiento por lotes de puzzles estaticos: con coordenadas normalizadas y un contrato de pixeles definido, es sencillo construir un pipeline que normalice la imagen a la banda 448²-720² y consuma la respuesta de forma determinista.
- Manejo de desafios animados en flujos automatizados: el soporte de prompts multi-imagen con fotogramas clave permite abordar captchas que requieren seleccion temporal, un caso que las versiones anteriores de la familia no cubrian.
- Evaluacion comparativa de adaptadores LoRA multimodales: su configuracion concreta (r=64, alpha=128, torre visual incluida) y su conjunto de evaluacion en tres niveles lo convierten en una referencia util para estudiar el ajuste fino de la torre visual frente al ajuste solo del lenguaje.
- Servicio alojado de resolucion bajo licencia permisiva: LGPL-3.0 permite ofrecer el modelo como servicio, siempre que se respeten las obligaciones de licencia al distribuir versiones modificadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la evaluacion interna del autor en tres niveles, con el prompt fijado a generacion 2.

| Nivel | Que mide | Resultado |
|---|---|---|
| Tier 1 | pytest hermetico + paridad de prompt | pasa |
| Tier 2 | Tasa de resolucion graduada frente a captchas estaticos reales retenidos | pasa; puntuacion global 0,6155 (linea base 0,5535, tolerancia 0) |
| Tier 3 | Ejecucion de fixtures HTML en vivo hasta completarlas, en ambos puertos | pasa |

El autor advierte explicitamente que la puntuacion de Tier 2 es una metrica graduada sobre capturas reales no vistas, no una tasa de exito binaria, y que debe interpretarse como senal de regresion y no como cifra de marketing. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,8 GB en el repositorio, pero requiere cargar el modelo base Qwen/Qwen3.5-9B para inferencia; el consumo de VRAM vendra dominado por el modelo base, no por el adaptador.
- VRAM estimada para el modelo base de 9B: no disponible de forma oficial en la informacion proporcionada; depende de la cuantizacion y del backend empleado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, el despliegue en GPU de datacenter (A100, H100) es el escenario natural, aunque no se confirma.
- Encaje en GPU de consumo: no disponible; no se aportan datos sobre cuantizaciones del adaptador ni sobre su compatibilidad con backends de cuantizacion.
- Opciones de despliegue: el autor documenta el uso mediante el cliente captchakraken >= 2.5.0 (pip o npm), sirviendo el adaptador sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito operativo critico: desactivar el modo de pensamiento (`enable_thinking: false`) y respetar la banda de pixeles MIN_PIXELS=200704 / MAX_PIXELS=518400.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaKraken-Lora-v1.2 | LoRA sobre base de 9B | no disponible | Captchas puzzle estaticos y animados, generacion 2 de prompts | LGPL-3.0-only | Hugging Face (37 descargas) |
| Versiones anteriores de CaptchaKraken (generacion 1) | LoRA sobre base de 9B | no disponible | Captchas puzzle estaticos, generacion 1 de prompts | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | Multimodal image-text-to-text generico | no disponible en la informacion | Hugging Face |
| Otros adaptadores de captchas | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con alternativas externas de la misma categoria con datos de rendimiento verificables.

## Limitaciones y advertencias

- Dependencia estricta de la generacion de prompt: enviar un prompt de generacion 1 no produce error, sino una degradacion silenciosa en todos los puzzles. Los clientes anteriores a 2.5.0 codifican el texto de generacion 1 de forma fija.
- Requiere captchakraken >= 2.5.0; el autor indica explicitamente no apuntar clientes antiguos a estos pesos.
- El modo de pensamiento debe desactivarse; de lo contrario la respuesta se enruta a `reasoning` y `content` queda vacio.
- Sensibilidad al presupuesto de pixeles: servir el modelo fuera de la banda 448²-720² le muestra el puzzle a una escala distinta de la aprendida, lo que degrada la lectura.
- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre captchas reales depende de que los generadores reproduzcan la distribucion real, algo que el autor vigila mediante evaluacion con capturas retenidas.
- La puntuacion de Tier 2 (0,6155) es una metrica graduada y debe tratarse como senal de regresion, no como tasa de exito.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de coordenadas, una respuesta incorrecta puede ser plausible y no detectable sin verificacion externa.
- Idiomas soportados: no disponible.
- Licencia LGPL-3.0-only: permite uso, modificacion y redistribucion, incluidos servicios comerciales y alojados; si se distribuye una version modificada, deben conservarse los avisos de licencia y copyright y publicar los cambios bajo LGPLv3.
- Consideracion de uso: la resolucion automatizada de captchas puede contravenir los terminos de servicio de terceros y la legislacion aplicable en materia de acceso no autorizado a sistemas; el uso previsto por el autor se orienta a fixtures propios y evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/CaptchaKraken-Lora-v1.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del adaptador: https://huggingface.co/CaptchaKraken/CaptchaKraken-Lora-v1.2/blob/main/LICENSE
- Prompts y regla de seleccion: https://huggingface.co/CaptchaKraken/CaptchaKraken-Lora-v1.2/blob/main/prompts.json
- Cliente CaptchaKraken (pip): `pip install "captchakraken>=2.5.0"`
- Cliente CaptchaKraken (npm): `npm install captchakraken@^2.5.0`
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
