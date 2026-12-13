# fr0stb1rd/ema-lightning-web-onnx

## Resumen

EMA Lightning Web — ONNX weights es una conversion a formato ONNX del modelo de sintesis de voz (text-to-speech) EMA Lightning, desarrollado originalmente por canberkkkkkk (canberk7) y adaptado por fr0stb1rd para inferencia directamente en el navegador. El objetivo del proyecto es permitir la generacion de audio en turco a 48 kHz sin depender de servidores, utilizando las APIs de ONNX Runtime Web sobre WebGPU o WASM. El repositorio contiene unicamente los pesos convertidos, no el modelo original ni el codigo de la aplicacion web.

La arquitectura es un pipeline de tres etapas diferenciadas: una etapa de texto que transforma la entrada textual en estados ocultos y duraciones, una etapa de sonido basada en un Diffusion Transformer (DiT) de 4 pasos que genera latentes a 25 Hz, y un decodificador HiFi-GAN que produce la forma de onda final a 48 kHz. Esta separacion en tres ficheros ONNX facilita el despliegue modular y permite cargar cada componente de forma independiente en el navegador.

El modelo es relevante para desarrolladores que necesiten TTS local en aplicaciones web sin backend, con una licencia permisiva Apache 2.0 y un tamano de repositorio reducido (0,1 GB). No obstante, esta especializado exclusivamente en turco y su adopcion en la comunidad es practicamente nula en el momento de la publicacion de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en tres etapas: text stage + DiT de 4 pasos + decoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no detalla cuantizacion) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (text_stage.onnx, sound_stage.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de sintesis de voz en cascada. La primera etapa (`text_stage.onnx`) procesa el texto de entrada y produce estados ocultos junto con las duraciones de cada unidad fonetica. La segunda etapa (`sound_stage.onnx`) emplea un Diffusion Transformer que, en solo 4 pasos de muestreo, genera latentes acusticos a una frecuencia de 25 Hz. La tercera etapa (`decoder.onnx`) es un vocoder HiFi-GAN que convierte esos latentes en audio PCM a 48 kHz. El caracter "Lightning" del nombre hace referencia precisamente a la reduccion de pasos de difusion, lo que abarata el coste computacional y lo hace viable en entornos con recursos limitados como un navegador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es `canberkkkkkk/ema-lightning`, y esta version es una conversion de pesos realizada por fr0stb1rd, no un reentrenamiento. La innovacion principal es la conversion a ONNX y la optimizacion para ONNX Runtime Web con soporte de WebGPU y WASM, lo que permite ejecutar el pipeline completo en el cliente.

## Capacidades

- Sintesis de voz (text-to-speech) en turco con salida de audio a 48 kHz.
- Generacion de audio en el navegador mediante ONNX Runtime Web (WebGPU o WASM).
- Pipeline modular de tres etapas que permite cargar componentes por separado.
- Muestreo rapido con DiT de 4 pasos, adecuado para inferencia interactiva.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio de entrada (solo texto a audio).
- Capacidad multilingue limitada exclusivamente al turco.

## Casos de uso

- Lectura por voz de contenido web en turco: el modelo puede integrarse en una pagina para leer articulos o noticias en voz alta sin enviar el texto a un servidor, gracias a la inferencia local con ONNX Runtime Web.
- Accesibilidad para usuarios con discapacidad visual: una aplicacion web puede sintetizar la interfaz y el contenido en turco en tiempo real, evitando dependencias de APIs externas y reduciendo la latencia percibida.
- Asistentes conversacionales embebidos: al ejecutarse en el cliente, se puede usar en chatbots o asistentes de navegador que necesiten respuestas habladas sin coste por peticion ni exposicion de datos.
- Aplicaciones educativas de idiomas: permite generar pronunciaciones de ejemplo en turco para ejercicios de aprendizaje, con la ventaja de funcionar offline una vez cargados los pesos.
- Prototipado rapido de interfaces de voz: desarrolladores que quieran validar una UX de voz en turco pueden desplegar el modelo en una pagina estatica sin montar infraestructura de backend.
- Demos y pruebas de concepto de TTS en navegador: util para evaluar el rendimiento de WebGPU frente a WASM en tareas de sintesis de voz, dado que el pipeline esta dividido en etapas medibles por separado.
- Generacion de audio para contenido multimedia local: pequenas herramientas de edicion o presentaciones que necesiten narracion en turco sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en el navegador, por lo que el consumo depende del backend (WebGPU o WASM) y del navegador.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador (por ejemplo, integradas recientes o dedicadas de gama media); en modo WASM no se requiere GPU.
- Cabe en GPU de consumo: si, al estar disenado para ejecucion en cliente; el tamano del repositorio es de 0,1 GB, lo que sugiere un modelo ligero.
- Opciones de despliegue: ONNX Runtime Web (WebGPU/WASM); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| EMA Lightning Web ONNX (este) | no disponible | no disponible | turco | Apache 2.0 | ONNX | Hugging Face |
| canberkkkkkk/ema-lightning (base) | no disponible | no disponible | turco | no disponible | no disponible | Hugging Face |
| Otros TTS multilingues open source (p. ej. Piper, Coqui) | no disponible | no disponible | varios | variable | ONNX / otros | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta turco; no es util para otros idiomas sin reentrenamiento o adaptacion.
- Al ser una conversion de pesos, hereda las limitaciones del modelo base, sobre las que no hay documentacion disponible.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en textos con nombres propios, siglas o palabras fuera del dominio de entrenamiento.
- No se han publicado evaluaciones objetivas (MOS, WER) ni benchmarks, por lo que la calidad real no esta cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara ausencia de garantias; conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- La ejecucion en navegador depende de la disponibilidad de WebGPU o del rendimiento de WASM, que puede variar significativamente entre dispositivos.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican los tipos de cuantizacion ni el proceso de conversion, lo que dificulta reproducir o auditar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr0stb1rd/ema-lightning-web-onnx
- Modelo base: https://huggingface.co/canberkkkkkk/ema-lightning
- Repositorio original (GitHub): https://github.com/canberk7/ema-lightning
- Repositorio de la aplicacion web (GitLab): https://gitlab.com/fr0stb1rd/ema-lightning-web
- Demo en vivo: https://ema-lightning-web-99ff50.gitlab.io/
- Licencia: https://gitlab.com/fr0stb1rd/ema-lightning-web/-/blob/main/LICENSE
