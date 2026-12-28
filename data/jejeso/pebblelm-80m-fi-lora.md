# jejeso/PebbleLM-80M-FI-LoRA

## Resumen

PebbleLM-80M-FI-LoRA es un adaptador LoRA de caracter experimental desarrollado por el usuario jejeso sobre el modelo base Brianhero23/PebbleLM-V1-80M-Release, un modelo causal de arquitectura Llama con 80 millones de parametros. El adaptador se ha entrenado sobre datos de instrucciones en finlandes y anade la capacidad de mantener conversaciones tipo chat en ese idioma, que el modelo base probablemente no cubre de forma especifica.

El aspecto mas diferencial del proyecto es su metodo de entrenamiento: todo el ajuste LoRA se ha realizado en NumPy puro, sin PyTorch, durante aproximadamente 51 minutos sobre la CPU de un telefono. Con r=8 y alpha=16, el adaptador entrena 1.628.160 parametros sobre un subconjunto de 800 ejemplos de entrenamiento y 40 de evaluacion del dataset jejeso/suomi-instruct-2747, alcanzando una loss de evaluacion de 2,9902 tras 162 pasos.

Su relevancia practica es limitada pero interesante desde el punto de vista pedagogico y de investigacion: demuestra que es viable realizar ajuste fino de un modelo conversacional en hardware extremadamente modesto y sin frameworks de deep learning convencionales. No obstante, el propio autor advierte de que la calidad del finlandes es limitada y que se trata de un adaptador experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (adaptador LoRA sobre modelo base de 80M) |
| Parametros totales | 80M (modelo base) + 1.628.160 parametros entrenables en el adaptador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | r=8 |
| Alpha LoRA | 16 |
| Libreria | peft |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Brianhero23/PebbleLM-V1-80M-Release, un modelo de lenguaje causal de tipo LlamaForCausalLM con 80 millones de parametros. El ajuste emplea LoRA con rango 8 y alpha 16, lo que da como resultado 1.628.160 parametros entrenables. La particularidad tecnica principal es que el entrenamiento se ha ejecutado en NumPy puro, sin PyTorch ni otros frameworks de diferenciacion automatica habituales.

Los datos de entrenamiento proceden de un subconjunto del dataset jejeso/suomi-instruct-2747, con 800 ejemplos de entrenamiento y 40 de evaluacion. Se solicito 1 epoca, aunque el entrenamiento se detuvo a las 162 iteraciones por limite de tiempo. La loss de evaluacion final registrada es de 2,9902. El ciclo completo requirio aproximadamente 51 minutos sobre la CPU de un telefono. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en finlandes orientada a instrucciones y conversacion multiturno mediante plantilla de chat.
- Capacidad de chat con roles user/assistant usando apply_chat_template del tokenizador del modelo base.
- Razonamiento basico y respuesta a preguntas simples (el ejemplo de la model card es una pregunta sobre la capital de Finlandia).
- No se documentan capacidades de codigo, matematicas avanzadas, vision, audio ni tool calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Prototipado de asistentes conversacionales en finlandes: el adaptador permite generar respuestas basicas en fi sobre el modelo base de 80M, adecuado para pruebas de concepto de muy bajo coste.
- Investigacion educativa sobre ajuste fino sin frameworks: sirve como referencia reproducible para estudiar LoRA implementado desde cero en NumPy.
- Experimentos de despliegue en dispositivos de recursos muy limitados: al trabajar con un modelo de 80M, es viable ejecutar inferencia en CPU domestica o incluso en movil.
- Generacion de texto en finlandes para tareas sencillas de completado o reformulacion en entornos sin acceso a modelos grandes.
- Evaluacion comparativa de tecnicas de entrenamiento minimalistas: util como caso de estudio de que se obtiene con 800 ejemplos y 162 pasos de LoRA.
- Base para iteraciones de fine-tuning especifico de dominio en finlandes: el adaptador puede servir como punto de partida, aunque su calidad actual es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la loss de evaluacion de 2,9902 sobre 40 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp16 para el modelo base de 80M; el adaptador LoRA anade una carga despreciable (1,6M de parametros).
- GPU recomendadas: cualquier GPU consumer, incluso integradas; no requiere aceleracion especifica.
- Cabe en GPU consumer: si, en cualquier GPU moderna e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: transformers con peft (segun la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El dato de referencia es que el entrenamiento completo se ejecuto en ~51 minutos en la CPU de un telefono.
- Entorno de entrenamiento: NumPy puro, sin GPU.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de 80M en finlandes con adaptadores LoRA publicos. Como referencia estructural, el modelo base PebbleLM-V1-80M-Release es el unico punto de comparacion directo disponible, respecto al cual este adaptador anade 1.628.160 parametros entrenables y especializacion en finlandes. No se dispone de datos de benchmark para comparar rendimiento frente a alternativas como TinyLlama o modelos multilingues de tamano similar.

## Limitaciones y advertencias

- Calidad del finlandes limitada segun el propio autor (adaptador experimental).
- Entrenamiento truncado por limite de tiempo: se pidio 1 epoca pero solo se ejecutaron 162 pasos, lo que probablemente deja el adaptador infraentrenado.
- Conjunto de entrenamiento pequeno: 800 ejemplos de entrenamiento y 40 de evaluacion.
- Riesgo elevado de alucinacion y respuestas incoherentes dada la combinacion de modelo base de 80M y adaptador infraentrenado.
- Licencia no disponible: no se puede verificar el uso comercial permitido ni las condiciones del modelo base.
- Longitud de contexto no documentada.
- Soporte limitado a finlandes; no hay garantia de comportamiento en castellano ni otros idiomas.
- Requiere cargar el modelo base PebbleLM-V1-80M-Release junto con el adaptador mediante PEFT; no es un checkpoint autocontenido.
- Repositorio sin descargas ni likes publicados: uso en produccion no recomendado sin evaluaciones adicionales.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jejeso/PebbleLM-80M-FI-LoRA
- Modelo base: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
