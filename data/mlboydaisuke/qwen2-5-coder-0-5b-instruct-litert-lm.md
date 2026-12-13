# mlboydaisuke/Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM

## Resumen

Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM es una conversion del modelo Qwen2.5-Coder-0.5B-Instruct de Alibaba Cloud (familia Qwen) al formato `.litertlm` de LiteRT-LM, el runtime de inferencia de Google basado en LiteRT (antes TensorFlow Lite). El autor de la conversion es el usuario de Hugging Face mlboydaisuke, no el desarrollador original del modelo base. El objetivo es permitir la ejecucion de un modelo de codigo de 0,5 mil millones de parametros directamente en dispositivos moviles Android mediante el runtime LiteRT-LM.

El modelo base es un transformer decoder-only denso de 0,5B parametros, afinado para instrucciones y especializado en generacion de codigo. Esta conversion aplica una cuantizacion int4 y empaqueta los pesos en un unico fichero de 558.475.440 bytes (aproximadamente 0,56 GB), lo que lo hace viable en telefonos de gama alta. La unica verificacion publicada se ha realizado en un Samsung Galaxy S26 con backend CPU y LiteRT-LM v0.19.0.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora del modelo base, sino de un artefacto de despliegue para un runtime concreto. Resulta de interes para desarrolladores que quieran probar inferencia local de un modelo de codigo en Android sin infraestructura de servidor, asumiendo que el rendimiento y la calidad no se han evaluado de forma exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (receta `int4` del conversor hf-to-litertlm) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (fichero unico de 558.475.440 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only denso de 0,5B parametros, afinado por Alibaba Cloud para seguir instrucciones y especializado en tareas de codigo. Esta ficha no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo original; esos datos deben consultarse en la model card de Qwen.

La contribucion de esta publicacion es exclusivamente el proceso de conversion y empaquetado. Segun la model card, el fichero se genero con la herramienta hf-to-litertlm a partir de Qwen/Qwen2.5-Coder-0.5B-Instruct en la revision `ea3f2471cf1b`, aplicando la receta `int4`. No se describe ninguna modificacion arquitectonica, destilacion ni tecnica de decodificacion especulativa. El resultado es un artefacto de inferencia optimizado para el runtime LiteRT-LM en Android arm64, con soporte de backend CPU y, de forma parcial, GPU.

## Capacidades

- Generacion de texto y respuestas a instrucciones breves, heredadas del modelo base Instruct.
- Generacion y asistencia en codigo, dado el ajuste especializado del modelo base Qwen2.5-Coder.
- Razonamiento aritmetico basico: la model card verifica respuestas correctas a preguntas cortas con respuesta conocida, incluida la suma 17 + 25.
- Inferencia local en dispositivo Android mediante LiteRT-LM, sin conexion a servidores.
- Ejecucion en backend CPU y, segun la model card, carga y respuesta correcta en backend GPU (una de las ocho preguntas de verificacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo embebido en aplicaciones Android: el modelo puede integrarse en una app movil mediante LiteRT-LM para autocompletar fragmentos, explicar errores o sugerir correcciones sin enviar codigo a un servidor, gracias al fichero unico de 0,56 GB y al backend CPU verificado en un Galaxy S26.
- Prototipado de funciones de IA on-device: desarrolladores que evaluen la viabilidad de inferencia local en Android pueden usar este artefacto como referencia de rendimiento (prefill 290,93 tok/s, decode 63,04 tok/s) antes de comprometerse con modelos mayores.
- Educacion y demos de codigo sin conectividad: en entornos con red restringida o requisitos de privacidad, el modelo permite generar ejemplos de codigo y responder preguntas tecnicas basicas localmente.
- Pruebas de integracion de LiteRT-LM: sirve como caso de prueba para validar pipelines de compilacion, empaquetado y despliegue del runtime LiteRT-LM v0.19.0 en dispositivos arm64.
- Automatizacion de tareas de texto cortas en el dispositivo: clasificacion de fragmentos, reformulacion de mensajes o generacion de respuestas breves en apps de productividad, donde la latencia de red no es aceptable.
- Evaluacion comparativa de cuantizacion int4: investigadores pueden medir la degradacion de calidad frente al modelo base sin cuantizar usando las ocho preguntas de verificacion publicadas como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta verificaciones funcionales y metricas de velocidad:

| Prueba | Entorno | Resultado |
|---|---|---|
| 8 preguntas cortas con respuesta conocida | Linux CPU, tras la conversion | 7/8 correctas (umbral: 6) |
| Las mismas 8 preguntas | Galaxy S26 CPU | 8/8 correctas (umbral: 6) |
| Velocidad de prefill | Galaxy S26 CPU | 290,93 tok/s (186 tokens) |
| Velocidad de decode | Galaxy S26 CPU | 63,04 tok/s (3910 tokens) |
| Carga y respuesta en GPU | Backend GPU | Carga correcta; 1 de 8 preguntas respondida correctamente (solo se puntuo CPU) |

## Requisitos de hardware

- VRAM / almacenamiento: el fichero `.litertlm` ocupa 558.475.440 bytes (aproximadamente 0,56 GB); se requiere ese espacio libre en el dispositivo.
- Dispositivo verificado: Samsung Galaxy S26 con backend CPU y LiteRT-LM v0.19.0; es el unico telefono probado segun la model card.
- Backend GPU: el fichero carga y responde en GPU, pero la velocidad aun se esta ajustando y no se han publicado metricas.
- GPU de escritorio (A100, H100, RTX 4090): no disponible en la informacion proporcionada; el artefacto esta orientado a Android arm64.
- Cabe en GPU de consumo: no confirmado; el formato `.litertlm` esta pensado para el runtime LiteRT-LM, no para llama.cpp, vLLM u Ollama.
- Opciones de despliegue: LiteRT-LM v0.19.0 con los binarios `litert_lm_main` y sus bibliotecas `.so` compilados para arm64 Android, desplegados via `adb push` en `/data/local/tmp/llm`.
- Latencia y throughput: prefill 290,93 tok/s y decode 63,04 tok/s en Galaxy S26 CPU; sin datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM (esta ficha) | 0,5B | no disponible | `.litertlm` int4 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-0.5B-Instruct (modelo base) | 0,5B | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face (oficial de Qwen) |
| Otros modelos de codigo de ~0,5B en formato movil | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de benchmarks ni de otros artefactos LiteRT-LM comparables. No se dispone de cifras de rendimiento del modelo base sin cuantizar para medir la degradacion introducida por la receta int4.

## Limitaciones y advertencias

- Artefacto de conversion, no modelo original: la autoria y el mantenimiento corresponden a un usuario individual (mlboydaisuke), no a Alibaba Cloud; no hay garantia de soporte ni actualizaciones.
- Verificacion muy limitada: solo se han probado ocho preguntas cortas y un unico dispositivo (Galaxy S26); no hay evaluacion de calidad en tareas de codigo reales ni de robustez.
- Sin datos de benchmarks: no se puede afirmar el rendimiento en HumanEval, MMLU ni GSM8K, ni comparar con el modelo base sin cuantizar.
- Cuantizacion int4: la reduccion de precision puede degradar la calidad en tareas de codigo complejas o de razonamiento largo; no se ha medido esa degradacion.
- Contexto e idiomas no documentados: la model card no especifica la longitud de contexto efectiva tras la conversion ni los idiomas soportados.
- Backend GPU sin validar: solo una de las ocho preguntas se respondio correctamente en GPU y no se puntuo; el rendimiento en GPU esta pendiente de ajuste.
- Dependencia de runtime: requiere LiteRT-LM v0.19.0 y binarios compilados para arm64 Android; no es compatible directamente con llama.cpp, vLLM, Ollama ni TGI.
- Riesgo de alucinacion: inherente a un modelo de 0,5B parametros; no se ha evaluado su tasa de alucinacion.
- Licencia Apache-2.0: permite uso comercial, pero el texto completo se incluye en el fichero `LICENSE` del repositorio y debe revisarse antes de redistribuir.
- Sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
