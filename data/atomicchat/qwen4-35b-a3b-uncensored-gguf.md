# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante tecnicas de abliteration sobre el modelo base, orientada a eliminar las capas de rechazo del modelo original y facilitar el uso local en llama.cpp y en la aplicacion Atomic Chat.

El modelo es multimodal (pipeline image-text-to-text), con arquitectura MoE segun indica el sufijo A3B del nombre (35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token). Se distribuye en cuantizaciones de 2 a 4 bits (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M) en dos shards, junto con un LoRA de reparacion opcional para la version v6. El repo tambien aloja safetensors BF16, FP8 y NVFP4 de la version 1.8, y el autor publica una variante MLX de 4 bits en otro repositorio.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo mediante cuantizacion agresiva, con la posibilidad de aplicar un LoRA de reparacion que, segun el autor, reduce un 19,1% los tokens de salida y un 17,1% el tiempo frente a la version 1.8 en 2.400 ejecuciones emparejadas. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (GGUF); BF16, FP8, NVFP4 (safetensors); MLX 4-bit en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La variante de AtomicChat aplica abliteration sobre el modelo base para eliminar los mecanismos de rechazo, y genera las cuantizaciones GGUF con imatrix (quantizacion guiada por matriz de importancia). La version v6 incorpora ademas un LoRA de reparacion (Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf) que se aplica en tiempo de inferencia para recuperar calidad tras la abliteration. El autor reporta que, en 2.400 ejecuciones emparejadas, v6 con Repair emplea un 19,1% menos de tokens de salida y un 17,1% menos de tiempo que v1.8.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4; no se detallan benchmarks).
- Ejecucion local en llama.cpp y en la aplicacion Atomic Chat.
- Aplicacion de LoRA de reparacion para mitigar la perdida de calidad de la abliteration.
- Variante abliterated que reduce los rechazos del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Thinking mode, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2/IQ3/IQ4 permiten cargar un MoE de 35B en GPUs de 16-24 GB, aprovechando que solo ~3B parametros estan activos por token para mantener un throughput razonable.
- Asistentes conversacionales sin filtros de rechazo: la abliteration elimina las capas de rechazo, util para investigacion sobre seguridad, red teaming y evaluacion de sesgos en entornos controlados.
- Procesamiento de imagenes y texto en pipelines locales: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados sin enviar datos a la nube.
- Integracion en Atomic Chat y llama.cpp: el formato GGUF y la aplicacion del autor permiten desplegar el modelo en escritorio con el LoRA de reparacion para recuperar calidad.
- Evaluacion comparativa de cuantizaciones: el repo ofrece cinco niveles de cuantizacion en dos versiones (v1.8 y v6), lo que permite medir el impacto de la cuantizacion en calidad y velocidad con el mismo modelo.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o scripts mediante llama.cpp, con la ventaja de no requerir conexion externa ni API de pago.
- Experimentacion con LoRA de reparacion: el LoRA publicado permite estudiar el efecto de la abliteration y su correccion sobre un modelo MoE multimodal.

## Benchmarks y rendimiento

El autor publica una comparativa interna entre las ocho variantes GGUF (v1.8 y v6 con Repair) basada en 2.400 ejecuciones emparejadas. Los unicos datos numericos disponibles son:

| Metrica | v6 con Repair frente a v1.8 |
|---|---|
| Tokens de salida | -19,1% |
| Tiempo de ejecucion | -17,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 1072,0 GB en total, pero ese tamano incluye todas las cuantizaciones, los safetensors BF16/FP8/NVFP4 y los shards de ambas versiones; no debe usarse para inferir el tamano de una cuantizacion concreta.
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo (35B totales, ~3B activos) y las cuantizaciones de 2 a 4 bits, es plausible que las variantes IQ2/IQ3 quepan en GPUs de 16-24 GB, pero el autor no publica requisitos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion; las cuantizaciones IQ2_XS, IQ2_XXS, IQ3_S e IQ4_XS estan disenadas para reducir huella de memoria, pero no se especifica VRAM minima.
- Opciones de despliegue: llama.cpp (soporte oficial del formato GGUF), aplicacion Atomic Chat, MLX (variante 4-bit en repo separado), API Uncensored de aimlapi.com.
- Latencia y throughput: no disponible; solo se reporta la mejora relativa de v6 con Repair (-17,1% de tiempo) frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Abliterated, multimodal, cuantizaciones IQ2-IQ4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo original sin abliteration |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit | Misma familia, formato Apple Silicon |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino o inapropiado sin filtros; debe usarse en entornos controlados y con supervision.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la abliteration y la cuantizacion agresiva (IQ2/IQ3) pueden degradar la calidad respecto al modelo base.
- Las cuantizaciones de 2 bits (IQ2_XS, IQ2_XXS) suelen introducir perdida notable de calidad; el autor recomienda usar v6 con el LoRA de reparacion para mitigarlo.
- La informacion sobre contexto, idiomas, tool calling y requisitos de hardware no esta disponible en la model card.
- El repo ocupa 1072,0 GB en total; descargar solo los shards de la cuantizacion deseada.
- Las versiones v6 y v1.8 usan los mismos nombres de fichero; deben guardarse en carpetas separadas para evitar confusiones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No se han publicado benchmarks estandar, por lo que no es posible comparar su rendimiento con otros modelos de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparacion (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
