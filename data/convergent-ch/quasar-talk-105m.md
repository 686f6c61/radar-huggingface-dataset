# Convergent-ch/Quasar-Talk-105M

## Resumen
Quasar Talk-105M es un modelo de lenguaje conversacional en ingles de 105.045.120 parametros, desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se trata de un modelo entrenado desde cero (inicializacion aleatoria, pipeline de datos propio y tokenizador propio denominado Convergent BPE) con el objetivo unico de mantener conversacion cotidiana fluida en ingles; el autor indica explicitamente que no se ha entrenado para matematicas ni codigo.

Arquitectonicamente sigue un decoder al estilo Llama, con 18 capas, dimension oculta de 640, 10 cabezas de atencion y 5 cabezas KV, SwiGLU de 1792 y RoPE, con embeddings de entrada y salida compartidos. Su contexto es de 2.048 tokens y esta disenado para ejecucion local en CPU o en GPU de consumo, lo que lo convierte en una opcion relevante para despliegue on-device y experimentacion de bajo coste en 2026.

El autor lo posiciona como modelo de investigacion y aficion: su ingles es fluido y bien formado, pero el contenido es frecuentemente incorrecto o fuera de tema. Incorpora una fase de DPO especificamente dirigida a eliminar bucles de repeticion, que redujo las respuestas con repeticiones de 42 a 2 sobre 180 evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 18 capas, hidden size 640, 10 cabezas / 5 cabezas KV, SwiGLU 1792, RoPE |
| Parametros totales | 105.045.120 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 en GGUF; bf16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Tokenizador | Convergent BPE, 32.768 tokens |
| Formato de chat | Etiquetas de rol `<\|user\|>` / `<\|assistant\|>` / `<\|system\|>`, con `<\|end\|>` al final de cada turno |

## Arquitectura y entrenamiento
El modelo sigue la forma "profunda y estrecha" (muchas capas, poca anchura) adoptada en SmolLM2 y MobileLLM, que segun el autor rinde mejor que un diseno ancho y superficial a esta escala. Es un transformer decoder con RoPE y atencion con 10 cabezas de consulta y 5 de clave/valor.

El preentrenamiento consumio 1.230 millones de tokens: 75 % de FineWeb-Edu y 25 % de FineWeb (ambos sample-10BT), mezclados en bloques de 64k tokens con orden aleatorio. Se uso learning rate de 2e-3, 200 pasos de warmup y plan warmup-stable-decay (decay en el ultimo 20 % hasta el 10 % del pico), con 524k tokens por paso y 2.350 pasos, en una unica ejecucion de 32 minutos en GPU en la nube. La perdida de validacion sobre un fichero reservado de FineWeb-Edu fue 3,254, frente a aproximadamente 3,13 de Quasar 3.0-800M con el mismo numero de tokens.

El ajuste conversacional fue full fine-tune sobre SmolTalk (Hugging Face), calculando perdida solo en las respuestas del asistente: everyday-conversations (repetido 3 veces), smol-magpie-ultra sin codigo, matematicas ni analisis de datos, systemchats-30k, smol-rewrite, explore-instruct-rewriting, smol-summarize y conversaciones de identidad de Convergent. Fueron unas 244.000 conversaciones y 212 millones de tokens en 1.744 pasos (0,8 epocas); se filtraron las respuestas con negativas enlatadas del tipo "as an AI I don't have the ability", que en un primer ajuste hacian que el modelo rechazara preguntas normales. La perdida de validacion bajo de 2,775 a 1,680.

Posteriormente se aplico DPO (beta 0,1 mas un termino de verosimilitud sobre la respuesta elegida con peso 0,2, learning rate 5e-5, 2 epocas) sobre 327 pares generados a partir de unas 900 peticiones cotidianas, seleccionando respuestas que terminaban solas, sin repeticiones de 6 palabras y con 8 a 220 palabras, mas 75 pares de instrucciones comprobables automaticamente. La precision en pares reservados fue 0,88. Un segundo ciclo usando Quasar 3.0 2B como juez se descarto por ruido (0,45 de precision).

## Capacidades
- Generacion de texto conversacional en ingles cotidiano, con tono amable y bien formado.
- Escritura creativa, edicion, juego de rol, lluvia de ideas y planificacion (via smol-magpie-ultra).
- Seguimiento de instrucciones con restricciones verificables (numero exacto de elementos de lista, frases o limite de palabras) gracias a los pares DPO de verificacion automatica.
- Reescritura y resumen de texto (smol-rewrite, explore-instruct-rewriting, smol-summarize).
- Seguimiento de prompt de sistema (systemchats-30k).
- Afirmacion de identidad ("I am Quasar Talk, made by Convergent") mediante conversaciones de identidad dedicadas.
- No soporta tool calling ni function calling: no hay indicios en la documentacion.
- No soporta agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No entrenado en matematicas ni codigo, por decision explicita del autor.

## Casos de uso
- Prototipado de chatbots locales en CPU: con aproximadamente 200 MB de RAM para el GGUF Q8_0, el modelo permite levantar un asistente conversacional en portatiles o mini-PC sin GPU, siendo apropiado para demos y pruebas de concepto.
- Generacion de texto de acompanamiento en aplicaciones offline: integrable via llama.cpp u Ollama para completar mensajes breves en apps de escritorio o edge donde no hay conectividad.
- Ejercicios academicos de entrenamiento de LLM: el modelo documenta todo el pipeline (tokenizador, datos, WSD, DPO) y sirve como caso de estudio reproducible de un entrenamiento completo desde cero con un coste de GPU minimo.
- Experimentos de investigacion sobre DPO en modelos pequenos: el autor publica la metodologia de construccion de pares (filtros de bucles, longitud y cierre de respuesta) y la caida de bucles de 42 a 2, util como referencia para aplicar DPO a modelos menores de 200M.
- Evaluacion comparativa de arquitecturas deep-and-thin: permite contrastar in-situ el diseno de 18 capas y anchura 640 frente a configuraciones mas anchas para investigar leyes de escala a baja capacidad.
- Generacion de respuestas de cortesia y small talk en simuladores educativos o de juegos de texto: el ajuste con everyday-conversations repetido tres veces favorece dialogos informales de turnos cortos, con media de 80 palabras por respuesta tras DPO.
- Identidad de marca en asistentes internos: las conversaciones de identidad permiten que el modelo declare ser Quasar Talk de Convergent si se necesita un asistente con personalidad fija en una demo.

## Benchmarks y rendimiento
No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible. El autor publica su propia evaluacion de 60 prompts (37 con comprobacion automatica, tres semillas: 7, 1 y 2, con los ajustes del Modelfile):

| Modelo | Checks superados | Respuestas con bucles (de 180) | Media de palabras | Instrucciones | Conocimiento | Problemas verbales | Edicion | Identidad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tras fine-tune conversacional | 38/111 | 42 | 179 | 3/30 | 13/36 | 4/24 | 12/15 | 6/6 |
| Quasar Talk-105M (tras DPO) | 37/111 | 2 | 80 | 5/30 | 11/36 | 4/24 | 12/15 | 5/6 |

Definicion de bucle segun el autor: una secuencia de 6 palabras que aparece al menos tres veces en una misma respuesta. El DPO elimino casi todos los bucles y redujo a la mitad la longitud media de respuesta. Como referencia de preentrenamiento, la perdida de validacion en FineWeb-Edu fue 3,254 frente a ~3,13 de Quasar 3.0-800M con los mismos tokens.

## Requisitos de hardware
- VRAM/RAM para inferencia: el GGUF Q8_0 (113 MB en disco) necesita aproximadamente 200 MB de RAM en CPU.
- GPU recomendadas: el autor cita unos 760 tokens por segundo en una RTX 3060 Ti usando Ollama; no publica cifras para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo y funciona en CPU sin acelerador.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp y Transformers. Los tags del repo incluyen text-generation-inference y endpoints_compatible.
- Ajustes de muestreo probados por el autor: temperature 0,3, top_p 0,9, repeat_penalty 1,15.
- Latencia y throughput: ~760 tok/s en RTX 3060 Ti con Ollama; sin datos para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quasar Talk-105M | 105 M | 2.048 | Apache 2.0 | Solo ingles, conversacional, entrenado desde cero, sin matematicas ni codigo |
| SmolLM2 (referencia citada por el autor) | 135 M | No disponible en la informacion | No disponible en la informacion | Inspira la forma deep-and-thin; el autor de Quasar no publica comparativa directa |
| MobileLLM (referencia citada) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Inspira la arquitectura profunda y estrecha |
| Quasar 3.0-800M | ~800 M | No disponible en la informacion | No disponible en la informacion | Mismo laboratorio y tokenizador; perdida de validacion ~3,13 frente a 3,254 de Quasar Talk-105M tras los mismos tokens |

No se dispone de datos comparativos de rendimiento entre estos modelos mas alla de las perdidas de validacion citadas.

## Limitaciones y advertencias
- El autor lo describe como modelo de investigacion y aficion: el ingles es fluido, pero el contenido es frecuentemente incorrecto o fuera de tema.
- Riesgo alto de alucinacion en conocimiento factual: solo 11/36 en la categoria de conocimiento de su propia evaluacion.
- No entrenado para matematicas ni codigo; no debe usarse en tareas cuantitativas o de programacion.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto corta (2.048 tokens), insuficiente para documentos largos o dialogos extensos.
- Sigue produciendo bucles de repeticion en una pequena proporcion de respuestas (2 de 180 tras DPO).
- Rendimiento bajo en seguimiento de instrucciones (5/30 en la evaluacion del autor).
- Licencia Apache 2.0: permite uso comercial, pero dado el estado del modelo no es recomendable para produccion.
- No hay datos sobre sesgos; el entrenamiento con FineWeb/FineWeb-Edu y SmolTalk puede heredar sesgos de esas fuentes.
- La evaluacion es interna y reducida (60 prompts, 37 con comprobacion automatica), sin benchmarks externos estandarizados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Talk-105M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-talk-105m
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre el laboratorio: https://convergent-web.vercel.app/about
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
