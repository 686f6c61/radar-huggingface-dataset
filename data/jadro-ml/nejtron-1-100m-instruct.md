# Jadro-ML/Nejtron-1-100M-Instruct

## Resumen
Nejtron-1-100M-Instruct es un modelo de lenguaje conversacional de 105,4 millones de parámetros desarrollado por Jadro ML. Se trata del ajuste fino con instrucciones del modelo base Nejtron-1-100M-Base, que a su vez fue entrenado desde cero sobre historias infantiles sencillas (estilo TinyStories). El ajuste se realizó sobre aproximadamente 20.000 conversaciones simples en inglés, por lo que el modelo está orientado a peticiones cortas y de baja complejidad.

Pertenece a la familia Nejtron 1, que incluye también versiones de 24,6M y 51,9M de parámetros. Su relevancia radica en que demuestra cómo un modelo entrenado con datos muy restringidos puede ofrecer un comportamiento conversacional básico (saludos, preguntas simples, consejos sencillos, cuentos cortos y reconocimiento explícito de sus límites) con un coste computacional mínimo y capacidad de ejecutarse en CPU.

El modelo está publicado bajo licencia Apache-2.0, con pesos en formato safetensors para transformers y también en GGUF, lo que facilita su despliegue en entornos ligeros. No está pensado para tareas de razonamiento complejo ni para conocimiento general del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag "llama"; detalles de capas y dimensiones no disponibles en la model card proporcionada) |
| Parametros totales | 105,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el autor menciona Q4_K_M en sus mediciones) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer con configuración tipo Llama, según los tags y el formato de chat (tokens especiales `<|user|>`, `<|assistant|>` y `<|end|>`). El modelo base, Nejtron-1-100M-Base, se entrenó desde cero sobre historias infantiles sencillas mediante entrenamiento autorregresivo de predicción del siguiente token. La variante Instruct se obtuvo por ajuste fino sobre aproximadamente 20.000 conversaciones simples en inglés.

La model card indica que el ajuste fino no empleó un prompt de sistema: cada turno se codifica con un token de inicio (`<|user|>` = 5, `<|assistant|>` = 6), el texto y un token de fin (`<|end|>` = 7), y la generación se detiene al emitir `<|end|>`. No se describe el uso de RLHF, DPO ni técnicas de alineación adicionales. También se señala que los temas sobre búhos se excluyeron deliberadamente de las conversaciones de entrenamiento para poder evaluar la generalización con ejemplos nuevos.

## Capacidades
- Generacion de texto conversacional basica: saludos, presentaciones y respuestas a preguntas sencillas.
- Cuentos cortos e historias infantiles simples (herencia del entrenamiento sobre TinyStories).
- Reconocimiento explicito de limites: cuando una peticion excede su capacidad (por ejemplo, multiplicaciones grandes), el modelo declara no poder hacerla.
- Conversaciones de varios turnos cortos mediante el formato de chat propietario (`<|user|>` / `<|assistant|>` / `<|end|>`).
- Conocimiento muy limitado del mundo real: la propia model card indica que en la mayoria de benchmarks estandar obtiene puntuaciones cercanas al azar.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento agéntico.

## Casos de uso
- Demo educativa de un modelo de lenguaje en CPU: permite mostrar el ciclo completo de entrenamiento desde cero y ajuste fino en un modelo de 105M, ejecutable en un portatil sin GPU.
- Bot conversacional de juguete en entornos docentes: util para practicar el formato de chat, la tokenizacion y el despliegue con llamafile, Ollama o llama.cpp en laboratorios.
- Generacion de cuentos infantiles cortos: el modelo produce historias de pocas frases con vocabulario sencillo, adecuado para pruebas de prototipado de aplicaciones de lectura infantil.
- Pruebas de cuantizacion y rendimiento: sirve como carga de trabajo de referencia para validar pipelines de cuantizacion GGUF (Q4_K_M y similares) en CPU y GPUs de consumo.
- Asistente de conversacion muy acotado en ejercicios de integracion con transformers y text-generation-inference: el endpoint es compatible con la infraestructura estandar del Hub.
- Evaluacion comparativa de "small language models": util como baseline en estudios sobre el efecto del tamano y los datos de entrenamiento en modelos sub-150M, como muestra la propia model card frente a SmolLM2-135M y TinyLlama-1.1B.
- Agente de soporte basico en entornos simulados: gestiona preguntas frecuentes muy simples y devuelve un mensaje de "no puedo" cuando excede su dominio, lo que puede usarse para probar estrategias de escalado a un modelo mayor.

## Benchmarks y rendimiento
La model card no publica una tabla numerica de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en el texto proporcionado. Los datos disponibles son las perdidas de validacion y evaluaciones cualitativas:

| Metrica | Nejtron-1-25M-Instruct | Nejtron-1-50M-Instruct | Nejtron-1-100M-Instruct |
|---|---|---|---|
| Perdida de validacion del modelo Base (historias) | 1,192 | 1,068 | 1,004 |
| Perdida de validacion del modelo Instruct (chats) | 1,695 | 1,540 | 1,483 |

La model card indica que en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) los modelos base de Nejtron 1 puntuan cerca de adivinar, y que en evaluacion ciega de conversacion (30 preguntas por modelo, con margen de +/-12-16 puntos) las tres tallas quedan aproximadamente al mismo nivel, por debajo de SmolLM2-135M y TinyLlama-1.1B. En calidad de cuentos, los modelos base escriben historias de calidad comparable a otros modelos entrenados con historias y mejor que GPT-2.

## Requisitos de hardware
- VRAM estimada: al tratarse de un modelo de 105,4M de parametros y un repo de 0,4 GB, la inferencia en precision completa ocupa alrededor de 0,4 GB de memoria; con cuantizacion GGUF Q4_K_M se reduce a decenas de MB adicionales.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 2060, RTX 3060, RTX 4060, RX 6800, etc.); tambien se puede ejecutar en CPU exclusivamente (el autor mide velocidades en un i5-12600K).
- Cabe en GPU de consumo? Si, practicamente en cualquier GPU actual e incluso en dispositivos embebidos o Raspberry Pi con cuantizacion.
- Opciones de despliegue: transformers, llama.cpp, Ollama/llamafile (por los GGUF publicados), text-generation-inference (el repo incluye tag `text-generation-inference` y es compatible con endpoints del Hub).
- Rendimiento: la model card indica que, con Q4_K_M, la version de 25M alcanza unos 2.900 tokens por segundo en un procesador de escritorio. No se publican cifras concretas para la version 100M en el texto proporcionado, aunque la grafica de velocidad compara una RX 6800 con un i5-12600K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nejtron-1-100M-Instruct | 105,4M | No disponible | Ingles | Apache-2.0 | Entrenado desde cero sobre historias; chat muy basico |
| SmolLM2-135M-Instruct | 135M | No disponible en la informacion proporcionada | Ingles (principalmente) | Apache-2.0 | Mejor rendimiento en chat segun la propia model card del autor |
| TinyLlama-1.1B-Chat | 1,1B | No disponible en la informacion proporcionada | Ingles | Apache-2.0 | 10 veces mas grande; supera a Nejtron 1 en conversacion segun la model card |
| Nejtron-1-50M-Instruct | 51,9M | No disponible | Ingles | Apache-2.0 | Version mas pequena de la misma familia; calidad de chat similar |

## Limitaciones y advertencias
- Conocimiento del mundo real practicamente inexistente: los benchmarks estandar estan cerca del nivel de azar.
- Riesgo alto de alucinacion en tareas que excedan su dominio; aunque el modelo en ocasiones admite que no puede resolver algo, no hay garantias systematicas.
- Solo soporta ingles; no esta entrenado ni evaluado para castellano u otros idiomas.
- No hay prompt de sistema en el formato de chat: no se contempla la instruccion a nivel de sistema, lo que limita el control del comportamiento.
- La longitud de contexto no esta documentada en la informacion proporcionada; se debe asumir un contexto corto.
- La evaluacion de chat es pequena (30 preguntas por modelo, evaluacion manual, margen de 12-16 puntos), por lo que las diferencias entre tamanos no son concluyentes.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento no es adecuado para aplicaciones de produccion fuera de entornos de demo o educativos.
- No dispone de capacidades de tool calling ni de agentes, por lo que no debe integrarse en flujos que dependan de esas funciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Version 25M: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Version 50M: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Demo de chat en navegador: https://chat.jadroml.com
- Pagina de la familia Nejtron y metodologia de evaluacion: https://jadroml.com/nejtron
- Paper de referencia (TinyStories): https://arxiv.org/abs/2305.07759
- Paper de referencia (arquitectura Llama): https://arxiv.org/abs/2302.13971
