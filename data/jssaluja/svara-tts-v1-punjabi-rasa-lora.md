# jssaluja/svara-tts-v1-punjabi-rasa-lora

## Resumen

svara-tts-v1-punjabi-rasa-lora es un adaptador LoRA de texto a voz (TTS) para punjabi, desarrollado por el usuario jssaluja sobre el modelo base kenpath/svara-tts-v1. Se trata de un ajuste fino con PEFT que anade control de estilo expresivo en nueve registros distintos (formal, conversacional, alegria, tristeza, enfado, miedo, asco, sorpresa y narracion), pensado para sintesis de voz en podcasts, entrevistas y boletines informativos en punjabi.

El adaptador se ha entrenado sobre el conjunto ai4bharat/Rasa en su variante punjabi, con 450 clips balanceados, durante 3 epocas en precision bf16. La perdida de validacion paso de 5,8970 a 3,7858, lo que indica una mejora sustancial en el ajuste al dominio, aunque la cifra absoluta sugiere que la calidad final depende en gran medida del modelo base.

Es relevante porque cubre un hueco poco atendido: la sintesis de voz expresiva y controlable por etiquetas de estilo en un idioma de bajos recursos como el punjabi. Al ser un adaptador LoRA de apenas 0,1 GB, se puede aplicar sobre el modelo base sin duplicar el coste de almacenamiento ni de inferencia, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo TTS base kenpath/svara-tts-v1; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador con r=16, alpha=32; tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Punjabi (pa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 en precision bf16, aplicado sobre el modelo de sintesis de voz kenpath/svara-tts-v1. No se dispone de informacion sobre la arquitectura interna del modelo base (si es un transformer autoregresivo, un modelo difusor o un esquema hibrido), por lo que no es posible detallar el mecanismo de generacion acustica.

El entrenamiento se realizo sobre ai4bharat/Rasa en punjabi, con 450 clips balanceados entre los nueve estilos expresivos. Se ejecutaron 3 epocas en bf16, con una perdida de validacion que descendio de 5,8970 a 3,7858. El control de estilo se implementa mediante etiquetas textuales insertadas en la entrada: formal, chat, happy, sad, anger, fear, disgust, surprise y narration. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz en punjabi a partir de texto.
- Control de estilo expresivo mediante nueve etiquetas: formal, chat, happy, sad, anger, fear, disgust, surprise y narration.
- Adaptacion al dominio de podcasts, entrevistas y boletines informativos.
- Aplicacion como adaptador PEFT ligero sobre el modelo base, sin necesidad de reentrenar el modelo completo.
- Compatibilidad con el ecosistema PEFT y, presumiblemente, con las herramientas de inferencia que soporten el modelo base.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Produccion de podcasts en punjabi: el adaptador permite generar narraciones con estilo conversacional o de narracion segun el segmento, manteniendo una voz consistente a lo largo de episodios completos.
- Boletines informativos: con la etiqueta formal se obtiene un registro adecuado para lectura de noticias, y con narration se pueden generar introducciones y cierres con entonacion descriptiva.
- Entrevistas simuladas o doblaje: las etiquetas chat, happy y surprise permiten dar variedad emocional a dialogos generados, util en produccion de contenido audiovisual.
- Audiolibros y contenido educativo en punjabi: la combinacion de narration y formal cubre la lectura de textos largos con un tono estable y comprensible.
- Accesibilidad y lectura de pantalla: sintesis de voz para aplicaciones que necesiten leer contenido en punjabi con un registro neutro y claro.
- Prototipado rapido de voces para videojuegos o asistentes: al ser un adaptador de 0,1 GB, se puede integrar en pipelines de generacion por lotes sin un coste de almacenamiento elevado.
- Investigacion en TTS de bajos recursos: sirve como punto de partida para experimentar con control de estilo en idiomas con pocos datos, reutilizando el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion del ajuste: 5,8970 antes del entrenamiento y 3,7858 tras 3 epocas en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base kenpath/svara-tts-v1, cuyo tamano no se documenta.
- El adaptador en si ocupa 0,1 GB, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponible; a falta de datos del base, no se puede confirmar compatibilidad con A100, H100 o RTX 4090.
- No se puede confirmar si cabe en GPU de consumo sin conocer el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con soporte de PEFT (por ejemplo, mediante la libreria transformers con PEFT). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores TTS para punjabi ni de modelos comparables de la misma categoria con los que establecer una comparacion fiable de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador solo cubre punjabi; no se ha validado su comportamiento en otros idiomas.
- La perdida de validacion final (3,7858) es relativamente alta, lo que puede traducirse en artefactos o inestabilidad en la prosodia segun el texto de entrada.
- El conjunto de entrenamiento es pequeno (450 clips), por lo que la cobertura de vocabularios, nombres propios y dominios especializados puede ser limitada.
- Riesgo de alucinacion acustica: como en cualquier TTS, la pronunciacion de palabras fuera del dominio de entrenamiento puede ser incorrecta.
- No se documentan sesgos de genero, edad o acento en la voz sintetizada; el balance de los clips no garantiza representatividad de todos los hablantes de punjabi.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base kenpath/svara-tts-v1 y del dataset ai4bharat/Rasa antes de desplegar en produccion.
- No hay informacion sobre latencia, throughput ni calidad subjetiva (MOS), por lo que no se recomienda su uso en produccion sin una evaluacion previa.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/svara-tts-v1-punjabi-rasa-lora
- Modelo base: https://huggingface.co/kenpath/svara-tts-v1
- Dataset: https://huggingface.co/datasets/ai4bharat/Rasa
