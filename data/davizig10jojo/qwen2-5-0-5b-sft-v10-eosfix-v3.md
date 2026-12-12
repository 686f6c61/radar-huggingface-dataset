# Davizig10jojo/qwen2.5-0.5b-sft-v10-eosfix-v3

## Resumen

El modelo `qwen2.5-0.5b-sft-v10-eosfix-v3` es un ajuste fino supervisado (SFT) de muy pequeno tamano derivado de la familia Qwen2.5, publicado por el usuario Davizig10jojo en Hugging Face. Concretamente, parte del modelo intermedio `Davizig10jojo/qwen2.5-0.5b-sft-v10`, que a su vez es un SFT sobre la base Qwen2.5-0.5B. Su proposito no es competir en capacidades generales, sino corregir un problema muy concreto de parada de generacion: forzar que el modelo emita correctamente el token terminador `<|endoftext|>` (id 151643) al final de sus respuestas, en lugar de continuar generando texto indefinidamente.

Se trata de un modelo de 494.032.768 parametros (aproximadamente 0,5 mil millones), con arquitectura transformer decoder-only de tipo Qwen2, orientado a conversacion en portugues de Brasil (pt-br). El ajuste se realizo sobre 5.035 ejemplos cortos con replay, durante 3 epocas, con una tasa de aprendizaje de 1e-5, usando Unsloth sobre una unica GPU T4 en Kaggle. La innovacion principal es el peso 10x aplicado en la funcion de perdida sobre la posicion del token EOS.

Su relevancia es practica y acotada: demuestra una tecnica reproducible para corregir el fallo de terminacion en modelos pequenos desplegados en entornos con recursos limitados, como moviles o dispositivos de borde mediante llama.cpp. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su alcance linguistico se limita al portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); safetensors en fp32 |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-0.5B: un transformer decoder-only con atencion causal estandar y tokenizador propio de la familia Qwen2.5, que emplea el formato de plantilla ChatML. Sobre esta base se aplico un ajuste fino supervisado en dos etapas: primero el SFT v10 (modelo base directo de esta ficha) y despues un mini-SFT adicional denominado EOS-fix v3, cuyo objetivo exclusivo es corregir la parada de las respuestas.

El entrenamiento del EOS-fix se realizo con el conjunto de datos `Davizig10jojo/SFT-Mini-EOS-Fix-v1`, compuesto por 5.035 ejemplos cortos mas datos de replay, durante 3 epocas, con LR de 1e-5, utilizando la libreria Unsloth sobre una sola GPU T4 en Kaggle. El entrenamiento duro 3.114 segundos y la perdida de validacion paso de 1,2449 a 1,2488. La innovacion tecnica clave es asignar un peso 10x a la posicion del token `<|endoftext|>` (id 151643) en la funcion de perdida, de modo que el modelo aprenda a emitir ese terminador de forma fiable. El token EOS nativo del modelo base coincide con el token grabado en el GGUF, lo que facilita la coherencia entre el checkpoint en safetensors y la version cuantizada.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, con plantilla ChatML.
- Terminacion controlada de respuestas mediante el token `<|endoftext|>`, corregida especificamente en este ajuste.
- Respuestas cortas fiables: en las pruebas reportadas, el modelo se detuvo limpiamente en 3 de 4 casos con transformers en fp32 y en 6 de 6 casos con llama-cli usando el GGUF Q4_K_M.
- Soporte de inferencia en movil y dispositivos de borde a traves de llama.cpp y PocketPal.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al portugues; no se declara soporte de otros idiomas.

## Casos de uso

- Asistente conversacional ligero en portugues para aplicaciones moviles: el modelo cabe en un GGUF Q4_K_M de aproximadamente 398 MB y puede ejecutarse en PocketPal o llama.cpp, ofreciendo respuestas cortas con parada fiable, ideal para chatbots de bolsillo sin conexion.
- Correccion de terminacion en pipelines de generacion: sirve como referencia reproducible para ingenieros que necesiten arreglar el fallo de no-parada en modelos pequenos mediante reponderacion de la perdida en el token EOS.
- Prototipado rapido de interfaces conversacionales en pt-br: con temperatura 0,6, top_p 0,95 y penalizacion de repeticion 1,15, el modelo produce respuestas breves y coherentes para demos y pruebas de concepto.
- Educacion e investigacion sobre SFT: el modelo documenta de forma transparente el dataset, hiperparametros y resultados de validacion, lo que lo convierte en un caso de estudio util para quienes aprenden ajuste fino con Unsloth en hardware modesto (una T4).
- Despliegue en entornos con restricciones de memoria: al tener menos de 500 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja, sirviendo para tareas de generacion de texto acotadas donde el coste computacional es critico.
- Base para nuevos ajustes en portugues: al estar bajo licencia Apache 2.0 y en formato safetensors, puede reutilizarse como punto de partida para SFT adicionales orientados a dominios concretos en pt-br.
- Generacion de respuestas cortas con limite de tokens: el autor recomienda limitar el parametro N Predict en la aplicacion para cubrir el punto debil conocido de respuestas largas en modo greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta pruebas cualitativas de parada: con transformers en fp32 el modelo se detuvo correctamente en 3 de 4 pruebas (saludo greedy de 12 tokens, saludo con muestreo de 12 tokens y poema greedy de 47 tokens; fallo en una receta de pastel en modo greedy), y con llama-cli sobre el GGUF Q4_K_M se detuvo limpiamente en 6 de 6 pruebas (saludo greedy, saludo con temperatura 0,6 en 4 semillas y poema greedy).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cuantizacion Q4_K_M (archivo de aproximadamente 398 MB); en fp32, alrededor de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; una T4 es suficiente para entrenamiento e inferencia. Para cuantizacion Q4_K_M basta con CPU o GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en moviles mediante llama.cpp.
- Opciones de despliegue: llama.cpp, PocketPal, transformers (fp32), Unsloth para reentrenamiento. No se documenta soporte especifico de vLLM ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento reportado duro 3.114 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v10-eosfix-v3 | 494.032.768 | no disponible | pt | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-0.5B (base) | 0,5 mil millones | no disponible | multilingue | Apache 2.0 | Hugging Face |
| Davizig10jojo/qwen2.5-0.5b-sft-v10 | no disponible | no disponible | pt | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia y autor, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. El modelo base Qwen2.5-0.5B es multilingue y de proposito general, mientras que esta variante esta especializada en conversacion en pt-br y en la correccion del terminador EOS.

## Limitaciones y advertencias

- Punto debil conocido: las respuestas largas en modo greedy (por ejemplo, una receta de pastel) pueden superar el final; el autor recomienda limitar N Predict en la aplicacion.
- El modelo esta entrenado exclusivamente en portugues de Brasil; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion elevado por su tamano reducido (menos de 500 millones de parametros) y por el limitado conjunto de datos de ajuste (5.035 ejemplos cortos).
- Sesgos conocidos: no documentados en la model card, pero previsibles en un modelo pequeno entrenado con datos limitados.
- Longitud de contexto no especificada; no debe asumirse la ventana nativa de Qwen2.5 sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con cero adopcion registrada (0 descargas, 0 likes), por lo que no hay validacion externa.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados complejos.
- El repositorio tiene un tamano de 2,4 GB, que incluye tanto safetensors como GGUF; conviene seleccionar el archivo adecuado segun el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v10-eosfix-v3
- Modelo base directo: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v10
- Dataset de ajuste: https://huggingface.co/datasets/Davizig10jojo/SFT-Mini-EOS-Fix-v1
- Familia Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
