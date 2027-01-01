# modrun/Muse-Glimmer-1.5-30B-MLX-4bit-DWQ

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit-DWQ es una cuantizacion a 4 bits en formato MLX del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario modrun (TweakLabs). Emplea la tecnica DWQ (Distilled Weight Quantization) de Apple MLX, que congela los pesos enteros de 4 bits y optimiza unicamente las escalas y los sesgos (el 3,13 % de los parametros) mediante divergencia KL frente al profesor BF16 de 59 GB. El objetivo es reducir el peso en disco y la memoria necesaria para inferencia en Apple Silicon sin degradar apenas la calidad: segun el autor, reduce la divergencia KL de validacion un 45,0 % (de 0,100 a 0,055) respecto a su cuantizacion RTN equivalente.

El resultado ocupa 15,67 GB, con group_size=64 y cuantizacion afin de alineacion de 16 bytes para mmap de Metal sin copias. El autor reporta tambien la eliminacion de la torre de vision (vision_tower) del modelo base, con la etiqueta text-only, que ahorra 1,19 GB (de 16,86 GB a 15,67 GB). La ficha del repositorio no proporciona datos sobre arquitectura interna, longitud de contexto, numero de parametros estimados ni idiomas soportados del modelo base.

Las cifras del autor sobre el rendimiento de inferencia se obtienen en un chip M5 Max con 128 GB y con el runtime river (v0.2.2+) en modo servidor: 28,9 tok/s en decodificacion plana con M=1, 115,2 tok/s con decodificacion especulativa DFlash-2 en tareas de JSON y 60,4 tok/s con esfuerzo bajo y DFlash-2 en tareas de matematicas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la ficha; etiquetas del modelo base: muse_glimmer) |
| Parametros totales | el recuento del repositorio esta sin verificar; el ID indica 30B, pero el README no lo confirma; no disponible como cifra verificada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, DWQ (Distilled Weight Quantization), group_size=64, afin, alineacion de 16 bytes para mmap de Metal; pesos enteros congelados, optimizacion de scales y biases (3,13 % de parametros) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo: 15,7 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (relacion: quantized) |
| Torre de vision | eliminada en esta cuantizacion (etiqueta text-only) |
| Runtime recomendado | river v0.2.2+ y mlx-lm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de los pesos del modelo base meta-models/Muse-Glimmer-1.5-30B. La arquitectura del modelo base no se describe en la informacion disponible; unicamente se indica que el modelo base contaba con una torre de vision (vision_tower), eliminada en esta cuantizacion para obtener una variante solo de texto. La cuantizacion se realiza con mlx_lm.quant.dwq (Apple MLX) con group_size=64 y esquema afin. Los pesos enteros de 4 bits se congelan y la destilacion optimiza solo las escalas y los sesgos, que representan el 3,13 % de los parametros, mediante divergencia KL contra el profesor BF16 de 59 GB.

La destilacion se llevo a cabo sobre 512 secuencias de entrenamiento y 32 de validacion de allenai/tulu-3-sft-mixture, con seq_len=512, lr=5e-7 y top-1024 logits del profesor. No se informa de otras fases de entrenamiento (SFT, RLHF, DPO) ni de la composicion detallada del dataset del modelo base.

## Capacidades

- Generacion de texto (etiqueta text-generation).
- Uso conversacional (etiqueta conversational).
- Ejecucion en Apple Silicon via Metal y mmap sin copias.
- Compatible con los runtimes river (v0.2.2+) y mlx-lm.
- Decodificacion especulativa con DFlash-2: el README incluye instrucciones para combinarlo con un modelo asistente (Muse-Glimmer-1.5-30B-assistant-MLX-4bit) con --draft-block-size 16.
- Modos de esfuerzo configurables: --effort off, low (se menciona en resultados de matematicas).
- Capacidad multimodal: no disponible en esta cuantizacion; la torre de vision se elimino y el modelo es text-only.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: gracias a los 15,67 GB del checkpoint y a la alineacion de 16 bytes para mmap de Metal, el modelo cabe en equipos con 32 GB de memoria unificada o superiores y se ejecuta con river o mlx-lm sin GPU dedicada.
- Asistentes conversacionales en local: la libreria mlx y la etiqueta conversational permiten integrar el modelo en aplicaciones de chat de escritorio o portatiles Mac sin enviar datos a la nube.
- Generacion de JSON estructurado: el autor reporta 115,2 tok/s con DFlash-2 sobre M5 Max en tareas estilo JSON, lo que es adecuado para pipelines que generan salidas estructuradas de forma interactiva.
- Razonamiento matematico interactivo: con effort en modo low y DFlash-2 el autor mide 60,4 tok/s, util para asistencia paso a paso de matematicas en local.
- Investigacion en cuantizacion: el repositorio es un ejemplo reproducible de DWQ sobre un modelo de 30B, con comparacion frente a cuantizacion RTN y 8 bits, util para evaluar tecnicas de destilacion de cuantizacion.
- Integracion en pipelines de generacion de codigo en local: el lexico de pruebas del autor incluye perplejidad sobre codigo Swift no visto (1,8673 en DWQ frente a 1,8010 en 8 bits), lo que permite evaluar el modelo en tareas de codigo con una perdida pequena de calidad por un ahorro de aproximadamente la mitad de memoria.
- Pruebas comparativas de decodificacion especulativa: el modelo se puede combinar con el asistente MLX de 4 bits incluido en las instrucciones de river para medir aceleraciones con DFlash-2 en flujos de generacion largos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en un chip M5 Max con 128 GB, usando el runtime river para las cifras a M=1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Checkpoint | Tamano | KL valida vs BF16 | PPL en codigo no visto | Plano (M=1) | JSON (+DFlash-2) | Matematicas (low, +DFlash-2) |
|---|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-1.5-30B-MLX-8bit (ref) | 31,71 GB | — | 1,8010 | 15,9 tok/s | 101,0 tok/s | 44,5 tok/s |
| Muse-Glimmer-1.5-30B-MLX-4bit (RTN) | 16,86 GB | 0,100 | 1,8716 | 28,7 tok/s | 127,9 tok/s | 60,2 tok/s |
| Muse-Glimmer-1.5-30B-MLX-4bit-DWQ (este modelo) | 15,67 GB | 0,055 (-45 %) | 1,8673 | 28,9 tok/s | 115,2 tok/s | 60,4 tok/s |
| Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ | 14,45 GB | 0,084 (-71 %) | 1,9771 | 32,2 tok/s | 113,7 tok/s | 50,3 tok/s |

Nota: la divergencia KL y la perplejidad son metricas frente al profesor o a un conjunto de prueba; los valores de tok/s corresponden exclusivamente a M5 Max con river.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 15,67 GB; se necesita al menos esa memoria para cargar los pesos, mas la memoria del contexto y del estado del runtime. El autor no proporciona cifras de pico de memoria.
- GPU recomendadas: Apple Silicon (el modelo es MLX y usa Metal); el autor reporta cifras en M5 Max con 128 GB. No se indican resultados en otros chips ni en GPU NVIDIA/AMD.
- Compatible con consumidor: si, en equipos Apple Silicon con al menos 32 GB de memoria unificada (estimacion razonable para cargar 15,67 GB mas contexto; no es una cifra publicada por el autor).
- Opciones de despliegue: libreria mlx y river v0.2.2+ (con soporte de DFlash-2 y del modelo asistente); no se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 28,9 tok/s en decodificacion plana M=1; 115,2 tok/s en JSON con DFlash-2; 60,4 tok/s en matematicas con effort low y DFlash-2; todos en M5 Max 128 GB.

## Comparativa con modelos similares

Se comparan las cuantizaciones del mismo modelo base con datos del autor.

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | KL vs BF16 | Tok/s plano (M5 Max) |
|---|---:|---|---|---|---:|---:|
| Muse-Glimmer-1.5-30B-MLX-8bit | 31,71 GB | no disponible | Apache 2.0 | Hugging Face | — | 15,9 |
| Muse-Glimmer-1.5-30B-MLX-4bit (RTN) | 16,86 GB | no disponible | Apache 2.0 | Hugging Face | 0,100 | 28,7 |
| Muse-Glimmer-1.5-30B-MLX-4bit-DWQ (este modelo) | 15,67 GB | no disponible | Apache 2.0 | Hugging Face | 0,055 | 28,9 |
| Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ | 14,45 GB | no disponible | Apache 2.0 | Hugging Face | 0,084 | 32,2 |

No se dispone de comparaciones con modelos de otros proveedores (por ejemplo, LLaMA, Qwen o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion.
- Riesgo de alucinacion: no se documenta; los valores de KL y perplejidad por si solos no permiten acotarlo.
- Longitud de contexto e idiomas: no disponibles en la ficha; no asumir ventanas largas ni multilingue.
- Restricciones de licencia: Apache 2.0; se permite uso comercial, pero se recomienda revisar la licencia del modelo base y la atribucion a meta-models, modrun y TweakLabs.
- El autor elimina la torre de vision en esta cuantizacion; no usar este checkpoint para tareas multimodales con imagen.
- Las cifras de rendimiento (tok/s y KL) son mediciones del autor en un unico chip (M5 Max 128 GB) y con un runtime concreto (river); no son valores verificados de forma independiente.
- El recuento de parametros del repositorio aparece marcado como sin verificar en la informacion; no inferir tamano real de parametros a partir de los 15,7 GB del repo.
- Requiere libreria mlx; no es un checkpoint GGUF y no es directamente compatible con llama.cpp, Ollama, vLLM o TGI.
- El modelo asistente para DFlash-2 (Muse-Glimmer-1.5-30B-assistant-MLX-4bit) se descarga aparte y anade memoria.
- El repositorio muestra 0 descargas y 0 likes, creado y actualizado el 2027-01-01; no hay evidencia publica de adopcion ni de pruebas de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-4bit-DWQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime river (Hugging Face): https://huggingface.co/modrun/river
- Runtime river (GitHub): https://github.com/tweak-labs/river
- Cuantizacion 3 bits: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ
- Modelo asistente para DFlash-2: modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Dataset citado: allenai/tulu-3-sft-mixture
- Organizacion: https://huggingface.co/modrun
- TweakLabs: https://tweaklabs.org
