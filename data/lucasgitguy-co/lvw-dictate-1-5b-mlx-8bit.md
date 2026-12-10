# Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit

## Resumen

LvW-Dictate-1.5B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo LvW-Dictate-1.5B, publicada por el usuario Lucasgitguy-co. El modelo base es un transformer de tipo llama con 1.078.285.824 parametros reales (segun los safetensors del repositorio), orientado, por su nombre, a tareas de dictado o transcripcion asistida, aunque la model card no detalla la tarea exacta ni el pipeline. La version que nos ocupa ha sido generada con `mlx_lm.convert` mediante la herramienta lvw-calibrate del propio autor y esta pensada para ejecutarse en hardware Apple Silicon a traves del framework MLX.

La relevancia de esta ficha radica en que documenta una cuantizacion de 8 bits con una fidelidad numerica muy alta respecto al modelo original en BF16: la divergencia KL media es de 0,0030 y el 96,9 % de los tokens predichos coinciden con los del modelo de referencia. Frente a la variante de 4 bits del mismo autor (KLD media de 0,2803), la version de 8 bits conserva mucho mejor la distribucion original a costa de velocidad (75 tok/s frente a 125,1 tok/s en un Apple M4 de 16 GB).

El repositorio ocupa 1,1 GB, tiene licencia Apache 2.0 y registra 35 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre el pipeline, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (deducido del tag `llama`) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien 4 bits MLX, int8/int4 OpenVINO y variantes GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla del tag `llama`, por lo que se asume una arquitectura transformer decoder-only de la familia Llama con aproximadamente 1.080 millones de parametros. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion, no en el entrenamiento original.

La innovacion tecnica documentada es el procedimiento de calibracion y evaluacion de la cuantizacion. El autor emplea `mlx_lm.convert` junto con la herramienta lvw-calibrate y mide la divergencia KL respecto al modelo BF16 sobre un conjunto de validacion (`calibration/heldout.txt`) siguiendo el metodo de llama-perplexity para GGUF: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens en total). El repositorio incluye ademas los conjuntos de calibracion y las instrucciones para afinar el modelo.

## Capacidades

- Generacion de texto autoregresiva: el smoke test de la model card muestra una continuacion correcta ("The capital of France is Paris").
- Razonamiento y respuesta a instrucciones: no hay informacion especifica en la model card; el nombre "Dictate" sugiere un uso orientado a dictado, pero no se documenta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Dictado y transcripcion asistida en macOS: dado el nombre del modelo y su empaquetado en MLX, el uso natural es la generacion de texto ligera en aplicaciones de escritorio de Apple Silicon, donde el modelo cabe en memoria unificada sin GPU dedicada.
- Prototipado local en equipos Apple: con 1,1 GB de pesos y 1,3 GB de memoria pico, permite iterar rapidamente en un Mac sin infraestructura de servidor.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia practica para comparar 8 bits frente a 4 bits, int8 OpenVINO y GGUF en terminos de KLD y coincidencia de tokens.
- Generacion de texto de baja latencia en el dispositivo: los 75 tok/s en un M4 de 16 GB lo hacen adecuado para completar frases o sugerencias en tiempo real dentro de una aplicacion local.
- Base para fine-tuning: la carpeta `training/` del repositorio explica como afinar el modelo, lo que permite adaptarlo a dominios concretos (por ejemplo, vocabulario de dictado especializado).
- Experimentacion con MLX: util para desarrolladores que quieran integrar inferencia MLX en pipelines propios con `mlx_lm.generate` y comparar su fidelidad frente a otras cuantizaciones.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de cuantizacion (KLD respecto al modelo BF16) y velocidad medida en un Apple M4 con 16 GB:

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits (este repo) | 0,0030 | 0,015 | 96,9 % | 75,0 |
| MLX 4 bits | 0,2803 | 1,640 | 72,3 % | 125,1 |
| OpenVINO int8 (CPU) | 0,0076 | 0,036 | 94,6 % | 30,5 |
| OpenVINO int4 (CPU) | 0,1377 | 0,806 | 80,7 % | 21,0 |

Como referencia adicional, el autor cita para GGUF con llama.cpp sobre el mismo texto: Q4_K_M 0,1144 en modo plano y 0,0221 en modo dinamico. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el smoke test reporta 1,304 GB de memoria pico con los pesos de 8 bits (repositorio de 1,1 GB).
- GPU recomendadas: hardware Apple Silicon con MLX; el autor mide en un Apple M4 con 16 GB de memoria unificada.
- Compatibilidad con GPU consumer: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA en esta variante (para ello habria que usar las variantes GGUF u OpenVINO del mismo autor).
- Opciones de despliegue: MLX (`mlx_lm.generate`); el ecosistema del autor incluye tambien GGUF (llama.cpp) y OpenVINO para CPU.
- Latencia y throughput: 75 tok/s en generacion y 52,6 tok/s en procesamiento de prompt sobre Apple M4 de 16 GB, segun el smoke test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-MLX-8bit | 1.078 M | No disponible | MLX 8 bits | Apache 2.0 | KLD 0,0030; 75 tok/s en M4 |
| LvW-Dictate-1.5B-MLX-4bit | 1.078 M (aprox.) | No disponible | MLX 4 bits | Apache 2.0 | KLD 0,2803; 125,1 tok/s en M4 |
| LvW-Dictate-1.5B (BF16) | 1.078 M | No disponible | safetensors | Apache 2.0 | Modelo de referencia; ejecutado en PyTorch |
| LvW-Dictate-1.5B-GGUF | 1.078 M (aprox.) | No disponible | GGUF | Apache 2.0 | Q4_K_M KLD 0,1144; dinamico 0,0221 |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria (1-2B parametros orientados a dictado), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base LvW-Dictate-1.5B antes de desplegarlo en produccion.
- Caveat de plataforma: esta variante esta empaquetada para MLX y solo se ejecuta de forma nativa en Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF u OpenVINO.
- Madurez: el repositorio tiene 35 descargas y 0 likes, sin pipeline declarado ni datos de entrenamiento publicados, por lo que su validacion en produccion es limitada.
- Fecha de creacion: la model card indica 2026-12-06, fecha posterior a la actual; conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
