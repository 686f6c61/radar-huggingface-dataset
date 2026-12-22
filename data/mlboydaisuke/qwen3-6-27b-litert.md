# mlboydaisuke/Qwen3.6-27B-LiteRT

## Resumen

Qwen3.6-27B LiteRT es una conversión no oficial del modelo Qwen/Qwen3.6-27B al formato LiteRT-LM, publicada por el usuario mlboydaisuke. Consiste en un único archivo `.litertlm` de 27,3 GB con pesos cuantizados a 8 bits, pensado para ejecutar inferencia de texto en CPU mediante la librería LiteRT-LM de Google AI Edge. El objetivo es ofrecer una alternativa de despliegue ligera frente a los formatos habituales (safetensors, GGUF), aprovechando el runtime de LiteRT para entornos sin GPU dedicada.

El modelo conserva el comportamiento de razonamiento del original: por defecto genera su cadena de pensamiento entre etiquetas think antes de responder. La ventana de contexto está limitada a 4.096 tokens en esta conversión, que incluye prompt, formato de chat, razonamiento y respuesta. La conversión fue realizada con la herramienta hf-to-litertlm y no cuenta con el respaldo oficial de Qwen.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de 27.000 millones de parámetros en CPU x86-64 con un consumo de memoria residente de aproximadamente 26,2 GiB (28,1 GB), lo que abre la puerta a despliegues en servidores sin aceleradores y a experimentación con el ecosistema LiteRT-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.6-27B; detalles internos no disponibles en la model card) |
| Parametros totales | 27.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (prompt, formato de chat, razonamiento y respuesta combinados) |
| Tipos de cuantizacion | Pesos a 8 bits (int8); cuantización de activaciones en tiempo de ejecución a 8 bits en CPU |
| Idiomas soportados | Inglés (etiqueta `en`); el modelo base podría soportar más, pero no se declara en esta conversión |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, archivo único de 27,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento de esta conversión, ya que se trata de un artefacto derivado. El modelo base Qwen/Qwen3.6-27B es un transformer de 27.000 millones de parámetros desarrollado por Qwen (Alibaba), pero esta ficha no dispone de información detallada sobre su arquitectura, composición del dataset, número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta conversión reside en el formato LiteRT-LM y en el runtime asociado. LiteRT-LM aplica cuantización de activaciones en tiempo de ejecución sobre las capas fully connected de 8 bits cuando se ejecuta en CPU, lo que reduce el consumo de memoria y acelera la inferencia. Además, el runtime gestiona el razonamiento del modelo mediante un mecanismo de filtrado del contenido de razonamiento en la caché KV (`filter_channel_content_from_kv_cache`), que elimina el razonamiento tras cada respuesta y vuelve a prellenar el mensaje del usuario y la respuesta sin él. El chat template fue adaptado específicamente para LiteRT-LM.

## Capacidades

- Generación de texto en inglés con razonamiento previo a la respuesta (etiquetas think).
- Razonamiento aritmético y de sentido común: en las pruebas del autor respondió correctamente 8 de 8 preguntas cortas (aritmética, hechos, un opuesto, una palabra en francés, una rima).
- Capacidad de responder con y sin modo de razonamiento (`--thinking false`).
- Soporte de conversaciones multi-turno, aunque no verificado con este archivo concreto.
- Tool calling / function calling: no probado con este archivo según la model card.
- Capacidades de visión: no incluidas en esta conversión (el modelo original lee imágenes y vídeo, pero esta versión es solo texto).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma; el modelo base podría tener más, pero no se declara.

## Casos de uso

- Despliegue en servidores sin GPU: el modelo se ejecuta en CPU x86-64 con aproximadamente 26,2 GiB de memoria residente, lo que permite inferencia de un modelo de 27B en máquinas con 32 GB de RAM y sin acelerador dedicado.
- Prototipado y experimentación con LiteRT-LM: sirve para evaluar el runtime de Google AI Edge y el formato `.litertlm` antes de adoptarlo en producción.
- Razonamiento en entornos de escritorio Linux: con un AMD Ryzen 7 5800X el modelo respondió correctamente a preguntas de aritmética y hechos, útil para asistentes locales de uso personal.
- Evaluación comparativa de cuantización: permite medir el impacto de la cuantización int8 frente al modelo original en tareas de razonamiento y generación de texto.
- Pruebas de integración con el ecosistema litert-lm: los desarrolladores pueden validar el pipeline de descarga, ejecución y gestión de conversaciones con un modelo grande real.
- Investigación sobre gestión de caché KV y razonamiento: el mecanismo de filtrado del contenido de razonamiento en la caché KV es un caso de estudio para quienes investigan eficiencia en modelos con cadena de pensamiento.
- Educación y demostraciones: el archivo único de 27,3 GB facilita mostrar el funcionamiento de un modelo grande en entornos académicos con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una comprobación cualitativa: 8 de 8 respuestas correctas en preguntas cortas (aritmética, hechos, un opuesto, una palabra en francés, una rima) en un AMD Ryzen 7 5800X, sin comparación con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU no verificado. En CPU, el pico de memoria residente medido fue de aproximadamente 26,2 GiB (28,1 GB), por lo que se recomienda al menos 32 GB de RAM.
- GPU recomendadas: no verificadas. La GPU de Apple M4 Max falla al crear el motor (`kPingPong requires matching input and output buffer types for state tensor 'kv_cache_r_0'`). No se han probado otras GPU.
- Cabe en consumer GPU: no verificado; el tamaño del archivo (27,3 GB) y el consumo de memoria sugieren que no cabe en GPU de consumo con menos de 32 GB de VRAM.
- Opciones de despliegue: LiteRT-LM (versión 0.20.1 probada en Linux x86-64; 0.21.0 en CPU de Apple M4 Max). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que la velocidad "aún se está ajustando".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B LiteRT (esta conversión) | 27B | 4.096 tokens | LiteRT-LM (int8) | Apache-2.0 | Hugging Face, no oficial |
| Qwen/Qwen3.6-27B (original) | 27B | no disponible en esta ficha | safetensors (presumible) | Apache-2.0 | Hugging Face, oficial |
| Otras conversiones LiteRT-LM de la familia Qwen3.5 | no disponible | no disponible | LiteRT-LM | no disponible | Hugging Face (mencionadas en la model card) |

No se dispone de datos de rendimiento comparativo entre esta conversión y el modelo original ni con otras alternativas.

## Limitaciones y advertencias

- Solo texto: no incluye las capacidades de visión (imágenes y vídeo) del modelo original.
- Contexto limitado a 4.096 tokens en total (prompt, formato de chat, razonamiento y respuesta). En LiteRT-LM 0.19.1, una conversación quedaba inutilizable tras un mensaje que no cabía; se recomienda iniciar una conversación nueva tras ese error.
- Reutilización del motor: antes de LiteRT-LM 0.20.0, una conversación sobre un motor ya usado podía arrancar desde el estado de la conversación anterior (issue #3165). En 0.20.0 cada conversación nueva parte de un estado limpio, pero el issue sigue abierto para rebobinados dentro de una conversación.
- Cuantización de activaciones en tiempo de ejecución en CPU: se cuantizan las entradas de las capas fully connected de 8 bits a 8 bits durante la ejecución, además de los pesos a 8 bits.
- Gestión de la caché KV con razonamiento activado: LiteRT-LM elimina el razonamiento de la caché KV tras cada respuesta y vuelve a prellenar el mensaje del usuario y la respuesta sin él. En 0.20.1 una respuesta en streaming se reporta como terminada mientras el relleno ocurre en segundo plano, y el siguiente mensaje espera a que termine.
- Tool calling y chats multi-turno no probados con este archivo. En chats multi-turno con razonamiento activado, otros archivos de la familia Qwen3.5 perdieron turnos anteriores bajo el filtrado por defecto en algunas builds de LiteRT-LM; desactivar el filtrado o el razonamiento los conservaba.
- Teléfonos: no probado; con 27,3 GB (unos 28,1 GB residentes en Linux) no se espera que quepa en la memoria de un teléfono.
- GPU: la GPU de Apple M4 Max falla al cargar; no se han probado otras GPU, ni la GPU de Android, ni iOS.
- El decodificador no lee ningún token id como padding: recibe embeddings, no token ids, y ninguna de sus operaciones de comparación lee los token ids.
- Conversión no oficial: no es un modelo de Qwen; fue convertida con hf-to-litertlm a partir de la revisión `1cda14dd` del modelo base.
- Riesgo de alucinación y sesgos: no se han documentado en la model card; al ser una conversión del modelo base, hereda los sesgos y riesgos de este, pero no se detallan.
- Restricciones de licencia: Apache-2.0, igual que el original; el texto de la licencia está en `LICENSE`, copiado de Qwen/Qwen3.6-27B.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.6-27B-LiteRT
- Archivo de pesos: https://huggingface.co/mlboydaisuke/Qwen3.6-27B-LiteRT/blob/main/Qwen3.6-27B_int8.litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/blob/1cda14dd71a3f47115850eb790f416f165da1cb5/LICENSE
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- Issue de LiteRT-LM #3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
