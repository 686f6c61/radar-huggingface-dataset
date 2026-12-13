# mlboydaisuke/Hermes-2-Pro-Mistral-7B-LiteRT-LM

## Resumen
Hermes-2-Pro-Mistral-7B-LiteRT-LM es una conversion al formato LiteRT-LM del modelo Hermes-2-Pro-Mistral-7B, desarrollado originalmente por NousResearch sobre la base de Mistral-7B. El autor de esta conversion es el usuario de Hugging Face mlboydaisuke, y su objetivo es permitir la ejecucion del modelo en dispositivos moviles Android mediante el runtime LiteRT-LM de Google, derivado de TensorFlow Lite. El repositorio contiene un unico fichero `.litertlm` de 4,1 GB con pesos cuantizados en int4.

El modelo resuelve el problema de desplegar un LLM de 7.000 millones de parametros en hardware movil sin necesidad de servidores externos ni de GPUs dedicadas. Frente a otras rutas de despliegue en dispositivo (llama.cpp, MLC), LiteRT-LM es la apuesta de Google para inferencia en Android con aceleracion por CPU y GPU. La relevancia de esta publicacion es, por tanto, demostrativa: valida que un modelo afinado para function calling y uso agentico puede ejecutarse en un telefono de gama alta.

La informacion disponible es limitada: se trata de una conversion, no de un modelo nuevo, y el autor solo documenta pruebas en un Galaxy S26 con LiteRT-LM v0.19.0. No se publican datos de benchmarks estandar, ni composicion del dataset de entrenamiento original, ni lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B), pesos cuantizados int4 para LiteRT-LM |
| Parametros totales | 7.000 millones (modelo base); el fichero `.litertlm` ocupa 4.147.445.728 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B soporta 32k tokens, pero no se confirma en esta conversion) |
| Tipos de cuantizacion | int4 (receta `int4` de hf-to-litertlm) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); sha256 `83126b04c75077aeb759846c445d3fc378c40e7e37bf6ce93a2a6eff8eeb423d` |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Mistral-7B: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention), activacion SwiGLU y normalizacion RMSNorm. Sobre esa base, NousResearch aplico un afinado de instrucciones y alineamiento para producir Hermes-2-Pro, orientado a function calling, salida estructurada en JSON y razonamiento multi-paso. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF/DPO empleado por NousResearch.

Esta publicacion concreta no entrena nada: es una conversion de pesos. Segun la model card, se genero con la herramienta `hf-to-litertlm` a partir de la revision `24dbda51d986` del modelo original, aplicando la receta de cuantizacion `int4`. El resultado es un unico fichero empaquetado que el runtime LiteRT-LM carga directamente en Android, con soporte de backend CPU y GPU. La innovacion tecnica relevante no esta en el modelo, sino en el pipeline de empaquetado y en la validacion de que la cuantizacion int4 preserva la calidad suficiente para tareas de respuesta corta.

## Capacidades
- Generacion de texto e instrucciones generales, heredadas del modelo base Hermes-2-Pro.
- Razonamiento aritmetico basico y respuesta a preguntas cortas con respuesta conocida (validado en las pruebas del autor).
- Soporte de function calling y salida en JSON estructurado (capacidad declarada del modelo base Hermes-2-Pro).
- Razonamiento multi-paso y uso agentico (capacidad del modelo base, no validada especificamente en esta conversion).
- Generacion de codigo (capacidad del modelo base, no medida en esta conversion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.

## Casos de uso
- Asistente conversacional offline en Android: el fichero `.litertlm` se carga con LiteRT-LM en el propio telefono, sin conexion a red, adecuado para escenarios de privacidad o entornos sin conectividad.
- Pruebas de concepto de inferencia en dispositivo: util para equipos que evaluan LiteRT-LM como runtime frente a llama.cpp u otras alternativas, con una referencia concreta de rendimiento (5,57 tok/s de decodificacion en Galaxy S26).
- Automatizacion de tareas simples en el dispositivo: responder preguntas cortas, extraer datos o generar respuestas estructuradas en aplicaciones moviles donde no se quiere enviar datos a la nube.
- Integracion en apps Android con function calling: el modelo base soporta llamadas a herramientas, lo que permite construir agentes locales que invoquen APIs del sistema o servicios del telefono.
- Evaluacion de cuantizacion int4 en produccion: sirve como caso de estudio de como afecta la cuantizacion int4 a la calidad en tareas de respuesta corta (8/8 aciertos en el conjunto de prueba del autor).
- Demostraciones y docencia: ejemplo reproducible de conversion de un modelo de 7B a formato movil con un solo comando, util para talleres sobre despliegue en dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo documenta las siguientes metricas de validacion:

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas con respuesta conocida, CPU Linux, tras la conversion | 8/8 correctas (minimo exigido: 6) |
| Las mismas 8 preguntas en Galaxy S26 (CPU) | 8/8 correctas (minimo exigido: 6) |
| Velocidad en Galaxy S26 (CPU) | prefill 16,67 tok/s (175 tokens); decode 5,57 tok/s (727 tokens) |
| Backend GPU en Galaxy S26 | el fichero carga y responde correctamente a 1 de las 8 preguntas; velocidad en ajuste |

## Requisitos de hardware
- VRAM/RAM estimada: el fichero pesa 4,1 GB; se necesita al menos esa cantidad de memoria libre para cargarlo, mas el overhead del runtime.
- GPU recomendadas: no aplica en el sentido habitual; el runtime objetivo es movil. El autor solo prueba en Galaxy S26 (CPU y GPU).
- Cabe en GPU de consumo: no se documenta; el formato `.litertlm` esta pensado para LiteRT-LM en Android, no para CUDA.
- Opciones de despliegue: LiteRT-LM (v0.19.0) en Android arm64, con backend CPU o GPU; el autor distribuye instrucciones con `adb push` y `litert_lm_main`.
- Latencia y throughput: prefill 16,67 tok/s y decode 5,57 tok/s en Galaxy S26 (CPU); sin datos para GPU ni para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-2-Pro-Mistral-7B-LiteRT-LM (esta ficha) | 7B | no disponible | `.litertlm` int4 | Apache-2.0 | Hugging Face, 0 descargas |
| NousResearch/Hermes-2-Pro-Mistral-7B (original) | 7B | 32k (segun modelo base Mistral-7B) | safetensors | Apache-2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct (referencia de la familia) | 7B | 32k | safetensors, GGUF | Apache-2.0 | Hugging Face, ecosistema amplio |
| Otras conversiones moviles de 7B (llama.cpp GGUF, MLC) | 7B | variable | GGUF, MLC | segun modelo base | amplia comunidad |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias
- Modelo derivado: cualquier sesgo, alucinacion o limitacion del Hermes-2-Pro-Mistral-7B original se hereda sin cambios.
- Validacion muy limitada: solo se prueba en un dispositivo (Galaxy S26) y con 8 preguntas; no hay evidencia de comportamiento en otros telefonos ni en tareas largas.
- Rendimiento modesto en dispositivo: 5,57 tok/s de decodificacion en CPU implica respuestas de varios cientos de tokens en decenas de segundos; poco adecuado para interaccion en tiempo real exigente.
- Cuantizacion int4: puede degradar la calidad en tareas de razonamiento complejo, generacion de codigo o contextos largos, aunque las 8 pruebas cortas pasen.
- Contexto no confirmado: no se especifica la ventana de contexto efectiva de esta conversion; no asumir los 32k del modelo base sin verificacion.
- Idiomas no documentados: no hay lista de idiomas soportados en esta publicacion.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y del runtime LiteRT-LM por separado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni actualizaciones.

## Enlaces
- Hugging Face (esta conversion): https://huggingface.co/mlboydaisuke/Hermes-2-Pro-Mistral-7B-LiteRT-LM
- Modelo base: https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- LiteRT-LM (runtime de Google): no disponible en la informacion proporcionada
- Paper o blog del modelo original: no disponible en la informacion proporcionada
