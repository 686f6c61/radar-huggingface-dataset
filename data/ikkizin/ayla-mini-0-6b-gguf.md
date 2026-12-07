# ikkizin/ayla-mini-0.6b-GGUF

## Resumen

Ayla Mini 0.6B es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario ikkizin para actuar como motor de function calling de la asistente Ayla, integrada en la aplicacion Ilha para Windows. El modelo resuelve un problema muy concreto: interpretar peticiones en portugues y emitir la llamada a la herramienta correcta (reproduccion de musica, control de volumen, recordatorios, notas, apertura de aplicaciones y juegos, busquedas) sin depender de conexion a internet ni de claves de API, ejecutandose integramente en el PC del usuario.

La relevancia del modelo radica en su eficiencia: con solo 596 millones de parametros y un unico archivo GGUF Q8_0 de 0,6 GB, consigue 63-64 aciertos sobre 68 peticiones reales en el banco de pruebas propio del autor, frente a 44 del Qwen3-1.7B sin ajustar y 15 del Qwen3-0.6B sin ajustar. Esto demuestra que un ajuste fino pequeno y especifico puede superar a modelos de mayor tamano en una tarea de dominio cerrado.

La arquitectura subyacente es la del Qwen3-0.6B, un transformer denso de la familia Qwen3, cuantizado a GGUF Q8_0 para su uso con llama.cpp. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), ajuste LoRA r=16 |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 6144` |
| Tipos de cuantizacion | GGUF Q8_0 (unico archivo publicado) |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de Alibaba con 596 millones de parametros. Sobre el se aplico un ajuste fino LoRA con rango r=16 durante 2 epocas, usando 2.249 ejemplos generados especificamente para el entrenamiento: peticiones de usuario, llamadas de herramienta y conversacion corta. El autor indica explicitamente que ninguna conversacion personal se incluyo en el dataset. El entrenamiento se realizo en una unica GPU RTX 3050 de 6 GB, lo que subraya el caracter ligero del procedimiento.

El formato de herramientas con el que se entreno sigue las reglas de la aplicacion Ilha: cada herramienta se describe con un nombre, una frase de descripcion y sus parametros. El autor advierte que fuera de ese ecosistema el modelo funciona mejor si las herramientas se describen de la misma manera. El ejemplo de despliegue con llama-server incluye `--jinja` y `--reasoning-budget 0`, lo que sugiere que se desactiva el modo de razonamiento extendido de la familia Qwen3 para priorizar latencia y llamadas directas a herramientas.

## Capacidades

- Generacion de llamadas a funciones (function calling) en portugues para un conjunto cerrado de herramientas de escritorio.
- Interpretacion de peticiones de usuario orientadas a acciones: musica, volumen, recordatorios, notas, apertura de aplicaciones y juegos, busquedas.
- Conversacion corta de soporte a la interaccion con herramientas.
- Ejecucion local sin conexion a internet y sin claves de API.
- Compatibilidad con el endpoint de llama.cpp (`endpoints_compatible`), lo que permite exponerlo como servidor compatible con la API de OpenAI.
- No dispone de capacidades de vision: segun el autor, 3 de los 4 fallos en su banco de pruebas corresponden a peticiones que requieren ver la pantalla.
- Capacidades multilingues limitadas al portugues; no se declara soporte de otros idiomas.
- No se documenta soporte de agentes multi-paso ni razonamiento extendido; de hecho, el ejemplo de uso desactiva el presupuesto de razonamiento.

## Casos de uso

- Asistente de escritorio local para Windows: el modelo recibe la peticion del usuario en portugues y emite la llamada a la herramienta correspondiente (por ejemplo, `abrir_app` o `controlar_volumen`), integrandose en la aplicacion Ilha sin depender de la nube.
- Control por voz o texto de reproduccion musical: con latencias de ~0,4 s en GPU y ~1,9 s en CPU, la respuesta es suficientemente rapida para una interaccion conversacional fluida en un asistente de escritorio.
- Gestion de recordatorios y notas: el modelo traduce frases naturales a llamadas estructuradas con parametros (fecha, texto, identificador), adecuado porque fue entrenado con el esquema exacto de herramientas de la aplicacion.
- Automatizacion de tareas cotidianas en el PC: apertura de aplicaciones y juegos mediante llamadas a funciones, con la ventaja de que todo el procesamiento ocurre en local y no se envian datos del usuario a terceros.
- Prototipado de asistentes de dominio cerrado: sirve como referencia de como un LoRA pequeno sobre un modelo de 0,6B puede superar a modelos mayores sin ajustar en una tarea de function calling especifica, util para equipos que disenen sus propios asistentes.
- Despliegue en hardware modesto: al caber en 0,6 GB y ejecutarse en una RTX 3050 de 6 GB o incluso solo en CPU, es adecuado para aplicaciones de escritorio que no pueden asumir requisitos de VRAM elevados.
- Servidor local compatible con la API de OpenAI: mediante `llama-server` se puede exponer el modelo como endpoint para integrarlo en pipelines existentes que ya usan el formato de function calling.

## Benchmarks y rendimiento

El autor publica un banco de pruebas propio ("exame da Ilha") con 68 peticiones reales y las herramientas de Ayla:

| Modelo | Aciertos sobre 68 |
|---|---|
| Ayla Mini 0.6B | 63-64 (varia entre ejecuciones) |
| Qwen3-1.7B sin ajustar | 44 |
| Qwen3-0.6B sin ajustar | 15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Datos de latencia aportados por el autor:

| Entorno | Tiempo por respuesta |
|---|---|
| RTX 3050 (Vulkan) | ~0,4 s |
| Solo CPU | ~1,9 s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con la cuantizacion Q8_0 publicada, mas el overhead del contexto (el ejemplo usa 6144 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo probo en una RTX 3050 de 6 GB con backend Vulkan. Tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en hardware antiguo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 6144 --reasoning-budget 0 -ngl 99`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque no se documentan explicitamente.
- Latencia y throughput: ~0,4 s por respuesta en RTX 3050 (Vulkan) y ~1,9 s en CPU, segun el autor. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aciertos en el examen del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayla Mini 0.6B | 596 M | no disponible | 63-64 / 68 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base sin ajustar) | 596 M | no disponible | 15 / 68 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (sin ajustar) | 1,7 B | no disponible | 44 / 68 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos por el autor en su propio banco de pruebas; no hay datos publicados frente a otros ajustes de function calling de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para el esquema de herramientas de la aplicacion Ilha; fuera de ese contexto su rendimiento puede degradarse y el autor recomienda describir las herramientas de la misma forma (nombre, descripcion y parametros).
- Solo soporta portugues; no se declara ni se evalua el comportamiento en otros idiomas.
- No dispone de vision, por lo que las peticiones que requieren ver la pantalla fallan (3 de los 4 errores documentados).
- Al ser un modelo de 0,6B, el riesgo de alucinacion en peticiones ambiguas o fuera de distribucion es alto; el banco de pruebas es pequeno (68 peticiones) y de dominio cerrado.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-0.6B puede heredar los sesgos del modelo base y de los datos sinteticos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como proyecto personal.
- El contexto maximo no esta documentado en la model card; el ejemplo de uso fija 6144 tokens, por lo que no se debe asumir una ventana mayor sin verificacion.
- No se han publicado evaluaciones independientes ni benchmarks estandar, por lo que las cifras de rendimiento proceden unicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikkizin/ayla-mini-0.6b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
