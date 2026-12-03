# Midnightshark/BReC-DM6L-50M-Instruct

## Resumen

BReC-DM6L-50M-Instruct es un checkpoint ajustado por instrucciones del modelo base BReC-DM6L-50M, desarrollado por el usuario Midnightshark. Se trata de un modelo de lenguaje muy compacto, con 50,28 millones de parámetros totales (50,02 millones en inferencia), disenado especificamente para tareas de contexto largo y recuperacion de informacion en documentos. Su interes radica en que implementa una arquitectura experimental de memoria dual con capas gated-deltanet, una variante de atencion lineal con estado recurrente, en lugar del transformer clasico con atencion cuadratica.

El modelo ha sido afinado con SFT durante 1500 pasos sobre una mezcla que combina un 40 por ciento de replay del preentrenamiento con datos de preguntas y respuestas sobre documentos disjuntos de hasta 1,65 KB, recuperacion de pares clave-valor y codigo Python. La model card reporta resultados de extrapolacion de contexto desde 1 KB hasta 32 KB, con retencion perfecta hasta 8 KB en tareas de passkey y degradacion progresiva a partir de 16 KB.

Es relevante ahora porque demuestra que un modelo de apenas 50 millones de parametros puede mantener capacidades de retrieval en ventanas de contexto muy superiores a su longitud de entrenamiento, lo que abre la puerta a despliegues en dispositivos con recursos muy limitados. No obstante, sus resultados en suites de razonamiento general (ARC-Easy, HellaSwag, PIQA) son propios de un modelo de este tamano y no compiten con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con memoria dual y capas gated-deltanet (atencion lineal con estado recurrente), sin RoPE (nope) |
| Parametros totales | 50.281.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 1,65 KB de documento; extrapolacion verificada hasta 32 KB con degradacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no especifica; los ejemplos son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como "dual-memory" con capas "gated-deltanet" y sin RoPE (etiqueta nope). Se trata, por tanto, de un modelo de atencion lineal con estado recurrente que sustituye la atencion cuadratica clasica por un mecanismo de memoria con compuertas, lo que permite procesar secuencias largas con coste lineal. El modelo base BReC-DM6L-50M tiene 50,61 millones de parametros totales y 50,02 millones en inferencia.

El ajuste por instrucciones (SFT v4) se realizo durante 1500 pasos sobre una mezcla compuesta por un 40 por ciento de replay del preentrenamiento y datos disjuntos de Document Q&A de hasta 1,65 KB, recuperacion KV y preguntas y respuestas de Python y proposito general. No se menciona en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de preentrenamiento. El formato de prompt es explicito: bloque `### User` seguido del documento y la pregunta, y bloque `### Assistant`, con parada limpia en `### End`.

## Capacidades

- Generacion de texto condicionada por instrucciones mediante un formato de prompt fijo.
- Recuperacion de informacion en documentos largos (Document Q&A) con extrapolacion de 1 KB a 32 KB.
- Recuperacion de pares clave-valor (KV retrieval) y tarea de passkey.
- Capacidad algoritmica de identificacion retenida (99,0 por ciento, 198 de 200) segun la model card.
- Generacion y respuesta a preguntas de codigo Python y proposito general.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Recuperacion de informacion en documentos: el modelo puede recibir un documento de hasta varios KB junto con una pregunta y devolver la respuesta citando el contenido, gracias a su ventana de entrenamiento de 1,65 KB y extrapolacion verificada hasta 8-16 KB.
- Passkey y tareas de aguja en pajar: util para validar pipelines de retrieval en entornos con recursos minimos, ya que mantiene el 100 por cien de acierto hasta 8 KB en la prueba Passkey48.
- Extraccion de campos clave-valor: adecuado para tareas de parsing estructurado sobre texto corto, como extraer pares clave-valor de formularios o registros.
- Asistente de Q&A sobre codigo Python: puede responder preguntas sobre fragmentos de codigo incluidos en el prompt, segun los datos de entrenamiento de Python Q&A.
- Prototipado en dispositivos embebidos o CPU: con 50 millones de parametros y pesos en safetensors de 0,2 GB, es viable para demos en Colab o entornos sin GPU.
- Evaluacion de arquitecturas de atencion lineal: sirve como banco de pruebas para investigadores que quieran comparar mecanismos de memoria recurrente frente a transformers clasicos en tareas de contexto largo.
- Filtrado y clasificacion de documentos cortos: puede usarse para responder preguntas binarias o de seleccion sobre fragmentos de hasta 1 KB con alta fidelidad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Passkey48 (1K) | 100,0% |
| Passkey48 (4K) | 100,0% |
| Passkey48 (8K) | 100,0% |
| Hard Mid-Doc Distractor Needle (1K) | 87,5% |
| Hard Mid-Doc Distractor Needle (4K) | 100,0% |
| Hard Mid-Doc Distractor Needle (8K) | 100,0% |
| Hard Mid-Doc Distractor Needle (16K) | 75,0% |
| Hard Mid-Doc Distractor Needle (32K) | 6,2% |
| Document Q&A no visto (1K) | 100,0% |
| Document Q&A no visto (4K) | 100,0% |
| Document Q&A no visto (8K) | 50,0% |
| Document Q&A no visto (16K) | 75,0% |
| Document Q&A no visto (32K) | 25,0% |
| Zero-Leak Algorithmic ID | 99,0% (198/200) |
| ARC-Easy | 38,7% |
| SciQ | 70,3% |
| WinoGrande | 51,1% |
| HellaSwag-1k | 31,5% (33,7% normalizado) |
| PIQA-1k | 56,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (0,2 GB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: la model card solo referencia un notebook de Google Colab y el repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Al estar en formato safetensors y pytorch, requiere cargar los pesos con la implementacion propia del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BReC-DM6L-50M-Instruct | 50,28 M | Entrenado 1,65 KB, extrapolado hasta 32 KB | Apache 2.0 | Hugging Face, GitHub, Colab |
| Modelos transformer pequenos (~50 M, p. ej. variantes de GPT-2 small) | ~124 M (GPT-2 small) | 1.024 tokens | MIT / otras | Amplia |
| Modelos de retrieval especializados de 100-500 M | 100-500 M | 2K-8K | Variable | Variable |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo se posiciona en un nicho distinto al de los transformers pequenos convencionales por su enfoque en contexto largo con atencion lineal, pero no se dispone de benchmarks cruzados con esos modelos.

## Limitaciones y advertencias

- Rendimiento en razonamiento general bajo: ARC-Easy 38,7 por ciento, HellaSwag 31,5 por ciento y PIQA 56,7 por ciento, propios de un modelo de 50 millones de parametros.
- Degradacion severa del retrieval a 32 KB: 6,2 por ciento en la prueba de distractor y 25 por ciento en Document Q&A no visto.
- El contexto de entrenamiento es de solo 1,65 KB; la extrapolacion mas alla de 8 KB no es fiable.
- Formato de prompt rigido: requiere los bloques `### User` y `### Assistant` y la parada en `### End`; fuera de ese formato el comportamiento no esta garantizado.
- Idiomas soportados no especificados; los ejemplos y benchmarks son en ingles.
- Riesgo de alucinacion no cuantificado en la model card; al ser un modelo pequeno, la fidelidad fuera de las tareas entrenadas es limitada.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio tiene 169 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-50M-Instruct
- Modelo base: https://huggingface.co/Midnightshark/BReC-DM6L-50M
- Repositorio GitHub: https://github.com/Mid-NIGHTSHARK/BReC-DM6L
- Demo en Google Colab: https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_50M_Demo.ipynb
