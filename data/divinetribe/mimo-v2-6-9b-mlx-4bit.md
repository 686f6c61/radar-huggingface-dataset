# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantizacion en 4 bits para MLX del checkpoint MiMo-V2.6-Distill-Qwen-9B de Xiaomi, publicada por el usuario divinetribe. El modelo original es un modelo agente multimodal de 9.4B parametros obtenido mediante ajuste supervisado de Qwen3.5-9B sobre datos generados por la familia MiMo, orientados a programacion, tareas de agente generales, programacion visual y ciberseguridad. Esta variante mantiene intacta la torre de vision y comprime los pesos con precision mixta a 5.059 bits por peso (grupo de 64), lo que reduce el repositorio a 6.0 GB.

Su relevancia practica radica en que permite ejecutar en Apple Silicon, con mlx-vlm, un modelo que lee imagenes y escribe codigo en una maquina de 8 GB de memoria unificada, algo inviable con el checkpoint bf16. La licencia MIT del modelo fuente y de la cuantizacion facilita el uso comercial, y el checkpoint declara un resultado de 61.1 en SWE-bench Verified (avg@3) frente a 60.0 de su base Qwen3.5-9B, un dato relevante para evaluar modelos de agente de codigo de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: torre de vision `qwen3_5_vision` + decodificador de texto `qwen3_5_text` |
| Parametros totales | 9.4B (modelo fuente) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con precision mixta (5.059 bits por peso, group size 64); existen builds bf16 y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Biblioteca de inferencia | mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 6.0 GB |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (a su vez basado en Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El checkpoint fuente sigue la arquitectura `Qwen3_5ForConditionalGeneration`, en la que una torre de vision `qwen3_5_vision` procesa las imagenes y alimenta a un decodificador de texto `qwen3_5_text`. Con 9.4B parametros, el modelo original se obtuvo por ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren cuatro dominios: programacion, tareas de agente generales, programacion visual y ciberseguridad. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO; el informe tecnico citado por el autor se titula *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement*, lo que sugiere que la familia MiMo-V2.6 se apoya en aprendizaje por refuerzo, aunque no se especifica el procedimiento aplicado a este checkpoint concreto.

La unica transformacion realizada en este repositorio es la cuantizacion a 4 bits para el runtime MLX, con grupo de 64 y precision mixta que mantiene capas sensibles a mayor precision (5.059 bits por peso de media) y conserva la torre de vision sin cuantizar. El autor declara haber sometido esta build a la misma prueba de lectura de poses que las versiones bf16 y 8-bit, con resultado correcto en el recuento de extremidades y la identificacion de la superposicion del avatar sobre la imagen real de fondo.

## Capacidades

- Generacion de texto y razonamiento de tipo conversacional, con soporte multi-turno mediante plantilla de chat.
- Comprension de imagenes y generacion de texto a partir de imagenes (image-text-to-text), incluida descripcion detallada de escenas, recuento de objetos y lectura de figuras superpuestas.
- Generacion y edicion de codigo, con enfasis en flujos de agente de programacion.
- Programacion visual: lectura de capturas de pantalla para reconstruir codigo y generacion de texto alternativo para imagenes de producto e interfaces.
- Tareas de agente: la model card etiqueta el modelo como "agentic" y cita datos de entrenamiento de tareas de agente generales y ciberseguridad; no se documenta el formato exacto de tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible (la model card no menciona etiquetas think ni un modo thinking).
- Entrada de audio: no soportada segun la informacion disponible.

## Casos de uso

- Agente de programacion local en Apple Silicon: el modelo puede resolver issues reales de repositorios (SWE-bench Verified es su benchmark de referencia) ejecutandose en un portatil con 8 GB de memoria unificada, lo que permite iterar sobre codigo sin depender de APIs externas.
- Control de calidad de vision por computador en videojuegos de movimiento: tal como documenta la model card, se le envia un fotograma con un avatar objetivo superpuesto a la camara y se le pregunta si la pose dibujada es anatomicamente correcta y si hay extremidades sobrantes o ausentes; el modelo responde con recuento de extremidades y observaciones sobre la superposicion.
- Generacion automatica de texto alternativo: el modelo describe imagenes de producto e interfaces de usuario, lo que permite poblar atributos `alt` en catalogos y tiendas con descripciones basadas en los pixeles reales.
- Reconstruccion de codigo desde capturas de pantalla: a partir de una captura de una interfaz o un fragmento de codigo mostrado en pantalla, el modelo produce codigo equivalente, util en tareas de migracion de prototipos visuales a componentes reales.
- Revision de seguridad asistida en local: el checkpoint se entreno sobre datos de ciberseguridad, por lo que puede emplearse como primer filtro para revisar fragmentos de codigo y configuraciones en entornos donde no se permite enviar codigo a la nube.
- Automatizacion de tareas de agente con contexto visual: pipeline que combina capturas de pantalla y peticiones en lenguaje natural (por ejemplo, rellenar formularios o resumir paneles de control) ejecutandose integramente en el dispositivo.
- Prototipado rapido de aplicaciones multimodal en macOS: gracias a la API de mlx-vlm, se puede llamar al modelo desde Python con unas pocas lineas para probar ideas de producto antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61.1 | 60.0 |

Los datos proceden del informe tecnico de MiMo-V2.6 y de la model card del autor de la cuantizacion. Las cifras de MiMo Code y MiMo Visual Coding que aparecen en el informe son conjuntos internos de los autores y no forman parte de un leaderboard externo. La cuantizacion a 4 bits introduce una perdida de precision frente a bf16; no se publican resultados de benchmarks medidos sobre esta build concreta, por lo que se espera una variacion ligera respecto a los numeros anteriores. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6 GB de pesos en 4 bits; disenado por el autor para maquinas de 8 GB de memoria unificada. No se publica una estimacion de memoria pico durante la inferencia con imagenes.
- GPU o plataformas recomendadas: Apple Silicon con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no es ejecutable en CUDA sin reconversion.
- Cabe en consumer GPU: si, en Macs de 8 GB o mas de memoria unificada. No se distribuye en formato GGUF ni en pesos compatibles con GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-vlm (biblioteca oficial de carga para este repo). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia.
- Otros builds del mismo autor para comparar consumo: bf16 (calidad completa) y 8-bit, ambos con la torre de vision conservada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (este) | 9.4B | no disponible | SWE-bench Verified 61.1 (heredado del checkpoint fuente) | MIT | MLX 4-bit, mlx-vlm, 6.0 GB |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9.4B | no disponible | SWE-bench Verified 61.1 (avg@3) | MIT | pesos originales, no MLX |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | SWE-bench Verified 60.0 (avg@3) | no disponible | transformers / ecosystem Qwen |
| Builds bf16 y 8-bit del mismo autor | 9.4B | no disponible | sin datos publicados | MIT | MLX bf16 / 8-bit |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de tamano y tarea similares en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje de 9B, puede generar codigo y descripciones plausibles pero incorrectas; la prueba de pose documentada muestra ademas un sesgo de lectura concreto (coloca los brazos bajos en lugar de en guardia), atribuido al modelo fuente y no a la cuantizacion.
- Precision reducida por cuantizacion: esta build de 4 bits con precision mixta (5.059 bits por peso) sacrifica exactitud frente a bf16; el autor recomienda bf16 para calidad maxima y 8-bit como termino medio.
- Sesgos conocidos: no hay informacion sobre evaluaciones de sesgo, toxicidad o sesgo de genero en la model card.
- Idiomas: no se declaran los idiomas soportados; no se debe asumir un buen rendimiento en castellano sin evaluarlo.
- Contexto e idioma: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Compatibilidad de plataforma: los pesos son MLX, exclusivos de Apple Silicon; para CUDA habria que partir del checkpoint original o reconvertir.
- Licencia: MIT en el modelo fuente y en la cuantizacion, sin restricciones conocidas para uso comercial; no obstante, las dependencias (mlx-vlm, MLX) tienen sus propias licencias que deben revisarse.
- Trazabilidad: el autor de la cuantizacion declara que el unico trabajo realizado es la conversion a 4 bits; la calidad del modelo corresponde integramente al equipo de Xiaomi. Las cifras de benchmark citadas no han sido verificadas independientemente sobre esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Build bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Checkpoint fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- SWE-bench: https://www.swebench.com/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
