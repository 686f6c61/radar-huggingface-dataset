# graadient/cohere-transcribe-2.0-context-mac

## Resumen

Cohere Transcribe 2.0 con contexto LoRA, fusionado y cuantizado, es una distribucion de pesos derivada de CohereLabs/cohere-transcribe-2.0 (modelo de reconocimiento automatico del habla de Cohere, licencia Apache 2.0) a la que se le ha incorporado el adaptador LoRA publico de Diarize que permite al decodificador aceptar una lista de terminos esperados como contexto. El resultado se ha empaquetado especificamente para Apple Silicon, con un motor de inferencia propio basado en Metal y un formato de pesos cerrado que solo lee dicho motor.

El repositorio lo mantiene el usuario graadient y esta pensado como dependencia del motor de dictado local Commando, que se instala en Macs con M1 o superior y macOS 26 o superior. No es un modelo entrenado desde cero ni afinado con datos nuevos: la model card indica explicitamente que no se ha realizado entrenamiento y que la salida difiere ligeramente de la del modelo original por efecto de la cuantizacion.

Su relevancia es practica mas que investigadora: demuestra un flujo completo de publicacion de un ASR con sesgo lexico por contexto (prompt de terminos) en hardware de consumo Apple, con verificacion de integridad por SHA-256 y empaquetado binario. No obstante, la documentacion publica es escasa en cuanto a arquitectura detallada, volumen de entrenamiento y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (encoder con atencion cruzada hacia el decodificador); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder a 8 bits, decodificador a 4 bits (formato propietario del motor cohere-metal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos); MIT (codigo de inferencia cohere-metal); se aplican los terminos de uso de Cohere Transcribe 2.0 |
| Formato de pesos | `bundle/weights.bin`, `bundle/index.json`, `bundle/vocab.json`, `bundle/bpe.json` (layout de cohere-metal; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Cohere Transcribe 2.0: un modelo encoder-decoder para reconocimiento de voz. Sobre el decodificador se ha fusionado en fp32 un adaptador LoRA de rango 32 y alpha 64, con 88 capas de decodificador afectadas, y se ha incorporado la fila de embedding del token de inicio de contexto. Ademas, las proyecciones de clave y valor de la atencion cruzada del encoder se han plegado junto con el puente encoder-decoder, lo que reduce operaciones en inferencia.

No se ha realizado entrenamiento adicional: el proceso es de fusion de adaptador, plegado de pesos y cuantizacion (8 bits en encoder, 4 bits en decodificador) al layout del motor cohere-metal. No hay informacion publica en este repositorio sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion destacable es el mecanismo de contexto: el decodificador acepta una lista de terminos esperados, lo que sesga la transcripcion hacia vocabulario especifico (nombres propios, jerga tecnica, dominios concretos).

## Capacidades

- Transcripcion de voz a texto en ingles (pipeline automatic-speech-recognition).
- Sesgo lexico por contexto: acepta una lista de terminos esperados que el decodificador utiliza para mejorar el reconocimiento de vocabulario especifico.
- Ejecucion local en Apple Silicon mediante kernels Metal, sin dependencia de servicios en la nube.
- Distribucion como binario arm64 firmado ad hoc que enlaza solo bibliotecas del sistema, con verificacion de integridad SHA-256 por parte del motor Commando.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio mas alla de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado local en macOS: el escenario principal del repositorio; Commando descarga estos pesos por commit y verifica su SHA-256 antes de usarlos, ofreciendo dictado sin conexion en un Mac con M1 o superior.
- Transcripcion de reuniones con jerga tecnica: pasando como contexto la lista de nombres de proyectos, siglas y nombres de personas, el decodificador reduce errores en terminos que un ASR generico suele deformar.
- Documentacion clinica o legal dictada: el contexto permite fijar terminologia especializada (farmacos, articulos legales) y mantener transcripciones consistentes en entornos donde los datos no pueden salir del dispositivo.
- Subtitulado de contenido en ingles: al ejecutarse en local sobre Metal, se puede integrar en flujos de postproduccion que requieren baja latencia y privacidad.
- Prototipado de interfaces de voz en macOS: el binario arm64 y el socket Unix del servicio permiten integrar el motor en aplicaciones de escritorio sin infraestructura adicional.
- Evaluacion de tecnicas de cuantizacion en ASR: comparar la salida de esta version (encoder 8 bits, decodificador 4 bits) con el modelo base permite medir el impacto de la cuantizacion en la tasa de error de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo advierte de que la salida del modelo cuantizado difiere ligeramente de la del original, sin cuantificar la diferencia en WER ni en latencia.

## Requisitos de hardware

- Plataforma: Apple Silicon, M1 o superior, con macOS 26.0 o superior.
- VRAM: no aplica; se usa memoria unificada. El repositorio ocupa 2.2 GB, lo que da una cota superior del espacio en disco necesario para los pesos y el motor.
- GPU: no se soportan A100, H100 ni RTX; el motor es un binario arm64 que enlaza solo bibliotecas del sistema y usa kernels Metal.
- Cabe en equipos de consumo Apple: cualquier Mac con M1 o posterior es el objetivo declarado.
- Despliegue: exclusivamente mediante el motor Commando/cohere-metal incluido (`commando-mac-engine.tar.gz`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Este modelo (Cohere Transcribe 2.0 + LoRA contexto, cuantizado) | no disponible | no disponible | en | Apache 2.0 (pesos), MIT (motor) | Formato cohere-metal, solo Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | en | Apache 2.0 | Pesos originales de Cohere; sin cuantizar |
| diarize-io/cohere-transcribe-2.0-context-lora | adaptador LoRA (rango 32, alpha 64) | no disponible | en | Apache 2.0 | Adaptador LoRA para fusionar sobre el base |

No se dispone de datos de rendimiento comparado (WER, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de ASR.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado.
- Pesos modificados: no son los originales; la cuantizacion introduce diferencias de salida no cuantificadas.
- Formato cerrado: los pesos solo los lee el motor cohere-metal incluido; no son utilizables con ecosistemas estandar como transformers, llama.cpp o vLLM.
- Plataforma unica: requiere Apple Silicon y macOS 26 o superior; el binario esta firmado ad hoc y enlaza solo bibliotecas del sistema.
- Sin datos de evaluacion: no hay WER, benchmarks ni analisis de sesgos publicados en el repositorio.
- Riesgo de alucinacion en transcripcion: como cualquier ASR generativo, puede producir texto plausible no pronunciado, especialmente con audio ruidoso; el sesgo por contexto puede aumentar falsos positivos hacia los terminos de la lista.
- Licencia: los pesos son Apache 2.0, pero se aplican los terminos de uso de Cohere Transcribe 2.0, que deben revisarse antes de un uso comercial.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/graadient/cohere-transcribe-2.0-context-mac
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Adaptador LoRA de contexto: https://huggingface.co/diarize-io/cohere-transcribe-2.0-context-lora
- Motor de inferencia cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Motor de dictado Commando: https://commando.sh
