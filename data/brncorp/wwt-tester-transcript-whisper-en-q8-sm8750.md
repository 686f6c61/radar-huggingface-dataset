# BrnCorp/wwt-tester-transcript-whisper-en-q8-sm8750

## Resumen

`wwt-tester-transcript-whisper-en-q8-sm8750` es un paquete de reconocimiento automatico del habla (ASR) en ingles derivado de `openai/whisper-large-v3-turbo`, publicado por BrnCorp para la aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones sin salida de datos del dispositivo. No es un modelo entrenado desde cero: los pesos son los del modelo base de OpenAI, convertidos a LiteRT/sherpa-onnx y cuantizados a 8 bits para ejecucion en el NPU Qualcomm de la plataforma Snapdragon 8 Elite (SM8750).

El paquete esta marcado explicitamente como compilacion de prueba para testers: la velocidad, el consumo de memoria y la precision en un telefono real no se han medido todavia, y solo se ha validado en el simulador QNN con algunos clips no vistos por el cuantizador. Se distribuye como un ZIP de 1,15 GB que la aplicacion descarga y verifica por SHA-256 antes de usar.

Su relevancia es acotada pero concreta: demuestra el despliegue de un modelo ASR tipo Whisper large en NPU de movil con cuantizacion INT8 en pesos y FP16 en activaciones, un escenario emergente para privacidad en transcripcion local. No obstante, al ser un artefacto de prueba sin mediciones en dispositivo y restringido a un SoC concreto, no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de `openai/whisper-large-v3-turbo`, convertido a LiteRT/sherpa-onnx para NPU QNN |
| Parametros totales | No disponible en la informacion proporcionada (deriva de whisper-large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8: pesos de 8 bits y activaciones de 16 bits (encoder); almacenamiento fp16 o int8 segun paquete |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (misma que el modelo base) |
| Formato de pesos | LiteRT (QNN), empaquetado como `wwt-whisper-en-snapdragon-SM8750-q8.zip` (1,15 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI, un transformer encoder-decoder para transcripcion de audio, en su variante `large-v3-turbo`. BrnCorp no ha realizado entrenamiento adicional: la unica modificacion es la conversion para inferencia on-device mediante LiteRT / sherpa-onnx, con pesos del modelo base almacenados en fp16 o int8 (los paquetes `-q8` usan pesos de 8 bits y activaciones de 16 bits en el encoder).

La ejecucion se delega en el NPU Qualcomm usando LiteRT + QNN, precompilado exclusivamente para Snapdragon 8 Elite (SM8750) y con un requisito de 8 GB de RAM o mas. El autor advierte que la salida puede aparecer en minusculas y sin puntuacion alli donde el modelo base fue entrenado con texto normalizado. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO distintas de las del modelo base; no se especifican innovaciones tecnicas adicionales.

## Capacidades

- Reconocimiento automatico del habla en ingles (speech-to-text), sin generacion de resumenes: el proposito declarado es transcripcion literal.
- Transcripcion offline en dispositivo para llamadas y reuniones en la app Android "What was that?".
- Inferencia acelerada en NPU Qualcomm (Snapdragon 8 Elite, SM8750) mediante LiteRT + QNN.
- Empaquetado como ZIP con verificacion de integridad SHA-256 por parte de la aplicacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles.
- Capacidades especiales (modo thinking, vision, audio bidireccional): no disponible.

## Casos de uso

- Transcripcion local de llamadas telefonicas: la app graba y transcribe la llamada en el propio telefono sin enviar audio a la nube, lo que encaja con requisitos de privacidad y cumplimiento en entornos corporativos o sanitarios.
- Actas de reuniones presenciales: transcripcion de audio capturado con el microfono del movil, con procesamiento offline y sin coste de API, adecuado para reuniones en redes sin cobertura o con politicas de no exfiltracion.
- Accesibilidad para personas con dificultades auditivas: subtitulado en tiempo real (sujeto a latencia real, aun no medida) de conversaciones cara a cara en ingles.
- Herramienta interna de evaluacion de modelos en movil: sirve como banco de pruebas para medir velocidad, memoria y precision de Whisper cuantizado sobre NPU Qualcomm frente a ejecucion en CPU.
- Prototipado de asistentes de voz con procesamiento 100 % local: integracion en apps Android que alimentan pipelines de notas o busqueda sobre transcripciones sin salida de datos.
- Distribucion verificable en entornos restringidos: el ZIP con SHA-256 permite que la app valide la integridad del paquete antes de cargarlo, util en despliegues internos de testers.

## Benchmarks y rendimiento

El autor indica que **no se ha medido en un telefono real**; unicamente se ha comprobado en el simulador QNN con algunos clips que el cuantizador nunca vio. No se publican cifras de WER, latencia, throughput ni memoria. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma: NPU Qualcomm precompilado exclusivamente para Snapdragon 8 Elite (SM8750), con LiteRT + QNN.
- Memoria: 8 GB de RAM o mas en el dispositivo.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; el paquete esta pensado para ejecucion en NPU de movil.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: la app Android "What was that?" que descarga y verifica el ZIP; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en dispositivo; solo validados en simulador QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Plataforma | Notas de rendimiento |
|---|---|---|---|---|---|
| `wwt-tester-transcript-whisper-en-q8-sm8750` | No disponible (base whisper-large-v3-turbo) | Ingles | MIT | NPU Snapdragon 8 Elite (SM8750) | Sin medicion en dispositivo; solo simulador QNN |
| `openai/whisper-large-v3-turbo` (base) | No disponible en la informacion | Multilingue | MIT | GPU/CPU generico | Modelo de referencia de OpenAI; sin cuantizar para NPU movil |
| Otros Whisper cuantizados en LiteRT/sherpa-onnx | No disponible | Segun variante | MIT (base) | CPU/NPU generico | No se dispone de datos comparativos en esta ficha |

Los unicos datos fiables disponibles son los del propio paquete y su modelo base; no se proporciona informacion de terceros para una comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de prueba: el autor lo etiqueta como "TESTER · Transcript" y advierte de que puede fallar o ser reemplazado en cualquier momento.
- Sin mediciones en dispositivo: velocidad, memoria y precision reales no verificadas; solo pruebas en simulador QNN con clips limitados.
- Restriccion de hardware severa: solo Snapdragon 8 Elite (SM8750) con 8 GB de RAM o mas; no funcionara en otros SoC.
- Solo ingles; no hay soporte multilingue declarado.
- Posible salida en minusculas y sin puntuacion segun el texto normalizado del modelo base.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencios; no se documenta mitigacion.
- Restricciones de licencia: MIT permite uso comercial, pero debe atribuirse a los autores del modelo base `openai/whisper-large-v3-turbo`.
- Incompatibilidad con pipelines estandar de servidor (vLLM, TGI, Ollama); el despliegue se limita al ecosistema Android/LiteRT.
- La verificacion SHA-256 es responsabilidad de la app cliente; un fallo en esa comprobacion expone a paquetes corruptos o manipulados.

## Enlaces

- [Hugging Face: BrnCorp/wwt-tester-transcript-whisper-en-q8-sm8750](https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-en-q8-sm8750)
- [Modelo base: openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [Aplicacion "What was that?" de BrnCorp.ie](https://BrnCorp.ie) (referencia citada en la model card; no se ha verificado la URL completa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
