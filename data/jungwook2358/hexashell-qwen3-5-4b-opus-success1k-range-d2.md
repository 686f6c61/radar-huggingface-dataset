# jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2

## Resumen

HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, desarrollado por el usuario jungwook2358, orientado a la generacion de codigo de control a partir de observaciones visuales en entornos de robotica. El modelo toma imagenes de observacion junto con instrucciones y produce codigo ejecutable para tareas manipulativas, entrenado sobre 1.000 demostraciones exitosas del benchmark LIBERO-PRO (250 por suite de tareas).

La relevancia de este checkpoint es acotada: se trata de un experimento de investigacion muy especializado en el que se compara una variante de entrenamiento ("Range D2", con distribucion de candidatos centrada en el valor de codigo original) frente a un checkpoint Base emparejado, partiendo ambos de los mismos pesos de Qwen3.5-4B y los mismos ejemplos. Con 23 descargas y 0 likes en el Hub, no es un modelo de proposito general sino una pieza de un estudio sobre como puntuar rangos de tokens durante el ajuste fino de modelos de vision-lenguaje aplicados a robotica.

El checkpoint conserva la arquitectura y el procesador multimodal de Qwen3.5-4B, con pesos en BF16 y licencia Apache 2.0, lo que facilita su reutilizacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) heredada de Qwen3.5-4B; no se detalla la configuracion interna |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con procesador multimodal incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un modelo multimodal de tipo vision-lenguaje con codificador de vision, modulo merger y modelo de lenguaje, y aplica un ajuste fino supervisado completo sobre el modelo de lenguaje manteniendo congelados el codificador de vision y el merger. El entrenamiento se realizo con Transformers 5.4.0, con el modo de razonamiento (etiquetas think) desactivado, en cuatro GPU A100 de 80 GB con PyTorch FSDP2 y precision mixta BF16.

Los datos de entrenamiento consisten en 7.688 ejemplos, 751.588 tokens objetivo originales y 5.426 imagenes de observacion, extraidos de 1.000 demostraciones exitosas de LIBERO-PRO (250 por suite de tareas), excluyendo las semillas de evaluacion 25 y 26. Se realizo una unica epoca con 241 pasos de optimizador, tamano de lote global de 32, semilla 42, AdamW con tasa de aprendizaje maxima de 1e-5, 5% de warmup y decaimiento coseno. La innovacion tecnica declarada es el esquema "Range D2": para los rangos etiquetados se usa una distribucion de candidatos centrada en el valor de codigo original (q[0]), puntuando cada candidato con su propio prefijo, mientras que fuera de esos rangos los objetivos provienen de los tokens del profesor original.

## Capacidades

- Generacion de codigo de control a partir de imagenes de observacion en tareas de robotica manipulativa (pipeline image-text-to-text).
- Comprension de imagenes de observacion de entornos simulados LIBERO-PRO junto con instrucciones en lenguaje natural.
- Generacion de codigo condicionada a la observacion visual, con objetivos de tokens alineados al comportamiento de un profesor ("Opus").
- Conversacion multimodal basica heredada del modelo base Qwen3.5-4B (tag conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento activo ni capacidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de politicas de control en simulacion: el modelo recibe una imagen del estado actual del entorno y una instruccion de tarea y emite codigo que puede ejecutarse en el simulador LIBERO-PRO para mover el brazo roboticos; es adecuado porque fue entrenado exactamente sobre ese formato de observacion-codigo.
- Investigacion en ajuste fino de vision-lenguaje: sirve como punto de comparacion frente al checkpoint Base emparejado para estudiar el efecto del esquema de puntuacion de rangos (Range D2) en la calidad del codigo generado.
- Evaluacion de generalizacion en robotica: al excluir las semillas 25 y 26 del entrenamiento, permite medir el rendimiento en tareas no vistas dentro del mismo benchmark.
- Prototipado de interfaces vision-a-codigo: puede integrarse en un bucle de simulacion donde la imagen renderizada se pasa al modelo y el codigo resultante se valida antes de ejecutarse.
- Generacion de demostraciones sinteticas: el codigo producido puede servir como borrador para ampliar conjuntos de datos de demostraciones en tareas relacionadas.
- Estudio de transferencia desde un modelo generalista: al partir de Qwen3.5-4B, permite analizar cuanto conocimiento previo de vision-lenguaje se conserva tras un SFT especializado de una sola epoca.
- No se recomienda su uso en atencion al cliente, generacion de codigo de proposito general ni produccion sin validacion, dado el dominio estrecho de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento en tareas no vistas (held-out) esta por establecer.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54 mil millones de parametros a 2 bytes), mas memoria para el procesador multimodal, imagenes y cache KV; en la practica se recomienda al menos 16-24 GB en BF16.
- En cuantizacion de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits: alrededor de 3 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 80 GB o H100 para entrenamiento o inferencia en lote; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits (no verificado para este checkpoint).
- Opciones de despliegue: Transformers (cargando con AutoProcessor y Qwen3_5ForConditionalGeneration, segun la model card); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2 | 4,54 mil millones | no disponible | Robotica (LIBERO-PRO), vision-codigo | Apache 2.0 | Hugging Face, 23 descargas |
| HexaShell-Qwen3.5-4B-Opus-Success1K-Base | no disponible (mismo base Qwen3.5-4B) | no disponible | Robotica (LIBERO-PRO), vision-codigo | no disponible en la informacion | Hugging Face (checkpoint emparejado) |
| Qwen3.5-4B | no disponible en la informacion | no disponible | Vision-lenguaje generalista | no disponible en la informacion | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento contienen unicamente demostraciones exitosas, lo que puede sesgar al modelo hacia comportamientos que solo funcionan en condiciones ideales.
- El rendimiento en tareas no vistas (held-out) no ha sido establecido; no hay evidencia publicada de generalizacion.
- La model card advierte explicitamente de que el codigo generado debe validarse en simulacion antes de usarlo para controlar hardware real.
- Dominio muy estrecho: fuera de tareas LIBERO-PRO de robotica manipulativa, el comportamiento no esta caracterizado.
- El modo de razonamiento (etiquetas think) se desactivo durante el entrenamiento; activarlo en inferencia puede degradar la calidad de las salidas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en codigo: no cuantificado, pero relevante dado el dominio de control fisico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de LIBERO-PRO pueden tener condiciones propias que deben verificarse.
- Advertencia de produccion: con 23 descargas y sin benchmarks publicados, no es un modelo validado para despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2
- Checkpoint Base emparejado: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
