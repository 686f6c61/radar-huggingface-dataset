# Goshenkata/d1-omni-600M-ONNX-fast

## Resumen

d1-omni-600M-ONNX-fast es una version optimizada del modelo decisional d1-omni-600M de Liquid AI, convertida a ONNX y preparada para ejecutarse en el navegador mediante transformers.js sobre WebGPU. El autor de esta modificacion es Goshenkata, y parte de la conversion ONNX original publicada por onnx-community. Su proposito no es generar texto libre, sino responder preguntas de opcion multiple (por ejemplo, si/no) devolviendo logits sobre opciones, a partir unicamente de entrada de texto.

El modelo mantiene el tamano de 600 millones de parametros del original, pero empaqueta los pesos en cuantizacion de 4 bits con flotantes de 16 bits, ocupando apenas 0,22 GB en un unico fichero ONNX. Las optimizaciones aplicadas (fusion de operadores, conversion a 16 bits, ajuste de accuracy_level en las multiplicaciones de matrices y poda de la ultima capa) reducen el numero de despachos GPU por llamada de 875 a aproximadamente 340-460.

Su relevancia actual radica en que permite inferencia en cliente, sin servidor, en GPUs de consumo via WebGPU, con latencias de decenas de milisegundos por llamada en una RTX 4070 Laptop. La contrapartida es que pierde las capacidades multimodales del modelo base (imagen y audio no estan soportadas) y limita la longitud de entrada a 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base d1-omni-600M; segun tags, decision model) |
| Parametros totales | 600 M |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (maximo de entrada) |
| Tipos de cuantizacion | 4 bits de pesos con flotantes de 16 bits (q4f16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, con umbral de uso comercial) |
| Formato de pesos | ONNX (model_q4f16.onnx, 0.22 GB) |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna en la informacion disponible. El repositorio indica que se trata de un modelo base d1-omni-600M de Liquid AI orientado a la toma de decisiones sobre opciones (decision model), con entradas y salidas de tokens y logits de opcion. No se ha realizado ningun reentrenamiento: los pesos de 4 bits son identicos a los del fichero original onnx/model_q4.onnx de onnx-community.

Las modificaciones son exclusivamente de grafo de calculo: fusion de pasos pequenos en operadores unicos (normalizacion, atencion, rotary embedding y convolucion), conversion de flotantes de 32 a 16 bits, ajuste de accuracy_level a 4 en las multiplicaciones de matrices de 4 bits y calculo en la ultima capa solo de los marcadores de opcion que se leen. Segun las mediciones del autor sobre 240 preguntas si/no, las probabilidades se desplazan como maximo 0,06 respecto al fichero original (0,005 de media).

## Capacidades

- Respuesta a preguntas sobre opciones (por ejemplo, si/no) a partir de texto.
- Salida de logits por opcion, apta para seleccionar la alternativa mas probable.
- Ejecucion en navegador via transformers.js y WebGPU.
- Compatibilidad de entradas y salidas con el modelo_q4.onnx original.
- Sin soporte de generacion libre de texto de forma documentada.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Sin soporte de vision ni audio (explicitamente no soportados en esta variante).
- Capacidades multilingues no disponibles.

## Casos de uso

- Clasificacion booleana en cliente: convalidar filtros o validaciones de formularios (por ejemplo, "¿este texto incumple la politica?") directamente en el navegador, sin enviar datos al servidor, gracias a los 4096 tokens de contexto y los logits de opcion.
- Enrutado o triaje ligero: elegir entre varias opciones en una pipeline web (categoria, prioridad, intencion) con latencias de decenas de milisegundos por llamada en una GPU de portatil via WebGPU.
- Asistencia moderada en aplicaciones web offline: responder preguntas si/no sobre contenido del usuario cuando no hay backend disponible, aprovechando el tamano reducido del fichero (0,22 GB).
- Evaluacion de calidad en pipelines de datos: cribar muestras con criterios binarios antes de entrenar o publicar datasets, ejecutando la inferencia en local con aceleracion WebGPU.
- Sistemas de encuesta o tests interactivos: determinar automaticamente si una respuesta del usuario cumple una condicion, con coste de inferencia nulo en servidor.
- Prototipado rapido de decision models: servir de base para experimentar con transformers.js en aplicaciones web sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica mediciones de latencia por llamada para una pregunta si/no en una NVIDIA RTX 4070 Laptop GPU:

| Longitud de entrada | Chromium, original | Chromium, fichero este repo | Firefox, original | Firefox, fichero este repo |
|---|---|---|---|---|
| 82 tokens | 22,3 ms | 15,0 ms | 73,6 ms | 53,9 ms |
| 232 tokens | 44,2 ms | 23,9 ms | 154,6 ms | 98,7 ms |
| 432 tokens | 76,2 ms | 37,0 ms | 252,1 ms | 170,4 ms |

Sobre 240 preguntas si/no, las probabilidades cambian como maximo 0,06 frente al fichero original (0,005 de media).

## Requisitos de hardware

- VRAM estimada: por debajo de 0,5 GB con la cuantizacion q4f16 (0,22 GB de pesos), asumiendo margen para activaciones y buffers de WebGPU.
- GPU recomendadas: cualquier GPU con soporte de la extension WebGPU shader-f16; el autor reporta mediciones en RTX 4070 Laptop.
- Si el hardware no soporta shader-f16, debe usarse el fichero original model_q4.onnx.
- Cabe en GPUs de consumo con soporte WebGPU (la eficiencia real dependera de la implementacion del navegador).
- Opciones de despliegue: transformers.js en navegador con WebGPU (Chromium y Firefox medidos por el autor). Otros runtimes como vLLM, llama.cpp, Ollama o TGI no estan documentados para este fichero.
- Latencia y throughput: 15-170 ms por llamada segun navegador y longitud de entrada (datos del autor en RTX 4070 Laptop GPU); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Soporte multimodal |
|---|---|---|---|---|---|
| Goshenkata/d1-omni-600M-ONNX-fast | 600 M | 4096 tokens | ONNX (q4f16) | lfm1.0 | No |
| onnx-community/d1-omni-600M-ONNX | 600 M | no disponible | ONNX (q4) | lfm1.0 | no disponible |
| LiquidAI/d1-omni-600M | 600 M | no disponible | no disponible | lfm1.0 | no disponible |

No se dispone de datos de rendimiento en benchmarks para comparar numericamente con otras alternativas fuera de las latencias reportadas frente al fichero ONNX original.

## Limitaciones y advertencias

- No soporta entradas de imagen ni audio, pese a que el modelo base si podria tratarlas.
- El parametro prefix_len debe ser 0.
- La entrada maxima es de 4096 tokens; entradas mas largas deberan truncarse.
- Requiere que la GPU soporte el feature shader-f16 de WebGPU; en caso contrario hay que usar el fichero original.
- El modelo no genera texto libre: su salida se limita a logits de opcion, por lo que no sirve para tareas generativas generales.
- El repositorio admite explicitamente haber modificado los ficheros respecto al original; conviene validar el comportamiento frente al original en el caso de uso concreto.
- Licencia lfm1.0 (LFM Open License v1.0), que incluye un umbral de uso comercial; es necesario revisar el texto de la licencia antes de uso comercial.
- Sesgos y riesgo de alucinacion no documentados en la informacion disponible.
- Idiomas soportados no documentados.
- El modelo no esta reentrenado tras la cuantizacion, pero las modificaciones de grafo introducen pequenas variaciones en las probabilidades (hasta 0,06 en las pruebas del autor).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Goshenkata/d1-omni-600M-ONNX-fast
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Conversion ONNX original: https://huggingface.co/onnx-community/d1-omni-600M-ONNX
- Licencia (LFM Open License v1.0): fichero LICENSE dentro del repositorio
