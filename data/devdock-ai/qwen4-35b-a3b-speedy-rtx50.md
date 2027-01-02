# DevDock-AI/Qwen4-35B-A3B-Speedy-RTX50

## Resumen
Qwen4-35B-A3B-Speedy-RTX50 es una cuantizacion en 4 bits del modelo MoE Qwen4-35B-A3B, empaquetada en un formato propietario ("Speedy") que la GPU RTX 50 (arquitectura Blackwell) puede ejecutar directamente. La publica el usuario DevDock-AI dentro de su coleccion "Speedy models" y esta pensada para una unica tarjeta RTX 5090 con 24 GB o mas, tanto de escritorio como de portatil, sobre Linux con al menos 32 GB de RAM en el sistema.

El problema que resuelve es la velocidad y la huella de memoria: en lugar de depender de un GGUF generico, el formato Speedy incluye los pesos cuantizados a 4 bits en safetensors repartidos por expertos (40 ficheros, uno por capa) y una parte densa separada, con un total de 20,6 GB en el repositorio (34,1 GB en total). El autor reporta 840 tokens/s en escritura de un chat, 2,9 s para leer 100.000 tokens y 0,05 s hasta que empieza la siguiente respuesta, ademas de decodificacion especulativa y soporte de entrada de imagen.

Su relevancia es acotada pero concreta: solo sirve para usuarios de RTX 5090 que quieran inferencia local muy rapida con un MoE de 35B totales y 3B activos, y solo con el runtime Speedy 0.8.2 o superior, version que aun no ha sido publicada. No es un formato portable a vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (modelo base Qwen4-35B-A3B), cuantizado a 4 bits en formato Speedy |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | No disponible de forma explicita; el autor mide 2,9 s en leer 100.000 tokens |
| Tipos de cuantizacion | 4 bits (4-bit float-esque, segun nombre `model-4bit-float.speedy`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors dentro de un directorio Speedy propio (`model-4bit-float.speedy/`) con `manifest.json`; 40 ficheros de expertos + `dense.safetensors` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token. El paquete Speedy separa la parte densa (`dense.safetensors`, 2,4 GB) de los expertos, almacenados en 40 ficheros `experts-00` a `experts-39.safetensors` (18,1 GB en total), un fichero por capa. Un `manifest.json` declara que ficheros componen el modelo.

La model card indica que el pipeline es image-text-to-text, por lo que hereda del modelo base la capacidad de entrada multimodal. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF/DPO. La innovacion tecnica destacable por parte del autor es el formato propietario compatible solo con el runtime Speedy, que segun la model card permite lectura directa por GPU, decodificacion especulativa y unos tiempos medidos muy agresivos; no se documenta el algoritmo interno de cuantizacion ni el de decodificacion especulativa.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno, con tiempo medido de 0,05 s hasta el inicio de la siguiente respuesta.
- Procesamiento de prompts largos (el autor reporta 2,9 s para leer 100.000 tokens).
- Generacion de codigo: el tag `coding` aparece en los metadatos del modelo.
- Capacidad multimodal de entrada image-text-to-text, heredada del pipeline declarado.
- Uso de decodificacion especulativa habilitada por el runtime Speedy (tag `speculative-decoding`).
- Rendimiento de escritura reportado en 840 tokens/s en un chat.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues concretas: no disponible.

## Casos de uso
- Asistente de codigo interactivo en una RTX 5090: con 840 tokens/s de escritura y 0,05 s de latencia inicial, permite ciclos de completado casi instantaneos en editores integrados. Adecuado porque el modelo esta ajustado para una tarjeta RTX 50 con 24 GB.
- Analisis de repositorios largos: los 2,9 s para leer 100.000 tokens permiten cargar varios ficheros completos de un proyecto y consultar sobre ellos en una sola pasada, si el contexto del modelo base lo alcanza.
- Chat multimodal local: al ser image-text-to-text, admite analizar capturas, diagramas o imagenes dentro de una conversacion con el mismo modelo cuantizado.
- Prototipado experimental de agentes en local: la velocidad alta de generacion reduce el bucle de iteracion cuando se estan probando ideas de razonamiento multi-paso, aunque el soporte formal de tool calling no esta confirmado.
- Pruebas de evaluacion rapida de prompts: 840 tokens/s hace viable generar decenas de respuestas por segundo para comparar plantillas de prompting.
- Sustitucion de APIs online en entornos de investigacion con Linux y GPU RTX 5090, donde no se quiere enviar codigo a servicios externos y se acepta la restriccion de tener Speedy 0.8.2.
- Benchmarking de la mejora frente a GGUF en la misma tarjeta: el autor compara contra cloudpc/unsloth GGUF para tarjetas de menos memoria, por lo que este paquete sirve para medir el salto de rendimiento en 24 GB.

## Benchmarks y rendimiento
El autor publica solo medidas de rendimiento del runtime, no de calidad de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de escritura | 840 tokens/s | chat individual |
| Lectura de prompt | 2,9 s | 100.000 tokens |
| Latencia inicial | 0,05 s | hasta el inicio de la siguiente respuesta |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- VRAM: se necesita una RTX 50 con 24 GB o mas; el autor exige al menos 23,4 GB libres en la tarjeta en tiempo de ejecucion. El modelo ocupa 20,6 GB (`model-4bit-float.speedy/`).
- GPU recomendadas: RTX 5090 de escritorio (32 GB) y RTX 5090 de portatil (24 GB). El autor lo ha probado en una RTX 5090 con memoria limitada a 24 GB, no en una tarjeta real de 24 GB.
- Compatibilidad: explicitamente no soportado en RTX 50 de 8, 12 o 16 GB, ni en RTX 20, 30 o 40, ni en Mac. Para esas tarjetas propone GGUF de terceros.
- RAM del sistema: 32 GB como minimo, segun la model card.
- Sistema operativo: Linux (Windows no probado).
- Despliegue: exclusivamente runtime Speedy 0.8.2 o superior (`./setup.sh --family qwen4`), version aun no publicada en el momento de la model card. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 840 tokens/s de generacion, 0,05 s de latencia inicial y 2,9 s de lectura de 100.000 tokens, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-RTX50 | 35B totales, ~3B activos | No especificado (lectura 100k en 2,9 s) | 840 tokens/s, 0,05 s latencia inicial | Apache 2.0 | Solo con Speedy 0.8.2 (no publicada), solo RTX 5090 24 GB+ |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face, formato original |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | No disponible | No disponible en esta ficha | Apache 2.0 (heredada) | GGUF para RTX 50 de 8-16 GB y RTX 20/30/40/Mac |
| DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Speedy, tarjetas RTX 30/40 con 8-20 GB |

## Limitaciones y advertencias
- Dependencia estricta de Speedy 0.8.2: la version del runtime necesaria "no ha sido publicada todavia", por lo que las versiones anteriores no pueden leer estos ficheros.
- Requisito de hardware muy estricto: solo RTX 50 con 24 GB o mas (esencialmente RTX 5090). El autor excluye RTX 20/30/40 y Mac.
- No se ha probado en una tarjeta de 24 GB real, solo simulando 24 GB sobre una RTX 5090.
- Windows no probado; el soporte declarado es Linux.
- Con 24 GB libres debe haber al menos 23,4 GB disponibles en la tarjeta, por lo que conviene cerrar juegos y programas que usen GPU antes de arrancar.
- Formato propietario no portable: no se puede emplear con llama.cpp, vLLM, Ollama ni TGI; la portabilidad frente al GGUF de unsloth es practicamente nula.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card mas alla de las caracteristicas del modelo base Qwen4-35B-A3B; al ser una cuantizacion de 4 bits, puede haber degradacion adicional de calidad frente al modelo original.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue concreta.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones comerciales adicionales conocidas.
- Soporte de tool calling, agentes y capacidad multimodal concreta no confirmado en la model card; solo el pipeline image-text-to-text y el tag `coding` se declaran.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX50
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Speedy: https://github.com/DevDock-AI/Speedy
- Coleccion Speedy models: https://huggingface.co/collections/DevDock-AI/speedy-models-6b33d93d2f203ecc63c45ae1
- Variante para RTX 30/40 8-20 GB: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB
- GGUF alternativo de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Comparativa de GPUs RTX 50 de escritorio (NVIDIA): https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
- Comparativa de GPUs RTX 50 de portatil (NVIDIA): https://www.nvidia.com/en-us/geforce/laptops/compare/
- Columna Speedy de Muse-Glimmer-1.5-30B en la misma coleccion: https://huggingface.co/DevDock-AI/Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB
